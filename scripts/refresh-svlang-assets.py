#!/usr/bin/env python3
"""Pin Fedora-specific binary RPMs from the latest svlang release."""
import json
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / 'maintenance/release-assets.json'
request = urllib.request.Request(
    'https://api.github.com/repos/yeager/svlang/releases/latest',
    headers={'User-Agent': 'yeager-rpm-repo-import/1'},
)
with urllib.request.urlopen(request, timeout=30) as response:
    release = json.load(response)
assets = json.loads(manifest.read_text())
by_name = {asset['name']: asset for asset in assets}
for asset in release['assets']:
    if not re.fullmatch(r'(?:svlang|python3-fluent-syntax)-.+\.fc(?:44|45|46)\.noarch\.rpm', asset['name']):
        continue
    pin = {
        'repo': 'yeager/svlang', 'tag': release['tag_name'],
        'name': asset['name'], 'size': asset['size'], 'url': asset['browser_download_url'],
    }
    digest = asset.get('digest') or ''
    if digest.startswith('sha256:'):
        pin['sha256'] = digest.removeprefix('sha256:')
    by_name[pin['name']] = pin
manifest.write_text(json.dumps(list(by_name.values()), indent=2, ensure_ascii=False) + '\n')
