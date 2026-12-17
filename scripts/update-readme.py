"""Refresh only the generated package table from the published index."""
from pathlib import Path
import sys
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
        yield package.findtext("{*}name"), evr, package.findtext("{*}arch")


def main():
    rows = sorted(set(packages()), key=lambda row: (row[0].casefold(), row))
    if not rows or any(not field for row in rows for field in row):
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
        "| Package | Version | Architecture |",
        "| --- | --- | --- |",
    ]
    lines.extend(f"| `{name}` | `{version}` | `{arch}` |" for name, version, arch in rows)
    updated = before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after
    if updated != original:
        if "--check" in sys.argv:
            raise SystemExit("Package list is stale. Run python3 scripts/update-readme.py")
        path.write_text(updated)


if __name__ == "__main__":
    main()
