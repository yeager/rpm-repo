#!/usr/bin/env python3
"""Index the mirrored game RPM at its release URL without staging a large Git blob."""

import gzip
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = "http://linux.duke.edu/metadata/common"
RPM = "http://linux.duke.edu/metadata/rpm"
REPO = "http://linux.duke.edu/metadata/repo"
XML_BASE = "{http://www.w3.org/XML/1998/namespace}base"


def main():
    source = Path(sys.argv[1]).resolve()
    base = sys.argv[2].rstrip("/") + "/"
    if not base.startswith("https://github.com/yeager/rpm-repo/releases/download/harbortownrollabout-v"):
        raise ValueError(f"Unexpected Harbor Town mirror: {base}")
    header = subprocess.check_output(
        ["rpm", "-qp", "--qf", "%{NAME} %{ARCH}", str(source)], text=True
    )
    if header != "harbortown x86_64":
        raise ValueError(f"Unexpected Harbor Town RPM: {header}")
    staging = ROOT / "packages" / source.name
    with staging.open("xb") as target, source.open("rb") as payload:
        shutil.copyfileobj(payload, target)
    try:
        subprocess.run(
            ["createrepo_c", "--update", "--excludes", "fedora/*", "--excludes", "packages/svlang-*", "--excludes", "packages/python3-fluent-syntax-*", "--no-database", "--general-compress-type", "gz", str(ROOT)],
            check=True,
        )
    finally:
        staging.unlink()
    repodata = ROOT / "repodata"
    manifest = ET.parse(repodata / "repomd.xml")
    entry = manifest.find(f"{{{REPO}}}data[@type='primary']/{{{REPO}}}location")
    with gzip.open(ROOT / entry.attrib["href"], "rb") as stream:
        primary = ET.parse(stream)
    package = primary.find(f".//{{{PRIMARY}}}location[@href='{staging.relative_to(ROOT)}']")
    if package is None:
        raise ValueError(f"Cannot find {staging.name} in primary metadata")
    package.set("href", staging.name)
    package.set(XML_BASE, base)
    ET.register_namespace("", PRIMARY)
    ET.register_namespace("rpm", RPM)
    with tempfile.TemporaryDirectory() as work:
        updated = Path(work) / "primary.xml"
        primary.write(updated, encoding="utf-8", xml_declaration=True)
        subprocess.run(
            ["modifyrepo_c", "--mdtype=primary", "--compress-type=gz", str(updated), str(repodata)], check=True
        )


if __name__ == "__main__":
    main()
