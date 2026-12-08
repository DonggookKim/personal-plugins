"""Verify published package boundaries and canonical skill parity."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from scripts.package_release import package, NAME, SKILLS


class ReleasePackageTest(unittest.TestCase):
    def test_openai_package_and_parity(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            self.assertIn("hierarchical-integration-testing", SKILLS)
            self.assertNotIn("create-test", SKILLS)
            cli_path = package("0.1.1", out)
            openai_path = out / f"{NAME}-v0.1.1-openai.zip"
            expected = {cli_path.name, openai_path.name}
            expected.update(f"{name}-v0.1.1.zip" for name in SKILLS)
            self.assertEqual({p.name for p in out.glob("*.zip")}, expected)
            self.assertEqual({p.name for p in out.glob("*.sha256")},
                             {name + ".sha256" for name in expected})
            with ZipFile(cli_path) as cli, ZipFile(openai_path) as plugin:
                self.assertIsNone(plugin.testzip())
                meta = json.loads(plugin.read("plugin.json"))
                self.assertEqual(meta["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
                self.assertEqual(meta["name"], NAME)
                self.assertEqual(meta["version"], "0.1.1")
                self.assertNotIn("skills", meta)
                self.assertNotIn("apps", meta)
                self.assertNotIn("mcpServers", meta)
                ext = meta["extensions"]["com.openai"]
                self.assertNotIn("apps", ext)
                self.assertNotIn("requires_local_executor", ext)
                interface = ext["interface"]
                self.assertLessEqual(len(interface["shortDescription"]), 30)
                self.assertLessEqual(len(interface["defaultPrompt"]), 3)
                self.assertEqual(interface["category"], "Productivity")
                self.assertEqual(interface["capabilities"], [])
                all_paths = set(plugin.namelist())
                skill_paths = all_paths - {"plugin.json"}
                self.assertTrue(all(path.startswith("skills/") for path in skill_paths))
                self.assertEqual({path.split("/")[1] for path in skill_paths}, set(SKILLS))
                for name in SKILLS:
                    prefix = f"skills/{name}/"
                    self.assertIn(prefix + "SKILL.md", skill_paths)
                    with ZipFile(out / f"{name}-v0.1.1.zip") as individual:
                        expected_paths = {path[len("skills/"):] for path in skill_paths if path.startswith(prefix)}
                        self.assertEqual(set(individual.namelist()), expected_paths)
                        for path in expected_paths:
                            content = individual.read(path)
                            self.assertEqual(plugin.read("skills/" + path), content)
                            self.assertEqual(cli.read(f"plugins/{NAME}/skills/" + path), content)
                self.assertEqual(skill_paths, {path[len(f"plugins/{NAME}/"):] for path in cli.namelist()
                                               if path.startswith(f"plugins/{NAME}/skills/")})
            for name in expected:
                archive = out / name
                checksum = archive.with_suffix(".zip.sha256").read_text().split()
                self.assertEqual(checksum, [hashlib.sha256(archive.read_bytes()).hexdigest(), name])


if __name__ == "__main__":
    unittest.main()
