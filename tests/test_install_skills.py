import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from scripts import install_skills as installer


def archive(entries):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, data in entries.items():
            z.writestr(name, data)
    return out.getvalue()


def bundle(name="project-resume", content=b"skill"):
    return archive({installer.PREFIX + name + "/SKILL.md": content,
                    installer.PREFIX + name + "/references/guide.md": b"reference",
                    ".agents/plugins/marketplace.json": b"not a skill"})


class InstallerTests(unittest.TestCase):
    def test_install_update_idempotent_rename_and_uninstall(self):
        with tempfile.TemporaryDirectory() as tmp:
            roots = installer.roots("all", Path(tmp))
            for root in roots:
                unrelated = root / "other"
                unrelated.mkdir(parents=True)
                (unrelated / "SKILL.md").write_text("other")
            skills = installer.unpack(bundle())
            installer.sync(roots, skills, "v0.1.1")
            for root in roots:
                self.assertEqual((root / "project-resume/references/guide.md").read_bytes(), b"reference")
                self.assertEqual(installer.managed(root / "project-resume")["tag"], "v0.1.1")
            with patch.object(Path, "rename", side_effect=AssertionError("unexpected write")):
                installer.sync(roots, skills, "v0.1.1")
            installer.sync(roots, installer.unpack(bundle(content=b"updated")), "v0.1.2")
            for root in roots:
                self.assertEqual((root / "project-resume/SKILL.md").read_bytes(), b"updated")
            installer.sync(roots, installer.unpack(bundle("renamed")), "v0.1.3")
            for root in roots:
                self.assertFalse((root / "project-resume").exists())
                self.assertTrue((root / "renamed/SKILL.md").is_file())
            installer.sync(roots, {}, None)
            for root in roots:
                self.assertFalse((root / "renamed").exists())
                self.assertEqual((root / "other/SKILL.md").read_text(), "other")

    def test_unmanaged_collision_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            (b / "project-resume").mkdir(parents=True)
            (b / "project-resume/SKILL.md").write_text("mine")
            with self.assertRaisesRegex(ValueError, "Unmanaged"):
                installer.sync([a, b], installer.unpack(bundle()), "v0.1.1")
            self.assertFalse(a.exists())
            self.assertEqual((b / "project-resume/SKILL.md").read_text(), "mine")

    def test_local_edits_block_update_and_removal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills = installer.unpack(bundle())
            installer.sync([root], skills, "v0.1.1")
            path = root / "project-resume/SKILL.md"
            path.write_text("local edit")
            for proposed in (skills, {}):
                with self.assertRaisesRegex(ValueError, "Locally modified"):
                    installer.sync([root], proposed, "v0.1.2")
            self.assertEqual(path.read_text(), "local edit")

    def test_reject_unsafe_and_incomplete_zip(self):
        for name in ("../SKILL.md", "valid/../SKILL.md", "valid/other.md",
                     "valid/evil:stream", "valid/\\evil", "valid/.personal-plugins-install.json"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                installer.unpack(archive({installer.PREFIX + name: b"bad"}))

    def test_release_checksum_and_exact_tag(self):
        tag = "v0.1.2"
        name = "personal-plugins-" + tag + ".zip"
        data = bundle()
        base = "https://github.com/" + installer.REPO + "/releases/download/" + tag + "/"
        info = json.dumps({"tag_name": tag, "draft": False, "prerelease": False,
                           "assets": [{"name": n, "browser_download_url": base + n}
                                      for n in (name, name + ".sha256")]}).encode()
        checksum = (hashlib.sha256(data).hexdigest() + "  " + name + "\n").encode()
        with patch.object(installer, "fetch", side_effect=[info, checksum, data]) as fetch:
            self.assertEqual(installer.release(tag), (tag, data))
            self.assertEqual(fetch.call_args_list[0].args[0], installer.API + "/releases/tags/" + tag)
        with patch.object(installer, "fetch", side_effect=[info, checksum, b"corrupt"]):
            with self.assertRaisesRegex(ValueError, "mismatch"):
                installer.release()
        with patch.object(installer, "fetch", return_value=info):
            with self.assertRaisesRegex(ValueError, "stable release"):
                installer.release("v0.1.3")


if __name__ == "__main__":
    unittest.main()
