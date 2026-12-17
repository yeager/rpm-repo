# Yeager RPM Repository

RPM packages for Linux tools and apps, published via GitHub Pages.

The repository currently contains **326 RPM packages**, including:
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
sudo dnf install ordverk svlang hunspell-sv aspell-sv swedish-tm swedish-foss-terminology po-translate
```

The mirror keeps the newest version of each package per architecture.
Imports compare package metadata using native version ordering and remove
superseded release pins. Upstream GitHub release assets are unaffected.
See [the active release manifest](maintenance/release-assets.json) for pinned downloads.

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
