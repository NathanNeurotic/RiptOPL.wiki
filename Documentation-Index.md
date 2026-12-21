# RiptOPL documentation

Current comparison: [RiptOPL fork-gap register](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAPS.md) (380 rows pinned to `rebuild/main@17957e31fa126fc1b6bb7c9c8468ca30d24499cf` with the 2026-12-12 re-audit, the 2026-12-13 FGOPL coverage pass and the 2026-12-18 Neutrino release refresh; 0 `UNKNOWN/UNVERIFIED`). The [2026-12-12 findings record](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAPS-FINDINGS-2026-12-12.md) tracks every change from the November snapshots, and the [2026-12-18 findings record](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAPS-FINDINGS-2026-12-18.md) the Neutrino v1.9.0-beta4 and v1.9.0-beta5 refresh. Source/branch/release evidence and console acceptance are recorded separately.

Start with [installation and first boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation)
and [your first game](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started).
The [website](https://nathanneurotic.github.io/RiptOPL/) provides searchable task guides.
Use the references below for implementation details, exact limits and contributor workflows.

- Dated history: [November 1 status](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAP-STATUS-2026-11-01.md), [October 29 ecosystem audit](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAP-ECOSYSTEM-AUDIT-2026-10-29.md) and [October 29 full refresh](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAP-FULL-REFRESH-2026-10-29.md).

## Installation and troubleshooting

| Task | Reference |
| --- | --- |
| Choose an edition, configuration or package | [Release reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Release-Reference) · [Build configurations](https://github.com/NathanNeurotic/RiptOPL/wiki/Build-Configurations) |
| Test a PR artifact or collect freeze diagnostics | [Test builds](https://github.com/NathanNeurotic/RiptOPL/wiki/Test-Builds) |
| Understand defaults and saved settings | [Fresh-start defaults](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Defaults) |
| Find which Settings page holds a setting, and its saved key | [Where every setting lives](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings-Map) |
| Diagnose setup or a failed launch | [Setup questions](https://github.com/NathanNeurotic/RiptOPL/wiki/Setup-Questions) · [Troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting) |
| Separate package, core, transport and launch-stage failures | [Launch diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics) |
| Recover a failed VMC creation | [VMC creation and recovery](https://github.com/NathanNeurotic/RiptOPL/wiki/VMC-Recovery) · [Automatic VMC](https://github.com/NathanNeurotic/RiptOPL/wiki/Automatic-VMC) |
| Copy, move or delete files, back up saves as PSU | [File Manager](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FILE_MANAGER.md) |
| Update RiptOPL from the menu | [Check for Updates](https://github.com/NathanNeurotic/RiptOPL/wiki/Check-For-Updates) |
| Diagnose an APA disk without formatting it | [APA safety](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Safety) · [Recovery tool](https://github.com/NathanNeurotic/RiptOPL/wiki/APA-Recovery-Tool) |

## Sources and game cores

| Topic | Reference |
| --- | --- |
| Game image formats | [ISO, ZSO, CHD, CSO and server decoding](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Formats-Reference) · [Compressed images](https://github.com/NathanNeurotic/RiptOPL/wiki/Compressed-Images) |
| USB, MX4SIO and iLink | [Device setup](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) · [MX4SIO launch notes](https://github.com/NathanNeurotic/RiptOPL/wiki/MX4SIO-Reference) |
| MMCE | [MMCE setup](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE) |
| Internal HDD | [APA/exFAT guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD) · [exFAT and APA-Jail](https://github.com/NathanNeurotic/RiptOPL/wiki/EXFAT-Reference) |
| SMB / NFS / UDPFS / UDPBD | [Network: SMB, NFS, UDPFS and UDPBD](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) · [SMB](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#smb) · [NFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#nfs) |
| HTTP | [HTTP profile and limits](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP-Reference) · [Host conformance tools](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP-Conformance) |
| Console i.LINK ID | [Optional per-game native-core identity](https://github.com/NathanNeurotic/RiptOPL/wiki/Console-iLINK-ID) |
| Neutrino | [Installation, core selection, arguments, cheats and VMC](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino-Reference) |
| PS1 | [POPSTARTER and Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Reference), including POPS UDPFS and device/core restrictions |
| [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) | [RA setup and runtime limits](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements-Reference); requires its separate kit |
| Experimental hardware | [PC CARD CF](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CF-Reference) · [PSX DESR DVR](https://github.com/NathanNeurotic/RiptOPL/wiki/DESR-DVR-Reference) |

## Settings and customization

- [Controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls-Reference), [in-game reset](https://github.com/NathanNeurotic/RiptOPL/wiki/IGR-Reference), [GSM video](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM-Reference) and [PADEMU](https://github.com/NathanNeurotic/RiptOPL/wiki/PADEMU-Reference).
- [Interface, folders and audio](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors), [theme authoring](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference), [languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Language-Maintenance), [Unicode game titles](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Titles-Reference) and [CFG titles](https://github.com/NathanNeurotic/RiptOPL/wiki/CFG-Titles).
- [Per-game background music](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors#per-game-background-music): ART filename, PS2/PS1 identity keys, lookup and fallback behavior.
- [Game library](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library-Reference): [listing limits by source](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library-Reference#game-listing-limits-by-source), All Games, Recent, Sort Games, Random Game, Hide Game, Delete and PNG artwork.
- [Favorites storage](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites-Storage), [per-game parental locks](https://github.com/NathanNeurotic/RiptOPL/wiki/Parental-Lock) and [autolaunch/global settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Autolaunch).
- [SIO2MAN compatibility](https://github.com/NathanNeurotic/RiptOPL/wiki/SIO2MAN-Compatibility) for contributors investigating VMC/pad hooks.
- [Notes for ps2sdk](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/PS2SDK-NOTES.md): the ps2sdk defects behind every IOP module RiptOPL builds or patches, with patches for ps2sdk.

## Credits

See the [project CREDITS](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/CREDITS) and [Credits & Sources](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits) for upstream contributors and community testers, including [Rmarinho01](https://github.com/Rmarinho01) for startup and USB exFAT/BGM regression reports ([#592](https://github.com/NathanNeurotic/RiptOPL/issues/592), [#591](https://github.com/NathanNeurotic/RiptOPL/issues/591)).

## Migration and history

[ps2build migration](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/PS2BUILD-MIGRATION.md), the [C++ conversion plan](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/CPP-CONVERSION-PLAN.md) and the
[parity ledger](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/UPSTREAM-PARITY-2026-10-12.md) record how RiptOPL tracks Open-PS2-Loader.
[RiptOPL fork-gap register](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAPS.md) is the current comparison against `rebuild/main@17957e31fa126fc1b6bb7c9c8468ca30d24499cf` (see the [2026-12-12 findings](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAPS-FINDINGS-2026-12-12.md) and [2026-12-18 findings](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAPS-FINDINGS-2026-12-18.md) for the delta records); earlier snapshots ([November 1 status](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAP-STATUS-2026-11-01.md) and the
[October 28 status](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/FORK-GAP-STATUS-2026-10-28.md)) remain as dated history.
[Learning across PS2 loader projects](https://github.com/NathanNeurotic/RiptOPL/wiki/Fork-Collaboration) says what evidence a candidate from
another fork needs before it is ported, and [Maintaining documentation](https://github.com/NathanNeurotic/RiptOPL/wiki/Maintaining-Docs) says
where each page of the website, wiki and these references is edited and how the wiki is rebuilt.

Integration plans, dated audits and community-report handoffs are engineering history. Their old
DONE/pending states, branches and package names describe that baseline; they are not current
installation instructions. Historical records: [gap ledger](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/DOCUMENTATION-GAPS.md),
[community reports](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/COMMUNITY_REPORTS_HANDOFF_2026-10-02.md), [contributor roadmap](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/TECH_CONTRIBUTOR_ROADMAP_2026-10-03.md),
[Ember plan](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/EMBER-INTEGRATION-PLAN.md), [HTTP plan](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/HTTP-INTEGRATION-PLAN.md),
[RA plan](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/RETROACHIEVEMENTS-INTEGRATION-PLAN.md), [VMC audit](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/VMC-AUDIT-2026-10-08.md) and [legacy changelog](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/OLD_DETAILED_CHANGELOG).

---

Source: [docs/README.md @ 172e9f09ba02](https://github.com/NathanNeurotic/RiptOPL/blob/172e9f09ba02d64e6073dd021e37fb17a0714b3e/docs/README.md).
