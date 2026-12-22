#!/usr/bin/env python3
"""Verify RPM metadata and every referenced package checksum before publishing."""
import gzip
import json
import hashlib
import os
from pathlib import Path
import subprocess
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'r': 'http://linux.duke.edu/metadata/repo', 'p': 'http://linux.duke.edu/metadata/common', 'rpm': 'http://linux.duke.edu/metadata/rpm'}
def validate(root):
    metadata = ET.parse(root / 'repodata/repomd.xml').getroot()
    primary = None
    for entry in metadata.findall('r:data', NS):
        path = root / entry.find('r:location', NS).get('href')
        data = path.read_bytes()
        checksum = entry.find('r:checksum', NS)
        assert hashlib.new(checksum.get('type'), data).hexdigest() == checksum.text, path
        assert len(data) == int(entry.findtext('r:size', namespaces=NS)), path
        if path.suffix == '.zst':
            decoded = subprocess.check_output(['zstd', '-dq', '--stdout', str(path)])
        elif path.suffix == '.gz':
            decoded = gzip.decompress(data)
        else:
            decoded = data
        checksum = entry.find('r:open-checksum', NS)
        assert hashlib.new(checksum.get('type'), decoded).hexdigest() == checksum.text, path
        assert len(decoded) == int(entry.findtext('r:open-size', namespaces=NS)), path
        if entry.get('type') == 'primary':
            primary = ET.fromstring(decoded)
    assert primary is not None
    packages = primary.findall('p:package', NS)
    assert len(packages) == int(primary.get('packages'))
    indexed = set()
    for package in packages:
        location = package.find('p:location', NS)
        name = location.get('href')
        if base := location.get('{http://www.w3.org/XML/1998/namespace}base'):
            prefix = 'https://github.com/yeager/rpm-repo/releases/download/'
            assert base.startswith(prefix), base
            tag = base.removeprefix(prefix).removesuffix('/')
            assert tag.startswith('harbortownrollabout-v') and '/' not in tag, tag
            assert package.findtext('p:name', namespaces=NS) == 'harbortown'
            api = f'https://api.github.com/repos/yeager/rpm-repo/releases/tags/{tag}'
            headers = {'User-Agent': 'yeager-rpm-repo-validator'}
            if token := os.environ.get('GH_TOKEN'):
                headers['Authorization'] = f'Bearer {token}'
            request = urllib.request.Request(api, headers=headers)
            with urllib.request.urlopen(request, timeout=30) as response:
                assets = json.load(response)['assets']
            asset = next(item for item in assets if item['browser_download_url'] == base + name)
            checksum = package.find('p:checksum', NS)
            assert f"{checksum.get('type')}:{checksum.text}" == asset['digest'], name
            assert int(package.find('p:size', NS).get('package')) == asset['size'], name
            continue
        assert name not in indexed, name
        indexed.add(name)
        path = (root / name).resolve()
        assert path.is_relative_to((root / 'packages').resolve()), name
        data = path.read_bytes()
        assert len(data) == int(package.find('p:size', NS).get('package')), name
        checksum = package.find('p:checksum', NS)
        assert hashlib.new(checksum.get('type'), data).hexdigest() == checksum.text, name
    expected = {str(p.relative_to(root)) for p in (root / 'packages').glob('*.rpm')
                if root != ROOT or not p.name.startswith(('svlang-', 'python3-fluent-syntax-'))}
    assert indexed == expected, (indexed - expected, expected - indexed)
    if root != ROOT:
        release = root.name
        for package in packages:
            assert package.findtext('p:name', namespaces=NS) in {'svlang', 'python3-fluent-syntax'}
            assert package.find('p:version', NS).get('rel').endswith(f'.fc{release}')
            requirements = package.findall('p:format/rpm:requires/rpm:entry', NS)
            abi = [entry.get('ver') for entry in requirements if entry.get('name') == 'python(abi)']
            assert abi == [{'44': '3.14', '45': '3.15', '46': '3.15'}[release]], abi
    print(f'{len(packages)} RPMs verified against published metadata')

validate(ROOT)
for release in ("44", "45", "46"):
    repo = ROOT / "fedora" / release
    if not (repo / "repodata/repomd.xml").exists():
        raise ValueError(f"Missing Fedora {release} metadata")
    validate(repo)
