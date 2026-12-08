"""Publish missing release assets without overwriting published bytes."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile


def gh(*args):
    return subprocess.run(["gh", *args], text=True, capture_output=True)


def require(result):
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "gh failed")
    return result.stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def publish(tag, dist, run=gh):
    if not re.fullmatch(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", tag):
        raise ValueError("Invalid release tag")
    files = sorted(dist.glob("*.zip")) + sorted(dist.glob("*.sha256"))
    if not files or {p.name + ".sha256" for p in files if p.suffix == ".zip"} != {
        p.name for p in files if p.suffix == ".sha256"
    }:
        raise ValueError("Incomplete archive/checksum pairs")
    for path in files:
        if path.suffix == ".zip":
            if path.with_suffix(".zip.sha256").read_text().split() != [digest(path), path.name]:
                raise ValueError("Checksum mismatch: " + path.name)

    def view():
        return run("release", "view", tag, "--json", "assets,isDraft")

    result = view()
    if result.returncode:
        # A user might publish the release between view and create.
        created = run("release", "create", tag, "--verify-tag", "--generate-notes")
        result = view()
        if result.returncode:
            require(created)
            require(result)
    release = json.loads(require(result))
    if release["isDraft"]:
        raise RuntimeError("Release is draft; publish it before uploading assets")
    existing = {a["name"] for a in release["assets"]}
    missing = []
    # Check every collision before uploading anything. Never use --clobber.
    with tempfile.TemporaryDirectory() as temp:
        for path in files:
            if path.name not in existing:
                missing.append(path)
                continue
            require(run("release", "download", tag, "--pattern", path.name, "--dir", temp))
            if digest(Path(temp) / path.name) != digest(path):
                raise RuntimeError("Existing asset differs; refusing overwrite: " + path.name)
            print("Unchanged:", path.name)
    if missing:
        require(run("release", "upload", tag, *(str(p) for p in missing)))
    final = json.loads(require(view()))
    absent = {p.name for p in files} - {a["name"] for a in final["assets"]}
    if absent:
        raise RuntimeError("Assets missing after upload: " + ", ".join(sorted(absent)))
    print(f"{tag}: {len(files)} expected assets present")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag")
    parser.add_argument("dist", type=Path)
    args = parser.parse_args()
    publish(args.tag, args.dist)
