#!/usr/bin/env python3
"""Refresh release pins for the Swedish localization tools."""
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = root / 'maintenance/release-assets.json'
assets = json.loads(manifest.read_text())
kind = 'deb' if root.name == 'debian-repo' else 'rpm'
repos = ['l10n-lint', 'svlang', 'hunspell-sv', 'swedish-foss-terminology', 'l10n-conv']
for name in repos:
    repo = 'yeager/' + name
    release = json.loads(subprocess.check_output(
        ['gh', 'api', f'repos/{repo}/releases/latest'], text=True))
    candidates = []
    for asset in release['assets']:
        filename = asset['name']
        if not filename.startswith(name + ('_' if kind == 'deb' else '-')):
            continue
        if not filename.endswith('.' + kind) or filename.endswith('.src.rpm'):
            continue
        digest = asset.get('digest') or ''
        if not digest.startswith('sha256:') or len(digest) != 71:
            raise ValueError(f'Missing SHA-256 for {filename}')
        candidates.append(dict(repo=repo, tag=release['tag_name'], name=filename,
                               size=asset['size'], url=asset['browser_download_url'],
                               sha256=digest[7:]))
    if not candidates:
        print(f'No {kind} packages yet for {repo}; retaining existing pins')
        continue
    assets = [a for a in assets if not (a['repo'] == repo and
              a['name'].startswith(name + ('_' if kind == 'deb' else '-')))]
    assets.extend(candidates)
manifest.write_text(json.dumps(assets, indent=2, ensure_ascii=False) + '\n')
