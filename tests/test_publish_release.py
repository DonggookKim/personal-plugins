"""Offline release publishing tests; no GitHub calls."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.publish_release import publish


class FakeGitHub:
    def __init__(self, exists=True, assets=None, race=False):
        self.exists = exists
        self.assets = assets or {}
        self.race = race
        self.calls = []

    def __call__(self, *args):
        self.calls.append(args)
        command = args[1]
        def result(code=0, stdout="", stderr=""):
            return subprocess.CompletedProcess(args, code, stdout, stderr)
        if command == "view":
            if not self.exists:
                return result(1, stderr="not found")
            return result(stdout=json.dumps({"assets": [{"name": n} for n in self.assets], "isDraft": False}))
        if command == "create":
            self.exists = True
            return result(1, stderr="already exists") if self.race else result()
        if command == "download":
            name, directory = args[4], args[6]
            (Path(directory) / name).write_bytes(self.assets[name])
            return result()
        if command == "upload":
            for arg in args[3:]:
                path = Path(arg)
                if path.name in self.assets:
                    return result(1, stderr="already exists")
                self.assets[path.name] = path.read_bytes()
            return result()
        raise AssertionError(args)


class PublishReleaseTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dist = Path(self.temp.name)
        self.zip = self.dist / "plugin-v0.1.1.zip"
        self.zip.write_bytes(b"package bytes")
        self.sha = self.zip.with_suffix(".zip.sha256")
        self.sha.write_text(hashlib.sha256(self.zip.read_bytes()).hexdigest() + "  " + self.zip.name + "\n")

    def check_assets(self, api):
        self.assertEqual(api.assets[self.zip.name], self.zip.read_bytes())
        self.assertEqual(api.assets[self.sha.name], self.sha.read_bytes())

    def test_new_release(self):
        api = FakeGitHub(exists=False)
        publish("v0.1.1", self.dist, api)
        self.check_assets(api)
        self.assertTrue(any(c[1] == "create" for c in api.calls))

    def test_existing_empty_release(self):
        api = FakeGitHub()
        publish("v0.1.1", self.dist, api)
        self.check_assets(api)
        self.assertFalse(any(c[1] == "create" for c in api.calls))

    def test_create_race(self):
        api = FakeGitHub(exists=False, race=True)
        publish("v0.1.1", self.dist, api)
        self.check_assets(api)

    def test_partial_release_and_retry(self):
        api = FakeGitHub(assets={self.zip.name: self.zip.read_bytes()})
        publish("v0.1.1", self.dist, api)
        self.check_assets(api)
        uploads = [c for c in api.calls if c[1] == "upload"]
        self.assertEqual(uploads, [("release", "upload", "v0.1.1", str(self.sha))])
        api.calls.clear()
        publish("v0.1.1", self.dist, api)
        self.assertFalse(any(c[1] in ("upload", "create") for c in api.calls))

    def test_conflict_refuses_all_uploads(self):
        api = FakeGitHub(assets={self.sha.name: b"wrong"})
        with self.assertRaisesRegex(RuntimeError, "refusing overwrite"):
            publish("v0.1.1", self.dist, api)
        self.assertFalse(any(c[1] == "upload" for c in api.calls))

    def test_invalid_checksum(self):
        self.sha.write_text("wrong")
        api = FakeGitHub()
        with self.assertRaisesRegex(ValueError, "Checksum mismatch"):
            publish("v0.1.1", self.dist, api)
        self.assertEqual(api.calls, [])


if __name__ == "__main__":
    unittest.main()
