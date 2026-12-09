# Yeager RPM Repository

RPM packages for Linux tools and apps, published via GitHub Pages.

The repository currently contains **316 RPM packages**, including:
- ANPR Viewer
- PaintBrush
- Signal Lantern
- Wi-Fi Analyzer
- and related localization/development tools

## Setup

```bash
sudo dnf config-manager addrepo --from-repofile=https://yeager.github.io/rpm-repo/yeager.repo
sudo dnf makecache
```

## Harbor Town Rollabout

With the Yeager RPM repository enabled, run `sudo dnf install harbortown`.
The repository index points to the full RPM stored in this repository's release assets.

## Install Signal Lantern

```bash
sudo dnf install signal-lantern
```

## Install Wi-Fi Analyzer

The repository provides Wi-Fi Analyzer 0.1.36 for Fedora 44 and compatible
systems:

```bash
sudo dnf install wifi-analyzer
```

## Install GnoMojo

```bash
sudo dnf install gnomojo
```

## Install Axels spel

The x86_64 preview requires glibc 2.44.

```bash
sudo dnf install axels-spel
```

## Notes

- Repository URL: <https://yeager.github.io/rpm-repo>
- RPM metadata is published under `repodata/`
- The repository currently includes `signal-lantern-0.1.0-1.fc43.noarch.rpm`
- GitHub Pages limits a published site to 1 GB. The import and deployment
  workflows check the generated artifact before publishing; larger archives need
  a separate package host.

## Swedish language tools

```bash
sudo dnf upgrade --refresh svlang
sudo dnf install hunspell-sv swedish-tm swedish-foss-terminology po-translate
```

- `svlang-0.2.0-2.noarch.rpm` includes both lexicons and the corrected language checks.
- `hunspell-sv-2026.12.05-1.noarch.rpm` provides the current reviewed Swedish Hunspell dictionaries.
- `swedish-tm-20260918-1.noarch.rpm` installs the repaired PO/TMX data in `/usr/share/swedish-tm/`.
- `swedish-foss-terminology-20260918-1.noarch.rpm` installs the corrected termbank and export script in `/usr/share/swedish-foss-terminology/`.
- `po-translate-1.6.2-1.noarch.rpm` contains the current DeepL compatibility updates.

All four packages are architecture independent and require Python 3.10 or later.
The svlang launcher uses its private `/usr/share/svlang/` module directory so it
works across supported Python versions. Optional Hunspell and polib support is
expressed as recommended dependencies. Source revisions and SHA-256 checksums
are recorded in `maintenance/swedish-tools-20260918.json` and inside each package.

### Building these snapshots

Install `rpm`, `dpkg`, `gettext`, `tar`, `xz` and Python 3.10+ for the build script.
Check out the three source repositories at the commits recorded in the script,
then run (the build directory must not already exist):

```bash
python3 packaging/build-swedish-tools.py --sources /path/to/source-clones --work /tmp/swedish-package-build --output /tmp/swedish-packages
```

The builder produces both RPM v4 packages and matching DEB packages. No
host-specific Python bytecode or backup files are included. Regenerate repository
metadata with `createrepo_c --update .`, then validate with
`python3 scripts/validate-repo.py` (requires `zstd`) before committing to `main`.

## Install SysInfo GTK

```sh
sudo dnf install sysinfo-gtk
```

## GNOME System Monitor

Version **1.0.5** is available in this repository for GNOME Shell 49 and newer. It provides five-minute CPU, memory, and network graphs. High-usage notifications share a compact `level · source · value` format and appear after the load remains high for 10 seconds, with a three-minute cooldown per resource and threshold.

```sh
sudo dnf install gnome-shell-extension-system-monitor
```

The release also includes a Debian package and standalone GNOME extension bundle: [v1.0.5 release](https://github.com/yeager/system-monitor-extension/releases/tag/v1.0.5).
## Install OBD2 Viewer

OBD2 Viewer 0.3.0 provides GNOME-based OBD-II diagnostics, a local demo mode, scan history, and Swedish translations. The RPM installs the `python3-OBD` backend dependency.

```bash
sudo dnf install obd2-viewer
```
