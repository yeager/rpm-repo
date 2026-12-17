# Yeager RPM Repository

RPM packages for Linux tools and apps, published via GitHub Pages.

[Browse the current package list](#package-list)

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

The repository provides Wi-Fi Analyzer for Fedora 44 and compatible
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

GNOME System Monitor is available in this repository for GNOME Shell 49 and newer. It provides five-minute CPU, memory, and network graphs. High-usage notifications share a compact `level · source · value` format and appear after the load remains high for 10 seconds, with a three-minute cooldown per resource and threshold.

```sh
sudo dnf install gnome-shell-extension-system-monitor
```

See [upstream releases](https://github.com/yeager/system-monitor-extension/releases) for standalone extension bundles.

## Install OBD2 Viewer

OBD2 Viewer provides GNOME-based OBD-II diagnostics, a local demo mode, scan history, and Swedish translations. The RPM installs the `python3-OBD` backend dependency.

```bash
sudo dnf install obd2-viewer
```

## Package list

<!-- package-list:start -->

**184 package entries** from the DNF index. Updated automatically on each import.

| Package | Version | Architecture |
| --- | --- | --- |
| `anpr-viewer` | `0.4.1-1` | `noarch` |
| `aspell-sv` | `50:2026.12.17-1.fc44` | `x86_64` |
| `asterics-board-editor` | `0.1.0-2.fc43` | `noarch` |
| `asterisk-prompt-sv-anton` | `0.1.0-1` | `noarch` |
| `autismappar` | `0.3.0-1.fc43` | `noarch` |
| `axels-spel` | `0.1.0-0.1.preview` | `x86_64` |
| `beloningskartan` | `0.1.8-1` | `noarch` |
| `berattarverkstan` | `0.1.1-1` | `noarch` |
| `bildordbok` | `0.3.6-2.fc43` | `noarch` |
| `bildquiz` | `1.0.1-1` | `noarch` |
| `bildschema` | `0.3.5-2.fc43` | `noarch` |
| `bildstod` | `0.4.9-1` | `noarch` |
| `bokstavsresan` | `0.1.0-2.fc43` | `noarch` |
| `breathingbuddy` | `0.1.0-1` | `noarch` |
| `breathingbuddy` | `0.2.0-1` | `x86_64` |
| `build-pkg` | `1.0.0-1.fc43` | `noarch` |
| `cert-watch` | `0.1.4-2.fc43` | `noarch` |
| `cldr-viewer` | `0.1.10-1` | `noarch` |
| `clipkeeper` | `0.2.1-1.fc43` | `noarch` |
| `codelingo` | `0.1.0-1` | `noarch` |
| `codelingo` | `0.2.0-1` | `x86_64` |
| `commonvoice-status` | `0.2.1-1` | `noarch` |
| `communityboard` | `0.1.0-1` | `noarch` |
| `communityboard` | `0.2.0-1` | `x86_64` |
| `cve-monitor` | `0.3.7-1` | `noarch` |
| `dagboken` | `0.1.0-2.fc43` | `noarch` |
| `ddtp-translate` | `0.8.0-1` | `noarch` |
| `debconf-translator` | `0.4.2-1` | `noarch` |
| `desktop-editor` | `0.2.10-1` | `noarch` |
| `diff-review` | `1.0.0-1.fc43` | `noarch` |
| `easybank` | `0.1.0-1` | `noarch` |
| `easybank` | `0.2.0-1` | `x86_64` |
| `efterharmaren` | `0.1.1-1` | `noarch` |
| `elementary-l10n` | `0.4.1-1` | `noarch` |
| `emergencycard` | `0.1.0-1` | `noarch` |
| `emergencycard` | `0.2.0-1` | `x86_64` |
| `energimataren` | `0.1.0-2.fc43` | `noarch` |
| `fedora-l10n` | `0.2.10-2.fc43` | `noarch` |
| `firestaff` | `3.0.426-1` | `aarch64` |
| `firestaff` | `3.0.426-1` | `x86_64` |
| `firewall-manager` | `0.1.5-1` | `noarch` |
| `flaggleken` | `1.0.1-1` | `noarch` |
| `flashkort` | `1.0.0-2.fc43` | `noarch` |
| `fokuskompis` | `0.2.4-2.fc43` | `noarch` |
| `font-preview` | `0.2.10-1` | `noarch` |
| `foodhelper` | `0.1.0-1` | `noarch` |
| `foodhelper` | `0.2.0-1` | `x86_64` |
| `formspelet` | `1.0.1-1` | `noarch` |
| `freeipa-manager` | `0.2.1-1` | `noarch` |
| `github-l10n` | `0.2.7-2.fc43` | `noarch` |
| `gnome-l10n` | `0.2.4-2.fc43` | `noarch` |
| `gnome-shell-extension-system-monitor` | `1.0.5-1` | `noarch` |
| `gnomojo` | `1.0.12-1` | `noarch` |
| `grammarbuddy` | `0.1.0-1` | `noarch` |
| `grammarbuddy` | `0.2.0-1` | `x86_64` |
| `ha-l10n` | `0.2.4-2.fc43` | `noarch` |
| `harbortown` | `0.3.6-1` | `x86_64` |
| `hardware` | `0.2.2-1` | `noarch` |
| `homehelper` | `0.1.0-1` | `noarch` |
| `homehelper` | `0.2.0-1` | `x86_64` |
| `hunspell-sv` | `2026.12.17-1` | `noarch` |
| `ilskehanteraren` | `0.1.0-2.fc43` | `noarch` |
| `iphone-import` | `0.1.1-1` | `noarch` |
| `kanslokartan` | `0.1.8-1` | `noarch` |
| `kladvaljaren` | `0.1.0-2.fc43` | `noarch` |
| `klocklararen` | `0.1.0-2.fc43` | `noarch` |
| `l10n-conv` | `1.0.9-2.fc43` | `noarch` |
| `l10n-dashboard` | `1.0.0-1.fc43` | `noarch` |
| `l10n-glossary` | `0.2.11-1` | `noarch` |
| `l10n-lint` | `1.23.37-1` | `noarch` |
| `l10n-preview` | `0.2.8-1` | `noarch` |
| `l10n-translate` | `1.0.0-1.fc43` | `noarch` |
| `langpack-inspector` | `0.2.10-1` | `noarch` |
| `levande-screensaver` | `0.1.0-1` | `noarch` |
| `lexiscan` | `0.1.0-1` | `noarch` |
| `lexiscan` | `0.2.0-1` | `x86_64` |
| `libretranslate-gui` | `0.2.8-1` | `noarch` |
| `libvisio-ng` | `0.7.0-1.fc43` | `noarch` |
| `linguaedit` | `1.8.15-2.fc43` | `noarch` |
| `ljudjakten` | `1.0.1-1` | `noarch` |
| `ljudladan` | `0.1.7-1` | `noarch` |
| `ljudlotteriet` | `0.1.1-1` | `noarch` |
| `locale-tester` | `0.2.8-1` | `noarch` |
| `log-viewer` | `0.1.6-1` | `noarch` |
| `lugnarummet` | `0.3.3-1` | `noarch` |
| `makebread` | `0.4.3-2.fc43` | `noarch` |
| `matlagaren` | `0.1.0-2.fc43` | `noarch` |
| `mediremind` | `0.1.0-1` | `noarch` |
| `mediremind` | `0.2.0-1` | `x86_64` |
| `meetinghelper` | `0.1.0-1` | `noarch` |
| `meetinghelper` | `0.2.0-1` | `x86_64` |
| `meningsbyggaren` | `0.1.0-2.fc43` | `noarch` |
| `minnet` | `0.1.8-1` | `noarch` |
| `mittschema` | `0.1.6-1` | `noarch` |
| `moneyteacher` | `0.1.0-1` | `noarch` |
| `moneyteacher` | `0.2.0-1` | `x86_64` |
| `moodtracker` | `0.1.0-1` | `noarch` |
| `moodtracker` | `0.2.0-1` | `x86_64` |
| `mqtt-dashboard` | `0.1.4-2.fc43` | `noarch` |
| `mqtt-inspector` | `0.2.4-2.fc43` | `noarch` |
| `mungymnastiken` | `0.1.1-1` | `noarch` |
| `obd2-viewer` | `0.3.0-1` | `noarch` |
| `opencaptive` | `1.1.127-1` | `x86_64` |
| `ordbyggaren` | `0.2.5-2.fc43` | `noarch` |
| `ordparaden` | `0.1.1-1` | `noarch` |
| `ordverk` | `0.6-1.fc44` | `src` |
| `ordverk` | `0.7.1-1.fc44` | `noarch` |
| `ovningstavlan` | `0.1.0-2.fc43` | `noarch` |
| `packetlens` | `0.2.9-1` | `noarch` |
| `paintbrush` | `1.4.1-1` | `x86_64` |
| `paintbrush` | `2.0.0-1` | `noarch` |
| `pauskollen` | `0.1.0-2.fc43` | `noarch` |
| `pcap-viewer` | `0.2.7-1` | `noarch` |
| `pecsbrada` | `0.3.5-2.fc43` | `noarch` |
| `pengakollen` | `0.1.0-2.fc43` | `noarch` |
| `po-diff` | `1.0.1-2.fc43` | `noarch` |
| `po-translate` | `1.6.3-1` | `noarch` |
| `process-explorer` | `0.1.5-1` | `noarch` |
| `project-eon` | `0.1.7-1` | `x86_64` |
| `project-status` | `1.0.0-1.fc43` | `noarch` |
| `pronounceit` | `0.1.0-1` | `noarch` |
| `pronounceit` | `0.2.0-1` | `x86_64` |
| `python-l10n-lint` | `1.21.4-1.fc44` | `src` |
| `python-svlang` | `0.2.2-1.fc44` | `src` |
| `python3-fluent-syntax` | `0.19.0-1.fc44` | `noarch` |
| `python3-l10n-lint` | `1.21.4-1.fc44` | `noarch` |
| `python3-svlang` | `0.2.2-1.fc44` | `noarch` |
| `quality-score` | `1.0.0-1.fc43` | `noarch` |
| `raknestod` | `0.1.0-2.fc43` | `noarch` |
| `readaloud` | `0.1.0-1` | `noarch` |
| `readaloud` | `0.2.0-1` | `x86_64` |
| `regex-tester` | `0.1.5-1` | `noarch` |
| `release-notes` | `1.0.0-1.fc43` | `noarch` |
| `rhvoice-language-swedish` | `0.1.0-1.fc43` | `noarch` |
| `rightsguide` | `0.1.0-1` | `noarch` |
| `rightsguide` | `0.2.0-1` | `x86_64` |
| `rpm-policy-checker` | `0.1.0-2.fc43` | `noarch` |
| `rutinkompis` | `0.3.5-2.fc43` | `noarch` |
| `safewalk` | `0.1.0-1` | `noarch` |
| `safewalk` | `0.2.0-1` | `x86_64` |
| `samtalsstod` | `0.1.0-2.fc43` | `noarch` |
| `scummvm-gtk` | `0.2.3-2.fc43` | `noarch` |
| `sensorysafe` | `0.1.0-1` | `noarch` |
| `sensorysafe` | `0.2.0-1` | `x86_64` |
| `signal-lantern` | `0.1.0-1.fc43` | `noarch` |
| `signal-lantern` | `0.1.0-1.fc43` | `src` |
| `signbridge` | `0.1.0-1` | `noarch` |
| `signbridge` | `0.2.0-1` | `x86_64` |
| `simplemail` | `0.1.0-1` | `noarch` |
| `simplemail` | `0.2.0-1` | `x86_64` |
| `skoldagen` | `1.0.0-2.fc43` | `noarch` |
| `sleepcoach` | `0.2.0-1` | `x86_64` |
| `smart-commit` | `1.0.0-1.fc43` | `noarch` |
| `snap-l10n` | `0.2.13-1` | `noarch` |
| `socialaberattelser` | `0.1.8-1` | `noarch` |
| `stegvisaren` | `0.1.0-2.fc43` | `noarch` |
| `storymaker` | `0.1.0-1` | `noarch` |
| `storymaker` | `0.2.0-1` | `x86_64` |
| `svlang` | `0.3.6-3.fc44` | `noarch` |
| `swedish-foss-terminology` | `20261217-1` | `noarch` |
| `swedish-tm` | `20261217-2` | `noarch` |
| `sysinfo-gtk` | `0.1.3-1` | `noarch` |
| `talrytmen` | `0.1.1-1` | `noarch` |
| `taskbreaker` | `0.1.0-1` | `noarch` |
| `taskbreaker` | `0.2.0-1` | `x86_64` |
| `terminology-db` | `1.0.0-1.fc43` | `noarch` |
| `tidskollen` | `0.2.5-2.fc43` | `noarch` |
| `tm-manager` | `0.2.13-1` | `noarch` |
| `tp-lint` | `1.8.4-2.fc43` | `noarch` |
| `tp-status` | `0.2.1-1` | `noarch` |
| `transitbuddy` | `0.1.0-1` | `noarch` |
| `transitbuddy` | `0.2.0-1` | `x86_64` |
| `tts-tester` | `0.2.4-2.fc43` | `noarch` |
| `tx-sync` | `1.0.0-1.fc43` | `noarch` |
| `ubuntu-cloud-sync` | `0.4.2-1` | `noarch` |
| `ubuntu-l10n` | `0.3.6-2.fc43` | `noarch` |
| `valjaren` | `0.1.0-2.fc43` | `noarch` |
| `verify-agent` | `1.0.0-1.fc43` | `noarch` |
| `voice-monitor` | `1.0.0-1.fc43` | `noarch` |
| `vsdview` | `0.6.0-1.fc43` | `noarch` |
| `waittimer` | `0.1.0-1` | `noarch` |
| `waittimer` | `0.2.0-1` | `x86_64` |
| `wifi-analyzer` | `0.1.37-1.fc44` | `noarch` |
| `zigbee-manager` | `0.1.5-1` | `noarch` |

<!-- package-list:end -->
