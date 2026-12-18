"""Refresh only the generated package table from the published index."""
from pathlib import Path
import sys
import html
import json
import re
from urllib.parse import quote
import gzip
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def packages():
    index = ET.parse(ROOT / "repodata/repomd.xml")
    location = index.find("{*}data[@type='primary']/{*}location")
    path = ROOT / location.attrib["href"]
    with gzip.open(path) as stream:
        primary = ET.parse(stream).getroot()
    if len(primary) != int(primary.attrib["packages"]):
        raise ValueError("Incomplete RPM index")
    for package in primary:
        version = package.find("{*}version").attrib
        epoch = version.get("epoch", "0")
        prefix = "" if epoch == "0" else epoch + ":"
        evr = prefix + version["ver"] + "-" + version["rel"]
        yield (package.findtext("{*}name"), evr, package.findtext("{*}arch"),
               package.findtext("{*}summary"), package.findtext("{*}url") or "",
               package.find("{*}location").attrib["href"])


DETAILS = json.loads((ROOT / "maintenance/package-details.json").read_text())
RELEASES = {item["name"]: item["repo"] for item in
            json.loads((ROOT / "maintenance/release-assets.json").read_text())}
MIRROR = "yeager/rpm-repo"


def render(row):
    name, version, arch, summary, homepage, filename = row
    info = DETAILS.get(name, {})
    text = " ".join(info.get("description", summary).split())
    text = html.escape(text, quote=False).replace("|", "&#124;").replace("`", "&#96;")
    match = re.match(r"https?://github[.]com/([\w.-]+/[\w.-]+)", homepage)
    source = info.get("repository") or (match[1].removesuffix(".git") if match else
                                        RELEASES.get(Path(filename).name))
    if source and source != MIRROR and not info.get("mirror"):
        if not re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", source):
            raise ValueError(f"Invalid GitHub repository for {name}")
        link = f"[{source}](https://github.com/{source})"
    else:
        path = quote(filename.removeprefix("./"))
        link = f"[Package mirror](https://github.com/{MIRROR}/blob/main/{path})"
    return f"| `{name}` | `{version}` | `{arch}` | {text} | {link} |"


def main():
    rows = sorted(set(packages()), key=lambda row: (row[0].casefold(), row))
    if not rows or any(not field for row in rows for field in row[:4]):
        raise ValueError("Empty or invalid package index")
    path = ROOT / "README.md"
    original = path.read_text()
    start = "<!-- package-list:start -->"
    end = "<!-- package-list:end -->"
    if original.count(start) != 1 or original.count(end) != 1:
        raise ValueError("Expected one package list marker pair")
    before, tail = original.split(start)
    _, after = tail.split(end)
    lines = [
        f"**{len(rows)} package entries** from the DNF index. Updated automatically on each import.",
        "",
        "Package mirror links point to the packaged file when no public source repository is known.",
        "",
        "| Package | Version | Architecture | Description | GitHub |",
        "| --- | --- | --- | --- | --- |",
    ]
    lines.extend(render(row) for row in rows)
    updated = before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after
    if updated != original:
        if "--check" in sys.argv:
            raise SystemExit("Package list is stale. Run python3 scripts/update-readme.py")
        path.write_text(updated)


if __name__ == "__main__":
    main()
