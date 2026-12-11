# Credits \& Sources

RiptOPL is a downstream fork of **Open PS2 Loader** — a labor of love, not a replacement for upstream.
Every feature in this fork began as someone else's code and someone else's ideas.
This page names the people and projects it stands on.

**Downstream, not canonical**

The canonical, actively-maintained project lives at
[**ps2homebrew/Open-PS2-Loader**](https://github.com/ps2homebrew/Open-PS2-Loader).
If you want the reference build, go there. This fork exists only because that upstream work
is open for everyone to study, learn from, and build on. Please support the canonical project.

<a name="foundation"></a>

## The Foundation: ps2homebrew \& PS2SDK

None of this would exist without the [**ps2homebrew**](https://github.com/ps2homebrew) team
and their many years of open-source work on Open PS2 Loader and the
[PS2SDK](https://github.com/ps2dev/ps2sdk).
The toolchain, the IOP module ecosystem, the network stack, the HDD drivers, the memory-card protocol,
the pad-emulation IRX chain — all of it was built, maintained, and kept free and open so that
people could study and extend it. Every feature in RiptOPL is built on that foundation.

Where RiptOPL replaces or patches a PS2SDK module, [Notes for ps2sdk](https://github.com/NathanNeurotic/RiptOPL/wiki/PS2SDK-Notes) records
why: each defect found, the evidence for it, and whether ps2sdk master still has it.

Original Open PS2 Loader authors: **[Ifcaro](https://github.com/ifcaro)** and **[jimmikaelkael](https://github.com/jimmikaelkael)** (copyright 2009).
Core OPL development has been carried on by Ifcaro, volca, jimmikaelkael, polo35, izdubar,
hominem.te.esse, [SP193](https://github.com/sp193), and many contributors listed in the
[CREDITS](https://github.com/ps2homebrew/Open-PS2-Loader/blob/master/CREDITS) file.

<a name="opl-family"></a>

## The OPL Family RiptOPL Draws From

RiptOPL is a direct agglomeration of the wider OPL family. The following projects each
contributed code, ideas, or directly-ported features:

| Project | Author(s) | What came from it | Source |
| --- | --- | --- | --- |
| **[rickgaiser](https://github.com/rickgaiser)'s OPL** | [rickgaiser](https://github.com/rickgaiser) | Various enhancements and modernisations used as a base | [GitHub](https://github.com/rickgaiser/Open-PS2-Loader) |
| **Neutrino** | [rickgaiser](https://github.com/rickgaiser) | **Launched, not derived from** — see [Special Thanks](#special-thanks). The external EE/IOP game-loader core RiptOPL hands games to per game, and the core behind the UDPBD block-device transport and the UDPFS network transports (a loose-ISO filesystem device plus a UDPFSBD block device), with its own IRX chain. Bundled in the release package. | [GitHub](https://github.com/ps2max32/neutrino) |
| **sOPL** (Stable OPL) | [mystyq](https://github.com/mystyq) | Stability fixes and polish fed into the shared lineage | [GitHub](https://github.com/mystyq/Stable-Open-PS2-Loader) |
| **uOPL** / **wOPL** | [KrahJohlito](https://github.com/KrahJohlito) | The single biggest influence on this fork: [KrahJohlito](https://github.com/KrahJohlito)'s uOPL (Unofficial Open PS2 Loader) and its continuation [wOPL](https://github.com/KrahJohlito/wOPL), where the modern OPL experience was invented. The [Neutrino](https://github.com/ps2max32/neutrino) external-core launcher and per-game Neutrino args; the Coverflow cover-art carousel; the Favorites tab and `favourites.bin` format; the PS2RD cheat-image loader | Historical project; public repository unavailable at the October 2026 audit |
| **uOPL fork** | [Wolf3s](https://github.com/Wolf3s) | An independent uOPL fork that kept unique features and unmerged upstream work alive; contributions across the wOPL effort and the wider OPL scene | [GitHub](https://github.com/Wolf3s) |
| **OPL Daily Builds (OPL DB)** | [Jay-Jay-OPL](https://github.com/Jay-Jay-OPL) / community | Build-pipeline patterns and 10th-Anniversary extras | [GitHub](https://github.com/Jay-Jay-OPL/OPL-Daily-Builds) |
| **POPSLoader** | [NathanNeurotic](https://github.com/NathanNeurotic) \& contributors | PS1/POPSTARTER launch chain; VCD listing; cover-art and GameID metadata integration | [GitHub](https://github.com/NathanNeurotic/POPSLoader) |
| **OPL RetroGEM ID** | [CosmicScale](https://github.com/CosmicScale) | Visual GameID barcode display | [GitHub](https://github.com/CosmicScale/Open-PS2-Loader-Retro-GEM) |
| **nhddl** | [pcm720](https://github.com/pcm720) | Reference implementation for Neutrino HDD launching and argument conventions | [GitHub](https://github.com/pcm720/nhddl) |
| **Modulo-R1** | [AdityaKumar7209](https://github.com/AdityaKumar7209) | Inspiration for folder browsing in the game list (the idea, not the code) | [GitHub](https://github.com/AdityaKumar7209/Modulo-R1-Beta-Preview---PS2) |
| **PS2-Launcher** | [Irfanlesnar](https://github.com/Irfanlesnar) | UI and feature ideas across the wider OPL fork ecosystem | [GitHub](https://github.com/Irfanlesnar/PS2-Launcher) |
| **Open PS2 Loader (canonical)** | ps2homebrew team | The project this fork is based on; every OPL feature RiptOPL inherits | [GitHub](https://github.com/ps2homebrew/Open-PS2-Loader) |

<a name="special-thanks"></a>

## Special Thanks

Beyond the repositories above, these individuals deserve particular recognition for contributions
that directly shaped this fork.

**[KrahJohlito](https://github.com/KrahJohlito) — uOPL / [wOPL](https://github.com/KrahJohlito/wOPL)**

The legend, and the single biggest influence on this fork. Creator of **uOPL (Unofficial Open PS2
Loader)** and its continuation **wOPL**, where the modern OPL experience was invented. The Neutrino
external-core launcher, the Coverflow interface, and the Favorites tab — the features that define
RiptOPL — were designed and pioneered by him, and everything this fork does with them is a
reimplementation of his work. We learned more reading his code than anywhere else. RiptOPL is,
above all, a tribute to it.

**[Wolf3s](https://github.com/Wolf3s) — the wider OPL scene**

For contributions across the wOPL effort and the wider OPL scene, and for past work on an independent
**uOPL** fork that kept unique features and unmerged work alive.

**[bbsan2k](https://github.com/bbsan2k) — MMCE Protocol**

Author of the **MMCE (Memory Card Mass Storage)** protocol that makes SD-card game loading
through the PS2's memory-card slot possible. OPL's entire MMCE device path — and everything
this fork builds on top of it — traces directly back to that work.

**[rickgaiser](https://github.com/rickgaiser) — [Neutrino](https://github.com/ps2max32/neutrino) (second PS2 core)**

Author of **[Neutrino](https://github.com/ps2max32/neutrino)**, a
*"Small, Fast and Modular PS2 Device Emulator"* — and RiptOPL's **second PS2 loader core**
alongside OPL's own.
Every release package bundles the official latest build, re-fetched from upstream at publish time, as
a ready-to-use `neutrino/` folder.

It is bundled under the **AFL-3.0** licence. One honest note on "unmodified": we add one
file, `config/bsd-udpfsbd.toml` — [Neutrino](https://github.com/ps2max32/neutrino) ships `udpfs_bd.irx` without a
matching `-bsd` token, and RiptOPL launches UDPFS as `-bsd=udpfsbd`. We also replace
the i.LINK pair, `modules/IEEE1394_bd_mini.irx` and `modules/iLinkman.irx`, with RiptOPL's
builds of the same ps2sdk modules, which keep the drive's login across an IOP reset (**NOT tested** on
hardware yet). Nothing else of [rickgaiser](https://github.com/rickgaiser)'s is altered or removed.

[Neutrino](https://github.com/ps2max32/neutrino) is deliberately **UI-agnostic** — it has no interface of its own, and that design
choice is precisely what makes front-ends like this one possible. RiptOPL is one of several:
**[LUNA](https://github.com/dnunezx/LUNA)** by [darkladark](https://github.com/dnunezx), **[NHDDL](https://github.com/pcm720/nhddl)**,
**XEB\+ Plugin**, **RETROLauncher**, **OSD-XMB** and **PSBBN/BBNL** drive the
same core, and are worth a look if you want a different shape of launcher over it. Please report
*launching* problems to
[us](https://github.com/NathanNeurotic/RiptOPL/issues) — building the arguments
and handing off are ours — and genuine Neutrino bugs upstream.

**[Gageformer](https://github.com/Gageformer) — [Ember](https://github.com/Gageformer/Ember) (second PS1 core)**

Author of **[Ember](https://github.com/Gageformer/Ember/releases)**, an independent PlayStation 1 emulator written from
scratch for the PlayStation 2 — original recompiler, memory model, geometry pipeline and graphics
translation. It ships inside the release
package as an `EMBER/` folder and serves as RiptOPL's **second PS1 core** alongside
POPSTARTER.

It is bundled unmodified under the **Ember Public Beta Testing
Licence** — included in the package as `EMBER/LICENSE-BETA.txt`, which governs the
build it accompanies. Please report Ember problems to
[us](https://github.com/NathanNeurotic/RiptOPL/issues) first, not to him: the
launching is ours.

Ember's own licence credits **[DuckStation](https://github.com/stenzek/duckstation)**
as a correctness reference for a small number of routines. Ember is not a fork or port of it.

**[hacan359 (yoba)](https://github.com/hacan359) — [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/))**

Author of **[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) support for real PlayStation 2 hardware**, and of the PC client
it talks to, **[xeRAbora](https://github.com/hacan359/xerabora)** (MIT). The console works out *which* game an image is and streams the
handful of memory addresses that game's achievements watch, while everything above the wire —
rcheevos, the [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) servers, your login — happens on the PC. That split is why the
console side stays small enough to live inside a loader.

RiptOPL implements the **published wire protocol** and ships
as its own `RIPTOPL-RetroAchievements-<version>.zip` build with a shortcut to xeRAbora inside. Please report
*RiptOPL* problems to [us](https://github.com/NathanNeurotic/RiptOPL/issues)
first, not to him — the loader side is ours.

**[oMrRexD](https://github.com/oMrRexD) — [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) stabilization**

Contributor of the **real-hardware investigation and stabilization pass** that made RiptOPL's
[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) build reliably boot and communicate on the tested USB/MMCE paths. His PRs
**#702–#705** traced and fixed the ee\_core stack squeeze, restored the MMCE DEV9 dependency,
made cold telemetry launches bring networking up safely with an unusable-IP fallback, and moved
the RA controls back to the Network page where they are actually read and saved.

The work was deliberately kept narrow and isolated from normal builds, and the fixes were backed
by testing on a real PlayStation 2\. That contribution is part of the reason the RA port moved from
"builds" to something that could actually be exercised on hardware.

<a name="darkladark"></a>

**[darkladark](https://github.com/dnunezx) — [LUNA](https://github.com/dnunezx/LUNA)**

Creator of **[LUNA](https://github.com/dnunezx/LUNA)** (*Lightweight Unified Neutrino
Access*), his own visual loader built on NHDDL and Neutrino, with a PS2-inspired glass interface
and four switchable library views.

He also contributes to RiptOPL directly: his
[#733](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/733) contributed LUNA's Collection display.
[#977](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/977) supersedes that PR by adapting
the display as the native [PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow#psbbn-flow) theme, retaining his
perspective geometry and animation while preserving the normal R3 Favorite action. Thank you for sharing your work with us.

<a name="danielnuld"></a>

**[Daniel (danielnuld)](https://github.com/danielnuld) — [NULD](https://github.com/danielnuld/nuld)**

Creator of **[NULD](https://github.com/danielnuld/nuld)**. The hold-L3 layout switch is modelled on NULD's view switch; the two projects share work in both directions.

**[Okeanos](https://github.com/Okeanos86) — POPS UDPFS / [BDM-UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases)**

**[BDM-UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases)** by **[Okeanos](https://github.com/Okeanos86)** — the UDPFS Assault (TEST 2026-10-28) [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) BDMA driver, which serves VCDs, BIN/CUE games, POPS files and VMC saves from a UDPFS server, based on [israpps](https://github.com/israpps)' BDM Assault. Credits also belong to [krHACKen](https://www.psx-place.com/members/krhacken.98/) (POPSTARTER), ps2max32 / [rickgaiser](https://github.com/rickgaiser) (UDPFS/UDPRDMA), [pcm720](https://github.com/pcm720) ([udpfsd](https://github.com/pcm720/udpfsd)), [Gageformer](https://github.com/Gageformer), and the PS2SDK contributors. See [POPS UDPFS setup](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#pops-udpfs) and the bundled upstream notices.

**[saildot4k](https://github.com/saildot4k) — BDMA-ATA / exFAT HDD**

Contributor of **BDMA-ATA** (exFAT internal-HDD block-device support via BDMAssault),
plus the fixes, feedback, and ongoing oversight that shaped this fork's block-device work.
Getting exFAT HDD right — for both PS2 and PS1 titles — would not have happened without that
collaboration.

**Aerosol — UDPFS and VMC testing**

Tested UDPFS across Linux, Windows and direct connections, identified the explicit-bind
workaround, and confirmed that CRLF config output could leave a carriage return in a VMC
filename. Converting the config to LF restored VMC loading.

**[Windows10User2](https://github.com/Windows10User2) — Real-hardware testing \& feedback**

For extensive real-PS2 testing, detailed regression reports and follow-up verification of network loaders, language updates, settings and device discovery ([Launchstation #467](https://github.com/NathanNeurotic/Launchstation/issues/467)).

**[Rmarinho01](https://github.com/Rmarinho01) — Real-hardware testing \& feedback**

For detailed startup and USB exFAT/BGM regression reports ([#592](https://github.com/NathanNeurotic/RiptOPL/issues/592), [#591](https://github.com/NathanNeurotic/RiptOPL/issues/591)) and launch-handoff testing feedback.

**Testers — Testing \& Feedback**

For dedicated **testing, bug reports, and real-hardware feedback** that has repeatedly
caught issues and shaped fixes across this fork. Hands-on QA on real PS2 hardware is what turns
a build that compiles into a build that actually works. Credited in the OPL CREDITS file:
**eliminator1403**, **[lucaslmgv](https://github.com/lucaslmgv)**, **[AndrewBento](https://github.com/AndrewBento)**, **[AcidReach](https://github.com/AcidReach)**, **bodvenomz**,
**[nuno6573](https://github.com/nuno6573)**, **[Blade1984](https://github.com/Blade1984)**, **[zackcage6](https://github.com/zackcage6)**, **Vapor**, **V3ditata**, and **Aislinn🏳️‍⚧️**.

**[AdityaKumar7209](https://github.com/AdityaKumar7209) — [Modulo-R1](https://github.com/AdityaKumar7209/Modulo-R1-Beta-Preview---PS2) (folder browsing idea)**

Whose [**Modulo-R1**](https://github.com/AdityaKumar7209/Modulo-R1-Beta-Preview---PS2)
project inspired this fork's **folder browsing** in the game list.

**[Irfanlesnar](https://github.com/Irfanlesnar) — [PS2-Launcher](https://github.com/Irfanlesnar/PS2-Launcher)**

Creator of [**PS2-Launcher**](https://github.com/Irfanlesnar/PS2-Launcher),
whose UI and feature ideas contributed to the wider OPL fork ecosystem and inspired parts of
RiptOPL's presentation.

**[pcm720](https://github.com/pcm720) — [udpfsd](https://github.com/pcm720/udpfsd) / [nhddl](https://github.com/pcm720/nhddl)**

For [**udpfsd**](https://github.com/pcm720/udpfsd) and
[**nhddl**](https://github.com/pcm720/nhddl), key foundations for modern PS2
network streaming and Neutrino HDD-launch conventions.

**[Ronnie Sahlberg](https://github.com/sahlberg) — [usmb2](https://github.com/sahlberg/usmb2) / [libsmb2](https://github.com/sahlberg/libsmb2) / [unfs4](https://github.com/sahlberg/unfs4)**

For [**usmb2**](https://github.com/sahlberg/usmb2), the tiny SMB2 client under RiptOPL's SMB2 browse
driver (see [SMB](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#smb)), for [**libsmb2**](https://github.com/sahlberg/libsmb2), which that
driver was built on before, for [**unfs4**](https://github.com/sahlberg/unfs4), the NFS version 4.0 client under
RiptOPL's NFS browse driver, and for the SMB and NFS backends he added to [Neutrino](https://github.com/ps2max32/neutrino)
([ps2max32/neutrino PR #236](https://github.com/ps2max32/neutrino/pull/236) and
[PR #240](https://github.com/ps2max32/neutrino/pull/240)), which let RiptOPL launch
SMB and NFS games on the Neutrino core. usmb2 is used under the **MIT** licence (see [License](#license)),
and unfs4 under the **BSD 2-Clause** licence, reproduced in
[`CREDITS`](https://github.com/NathanNeurotic/RiptOPL/blob/a1727aa197cc9c9d741230ac970c5a56c16d49c3/CREDITS).

**[classiphil](https://github.com/classiphil) — MMCE Game ID with Neutrino on the card**

Traced why the MMCE Game ID was skipped when Neutrino sits on the card's own `mmceN:` storage,
then wrote the fix and tested it on a real PS2 with an SD2PSX
([issue #570](https://github.com/NathanNeurotic/RiptOPL/issues/570),
[PR #571](https://github.com/NathanNeurotic/RiptOPL/pull/571),
[PR #572](https://github.com/NathanNeurotic/RiptOPL/pull/572)).

**Pull request contributors**

For code sent straight to this repository:
**[techwritescode](https://github.com/techwritescode)** (two steps of the ps2build port and clang builds,
[#9](https://github.com/NathanNeurotic/RiptOPL/pull/9), [#10](https://github.com/NathanNeurotic/RiptOPL/pull/10),
[#18](https://github.com/NathanNeurotic/RiptOPL/pull/18)),
**[belomaxorka](https://github.com/belomaxorka)** of [YAOPL](https://github.com/yaopl/yaopl) (RiptOPLite updater asset names,
[#563](https://github.com/NathanNeurotic/RiptOPL/pull/563)),
**[sahlberg](https://github.com/sahlberg)** (per-game background music,
[#564](https://github.com/NathanNeurotic/RiptOPL/pull/564), open), and
**[seaweedflow](https://github.com/seaweedflow)** (a cached PS1 list for the internal HDD,
[#461](https://github.com/NathanNeurotic/RiptOPL/pull/461), closed).

**[Berion](https://www.psx-place.com/members/berion.1431) — Artwork \& Theme Design**

Responsible for the UI design and artwork that has defined how OPL looks for years. The
visual language this fork builds on — icon style, layout sensibility, theme conventions —
owes a great deal to that craft. [Berion](https://www.psx-place.com/members/berion.1431) is credited as UI designer in the original OPL
CREDITS file.

**[Ifcaro](https://github.com/ifcaro) \& [jimmikaelkael](https://github.com/jimmikaelkael) — OPL Origins**

The **original Open PS2 Loader authors** (copyright 2009). Without their decision to write
OPL in the open — and license it under the Academic Free License — none of the downstream
work described on this page would have been possible. Everything starts here.

<a name="companion-tools"></a>

## Companion Tools

Most of these the release package links to rather than vendoring, so you always get the maintained
version; the two **cores** at the end are the exception and ship inside the package. All but
PS2-Servers are **third-party projects**, independently maintained and not part of RiptOPL —
**please report issues with those to their own repository, not here.**

- **[PS2-Servers](https://github.com/NathanNeurotic/PS2-Servers)** by **[Ripto](https://github.com/NathanNeurotic)** —
  all-in-one PC server launcher for **SMB, NFS, UDPFS, UDPBD and HTTP**. This one is ours, from the same
  author as RiptOPL, so its issues belong on its own tracker but are the same hands. Shipped as
  `PS2-Servers.url`.
- **[udpfs-server](https://github.com/YouKnow-sys/udpfs-server)** by **[YouKnow-sys](https://github.com/YouKnow-sys)** —
  the same idea *from a phone*: an **Android** app that shares folders and disk images to
  the PS2 over **UDPFS**. It is found by broadcast, so there is no server address to type in on
  the console, and it works over a router or a direct cable. Built on
  **[udpfsd](https://github.com/pcm720/udpfsd)** by
  **[pcm720](https://github.com/pcm720)**; MIT licensed. Reach for it when the games
  live on a phone or tablet and there is no PC on the network. Shipped as
  `udpfs-server.url`.
- **[OrbitPS2 Manager](https://github.com/Luden02/OrbitPS2-Manager)** by **[Luden](https://github.com/Luden02)** —
  cross-platform library manager: import games from disc images, fetch cover art and screenshots,
  compress ISOs to ZSO, edit per-game settings and manage virtual memory cards. It writes the
  `ART` folder and per-game configs in exactly the layout RiptOPL expects, which
  resolves most "looks wrong on my setup" reports. Shipped as
  `OrbitPS2-Manager.url`.
- **[OPL PS1 AIO
  Converter GUI](https://github.com/shaanhomebrew-cloud/OPL-PS1-AIO-Converter-GUI)** by **[shaan](https://github.com/shaanhomebrew-cloud)** — Windows all-in-one PS1 preparation tool: converts BIN/CUE backups to
  `*.VCD` and installs them to USB, MX4SIO, MMCE, iLink, exFAT HDD, SMB and the APA
  internal HDD. Shipped as `OPL-PS1-AIO-Converter-GUI.url`.
- **[PS2RD CHT Manager](https://github.com/TheRealNextria/PS2RD-CHT-Manager)** by **[TheRealNextria](https://github.com/TheRealNextria)** —
  manages the PS2RD `.cht` cheat files RiptOPL reads from a device's `CHT`
  folder. Shipped as `PS2RD-CHT-Manager.url`.
- **[Neutrino](https://github.com/ps2max32/neutrino)** by **[rickgaiser](https://github.com/rickgaiser)** — not a shortcut but a
  *bundle*: ships *inside* the package as a ready-to-use `neutrino/`
  folder. Ordinary memory-card placement is supported; for MMCE \+ GameID card switching, keep the
  complete folder on `mmceN:` (or under the MMCE Prefix Path) rather than the switched
  `mcN:` view. AFL-3.0. RiptOPL's second PS2 loader core. See above.
- **[Ember](https://github.com/Gageformer/Ember/releases)** by **[Gageformer](https://github.com/Gageformer)** — likewise bundled rather than
  linked: an `EMBER/` folder inside the package, unmodified, under its own licence.
  RiptOPL's second PS1 core. See above.

<a name="other-credits"></a>

## Other Credits (from the OPL CREDITS file)

The full OPL CREDITS file records many more contributors. Selected entries relevant to
RiptOPL's codebase:

- **[misfire](https://github.com/mlafeldt)** — NETLOG module and other contributions
- **Eugene Plotnikov** — SMSUTILS, SMSMAP \& SMSTCPIP modules
- **Marcus R. Brown** — DEV9, ATAD modules and derived code used in cdvdman
- **[icyson55](https://github.com/IcySon55)** — OPL-CL project / network update support
- **[fjtrujy](https://github.com/fjtrujy)** — CI/CD implementation using Docker and GitHub Actions
- **Eric Young** — DES algorithm used in the SMB code
- **ps2dev team** — USB, Network, and PS2HDD modules via PS2SDK
- Quality assurance over OPL's history: [RandQalan](https://github.com/RandQalan), yoshi314, EP, LocalH, lee4, [El\_Patas](https://github.com/ElPatas1),
  [ShaolinAssassin](https://github.com/ShaolinAssassin), algol, gledson999, [jolek](https://github.com/J013k), zero35, and many others

For the complete list, see the
[CREDITS](https://github.com/ps2homebrew/Open-PS2-Loader/blob/master/CREDITS)
file in the canonical OPL repository.

<a name="ps1-note"></a>

## A Note on PS1 Emulation

RiptOPL plays PS1 titles through **two independent cores**, and they work in completely
different ways.

**POPSTARTER uses POPS, Sony's own emulator**

The `*.VCD` path in RiptOPL (and in all OPL forks) runs through **POPS** — Sony's own
PS1 emulator built into PS2 firmware — combined with the open-source **POPSTARTER**
launcher. POPS itself is not distributed here, and its use depends on your console's firmware.
For the deep reference on PS1 / POPSTARTER internals — the 32-byte config table, IGR, cheats,
multi-disc, and storage — see the sister site:
[**POPStarter docs**](https://nathanneurotic.github.io/POPSLoader/).

**Ember is a real emulator, not a Sony component**

The `*.cue` path runs through **[Ember](https://github.com/Gageformer/Ember)**, [Gageformer](https://github.com/Gageformer)'s independent PS1 emulator for the
PS2. It does not use POPS and does not depend on your console's firmware — but it does need
**your own PS1 BIOS**, which you supply as `EMBER/bios.bin`. No BIOS and no game data
are distributed with Ember or with RiptOPL. See [Ember — the second PS1
core](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#ember).

<a name="dvr-tool"></a>

## PSX DVR / DTL TOOL: developers and technical references

The experimental [PSX DESR DVR ISO support](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR) builds upon [**pcm720**](https://github.com/pcm720/neutrino/tree/bsd-dvr)'s external DVR-enabled Neutrino backend; DVRP modules from [**ps2dev / PS2SDK contributors**](https://github.com/ps2dev/ps2sdk); and DVR initialization precedent in [**wLaunchELF\_R3Z**](https://github.com/saildot4k/wLaunchELF_R3Z) and the LaunchELF family. [PR #947](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/947) tracks RiptOPL's own integration.

Credit also belongs to the PS2 community members who support Sony's **DTL-T10000 development TOOL** systems, including maintainers of [wOPL](https://github.com/ps2homebrew/wOPL) and upstream OPL's `DTL_T10000` build variants. These are **different** consoles from Sony's PSX DESR DVR; support for one does not prove compatibility with the other. Early PC CARD CompactFlash work independently credits [**mihhru / PS2CF**](https://github.com/mihhru/PS2CF) on the [CompactFlash page](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash).

<a name="license"></a>

## License

Open PS2 Loader, and this fork, are licensed under the
**Academic Free License version 3.0**. Review the
[LICENSE](https://github.com/NathanNeurotic/RiptOPL/blob/a1727aa197cc9c9d741230ac970c5a56c16d49c3/LICENSE)
file in the repository for the full terms.

The SMB2 browse driver (`smb2man.irx`, which every loader embeds) is built on [usmb2](https://github.com/sahlberg/usmb2) by [Ronnie Sahlberg](https://github.com/sahlberg), used under the
**MIT** licence. Every install kit and bundle zip carries that licence as `LICENSE-USMB2.txt`, configuration and
bug-report builds carry it under `licenses/usmb2/`, and each release publishes the same file beside the standalone
loader. The vendored copy, its upstream commit and RiptOPL's small local changes are in
[`modules/network/smb2man/usmb2/VENDORED.txt`](https://github.com/NathanNeurotic/RiptOPL/blob/a1727aa197cc9c9d741230ac970c5a56c16d49c3/modules/network/smb2man/usmb2/VENDORED.txt). Its MD4 and MD5 code is derived from the RSA Data Security, Inc. MD4 and MD5 Message-Digest Algorithms.
The in-game SMB2 reader is RiptOPL's own code under the Academic Free License 3.0. Builds from before the switch to
usmb2 embedded [libsmb2](https://github.com/sahlberg/libsmb2) instead, under the GNU LGPL-2.1, and carried
its licence as `LICENSE-LIBSMB2.txt`.

**Why a fork at all, rather than contributing upstream?**

RiptOPL was built primarily as a personal "definitive build" — features ported from uOPL/wOPL assembled in one place for testers
without strong opinions about which fork to run. The intent was never to compete with or
fragment the upstream project. Contributing features back upstream is always welcome; the
fork format was simply the fastest path to a working, testable build with all the desired
pieces together. The canonical project at
[ps2homebrew/Open-PS2-Loader](https://github.com/ps2homebrew/Open-PS2-Loader)
is where the community's energy should go for long-term development.

---

Source: [credits.html @ 83d18f7e1e76](https://github.com/NathanNeurotic/RiptOPL/blob/83d18f7e1e7686692db6a49be83962a6cba91d42/credits.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/credits.html).
