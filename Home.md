> [!WARNING]
> ## [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) and IGR Menu are Experimental, Regular Build Kit Recommended for Best Reliability and Compatibility.
>
> Regular Build Kit: `RIPTOPL-<version>.zip` from the [Releases](https://github.com/NathanNeurotic/RiptOPL/releases/latest) page.

[![Language Packs](https://img.shields.io/badge/Language%20Packs-986321?style=for-the-badge)](https://github.com/NathanNeurotic/RiptOPL/releases/latest)

[![Make your own RiptOPL theme: drag things around on a live PS2 preview, add your own art and fonts, then download a ready-to-play thm_<Name>.tar. Start creating.](https://nathanneurotic.github.io/RiptOPL/assets/theme-creator-ad.jpg)](https://nathanneurotic.github.io/RiptOPL/theme-creator.html)

**[Open the Theme Creator](https://nathanneurotic.github.io/RiptOPL/theme-creator.html)** · [Browse community themes](https://nathanneurotic.github.io/RiptOPL-Themes/)

> [!NOTE]
> This is the wiki of **RiptOPL**, the C++ edition built with ps2build, where RiptOPL is developed.
> The C codebase continues as the [legacy Open-PS2-Loader edition](https://github.com/NathanNeurotic/Open-PS2-Loader).

![RiptOPL](https://nathanneurotic.github.io/RiptOPL/assets/riptopl.png)

# RiptOPL Wiki

Setup guides and complete references for RiptOPL, the Open PS2 Loader fork.
Start with your storage device, choose the right game core, and keep the detailed
settings and troubleshooting guides close by.

**New installation:** [Getting started](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started) → [Installation and first boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation) → [Controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls).

**Already running:** [Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings) · [Per-game settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings) · [Troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting) · [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases).

The [documentation website](https://nathanneurotic.github.io/RiptOPL/), [repository documentation](https://github.com/NathanNeurotic/RiptOPL/tree/rebuild/main/docs),
and this wiki offer complementary ways to read the project guides. The wiki includes
the website's task guides and unique repository references. Overlapping source references are linked
as section indexes, so each subject has one main wiki reading page. Language support
and translation maintenance are covered under [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages).

## See the interface

| List | Grid |
| --- | --- |
| ![RiptOPL List view](https://github.com/NathanNeurotic/RiptOPL/raw/f98afb20af25fc1bd8ef9325141a1263e8ed0527/docs/assets/ui/list.png) | ![RiptOPL Grid view](https://github.com/NathanNeurotic/RiptOPL/raw/f98afb20af25fc1bd8ef9325141a1263e8ed0527/docs/assets/ui/grid.png) |

| Coverflow (3) | Coverflow (5) |
| --- | --- |
| ![RiptOPL three-cover carousel](https://github.com/NathanNeurotic/RiptOPL/raw/f98afb20af25fc1bd8ef9325141a1263e8ed0527/docs/assets/ui/coverflow-three.png) | ![RiptOPL five-cover carousel](https://github.com/NathanNeurotic/RiptOPL/raw/f98afb20af25fc1bd8ef9325141a1263e8ed0527/docs/assets/ui/coverflow-five.png) |

| PSBBN Flow | Grid (7×2) |
| --- | --- |
| ![RiptOPL PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/raw/f98afb20af25fc1bd8ef9325141a1263e8ed0527/docs/assets/ui/psbbn-flow.png) | ![RiptOPL Grid with seven columns](https://github.com/NathanNeurotic/RiptOPL/raw/f98afb20af25fc1bd8ef9325141a1263e8ed0527/docs/assets/ui/grid-7x2.png) |

The built-in PSBBN theme uses the same library across all six views. Captured in PCSX2.
[More screenshots and capture notes](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

## Choose a starting point

| I want to… | Start here |
| --- | --- |
| Run my first PS2 game | [Getting started](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started) · [Fresh-start defaults](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Guide) |
| Choose an edition or build configuration | [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases) · [Build configurations](https://github.com/NathanNeurotic/RiptOPL/wiki/Build-Configurations) · [Setup questions](https://github.com/NathanNeurotic/RiptOPL/wiki/Setup-Questions) |
| Use ISO, ZSO, CHD or CSO game images | [Game image formats](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Formats) · [ZSO](https://github.com/NathanNeurotic/RiptOPL/wiki/ZSO) |
| Use USB, MX4SIO or iLink storage | [USB, MX4SIO and iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) |
| Use an SD2PSX or compatible MMCE device | [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE) |
| Test a supplied preview or diagnose a failed save card | [Test builds](https://github.com/NathanNeurotic/RiptOPL/wiki/Test-Builds) · [VMC recovery](https://github.com/NathanNeurotic/RiptOPL/wiki/VMC-Recovery) |
| Diagnose by package, core and transport | [Launch diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics) |
| Compare and share improvements across projects | [Fork collaboration](https://github.com/NathanNeurotic/RiptOPL/wiki/Fork-Collaboration) |
| Use experimental special hardware | [DESR DVR](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR) · [PC CARD CF](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash) |
| Use an internal HDD | [APA and exFAT HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD) · [Disk safety and code 402](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Safety) |
| Share games from a PC or NAS | [SMB](https://github.com/NathanNeurotic/RiptOPL/wiki/SMB) · [UDPFS / UDPBD](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) · [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP) |
| Choose between OPL and Neutrino | [Neutrino](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino) · [Per-game settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings) |
| Play PS1 games | [POPStarter and Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games) · [Full PS1 reference](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Reference) |
| Adjust startup and menu behavior | [Autolaunch](https://github.com/NathanNeurotic/RiptOPL/wiki/Autolaunch) · [Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings) · [Interface behaviors](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors) |
| Customize the interface | [Coverflow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow) · [Themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes) · [Theme authoring reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference) |
| Build or contribute | [Repository guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Repository-Guide) · [Language maintenance](https://github.com/NathanNeurotic/RiptOPL/wiki/Language-Maintenance) · [Credits](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits) |

## Compatibility and validation

Support depends on the **device, game core, and build**. Read the status and limitations
on each feature page before treating a setting as available for every launch path.
The HTTP and RetroAchievements guides explicitly distinguish implementation and host
tests from PS2 hardware validation. This wiki preserves those qualifications; publishing
a guide does not establish hardware compatibility.

## Browse all guides

### Start here

- [Getting started](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)
- [Fresh-start defaults](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Guide)
- [Installation and first boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation)
- [Releases and packages](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases)
- [Launch diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics-Guide)

### Storage and networking

- [USB, MX4SIO and iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)
- [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE)
- [Internal HDD: APA and exFAT](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)
- [PSX DESR DVR (experimental)](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR)
- [PC CARD CompactFlash (experimental)](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash)
- [SMB (moved to Network)](https://github.com/NathanNeurotic/RiptOPL/wiki/SMB)
- [Network: SMB, UDPFS and UDPBD](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)
- [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP)
- [NBD server](https://github.com/NathanNeurotic/RiptOPL/wiki/NBD-Server)

### Games and features

- [Game image formats: ISO, ZSO, CHD and CSO](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Formats)
- [Neutrino core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)
- [PS1: POPStarter and Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)
- [Per-game settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings)
- [Virtual memory cards](https://github.com/NathanNeurotic/RiptOPL/wiki/Virtual-Memory-Cards)
- [File Manager](https://github.com/NathanNeurotic/RiptOPL/wiki/File-Manager)
- [GSM video modes](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM)
- [In-game reset](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset)
- [Cheats](https://github.com/NathanNeurotic/RiptOPL/wiki/Cheats)
- [PADEMU](https://github.com/NathanNeurotic/RiptOPL/wiki/PADEMU)
- [RetroAchievements](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)
- [Apps](https://github.com/NathanNeurotic/RiptOPL/wiki/Apps)

### Interface and customization

- [Settings reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings)
- [Controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls)
- [Coverflow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)
- [Favorites](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites)
- [Game library: All Games, Recent, Hide and Delete](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library)
- [Theme engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes)
- [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages)
- [Japanese / Unicode game titles](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Game-Titles)

### Help and reference

- [Troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting)
- [ZSO format](https://github.com/NathanNeurotic/RiptOPL/wiki/ZSO)
- [Backward-compatible PS3](https://github.com/NathanNeurotic/RiptOPL/wiki/PS3-Compatibility)
- [Credits and sources](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits)
- [Features in other forks](https://github.com/NathanNeurotic/RiptOPL/wiki/Fork-Feature-Gaps)
- [Notes for ps2sdk](https://github.com/NathanNeurotic/RiptOPL/wiki/PS2SDK-Notes)
- [Project overview](https://github.com/NathanNeurotic/RiptOPL/wiki/Project-Overview)

### Detailed repository references

- [Documentation index](https://github.com/NathanNeurotic/RiptOPL/wiki/Documentation-Index)
- [Interface screenshots and capture workflow](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures)
- [Test builds and diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Test-Builds)
- [Launch diagnostics by package, core and transport](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics)
- [Learning across PS2 loader projects](https://github.com/NathanNeurotic/RiptOPL/wiki/Fork-Collaboration)
- [VMC creation and recovery](https://github.com/NathanNeurotic/RiptOPL/wiki/VMC-Recovery)
- [PC CARD CF implementation reference](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CF-Reference)
- [DESR DVR implementation reference](https://github.com/NathanNeurotic/RiptOPL/wiki/DESR-DVR-Reference)
- [Per-game console i.LINK ID](https://github.com/NathanNeurotic/RiptOPL/wiki/Console-iLINK-ID)
- [Per-game parental lock](https://github.com/NathanNeurotic/RiptOPL/wiki/Parental-Lock)
- [SIO2MAN hook compatibility](https://github.com/NathanNeurotic/RiptOPL/wiki/SIO2MAN-Compatibility)
- [APA hard disk safety and code 402](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Safety)
- [Autolaunch and global settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Autolaunch)
- [Folders, parental lock and audio](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors)
- [Language maintenance](https://github.com/NathanNeurotic/RiptOPL/wiki/Language-Maintenance)
- [HTTP server conformance tools](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP-Conformance)
- [APA recovery tool](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Recovery-Tool)
- [Setup questions and reporting launch failures](https://github.com/NathanNeurotic/RiptOPL/wiki/Setup-Questions)
- [Editions and build configurations](https://github.com/NathanNeurotic/RiptOPL/wiki/Build-Configurations)
- [Automatic VMC creation](https://github.com/NathanNeurotic/RiptOPL/wiki/Automatic-VMC)
- [Compressed PS2 images: ZSO, CSO and CHD](https://github.com/NathanNeurotic/RiptOPL/wiki/Compressed-Images)
- [Favorites storage, staged saves and recovery](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites-Storage)
- [CFG titles in game lists](https://github.com/NathanNeurotic/RiptOPL/wiki/CFG-Titles)
- [RA watch-list and snapshot budgets](https://github.com/NathanNeurotic/RiptOPL/wiki/RA-Runtime-Budgets)
- [Maintaining the documentation](https://github.com/NathanNeurotic/RiptOPL/wiki/Maintaining-Docs)
- [Where every setting lives](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings-Map)
- [Check for Updates](https://github.com/NathanNeurotic/RiptOPL/wiki/Check-For-Updates)

For documentation corrections and rebuilding this wiki, see [Wiki maintenance](https://github.com/NathanNeurotic/RiptOPL/wiki/Wiki-Maintenance).
