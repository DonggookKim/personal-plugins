"""Build versioned CLI, standalone Skill, and portable OpenAI Plugin ZIPs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("project-resume", "prior-work-research", "hierarchical-integration-testing")
NAME = "personal-plugins"
DESCRIPTION = "Project resumption, prior-work research, and hierarchical integration testing."


def package(version, out):
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", version):
        raise ValueError("Expected MAJOR.MINOR.PATCH")
    files = {}
    def add_json(path, value):
        files[path] = (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()
    prefix = "plugins/" + NAME + "/"
    manifest = {"name": NAME, "version": version, "description": DESCRIPTION}
    add_json(prefix + ".codex-plugin/plugin.json", {**manifest, "skills": "./skills/"})
    add_json(prefix + ".claude-plugin/plugin.json", {**manifest, "author": {"name": "DonggookKim"}})
    add_json(".agents/plugins/marketplace.json", {
        "name": NAME, "interface": {"displayName": "Personal Plugins"},
        "plugins": [{"name": NAME, "source": {"source": "local", "path": "./plugins/" + NAME},
                     "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                     "category": "Productivity"}]})
    add_json(".claude-plugin/marketplace.json", {
        "name": NAME, "owner": {"name": "DonggookKim"}, "description": DESCRIPTION,
        "plugins": [{"name": NAME, "source": "./plugins/" + NAME, "description": DESCRIPTION}]})
    for name in SKILLS:
        source = ROOT / ".agents" / "skills" / name
        skill = (source / "SKILL.md").read_text(encoding="utf-8")
        front = skill.split("---", 2)
        if len(front) != 3 or front[0].strip() or not re.search(r"^name: " + re.escape(name) + r"$", front[1], re.M) or not re.search(r"^description: \S", front[1], re.M):
            raise ValueError("Invalid SKILL.md frontmatter: " + name)
        for link in re.findall(r"\]\((references/[^)#]+)(?:#[^)]*)?\)", skill):
            target = (source / link).resolve()
            if not target.is_relative_to(source.resolve()) or not target.is_file():
                raise ValueError("Missing or invalid reference: " + link)
        for path in sorted(source.rglob("*")):
            if path.is_symlink():
                raise ValueError("Symlinks not supported: " + str(path))
            if path.is_file():
                rel = path.relative_to(source)
                if any(p.startswith(".") or p == "__pycache__" for p in rel.parts):
                    continue
                files[prefix + "skills/" + name + "/" + rel.as_posix()] = path.read_bytes()
    out.mkdir(parents=True, exist_ok=True)
    archive = write_archive(out / f"{NAME}-v{version}.zip", files)
    for name in SKILLS:
        skill_prefix = prefix + "skills/" + name + "/"
        skill_files = {
            name + "/" + path[len(skill_prefix):]: content
            for path, content in files.items()
            if path.startswith(skill_prefix)
        }
        if name + "/SKILL.md" not in skill_files:
            raise ValueError("Missing Skill entrypoint: " + name)
        write_archive(out / f"{name}-v{version}.zip", skill_files)
    openai_files = {
        path[len(prefix):]: content
        for path, content in files.items()
        if path.startswith(prefix + "skills/")
    }
    openai_manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        **manifest,
        "author": {"name": "DonggookKim"},
        "repository": "https://github.com/DonggookKim/personal-plugins",
        "extensions": {
            "com.openai": {
                "interface": {
                    "displayName": "Personal Plugins",
                    "shortDescription": "Project workflow skills",
                    "longDescription": (
                        "Recover project status and next steps, investigate prior work, "
                        "and maintain hierarchical integration tests and intended user flows. "
                        "Uses available authorized tools; no bundled server or app."
                    ),
                    "developerName": "DonggookKim",
                    "category": "Productivity",
                    "capabilities": [],
                    "defaultPrompt": [
                        "우리 프로젝트 어디까지 진행했더라?",
                        "만들기 전에 선행 연구와 구현 사례를 조사해줘.",
                        "사용자 흐름을 기준으로 통합 테스트 공백을 찾아줘.",
                    ],
                }
            }
        },
    }
    assert len(openai_manifest["extensions"]["com.openai"]["interface"]["shortDescription"]) <= 30
    openai_files["plugin.json"] = (json.dumps(openai_manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    write_archive(out / f"{NAME}-v{version}-openai.zip", openai_files)
    return archive


def write_archive(archive, files):
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for path, content in sorted(files.items()):
            info = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, content)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and set(z.namelist()) == set(files)
        for path, expected in files.items():
            assert z.read(path) == expected
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(f"{digest}  {archive.name}\n", encoding="ascii")
    print(archive)
    return archive


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    package(args.version, args.out)
