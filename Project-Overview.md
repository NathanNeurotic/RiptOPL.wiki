![RiptOPL](https://nathanneurotic.github.io/RiptOPL/assets/riptopl.png)

# RiptOPL Documentation

A C\+\+/ps2build fork of Open PS2 Loader for PS2 games, PS1 games and homebrew, with flexible library views, multiple storage sources and per-game core selection.

**RiptOPL is developed in partnership and collaboration with the [RIPPS2 Project](https://gitlab.com/akilluminati247/RIPPS2) by [Akilluminati47](https://gitlab.com/akilluminati247).** The C\+\+/ps2build work is built in collaboration with [techwritescode](https://github.com/techwritescode).

LIST / COVERFLOW / PSBBN / GRID
NEUTRINO CORE
FAVORITES
PS1 POPSTARTER \+ EMBER

SMB / NFS / UDPFS / UDPBD / HTTP
APA \& EXFAT

[Launch your first game](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)
[Browse the full reference](#sections)

<a name="interface-preview"></a>

<a name="interface-preview-title"></a>

## Your collection, your view

Korium and IncebtIon, together. The same sample collection, artwork and release source, shown in both editions. Open any capture at full size.

[![Five-cover carousel — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-five.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-five.png)

Five-cover carousel — Korium

[![Five-cover carousel — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/coverflow-five.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/coverflow-five.png)

Five-cover carousel — IncebtIon

**Compare the list, PSBBN Flow and game information**

[![Classic list — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/list.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/list.png)

Classic list — Korium

[![Classic list — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/list.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/list.png)

Classic list — IncebtIon

[![PSBBN Flow — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/psbbn-flow.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/psbbn-flow.png)

PSBBN Flow — Korium

[![PSBBN Flow — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/psbbn-flow.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/psbbn-flow.png)

PSBBN Flow — IncebtIon

[![Game information — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/info-okami.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/info-okami.png)

Game information — Korium

[![Game information — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/info-okami.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/info-okami.png)

Game information — IncebtIon



**Watch the library views in motion**

[Download Korium tour](https://nathanneurotic.github.io/RiptOPL/assets/ui/library-tour.mp4).

Korium — 24 seconds, silent. [GIF](https://nathanneurotic.github.io/RiptOPL/assets/ui/library-tour.gif).

[Download IncebtIon tour](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/library-tour.mp4).

IncebtIon — 24 seconds, silent. [GIF](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/library-tour.gif).

v1.2.0-Beta-4052 in [RIPPCSX2](https://gitlab.com/akilluminati247/RIPPCSX2). Twelve non-bootable documentation sample titles. [All paired captures, artwork credits and recording notes](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

<a name="first-boot"></a>

**Start with one game source**

Install a kit from [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases), prepare your game folders, then enable the device under **Settings → Game Sources**. Sources start off until enabled. For a network library, also choose the protocol and configure the server under **Network**. Choose **Save Changes** before launching. The [Getting Started guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started) covers the full path.

A fresh configuration uses the built-in `<OPL>` theme in List view, 4:3 and Auto menu video. Cover art, notifications and the PS2 logo are on; audio and menu vibration are off. Saved settings override these [fresh-start defaults](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Guide).

<a name="configuration"></a>

**Settings and migration**

RiptOPL reads and writes `settings_riptopl.cfg`. Older RiptOPL `conf_riptopl.cfg` files are still read and migrate on save. Stock OPL's `conf_opl.cfg` is not imported as the master configuration. Set up this edition through its Settings hub; the [Settings Reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings) maps the options and saved keys.

The settings home follows boot-directory discovery or **Custom Settings Path**; it is not always `mc0:/OPL/`. Network settings in `conf_network.cfg`, app lists, per-game configuration and support files can still be shared. Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's `OFAV` format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if you use them too.

<a name="editions"></a>

**Choose your download**

[Korium](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-korium) and [IncebtIon](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-incebtion) are the standard full kits with different built-in themes. The [RetroAchievements channel](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra) offers either theme with the achievement runtime; follow the [RA setup guide and limits](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements). Installing the other RA theme replaces the same `APP_RIPTOPL-RA` app.

[RiptOPLite](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-lite) offers smaller, single-device loaders. [RiptOPLLVM](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-llvm) is the separate LLVM/Clang pre-release channel for Korium, Korium RA and Lite builds. Start with the standard GCC kits unless you specifically want to test LLVM. See [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases) for packages and installation details.

<a name="ripps2"></a>

**Development partner: [RIPPS2](https://gitlab.com/akilluminati247/RIPPS2)**

[**RIPPS2**](https://gitlab.com/akilluminati247/RIPPS2) by [akilluminati47](https://gitlab.com/akilluminati247) is a PS2 front end and loader with its own interface, game libraries, Memory Files browser and save tools. It builds on the RiptOPL legacy C tree and shares development work with RiptOPL. Visit its [releases](https://gitlab.com/akilluminati247/RIPPS2/-/releases) for current PS2 builds.

<a name="additions"></a>

## Explore RiptOPL

- **Coverflow view (optional)** — a centered cover-art carousel with reflection, animated scrolling, three- or five-cover views, and aspect-correct covers in 4:3 and widescreen. Tunable live under **Coverflow Settings**.
- **[Optional PSBBN Flow view](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow#psbbn-flow)** — [darkladark](https://github.com/dnunezx)'s Collection-style perspective fan, with a large focal cover on the right and a diminishing tail on the left. Pick it under Theme View or hold L3; sources, artwork and launch actions are shared, and R3 remains Favorite.
- **[In-Game Menu (beta)](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset#in-game-menu)** — from [akilluminati47](https://gitlab.com/akilluminati247)'s [RIPPS2](https://gitlab.com/akilluminati247/RIPPS2): the reset combination pauses an OPL-core game under a panel with Resume, live Cheats, Achievements (RetroAchievements editions), Exit Game and Power Off, with a silent pause and the exact picture back on Resume. Off by default under Settings → Game Launching. NOT TESTED on hardware.
- **[Multi-view themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#views)** — one theme can offer List, Coverflow, PSBBN Flow and Grid views (Grid arranges covers in rows and columns). Pick one under **Settings → Interface → Theme View**, or hold L3 for half a second on the main page. Idea and design: [KrahJohlito](https://github.com/KrahJohlito).
- **Favorites tab** — press **R3** to star any game; a virtual Favorites page gathers starred games from
  every device, with its own PS2, PS1, ELF, All in One and Recent views. See the one-way migration note above.
- **Neutrino external core (per-game)** — hand a game to an external `neutrino.elf` instead of OPL's
  built-in core, with a full **Neutrino Path** setting and a structured **Launch Args** screen.
- **[Network libraries](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)** — SMB, NFS, UDPFS Files or IMG, and UDPBD, plus [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP) ISO catalogs. UDPFS and UDPBD default to Neutrino and also support OPL per game; SMB and NFS follow the global Loader Core (\<OPL\> unless you change it) unless a game picks its own; HTTP uses OPL. Available formats, VMC support and validation differ by source.
- **[PS1 games](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)** — POPSTARTER and Ember share one library, with separate PS2/PS1 views or a mixed list. POPSTARTER uses VCDs; Ember uses CUE/BIN images. POPS UDPFS also plays CUE/BIN with no manual conversion step through Okeanos's UDPFS Assault driver. That CUE/BIN playback is NOT TESTED on a real console. Setup, companion files and supported sources depend on the core.
- **Category settings layout** — organised category pages (Game Sources, General \& System, Network, Interface, Game Launching, PS Emulation Settings, Controller Settings, Audio Settings, Language) instead of one flat list.
- **[Library organization](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library)** — per-device pages or All Games, optional folder browsing, hidden games and mixed PS2/PS1 displays.
- **[File Manager](https://github.com/NathanNeurotic/RiptOPL/wiki/File-Manager)** — browse devices and manage files from RiptOPL; use the [VMC guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Virtual-Memory-Cards) for virtual cards and saves.
- **[RetroAchievements](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)** — dedicated RA builds and the xeRAbora PC client, with source- and core-specific setup requirements.

<a name="compatibility"></a>

**Check the source and core before launching**

Implemented support does not guarantee a successful hardware launch. [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP), [PC CARD CF](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash) and [PSX DESR DVR ISO loading](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR) still need hardware validation. [iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) needs a passing retest for the OPL, Neutrino and POPSTARTER handoffs. The C\+\+ [RA integration](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements) and beta in-game menu also need hardware testing. See each guide for limits and [Launch Diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics-Guide) when reporting a failure.

<a name="sections"></a>

## Full reference

Jump straight in, or use the search box up top to find any device, setting, or theme key instantly.

- [Getting Started First game, end-to-end](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)



- [USB / MX4SIO / iLink FAT32 \& exFAT mass devices](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)



- [MMCE SD2PSX / MemCard PRO2](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE)



- [Internal HDD APA/PFS \& exFAT (BDMA)](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)



- [PSX DVR (DESR) Experimental read-only DVR ISO loading; special Neutrino required](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR)



- [PC CARD CompactFlash Early Japanese PS2 models; experimental native core; hardware testing pending](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash)



- [Network SMB, NFS, UDPFS \& UDPBD](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)



- [PS1 Games POPSTARTER \+ Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)



- [Neutrino Core Runtime path and launch arguments](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)



- [Coverflow \& PSBBN Flow Choose a cover-art theme and learn its controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)



- [HTTP ISO catalog and range streaming; development feature](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP)



- [RetroAchievements RA build and xeRAbora; hardware validation pending](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)



- [Favorites R3 to star · PS2 / PS1 / ELF / All in One / Recent](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites)



- [Theme Engine Author your own themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes)



- [Languages Install and pick a UI language](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages)



- [Japanese / Unicode Titles English menus with Japanese names](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Game-Titles)



- [PADEMU DualShock 3/4 emulation](https://github.com/NathanNeurotic/RiptOPL/wiki/PADEMU)



- [Apps Launch your homebrew ELFs](https://github.com/NathanNeurotic/RiptOPL/wiki/Apps)



- [GSM Video Modes Force 480p/720p/1080i](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM)



- [In-Game Reset Quit a game from the pad](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset)



- [Controls Every button, in one place](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls)



- [Settings Reference Every menu \& option](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings)



- [Fork Feature Gaps What other PS2 projects have that RiptOPL doesn't yet](https://github.com/NathanNeurotic/RiptOPL/wiki/Fork-Feature-Gaps)

<a name="ecosystem"></a>

## Companion Ecosystem \& Tools

<a name="external-tools"></a>

**External Tools \& Services**

**[PS2-Servers](https://github.com/NathanNeurotic/PS2-Servers)** by **[Ripto](https://github.com/NathanNeurotic)** — all-in-one PC server launcher for **SMB, NFS, UDPFS, UDPBD and HTTP**.\
**[udpfs-server](https://github.com/YouKnow-sys/udpfs-server)** by **[YouKnow-sys](https://github.com/YouKnow-sys)** — the same idea from a phone: an **Android** app that shares folders and disk images to the PS2 over **UDPFS**, found by broadcast so there is no server address to type in on the console. Built on [udpfsd](https://github.com/pcm720/udpfsd) by [pcm720](https://github.com/pcm720); MIT licensed.\
**[OrbitPS2 Manager](https://github.com/Luden02/OrbitPS2-Manager)** by **[Luden](https://github.com/Luden02)** — cross-platform PC library manager for importing discs, artwork/screenshots, ZSO compression, per-game settings and VMC management.\
**[RIPPS2](https://gitlab.com/akilluminati247/RIPPS2)** by **[Akilluminati47](https://gitlab.com/akilluminati247)** — a PS2 front end and loader developed in collaboration with RiptOPL, with its own interface, game libraries, Memory Files browser and save tools. Built on the RiptOPL legacy C tree; see its [releases](https://gitlab.com/akilluminati247/RIPPS2/-/releases) for current PS2 builds.\
**[OPL PS1 AIO Converter GUI](https://github.com/shaanhomebrew-cloud/OPL-PS1-AIO-Converter-GUI)** by **[shaan](https://github.com/shaanhomebrew-cloud)** — Windows all-in-one PS1/POPStarter preparation tool for BIN/CUE → VCD conversion and installation to USB, MX4SIO, MMCE, iLink, exFAT HDD, SMB and APA internal HDD.\
**[xeRAbora](https://github.com/hacan359/xerabora)** by **[hacan359](https://github.com/hacan359)** — the PC client for **RetroAchievements** on real PS2 hardware. Client: **[v2.2.0](https://github.com/hacan359/xerabora/releases/tag/v2.2.0)**; v1.0.1 (alpha.17 or later) also works. RiptOPL's RA build reads both clients' watch lists. After updating both the loader and client, run **RA: check game support** again for every game you play. xeRAbora runs rcheevos, talks to the RetroAchievements servers, unlocks achievements and builds the per-game watch list. Shipped as a shortcut inside `RIPTOPL-RetroAchievements-<version>.zip`; MIT licensed. RiptOPL’s RA stabilization on real hardware was driven by **[oMrRexD](https://github.com/oMrRexD)**, whose PRs #702–#705 fixed the ee\_core stack squeeze, MMCE DEV9 path, cold-launch networking and settings placement.\
**[OPL HTTP PC server](https://github.com/Docmine17/Open-PS2-Loader-HTTP)** by **[Docmine17](https://github.com/Docmine17)** — the PC side of RiptOPL’s **HTTP** protocol: a small static HTTP server with byte-range support that serves your `games.csv` catalog and streams the ISOs. RiptOPL works with it **unmodified** — no new API, no catalog conversion, no changed layout — with host conformance checks against the upstream server; PS2 hardware validation is still pending.\
**[PS2RD CHT Manager](https://github.com/TheRealNextria/PS2RD-CHT-Manager)** by **[TheRealNextria](https://github.com/TheRealNextria)** — PC manager for the PS2RD `.cht` cheat files RiptOPL reads from your device's `CHT` folder.\
**[Ember](https://github.com/Gageformer/Ember)** by **[Gageformer](https://github.com/Gageformer)** — a PS1 emulator running natively on the PS2, used as RiptOPL's second PS1 core alongside [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/). Ships as an `EMBER/` folder inside the release package, bundled unmodified under the Ember Public Beta Testing Licence (`EMBER/LICENSE-BETA.txt`); [releases](https://github.com/Gageformer/Ember/releases).\
**[BDM-UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases)** by **[Okeanos](https://github.com/Okeanos86)** — UDPFS Assault (release 1.0.1 of 2026-11-08), the [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) network VCD driver RiptOPL ships as `POPS/usbd.irx.udpfs`: it reads every VCD file, plays `.cue` \+ `.bin` games without conversion, writes VMC saves on the PC and can share one save folder between the discs of a game (`PATHMAP.INI`). Based on [israpps](https://github.com/israpps)' BDM Assault.\
**[POPStarter](https://www.psx-place.com/resources/popstarter.683/)** by **[krHACKen](https://www.psx-place.com/members/krhacken.98/)** — a PS1 launcher built around Sony's native **POPS** emulator for the PS2, used as RiptOPL's primary PS1 core alongside [Ember](https://github.com/Gageformer/Ember). POPStarter provides the compatibility and launch layer for running PS1 VCDs from USB, MX4SIO, MMCE, iLink, internal HDD, and SMB; RiptOPL's iLink handoff is wired but still awaiting a passing hardware retest. The official POPStarter r13 package contains no Sony emulator binaries, libraries, or BIOS files; those components must be supplied separately by the user. Official download, documentation, compatibility information, and releases are maintained on [PSX-Place](https://www.psx-place.com/resources/popstarter.683/).\
**[NULD (formerly ORBIT) Neutrino RA runtime](https://github.com/danielnuld/nuld/releases/tag/v1.2.14)** by **[Daniel (danielnuld)](https://github.com/danielnuld)** — the existing RA-capable [Neutrino](https://github.com/ps2max32/neutrino) runtime, bundled only in the RetroAchievements kit. Based on Neutrino by [Maximus32](https://github.com/rickgaiser) and [xeRAbora](https://github.com/hacan359/xerabora) protocol work by [hacan359](https://github.com/hacan359); AFL-3.0. Exact release, archive digest and source commit ship in `neutrino/ORBIT-RA.json`. Standard kits retain ordinary upstream Neutrino.\
**[Neutrino](https://github.com/ps2max32/neutrino)** by **[rickgaiser](https://github.com/rickgaiser)** — a small, fast, modular PS2 device emulator, and RiptOPL's second PS2 loader core alongside OPL's own. Ships as a ready-to-use `neutrino/` folder inside each installable ZIP (drag-and-drop to `mc?:/neutrino/`), under the **AFL-3.0** licence; [releases](https://github.com/ps2max32/neutrino/releases).\
**[PSUManager](https://git.techwritescode.dev/techwritescode/PSUManager)** by **[techwritescode](https://github.com/techwritescode)** — the CC0 PS2 save-container implementation used by RiptOPL release tooling to independently validate `APP_RIPTOPL.psu` and `APP_RIPTOPL-RA.psu`. The exact upstream core and license used by CI are preserved in `third_party/PSUManager/`.

**What's the difference between OPL, RiptOPL, and wOPL?**

**Open PS2 Loader (OPL)** is the canonical, community-maintained loader at
[ps2homebrew/Open-PS2-Loader](https://github.com/ps2homebrew/Open-PS2-Loader). **[wOPL](https://github.com/KrahJohlito/wOPL)** — [KrahJohlito](https://github.com/KrahJohlito)'s
continuation of his earlier **uOPL** (Unofficial Open PS2 Loader) — is the fork where much of the modern
Coverflow / Favorites / [Neutrino](https://github.com/ps2max32/neutrino) work originated. **RiptOPL**
is a downstream "agglomeration" fork that brings those features together with opinionated defaults and additional device
support, with a separate master settings filename and shared support files (favorites migration is one-way). This site documents
its C\+\+ edition, built with ps2build; the original C codebase is kept as the
[legacy Open-PS2-Loader edition](https://github.com/NathanNeurotic/Open-PS2-Loader). It is a labor of love, **not** a replacement for upstream — please support the
canonical project.

**Detailed reference:** [Complete repository guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Repository-Guide).

---

Source: [index.html @ 626e3c3adfe3](https://github.com/NathanNeurotic/RiptOPL/blob/626e3c3adfe374bd24bb03b14cdf8f123a62f712/index.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/index.html).
