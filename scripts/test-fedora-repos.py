#!/usr/bin/env python3
"""Regression: importing one release must not retire another Fedora's RPMs."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='svlang-repo-test-') as work:
    root = Path(work)
    (root / 'scripts').mkdir()
    (root / 'packages').mkdir()
    (root / 'maintenance').mkdir()
    (root / 'maintenance/release-assets.json').write_text('[]\n')
    for name in ('import-release-rpms.py', 'fedora-repos.py', 'validate-repo.py'):
        shutil.copy2(ROOT / 'scripts' / name, root / 'scripts' / name)
    expected = {}
    for release in ('44', '45', '46'):
        files = list((ROOT / 'fedora' / release / 'packages').glob('*.rpm'))
        assert len(files) == 2, f'Expected svlang and Fluent for Fedora {release}'
        expected[release] = {path.name for path in files}
        for path in files:
            shutil.copy2(path, root / 'packages' / path.name)
    subprocess.run([sys.executable, str(root / 'scripts/import-release-rpms.py')], check=True)
    for release, names in expected.items():
        actual = {p.name for p in (root / 'fedora' / release / 'packages').glob('*.rpm')}
        assert actual == names, (release, actual, names)
    assert len(list((root / 'packages').glob('*.rpm'))) == 6
    subprocess.run([sys.executable, str(root / 'scripts/validate-repo.py')], check=True)
print('Cross-Fedora import retention and metadata isolation passed')
