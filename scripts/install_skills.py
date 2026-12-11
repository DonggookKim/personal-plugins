"""Install released Personal Plugins as standalone, user-scoped Agent Skills."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import tempfile
from urllib.request import Request, urlopen
import zipfile

REPO = "DonggookKim/personal-plugins"
API = "https://api.github.com/repos/" + REPO
PREFIX = "plugins/personal-plugins/skills/"
MARKER = ".personal-plugins-install.json"
TAG = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def fetch(url):
    with urlopen(Request(url, headers={"User-Agent": "personal-plugins-installer",
                                       "Accept": "application/vnd.github+json"}), timeout=60) as response:
        return response.read()


def release(tag=None):
    if tag is not None and not TAG.fullmatch(tag):
        raise ValueError("Expected release tag vMAJOR.MINOR.PATCH")
    info = json.loads(fetch(API + ("/releases/tags/" + tag if tag else "/releases/latest")))
    actual = info["tag_name"]
    if not TAG.fullmatch(actual) or (tag and tag != actual) or info["draft"] or info["prerelease"]:
        raise ValueError("Expected a published stable release")
    filename = "personal-plugins-" + actual + ".zip"
    assets = {a["name"]: a["browser_download_url"] for a in info["assets"]}
    base = "https://github.com/" + REPO + "/releases/download/" + actual + "/"
    for name in (filename, filename + ".sha256"):
        if assets.get(name) != base + name:
            raise ValueError("Release asset not ready: " + name)
    checksum = fetch(assets[filename + ".sha256"]).decode("ascii").split()
    if len(checksum) != 2 or checksum[1] != filename or not re.fullmatch(r"[0-9a-fA-F]{64}", checksum[0]):
        raise ValueError("Invalid SHA-256 file")
    data = fetch(assets[filename])
    if hashlib.sha256(data).hexdigest() != checksum[0].lower():
        raise ValueError("Release SHA-256 mismatch")
    return actual, data


def unpack(data):
    """Read only packaged skill files; never extract archive paths directly."""
    skills = {}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for entry in archive.infolist():
            if not entry.filename.startswith(PREFIX):
                continue
            rel = entry.filename[len(PREFIX):]
            parts = rel.split("/")
            if (len(parts) < 2 or not NAME.fullmatch(parts[0])
                    or any(not p or p in (".", "..") or p.startswith(".")
                           or any(c in p for c in '\\:<>|?*"') or p.endswith((" ", "."))
                           for p in parts)
                    or entry.is_dir() or stat.S_ISLNK(entry.external_attr >> 16)):
                raise ValueError("Unsafe skill archive entry: " + entry.filename)
            name, path = parts[0], PurePosixPath(*parts[1:]).as_posix()
            files = skills.setdefault(name, {})
            if path.casefold() in {p.casefold() for p in files}:
                raise ValueError("Duplicate skill archive entry: " + entry.filename)
            files[path] = archive.read(entry)
    if not skills or any("SKILL.md" not in files for files in skills.values()):
        raise ValueError("Release is missing complete Skills")
    return skills


def digest(files):
    return hashlib.sha256(json.dumps(
        {p: hashlib.sha256(data).hexdigest() for p, data in files.items()},
        sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def managed(path):
    """Return ownership metadata only for an unmodified managed directory."""
    if path.is_symlink() or not path.is_dir():
        return None
    marker = path / MARKER
    if not marker.exists() and not marker.is_symlink():
        return None
    if marker.is_symlink() or not marker.is_file():
        raise ValueError("Invalid installer marker: " + str(path))
    metadata = json.loads(marker.read_text(encoding="utf-8"))
    if metadata.get("repo") != REPO or metadata.get("skill") != path.name:
        raise ValueError("Invalid installer ownership: " + str(path))
    files = {}
    for item in path.rglob("*"):
        if item == marker:
            continue
        if item.is_symlink():
            raise ValueError("Locally modified managed Skill: " + str(path))
        if item.is_file():
            files[item.relative_to(path).as_posix()] = item.read_bytes()
        elif not item.is_dir():
            raise ValueError("Unsupported local file: " + str(item))
    if metadata.get("digest") != digest(files):
        raise ValueError("Locally modified managed Skill; back it up before updating: " + str(path))
    return metadata


def roots(target, home=None):
    home = home or Path.home()
    paths = {"claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude") / "skills",
             "codex": home / ".agents" / "skills"}
    return [paths[t] for t in paths if target in ("all", t)]


def sync(destinations, skills, tag):
    """Preflight all destinations, then stage and replace managed directories."""
    plans = []
    for root in destinations:
        if root.exists() and not root.is_dir():
            raise ValueError("Skill root is not a directory: " + str(root))
        old = {}
        if root.is_dir():
            for child in root.iterdir():
                if child.name.startswith("."):
                    continue
                meta = managed(child)
                if meta is not None:
                    old[child.name] = meta
        for name in skills:
            path = root / name
            if (path.exists() or path.is_symlink()) and name not in old:
                raise ValueError("Unmanaged Skill already exists; not overwritten: " + str(path))
        plans.append((root, old))
    for root, old in plans:
        if not skills and not old:
            continue
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".personal-plugins-", dir=root) as tmp:
            stage = Path(tmp)
            for name, files in skills.items():
                if old.get(name, {}).get("tag") == tag and old[name]["digest"] == digest(files):
                    print("[unchanged]", root / name)
                    continue
                new = stage / ("new-" + name)
                new.mkdir()
                for rel, data in files.items():
                    path = new / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
                (new / MARKER).write_text(json.dumps({
                    "repo": REPO, "skill": name, "tag": tag, "digest": digest(files)
                }) + "\n", encoding="utf-8")
            # Stage all new files before changing existing installations.
            # Recheck ownership before each rename; restore this Skill on failure.
            for name in sorted(set(old) | set(skills)):
                dest = root / name
                new = stage / ("new-" + name)
                backup = stage / ("old-" + name)
                if name in skills and not new.exists():
                    continue
                if name in old:
                    if managed(dest) != old[name]:
                        raise ValueError("Skill changed during installation: " + str(dest))
                    dest.rename(backup)
                elif dest.exists() or dest.is_symlink():
                    raise ValueError("Skill appeared during installation: " + str(dest))
                try:
                    if new.exists():
                        new.rename(dest)
                except BaseException:
                    if backup.exists():
                        backup.rename(dest)
                    raise
                print("[installed]" if name in skills else "[removed]", dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("claude", "codex", "all"), default="all")
    parser.add_argument("--tag", help="Install a specific stable release instead of latest")
    parser.add_argument("--uninstall", action="store_true", help="Remove only installer-managed Skills")
    args = parser.parse_args()
    if args.uninstall and args.tag:
        parser.error("--uninstall cannot be combined with --tag")
    try:
        if args.uninstall:
            sync(roots(args.target), {}, None)
        else:
            tag, data = release(args.tag)
            sync(roots(args.target), unpack(data), tag)
            print("Installed release:", tag)
        print("Complete. Open a new agent session to discover Skills.")
    except (OSError, ValueError, KeyError, RuntimeError, zipfile.BadZipFile) as exc:
        parser.exit(1, "Installation failed: " + str(exc) + "\n")


if __name__ == "__main__":
    main()
