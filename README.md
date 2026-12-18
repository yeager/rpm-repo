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

Package mirror links point to the packaged file when no public source repository is known.

| Package | Version | Architecture | Description | GitHub |
| --- | --- | --- | --- | --- |
| `anpr-viewer` | `0.4.1-1` | `noarch` | GTK4 license plate recognition from video streams and files | [yeager/anpr-viewer](https://github.com/yeager/anpr-viewer) |
| `aspell-sv` | `50:2026.12.17-1.fc44` | `x86_64` | Swedish dictionary for GNU Aspell | [yeager/aspell-sv](https://github.com/yeager/aspell-sv) |
| `asterics-board-editor` | `0.1.0-2.fc43` | `noarch` | AsTeRICS board editor | [yeager/asterics-board-editor](https://github.com/yeager/asterics-board-editor) |
| `asterisk-prompt-sv-anton` | `0.1.0-1` | `noarch` | Swedish Asterisk and FreePBX prompts | [yeager/asterisk-prompts-sv](https://github.com/yeager/asterisk-prompts-sv) |
| `autismappar` | `0.3.0-1.fc43` | `noarch` | Autism Apps - Communication and Learning Tools | [yeager/autismapps](https://github.com/yeager/autismapps) |
| `axels-spel` | `0.1.0-0.1.preview` | `x86_64` | Explore a friendly Swedish waterfront neighbourhood | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/axels-spel-0.1.0-0.1.preview.x86_64.rpm) |
| `beloningskartan` | `0.1.8-1` | `noarch` | Visual reward system with stars and goals | [yeager/beloningskartan](https://github.com/yeager/beloningskartan) |
| `berattarverkstan` | `0.1.1-1` | `noarch` | Narrative building and story sequencing for language therapy | [yeager/berattarverkstan](https://github.com/yeager/berattarverkstan) |
| `bildordbok` | `0.3.6-2.fc43` | `noarch` | Bilingual picture dictionary with TTS for children | [yeager/bildordbok](https://github.com/yeager/bildordbok) |
| `bildquiz` | `1.0.1-1` | `noarch` | Picture quiz for matching images and words | [yeager/bildquiz](https://github.com/yeager/bildquiz) |
| `bildschema` | `0.3.5-2.fc43` | `noarch` | Visual daily schedule with image support for children with autism | [yeager/bildschema](https://github.com/yeager/bildschema) |
| `bildstod` | `0.4.9-1` | `noarch` | Visual schedule and picture support tool with ARASAAC integration | [yeager/bildstod](https://github.com/yeager/bildstod) |
| `bokstavsresan` | `0.1.0-2.fc43` | `noarch` | Phonetics and letter learning game | [yeager/bokstavsresan](https://github.com/yeager/bokstavsresan) |
| `breathingbuddy` | `0.1.0-1` | `noarch` | Guided breathing exercises with animated cues | [yeager/BreathingBuddy](https://github.com/yeager/BreathingBuddy) |
| `breathingbuddy` | `0.2.0-1` | `x86_64` | Guided breathing exercises with animated cues | [yeager/BreathingBuddy](https://github.com/yeager/BreathingBuddy) |
| `build-pkg` | `1.0.0-1.fc43` | `noarch` | Build DEB and RPM packages for Python projects | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/build-pkg-1.0.0-1.fc43.noarch.rpm) |
| `cert-watch` | `0.1.4-2.fc43` | `noarch` | Monitor TLS certificate expiration dates | [yeager/cert-watch](https://github.com/yeager/cert-watch) |
| `cldr-viewer` | `0.1.10-1` | `noarch` | GTK4/Adwaita app to visualize Unicode CLDR locale data completeness | [yeager/cldr-viewer](https://github.com/yeager/cldr-viewer) |
| `clipkeeper` | `0.2.1-1.fc43` | `noarch` | GTK4 clipboard manager for Linux | [yeager/clipkeeper](https://github.com/yeager/clipkeeper) |
| `codelingo` | `0.1.0-1` | `noarch` | Learn programming with Swedish commands | [yeager/CodeLingo](https://github.com/yeager/CodeLingo) |
| `codelingo` | `0.2.0-1` | `x86_64` | Learn programming with Swedish commands | [yeager/CodeLingo](https://github.com/yeager/CodeLingo) |
| `commonvoice-status` | `0.2.1-1` | `noarch` | View Mozilla Common Voice recording statistics per language | [yeager/commonvoice-status](https://github.com/yeager/commonvoice-status) |
| `communityboard` | `0.1.0-1` | `noarch` | Local community noticeboard | [yeager/CommunityBoard](https://github.com/yeager/CommunityBoard) |
| `communityboard` | `0.2.0-1` | `x86_64` | Local community noticeboard | [yeager/CommunityBoard](https://github.com/yeager/CommunityBoard) |
| `cve-monitor` | `0.3.7-1` | `noarch` | Monitor CVE vulnerabilities for installed system packages | [yeager/cve-monitor](https://github.com/yeager/cve-monitor) |
| `dagboken` | `0.1.0-2.fc43` | `noarch` | Picture diary for children with autism | [yeager/dagboken](https://github.com/yeager/dagboken) |
| `ddtp-translate` | `0.8.0-1` | `noarch` | Translate Debian package descriptions via DDTP | [yeager/ddtp-translate](https://github.com/yeager/ddtp-translate) |
| `debconf-translator` | `0.4.2-1` | `noarch` | GTK4/Adwaita tool for managing Debconf template translations | [yeager/debconf-translator](https://github.com/yeager/debconf-translator) |
| `desktop-editor` | `0.2.10-1` | `noarch` | Visual editor for .desktop files with preview, validation, and translation management | [yeager/desktop-editor](https://github.com/yeager/desktop-editor) |
| `diff-review` | `1.0.0-1.fc43` | `noarch` | Compare translation changes side by side | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/diff-review-1.0.0-1.fc43.noarch.rpm) |
| `easybank` | `0.1.0-1` | `noarch` | Visual budgeting with pictograms | [yeager/EasyBank](https://github.com/yeager/EasyBank) |
| `easybank` | `0.2.0-1` | `x86_64` | Visual budgeting with pictograms | [yeager/EasyBank](https://github.com/yeager/EasyBank) |
| `efterharmaren` | `0.1.1-1` | `noarch` | Speech imitation and motor planning exercises for dyspraxia | [yeager/efterharmaren](https://github.com/yeager/efterharmaren) |
| `elementary-l10n` | `0.4.1-1` | `noarch` | Translation status viewer for Weblate-hosted projects | [yeager/elementary-l10n](https://github.com/yeager/elementary-l10n) |
| `emergencycard` | `0.1.0-1` | `noarch` | Digital emergency information card | [yeager/EmergencyCard](https://github.com/yeager/EmergencyCard) |
| `emergencycard` | `0.2.0-1` | `x86_64` | Digital emergency information card | [yeager/EmergencyCard](https://github.com/yeager/EmergencyCard) |
| `energimataren` | `0.1.0-2.fc43` | `noarch` | Visual energy level tracker for children with NPF | [yeager/energimataren](https://github.com/yeager/energimataren) |
| `fedora-l10n` | `0.2.10-2.fc43` | `noarch` | View Fedora translation progress via Weblate API | [yeager/fedora-l10n](https://github.com/yeager/fedora-l10n) |
| `firestaff` | `3.0.426-1` | `aarch64` | Firestaff native Dungeon Master engine | [yeager/firestaff](https://github.com/yeager/firestaff) |
| `firestaff` | `3.0.426-1` | `x86_64` | Firestaff native Dungeon Master engine | [yeager/firestaff](https://github.com/yeager/firestaff) |
| `firewall-manager` | `0.1.5-1` | `noarch` | Firewall Manager — GTK4/Adwaita frontend for UFW | [yeager/firewall-manager](https://github.com/yeager/firewall-manager) |
| `flaggleken` | `1.0.1-1` | `noarch` | Learn to recognize national flags | [yeager/flaggleken](https://github.com/yeager/flaggleken) |
| `flashkort` | `1.0.0-2.fc43` | `noarch` | Flashcard game for children | [yeager/flashkort](https://github.com/yeager/flashkort) |
| `fokuskompis` | `0.2.4-2.fc43` | `noarch` | Focus &amp; task manager for people with ADHD and autism | [yeager/fokuskompis](https://github.com/yeager/fokuskompis) |
| `font-preview` | `0.2.10-1` | `noarch` | A better font viewer for Linux — preview, compare, and analyze Unicode coverage | [yeager/font-preview](https://github.com/yeager/font-preview) |
| `foodhelper` | `0.1.0-1` | `noarch` | Illustrated food diary for selective eaters | [yeager/FoodHelper](https://github.com/yeager/FoodHelper) |
| `foodhelper` | `0.2.0-1` | `x86_64` | Illustrated food diary for selective eaters | [yeager/FoodHelper](https://github.com/yeager/FoodHelper) |
| `formspelet` | `1.0.1-1` | `noarch` | Practice recognizing shapes | [yeager/formspelet](https://github.com/yeager/formspelet) |
| `freeipa-manager` | `0.2.1-1` | `noarch` | GTK4/Adwaita GUI and CLI for managing FreeIPA servers | [yeager/freeipa-manager](https://github.com/yeager/freeipa-manager) |
| `github-l10n` | `0.2.7-2.fc43` | `noarch` | Scan popular GitHub repos for missing translations | [yeager/github-l10n](https://github.com/yeager/github-l10n) |
| `gnome-l10n` | `0.2.4-2.fc43` | `noarch` | GTK4/Adwaita translation statistics viewer for GNOME | [yeager/gnome-l10n](https://github.com/yeager/gnome-l10n) |
| `gnome-shell-extension-system-monitor` | `1.0.5-1` | `noarch` | CPU, memory, and network monitor for GNOME Shell | [yeager/system-monitor-extension](https://github.com/yeager/system-monitor-extension) |
| `gnomojo` | `1.0.12-1` | `noarch` | Playful GTK camera studio for GNOME | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/gnomojo-1.0.12-1.noarch.rpm) |
| `grammarbuddy` | `0.1.0-1` | `noarch` | Practice Swedish grammar with explained corrections | [yeager/GrammarBuddy](https://github.com/yeager/GrammarBuddy) |
| `grammarbuddy` | `0.2.0-1` | `x86_64` | Practice Swedish grammar with explained corrections | [yeager/GrammarBuddy](https://github.com/yeager/GrammarBuddy) |
| `ha-l10n` | `0.2.4-2.fc43` | `noarch` | Home Assistant translation status dashboard | [yeager/ha-l10n](https://github.com/yeager/ha-l10n) |
| `harbortown` | `0.3.6-1` | `x86_64` | Harbor Town Rollabout family driving and exploration game | [yeager/harbortownrollabout](https://github.com/yeager/harbortownrollabout) |
| `hardware` | `0.2.2-1` | `noarch` | GNOME app for hardware and driver inventory | [yeager/hardware](https://github.com/yeager/hardware) |
| `homehelper` | `0.1.0-1` | `noarch` | Visual instructions for household tasks | [yeager/HomeHelper](https://github.com/yeager/HomeHelper) |
| `homehelper` | `0.2.0-1` | `x86_64` | Visual instructions for household tasks | [yeager/HomeHelper](https://github.com/yeager/HomeHelper) |
| `hunspell-sv` | `2026.12.17-1` | `noarch` | Swedish spelling dictionary for Hunspell | [yeager/hunspell-sv](https://github.com/yeager/hunspell-sv) |
| `ilskehanteraren` | `0.1.0-2.fc43` | `noarch` | Step-by-step anger management for children with NPF | [yeager/ilskehanteraren](https://github.com/yeager/ilskehanteraren) |
| `iphone-import` | `0.1.1-1` | `noarch` | Browse iPhones in GNOME Files and import photos and videos | [yeager/iphone-import](https://github.com/yeager/iphone-import) |
| `kanslokartan` | `0.1.8-1` | `noarch` | Emotion recognition and journal for autism and ADHD | [yeager/kanslokartan](https://github.com/yeager/kanslokartan) |
| `kladvaljaren` | `0.1.0-2.fc43` | `noarch` | Choose clothes by weather for children | [yeager/kladvaljaren](https://github.com/yeager/kladvaljaren) |
| `klocklararen` | `0.1.0-2.fc43` | `noarch` | Learn to read the clock for children with IF | [yeager/klocklararen](https://github.com/yeager/klocklararen) |
| `l10n-conv` | `1.0.9-2.fc43` | `noarch` | Convert, validate and compile localization files | [yeager/l10n-conv](https://github.com/yeager/l10n-conv) |
| `l10n-dashboard` | `1.0.0-1.fc43` | `noarch` | Track translation progress across Weblate, Transifex and Crowdin | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/l10n-dashboard-1.0.0-1.fc43.noarch.rpm) |
| `l10n-glossary` | `0.2.11-1` | `noarch` | Glossary editor for localization — manage term lists, flag inconsistencies | [yeager/l10n-glossary](https://github.com/yeager/l10n-glossary) |
| `l10n-lint` | `1.23.37-1` | `noarch` | Swedish localization l10n-lint | [yeager/l10n-lint](https://github.com/yeager/l10n-lint) |
| `l10n-preview` | `0.2.8-1` | `noarch` | Preview PO/TS translations in simulated UI elements | [yeager/l10n-preview](https://github.com/yeager/l10n-preview) |
| `l10n-translate` | `1.0.0-1.fc43` | `noarch` | Translate PO and Qt TS files | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/l10n-translate-1.0.0-1.fc43.noarch.rpm) |
| `langpack-inspector` | `0.2.10-1` | `noarch` | GTK4/Adwaita app to inspect Ubuntu language packs and find missing translations | [yeager/langpack-inspector](https://github.com/yeager/langpack-inspector) |
| `levande-screensaver` | `0.1.0-1` | `noarch` | Animated screensavers for GNOME | [yeager/levande-screensaver](https://github.com/yeager/levande-screensaver) |
| `lexiscan` | `0.1.0-1` | `noarch` | Look up words from other applications | [yeager/LexiScan](https://github.com/yeager/LexiScan) |
| `lexiscan` | `0.2.0-1` | `x86_64` | Look up words from other applications | [yeager/LexiScan](https://github.com/yeager/LexiScan) |
| `libretranslate-gui` | `0.2.8-1` | `noarch` | GTK4/Adwaita translation assistant using LibreTranslate API | [yeager/libretranslate-gui](https://github.com/yeager/libretranslate-gui) |
| `libvisio-ng` | `0.7.0-1.fc43` | `noarch` | Pure-Python parser for Microsoft Visio files | [yeager/libvisio-ng](https://github.com/yeager/libvisio-ng) |
| `linguaedit` | `1.8.15-2.fc43` | `noarch` | Edit PO, TS, XLIFF and other translation formats | [yeager/linguaedit](https://github.com/yeager/linguaedit) |
| `ljudjakten` | `1.0.1-1` | `noarch` | Identify sounds in a listening game | [yeager/ljudjakten](https://github.com/yeager/ljudjakten) |
| `ljudladan` | `0.1.7-1` | `noarch` | Sound sensitivity tool with custom sound profiles | [yeager/ljudladan](https://github.com/yeager/ljudladan) |
| `ljudlotteriet` | `0.1.1-1` | `noarch` | Sound discrimination and phoneme lottery for speech therapy | [yeager/ljudlotteriet](https://github.com/yeager/ljudlotteriet) |
| `locale-tester` | `0.2.8-1` | `noarch` | GTK4/Adwaita app for testing and comparing locale behavior on Linux | [yeager/locale-tester](https://github.com/yeager/locale-tester) |
| `log-viewer` | `0.1.6-1` | `noarch` | GTK4 journalctl frontend | [yeager/log-viewer](https://github.com/yeager/log-viewer) |
| `lugnarummet` | `0.3.3-1` | `noarch` | Sensory regulation and calming strategies for autism and ADHD | [yeager/lugnarummet](https://github.com/yeager/lugnarummet) |
| `makebread` | `0.4.3-2.fc43` | `noarch` | A simple bread machine recipe manager | [yeager/makebread](https://github.com/yeager/makebread) |
| `matlagaren` | `0.1.0-2.fc43` | `noarch` | Step-by-step cooking recipes for children | [yeager/matlagaren](https://github.com/yeager/matlagaren) |
| `mediremind` | `0.1.0-1` | `noarch` | Medication reminders with images and audio | [yeager/MediRemind](https://github.com/yeager/MediRemind) |
| `mediremind` | `0.2.0-1` | `x86_64` | Medication reminders with images and audio | [yeager/MediRemind](https://github.com/yeager/MediRemind) |
| `meetinghelper` | `0.1.0-1` | `noarch` | Visual support for planning meetings | [yeager/MeetingHelper](https://github.com/yeager/MeetingHelper) |
| `meetinghelper` | `0.2.0-1` | `x86_64` | Visual support for planning meetings | [yeager/MeetingHelper](https://github.com/yeager/MeetingHelper) |
| `meningsbyggaren` | `0.1.0-2.fc43` | `noarch` | Build sentences with symbols for children with language disorders | [yeager/meningsbyggaren](https://github.com/yeager/meningsbyggaren) |
| `minnet` | `0.1.8-1` | `noarch` | Working memory training games for autism and ADHD | [yeager/minnet](https://github.com/yeager/minnet) |
| `mittschema` | `0.1.6-1` | `noarch` | Weekly visual schedule with school integration | [yeager/mittschema](https://github.com/yeager/mittschema) |
| `moneyteacher` | `0.1.0-1` | `noarch` | Practice payments with a virtual cash register | [yeager/MoneyTeacher](https://github.com/yeager/MoneyTeacher) |
| `moneyteacher` | `0.2.0-1` | `x86_64` | Practice payments with a virtual cash register | [yeager/MoneyTeacher](https://github.com/yeager/MoneyTeacher) |
| `moodtracker` | `0.1.0-1` | `noarch` | Track daily moods with pictograms | [yeager/MoodTracker](https://github.com/yeager/MoodTracker) |
| `moodtracker` | `0.2.0-1` | `x86_64` | Track daily moods with pictograms | [yeager/MoodTracker](https://github.com/yeager/MoodTracker) |
| `mqtt-dashboard` | `0.1.4-2.fc43` | `noarch` | MQTT dashboard with GTK4/Adwaita | [yeager/mqtt-dashboard](https://github.com/yeager/mqtt-dashboard) |
| `mqtt-inspector` | `0.2.4-2.fc43` | `noarch` | MQTT message inspector for IoT | [yeager/mqtt-inspector](https://github.com/yeager/mqtt-inspector) |
| `mungymnastiken` | `0.1.1-1` | `noarch` | Oral motor exercises for speech and verbal dyspraxia | [yeager/mungymnastiken](https://github.com/yeager/mungymnastiken) |
| `obd2-viewer` | `0.3.0-1` | `noarch` | OBD2 diagnostic data viewer and logger | [yeager/obd2-viewer](https://github.com/yeager/obd2-viewer) |
| `opencaptive` | `1.1.127-1` | `x86_64` | Reimplementation of Captive and Liberation: Captive 2 | [yeager/OpenCaptive](https://github.com/yeager/OpenCaptive) |
| `ordbyggaren` | `0.2.5-2.fc43` | `noarch` | Phonological training app - build words from sounds and letters | [yeager/ordbyggaren](https://github.com/yeager/ordbyggaren) |
| `ordparaden` | `0.1.1-1` | `noarch` | Word sequencing and articulation practice for CAS | [yeager/ordparaden](https://github.com/yeager/ordparaden) |
| `ordverk` | `0.6-1.fc44` | `src` | Swedish translation workbench for Linux | [yeager/ordverk](https://github.com/yeager/ordverk) |
| `ordverk` | `0.7.1-1.fc44` | `noarch` | Swedish translation workbench for Linux | [yeager/ordverk](https://github.com/yeager/ordverk) |
| `ovningstavlan` | `0.1.0-2.fc43` | `noarch` | Practice board with visual feedback for children | [yeager/ovningstavlan](https://github.com/yeager/ovningstavlan) |
| `packetlens` | `0.2.9-1` | `noarch` | GTK4 network packet analyzer and PCAP viewer | [yeager/pcap-viewer](https://github.com/yeager/pcap-viewer) |
| `paintbrush` | `1.4.1-1` | `x86_64` | Simple painting and drawing application | [yeager/paintbrush](https://github.com/yeager/paintbrush) |
| `paintbrush` | `2.0.0-1` | `noarch` | Professional painting and image editing application for Linux | [yeager/paintbrush](https://github.com/yeager/paintbrush) |
| `pauskollen` | `0.1.0-2.fc43` | `noarch` | Visual timer and regulation exercises for children with ADHD | [yeager/pauskollen](https://github.com/yeager/pauskollen) |
| `pcap-viewer` | `0.2.7-1` | `noarch` | PacketLens — GTK4 network capture analyzer with file extraction, proto | [yeager/pcap-viewer](https://github.com/yeager/pcap-viewer) |
| `pecsbrada` | `0.3.5-2.fc43` | `noarch` | Digital PECS communication board with text-to-speech | [yeager/pecsbrada](https://github.com/yeager/pecsbrada) |
| `pengakollen` | `0.1.0-2.fc43` | `noarch` | Learn about money for children with IF | [yeager/pengakollen](https://github.com/yeager/pengakollen) |
| `po-diff` | `1.0.1-2.fc43` | `noarch` | Diff tool for PO translation files | [yeager/po-diff](https://github.com/yeager/po-diff) |
| `po-translate` | `1.6.3-1` | `noarch` | Batch translate PO and TS localization files | [yeager/po-translate](https://github.com/yeager/po-translate) |
| `process-explorer` | `0.1.5-1` | `noarch` | GTK4 process explorer - htop in a GUI | [yeager/process-explorer](https://github.com/yeager/process-explorer) |
| `project-eon` | `0.1.7-1` | `x86_64` | SDL3 re-implementation project for Millennium 2.2 and Deuteros | [yeager/project-eon](https://github.com/yeager/project-eon) |
| `project-status` | `1.0.0-1.fc43` | `noarch` | Summarize active projects, blockers and deadlines | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/project-status-1.0.0-1.fc43.noarch.rpm) |
| `pronounceit` | `0.1.0-1` | `noarch` | Practice pronunciation with visual feedback | [yeager/PronounceIt](https://github.com/yeager/PronounceIt) |
| `pronounceit` | `0.2.0-1` | `x86_64` | Practice pronunciation with visual feedback | [yeager/PronounceIt](https://github.com/yeager/PronounceIt) |
| `python-l10n-lint` | `1.21.4-1.fc44` | `src` | Python source package for translation checks | [yeager/l10n-lint](https://github.com/yeager/l10n-lint) |
| `python-svlang` | `0.2.2-1.fc44` | `src` | Python source package for Swedish language checks | [yeager/svlang](https://github.com/yeager/svlang) |
| `python3-fluent-syntax` | `0.19.0-1.fc44` | `noarch` | Parser for Mozilla Fluent translations in Python 3 | [projectfluent/python-fluent](https://github.com/projectfluent/python-fluent) |
| `python3-l10n-lint` | `1.21.4-1.fc44` | `noarch` | Python library for checking translation files | [yeager/l10n-lint](https://github.com/yeager/l10n-lint) |
| `python3-svlang` | `0.2.2-1.fc44` | `noarch` | Python library for Swedish language checks | [yeager/svlang](https://github.com/yeager/svlang) |
| `quality-score` | `1.0.0-1.fc43` | `noarch` | Assess translation file quality | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/quality-score-1.0.0-1.fc43.noarch.rpm) |
| `raknestod` | `0.1.0-2.fc43` | `noarch` | Visual math for children with IF | [yeager/raknestod](https://github.com/yeager/raknestod) |
| `readaloud` | `0.1.0-1` | `noarch` | Scan printed text and hear it read aloud | [yeager/ReadAloud](https://github.com/yeager/ReadAloud) |
| `readaloud` | `0.2.0-1` | `x86_64` | Scan printed text and hear it read aloud | [yeager/ReadAloud](https://github.com/yeager/ReadAloud) |
| `regex-tester` | `0.1.5-1` | `noarch` | Visual regex tester with GTK4/Adwaita | [yeager/regex-tester](https://github.com/yeager/regex-tester) |
| `release-notes` | `1.0.0-1.fc43` | `noarch` | Generate release notes from Git history and translation progress | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/release-notes-1.0.0-1.fc43.noarch.rpm) |
| `rhvoice-language-swedish` | `0.1.0-1.fc43` | `noarch` | Swedish language module for RHVoice | [yeager/rhvoice-swedish](https://github.com/yeager/rhvoice-swedish) |
| `rightsguide` | `0.1.0-1` | `noarch` | Guide to Swedish disability support and personal assistance | [yeager/RightsGuide](https://github.com/yeager/RightsGuide) |
| `rightsguide` | `0.2.0-1` | `x86_64` | Guide to Swedish disability support and personal assistance | [yeager/RightsGuide](https://github.com/yeager/RightsGuide) |
| `rpm-policy-checker` | `0.1.0-2.fc43` | `noarch` | RPM policy checker for Fedora packages | [yeager/rpm-policy-checker](https://github.com/yeager/rpm-policy-checker) |
| `rutinkompis` | `0.3.5-2.fc43` | `noarch` | Step-by-step visual routine guides for children with autism | [yeager/rutinkompis](https://github.com/yeager/rutinkompis) |
| `safewalk` | `0.1.0-1` | `noarch` | Share GPS location during walks | [yeager/SafeWalk](https://github.com/yeager/SafeWalk) |
| `safewalk` | `0.2.0-1` | `x86_64` | Share GPS location during walks | [yeager/SafeWalk](https://github.com/yeager/SafeWalk) |
| `samtalsstod` | `0.1.0-2.fc43` | `noarch` | Visual conversation support cards for children with autism | [yeager/samtalsstod](https://github.com/yeager/samtalsstod) |
| `scummvm-gtk` | `0.2.3-2.fc43` | `noarch` | GTK4/Adwaita frontend for ScummVM | [yeager/scummvm-gtk](https://github.com/yeager/scummvm-gtk) |
| `sensorysafe` | `0.1.0-1` | `noarch` | Map places with high levels of noise, light or crowding | [yeager/SensorySafe](https://github.com/yeager/SensorySafe) |
| `sensorysafe` | `0.2.0-1` | `x86_64` | Map places with high levels of noise, light or crowding | [yeager/SensorySafe](https://github.com/yeager/SensorySafe) |
| `signal-lantern` | `0.1.0-1.fc43` | `noarch` | GTK 4 desktop helper for common Linux system problems | [yeager/signal-lantern](https://github.com/yeager/signal-lantern) |
| `signal-lantern` | `0.1.0-1.fc43` | `src` | GTK 4 desktop helper for common Linux system problems | [yeager/signal-lantern](https://github.com/yeager/signal-lantern) |
| `signbridge` | `0.1.0-1` | `noarch` | Camera-based sign recognition and text display | [yeager/SignBridge](https://github.com/yeager/SignBridge) |
| `signbridge` | `0.2.0-1` | `x86_64` | Camera-based sign recognition and text display | [yeager/SignBridge](https://github.com/yeager/SignBridge) |
| `simplemail` | `0.1.0-1` | `noarch` | Email client with pictograms and text-to-speech | [yeager/SimpleMail](https://github.com/yeager/SimpleMail) |
| `simplemail` | `0.2.0-1` | `x86_64` | Email client with pictograms and text-to-speech | [yeager/SimpleMail](https://github.com/yeager/SimpleMail) |
| `skoldagen` | `1.0.0-2.fc43` | `noarch` | School day planner for children | [yeager/skoldagen](https://github.com/yeager/skoldagen) |
| `sleepcoach` | `0.2.0-1` | `x86_64` | Visual bedtime routines and sleep log | [yeager/sleepcoach](https://github.com/yeager/sleepcoach) |
| `smart-commit` | `1.0.0-1.fc43` | `noarch` | Generate commit messages from Git changes | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/smart-commit-1.0.0-1.fc43.noarch.rpm) |
| `snap-l10n` | `0.2.13-1` | `noarch` | View snap package translation status | [yeager/snap-l10n](https://github.com/yeager/snap-l10n) |
| `socialaberattelser` | `0.1.8-1` | `noarch` | Create and view social stories with images for autism | [yeager/socialaberattelser](https://github.com/yeager/socialaberattelser) |
| `stegvisaren` | `0.1.0-2.fc43` | `noarch` | Break down tasks into visual steps for children with ADHD/autism | [yeager/stegvisaren](https://github.com/yeager/stegvisaren) |
| `storymaker` | `0.1.0-1` | `noarch` | Create interactive stories with pictograms | [yeager/StoryMaker](https://github.com/yeager/StoryMaker) |
| `storymaker` | `0.2.0-1` | `x86_64` | Create interactive stories with pictograms | [yeager/StoryMaker](https://github.com/yeager/StoryMaker) |
| `svlang` | `0.3.6-3.fc44` | `noarch` | Check Swedish spelling, grammar and style | [yeager/svlang](https://github.com/yeager/svlang) |
| `swedish-foss-terminology` | `20261217-1` | `noarch` | Swedish terminology for free and open source software | [yeager/swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology) |
| `swedish-tm` | `20261217-2` | `noarch` | English to Swedish translation memories for free software | [yeager/swedish-tm](https://github.com/yeager/swedish-tm) |
| `sysinfo-gtk` | `0.1.3-1` | `noarch` | GTK4/Adwaita system information and benchmark tool | [yeager/sysinfo-gtk](https://github.com/yeager/sysinfo-gtk) |
| `talrytmen` | `0.1.1-1` | `noarch` | Speech rhythm and prosody training for verbal dyspraxia | [yeager/talrytmen](https://github.com/yeager/talrytmen) |
| `taskbreaker` | `0.1.0-1` | `noarch` | Break tasks into small steps | [yeager/TaskBreaker](https://github.com/yeager/TaskBreaker) |
| `taskbreaker` | `0.2.0-1` | `x86_64` | Break tasks into small steps | [yeager/TaskBreaker](https://github.com/yeager/TaskBreaker) |
| `terminology-db` | `1.0.0-1.fc43` | `noarch` | Search translation terms, context and usage examples | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/terminology-db-1.0.0-1.fc43.noarch.rpm) |
| `tidskollen` | `0.2.5-2.fc43` | `noarch` | Visual Time Timer for classrooms and children with autism | [yeager/tidskollen](https://github.com/yeager/tidskollen) |
| `tm-manager` | `0.2.13-1` | `noarch` | Manage local Translation Memory files (TMX) | [yeager/tm-manager](https://github.com/yeager/tm-manager) |
| `tp-lint` | `1.8.4-2.fc43` | `noarch` | Translation project linter | [yeager/tp-lint](https://github.com/yeager/tp-lint) |
| `tp-status` | `0.2.1-1` | `noarch` | Translation Project status viewer | [yeager/tp-status](https://github.com/yeager/tp-status) |
| `transitbuddy` | `0.1.0-1` | `noarch` | Plan public transport trips with step-by-step guidance | [yeager/TransitBuddy](https://github.com/yeager/TransitBuddy) |
| `transitbuddy` | `0.2.0-1` | `x86_64` | Plan public transport trips with step-by-step guidance | [yeager/TransitBuddy](https://github.com/yeager/TransitBuddy) |
| `tts-tester` | `0.2.4-2.fc43` | `noarch` | Text-to-speech engine comparison tool | [yeager/tts-tester](https://github.com/yeager/tts-tester) |
| `tx-sync` | `1.0.0-1.fc43` | `noarch` | Synchronize translation templates with Transifex and Weblate | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/tx-sync-1.0.0-1.fc43.noarch.rpm) |
| `ubuntu-cloud-sync` | `0.4.2-1` | `noarch` | GTK cloud sync with GNOME Files integration | [yeager/gnome-cloud-sync](https://github.com/yeager/gnome-cloud-sync) |
| `ubuntu-l10n` | `0.3.6-2.fc43` | `noarch` | Ubuntu/Launchpad translation statistics viewer | [yeager/ubuntu-l10n](https://github.com/yeager/ubuntu-l10n) |
| `valjaren` | `0.1.0-2.fc43` | `noarch` | Visual decision helper for children with autism/NPF | [yeager/valjaren](https://github.com/yeager/valjaren) |
| `verify-agent` | `1.0.0-1.fc43` | `noarch` | Compare reported agent work with actual changes | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/verify-agent-1.0.0-1.fc43.noarch.rpm) |
| `voice-monitor` | `1.0.0-1.fc43` | `noarch` | Monitor voice model training and export ONNX models | [Package mirror](https://github.com/yeager/rpm-repo/blob/main/packages/voice-monitor-1.0.0-1.fc43.noarch.rpm) |
| `vsdview` | `0.6.0-1.fc43` | `noarch` | Read-only viewer for Microsoft Visio files | [yeager/vsdview](https://github.com/yeager/vsdview) |
| `waittimer` | `0.1.0-1` | `noarch` | Visual countdown timer for waiting | [yeager/WaitTimer](https://github.com/yeager/WaitTimer) |
| `waittimer` | `0.2.0-1` | `x86_64` | Visual countdown timer for waiting | [yeager/WaitTimer](https://github.com/yeager/WaitTimer) |
| `wifi-analyzer` | `0.1.37-1.fc44` | `noarch` | GTK application for inspecting nearby Wi-Fi networks | [yeager/wifi-analyzer](https://github.com/yeager/wifi-analyzer) |
| `zigbee-manager` | `0.1.5-1` | `noarch` | Zigbee device management via Zigbee2MQTT | [yeager/zigbee-manager](https://github.com/yeager/zigbee-manager) |

<!-- package-list:end -->
