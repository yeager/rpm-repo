#!/usr/bin/env python3
"""Import pinned RPM release assets and rebuild repository metadata."""
import hashlib
import rpm
import json
import re
import subprocess
import urllib.request
import runpy
from pathlib import Path

target_release = runpy.run_path(str(Path(__file__).with_name("fedora-repos.py")))["target_release"]

ROOT = Path(__file__).resolve().parents[1]
ASSETS = json.loads((ROOT / "maintenance/release-assets.json").read_text())
PACKAGES = ROOT / "packages"
PACKAGES.mkdir(exist_ok=True)


def header(path, source=None):
    out = subprocess.check_output([
        "rpm", "-qp", "--qf", "%{NAME}\\t%{EPOCHNUM}\\t%{VERSION}\\t%{RELEASE}\\t%{ARCH}\\n", str(path)
    ], text=True).strip().split("\t")
    if len(out) != 5:
        raise ValueError(f"Could not parse RPM header: {path}")
    if source is None:
        source = path.name.endswith(".src.rpm")
    if source:
        out[-1] = "src"
    return tuple(out)


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


existing = {}
for path in PACKAGES.glob("*.rpm"):
    existing[header(path)] = path
for asset in ASSETS:
    name = asset["name"]
    if not re.fullmatch(r"[A-Za-z0-9._+~-]+\.rpm", name):
        raise ValueError(f"Unsafe asset filename: {name!r}")
    if not asset["url"].startswith(f"https://github.com/{asset['repo']}/releases/download/"):
        raise ValueError(f"Unexpected release URL: {asset['url']}")
    target = PACKAGES / name
    temp = target.with_suffix(target.suffix + ".download")
    request = urllib.request.Request(asset["url"], headers={"User-Agent": "yeager-rpm-repo-import/1"})
    with urllib.request.urlopen(request, timeout=180) as response, temp.open("wb") as stream:
        while chunk := response.read(1024 * 1024):
            stream.write(chunk)
    if temp.stat().st_size != asset["size"]:
        raise ValueError(f"Size mismatch for {asset['repo']}:{name}")
    if asset.get("sha256") and sha256(temp) != asset["sha256"]:
        raise ValueError(f"Checksum mismatch: {name}")
    identity = header(temp, source=name.endswith(".src.rpm"))
    old_path = existing.get(identity)
    if old_path and old_path.name != name:
        if sha256(old_path) != sha256(temp):
            raise ValueError(f"Conflicting RPM identity {identity}: {old_path.name} and {name}")
        temp.unlink()
        continue
    if target.exists() and sha256(target) == sha256(temp):
        temp.unlink()
        continue
    temp.replace(target)
    existing[identity] = target

# Compare epoch, version and release using the native RPM ordering.
latest = {}
for name, epoch, version, release, arch in existing:
    key = name, arch, target_release(name, release)
    evr = epoch, version, release
    if key not in latest or rpm.labelCompare(evr, latest[key]) > 0:
        latest[key] = evr

retired = set()
for path in PACKAGES.glob("*.rpm"):
    name, epoch, version, release, arch = header(path)
    if rpm.labelCompare((epoch, version, release), latest[name, arch, target_release(name, release)]) < 0:
        print(f"Retiring {path.name}")
        retired.add(path.name)
        path.unlink()

if retired:
    remaining = [asset for asset in ASSETS if asset["name"] not in retired]
    (ROOT / "maintenance/release-assets.json").write_text(
        json.dumps(remaining, indent=2, ensure_ascii=False) + "\n"
    )

count = len(list(PACKAGES.glob("*.rpm")))
subprocess.run(["createrepo_c", "--update", "--excludes", "fedora/*", "--excludes", "packages/svlang-*", "--excludes", "packages/python3-fluent-syntax-*", "--general-compress-type", "gz", str(ROOT)], check=True)
print(f"Indexed {count} RPMs")

subprocess.run(["python3", str(ROOT / "scripts/fedora-repos.py")], check=True)
