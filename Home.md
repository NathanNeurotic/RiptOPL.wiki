> **Migration status:** This is the complete production wiki import for the C++/ps2build transition. Imported hardware claims describe the original tested production builds. Check the [migration ledger](https://github.com/NathanNeurotic/RiptOPL/blob/rebuild/main/docs/UPSTREAM-PARITY-2026-10-12.md) for this repository's verified state. Release editions: **Korium, RetroAchievements, IncebtIon**, all using ps2build.

![RiptOPL](https://nathanneurotic.github.io/RiptOPL/assets/riptopl.png)

# RiptOPL Wiki

Setup guides and complete references for RiptOPL, the Open PS2 Loader fork.
Start with your storage device, choose the right game core, and keep the detailed
settings and troubleshooting guides close by.

**New installation:** [Getting started](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started) → [Installation and first boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation) → [Controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls).

**Already running:** [Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings) · [Per-game settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings) · [Troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting) · [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases).

The [documentation website](https://nathanneurotic.github.io/RiptOPL/), [repository documentation](https://github.com/NathanNeurotic/RiptOPL/tree/rebuild/main/docs),
and this wiki offer complementary ways to read the project guides. The wiki includes
the website's task guides and the repository's detailed references. Language support
and translation maintenance are covered under [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages).

## Choose a starting point

| I want to… | Start here |
| --- | --- |
| Run my first PS2 game | [Getting started](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started) |
| Use USB, MX4SIO or iLink storage | [USB, MX4SIO and iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) |
| Use an SD2PSX or compatible MMCE device | [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE) |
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

### Storage and networking

- [USB, MX4SIO and iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)
- [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE)
- [Internal HDD: APA and exFAT](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)
- [SMB shares](https://github.com/NathanNeurotic/RiptOPL/wiki/SMB)
- [Network boot: UDPFS and UDPBD](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)
- [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP)
- [NBD server](https://github.com/NathanNeurotic/RiptOPL/wiki/NBD-Server)

### Games and features

- [Neutrino core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)
- [PS1: POPStarter and Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)
- [Per-game settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings)
- [Virtual memory cards](https://github.com/NathanNeurotic/RiptOPL/wiki/Virtual-Memory-Cards)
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
- [Theme engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes)
- [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages)

### Help and reference

- [Troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting)
- [ZSO format](https://github.com/NathanNeurotic/RiptOPL/wiki/ZSO)
- [Backward-compatible PS3](https://github.com/NathanNeurotic/RiptOPL/wiki/PS3-Compatibility)
- [Credits and sources](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits)
- [Features in other forks](https://github.com/NathanNeurotic/RiptOPL/wiki/Fork-Feature-Gaps)
- [Project overview](https://github.com/NathanNeurotic/RiptOPL/wiki/Project-Overview)

### Detailed repository references

- [Fresh-start defaults reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Defaults)
- [Complete repository guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Repository-Guide)
- [Rolling release reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Release-Reference)
- [APA hard disk safety and code 402](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Safety)
- [Autolaunch and global settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Autolaunch)
- [Controls reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls-Reference)
- [GSM reference](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM-Reference)
- [HTTP reference](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP-Reference)
- [In-game reset reference](https://github.com/NathanNeurotic/RiptOPL/wiki/IGR-Reference)
- [Folders, parental lock and audio](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors)
- [Language maintenance](https://github.com/NathanNeurotic/RiptOPL/wiki/Language-Maintenance)
- [MX4SIO launch reference](https://github.com/NathanNeurotic/RiptOPL/wiki/MX4SIO-Reference)
- [Neutrino reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino-Reference)
- [PADEMU reference](https://github.com/NathanNeurotic/RiptOPL/wiki/PADEMU-Reference)
- [RetroAchievements reference](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements-Reference)
- [Theme engine: full authoring reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference)
- [PS1/VCD reference](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Reference)
- [HTTP server conformance tools](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP-Conformance)
- [APA recovery tool](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Recovery-Tool)

For documentation corrections and rebuilding this wiki, see [Wiki maintenance](https://github.com/NathanNeurotic/RiptOPL/wiki/Wiki-Maintenance).

[Japanese / Unicode Game Titles](Unicode-Game-Titles) — optional CJK font activation with English menus.
