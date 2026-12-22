#!/usr/bin/env python3
"""Publish release-specific Python packages without mixing their interpreter ABIs."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess

SCOPED = {'svlang', 'python3-fluent-syntax'}
RELEASES = ('44', '45', '46')
ROOT = Path(__file__).resolve().parents[1]


def target_release(name, release):
    if name not in SCOPED:
        return None
    match = re.search(r'\.fc(\d+)(?:\.|$)', release)
    if not match or match[1] not in RELEASES:
        raise ValueError(f'{name}: missing or unsupported Fedora release: {release}')
    return match[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.root
    selected = {release: [] for release in RELEASES}
    for path in (root / 'packages').glob('*.rpm'):
        name, release, arch = subprocess.check_output(
            ['rpm', '-qp', '--qf', '%{NAME} %{RELEASE} %{ARCH}', str(path)], text=True
        ).split()
        target = target_release(name, release)
        if target and arch != 'src' and not path.name.endswith('.src.rpm'):
            selected[target].append(path)
    for release, packages in selected.items():
        repo = root / 'fedora' / release
        dest = repo / 'packages'
        dest.mkdir(parents=True, exist_ok=True)
        wanted = {path.name for path in packages}
        for old in dest.glob('*.rpm'):
            if old.name not in wanted:
                old.unlink()
        for path in packages:
            shutil.copy2(path, dest / path.name)
        subprocess.run(['createrepo_c', '--update', '--general-compress-type', 'gz', str(repo)], check=True)
        print(f'Fedora {release}: {len(packages)} RPMs')


if __name__ == '__main__':
    main()
