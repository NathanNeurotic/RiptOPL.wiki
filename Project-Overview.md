![RiptOPL](https://nathanneurotic.github.io/RiptOPL/assets/riptopl.png)

# RiptOPL Documentation

**RiptOPL is developed in partnership and collaboration with the [RIPPS2 Project](https://github.com/akilluminati47/RIPPS2) by [Akilluminati47](https://github.com/akilluminati47).**

COVERFLOW 3D
NEUTRINO CORE
FAVORITES
PS1 POPSTARTER \+ EMBER

UDPBD \& UDPFS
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

v1.2.0-Beta-4052 in RIPPCSX2. Twelve non-bootable documentation sample titles. [All paired captures, artwork credits and recording notes](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

**New to OPL? Read this first**

Open PS2 Loader (OPL) is a 100% open-source
game/app loader for the PS2 and backward-compatible PS3. **RiptOPL** is a downstream fork with opinionated
defaults and extra features layered on top. RiptOPL's master settings use `settings_riptopl.cfg` (with migration from
`conf_riptopl.cfg`). That filename is separate from stock OPL's master config, but
`conf_network.cfg`, app lists, per-game configuration and support files can still be shared.
Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's own `OFAV`
format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if
you use them too. The settings home follows boot-directory discovery or **Custom Settings Path**;
do not assume it is always `mc0:/OPL/`. The [**Getting Started**](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started) guide walks you through your first game;
the sections below are the deep reference. For the canonical project, see
[ps2homebrew/Open-PS2-Loader](https://github.com/ps2homebrew/Open-PS2-Loader).
This C\+\+ edition, built with ps2build, is where RiptOPL is developed now; the C codebase continues as the
[legacy Open-PS2-Loader edition](https://github.com/NathanNeurotic/Open-PS2-Loader).

<a name="editions"></a>

**Downloads: three editions**

Pick one edition from [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases): **Korium** (`rolling-korium`, the Korium Komblete theme, plus the variant and debug builds), **IncebtIon** (`rolling-incebtion`, GitHub's Latest) or **RetroAchievements** (`rolling-ra`, Korium or IncebtIon theme with the achievement runtime and the [ORBIT Neutrino RA runtime v1.0.2](https://github.com/danielnuld/ps2-launcher/releases/tag/v1.0.2)). The standard kits carry no RetroAchievements code; installing the other RA theme replaces the same `APP_RIPTOPL-RA` app. See the [RA setup guide and limits](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements).

<a name="luna"></a>

**Featured Alternative: LUNA**

[![LUNA logo](https://nathanneurotic.github.io/RiptOPL/assets/luna-logo.png)](https://github.com/dnunezx/LUNA "Visit LUNA on GitHub (Lightweight Unified Neutrino Access)")

**[LUNA](https://github.com/dnunezx/LUNA)** (*Lightweight Unified Neutrino Access*) by
**[darkladark](https://github.com/dnunezx)** is a visual loader built on [NHDDL](https://github.com/pcm720/nhddl) and [Neutrino](https://github.com/ps2max32/neutrino) for
**lightweight, customized Neutrino gameplay**. If RiptOPL is more loader than you need, start there.
darkladark also contributes to RiptOPL itself; see [Credits](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits#darkladark).

<a name="ripps2"></a>

**RIPPS2**

**[RIPPS2](https://github.com/akilluminati47/RIPPS2)** by
**[akilluminati47](https://github.com/akilluminati47)** is
a PS2-inspired front end with a **[web-theme beta available now](https://akilluminati47.github.io/RIPPS2/)**.
The project is still alpha. It now offers a downloadable PS2 ELF; see
[its repository](https://github.com/akilluminati47/RIPPS2) for current builds. Its features are intended to be on par with RiptOPL.

<a name="ps2build-cpp"></a>

**ps2build C\+\+ Edition**

RiptOPL's **C\+\+ edition on ps2build** is built in collaboration with
**[techwritescode](https://git.techwritescode.dev/techwritescode/PSUManager)**.

<a name="additions"></a>

## What RiptOPL adds on top of OPL

- **Fresh-start defaults** — built-in \<OPL\>, 4:3 and Auto menu video, as in the original. Saved settings override defaults. See [the verified defaults guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Guide).
- **Coverflow view (optional)** — a centered cover-art carousel with reflection, animated scrolling, a
  configurable cover count, and aspect-correct covers in 4:3 and widescreen. Tunable live under **Coverflow Settings**.
- **[Optional PSBBN Flow view](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow#psbbn-flow)** — [darkladark](https://github.com/dnunezx)'s Collection-style perspective fan, with a large focal cover on the right and a diminishing tail on the left. Pick it under Theme View or hold L3; sources, artwork and launch actions are shared, and R3 remains Favorite.
- **[In-Game Menu (beta)](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset#in-game-menu)** — from [akilluminati47](https://github.com/akilluminati47)'s [RIPPS2](https://github.com/akilluminati47/RIPPS2): the reset combination pauses an OPL-core game under a panel with Resume, live Cheats, Achievements (RetroAchievements editions), Exit Game and Power Off, with a silent pause and the exact picture back on Resume. Off by default under Settings → Game Launching. NOT TESTED on hardware.
- **[Multi-view themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#views)** — one theme can offer List, Coverflow, PSBBN Flow and Grid looks (Grid: covers in rows and columns, [RiptOPL #121](https://github.com/NathanNeurotic/RiptOPL/pull/121)). Pick one under **Settings → Interface → Theme View**, or hold L3 for half a second on the main page. Idea and design: [KrahJohlito](https://github.com/KrahJohlito). [RiptOPL #102](https://github.com/NathanNeurotic/RiptOPL/pull/102); NOT TESTED on hardware.
- **Favorites tab** — press **R3** to star any game; a virtual Favorites page gathers starred games from
  every device. Imports an existing uOPL / wOPL `favourites.bin`.
- **Neutrino external core (per-game)** — hand a game to an external `neutrino.elf` instead of OPL's
  built-in core, with a full **Neutrino Path** setting and a structured **Launch Args** screen.
- **Network boot** — stream games from a PC over the LAN as their own list via **UDPBD** or **UDPFS** (Neutrino by default; UDPBD and UDPFS also run on the OPL core).
- **PS1 games — two cores, flexible display** — **[POPSTARTER](https://www.psx-place.com/resources/popstarter.683/)** (`*.VCD`) and
  **[Ember](https://github.com/Gageformer/Ember)** (`*.cue`) share one PS1 library, while **PS2/PS1 Game Display** offers
  separate L3 views, a combined Mixed list with filters, or a locked PS2/PS1 list. UDPFS Files lists
  Ember and uppercase VCDs; UDPBD and UDPFS IMG remain Ember-only; [POPS UDPFS](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#pops-udpfs) uses [Okeanos](https://github.com/Okeanos86)’s network-only [UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases) driver and also plays `POPS/*.cue` \+ `.bin` games without conversion; APA HDD supports `__.EMBER` and `__.EMBER0`–`9`.
- **Category settings layout** — organised category pages (Game Sources, General \& System, Network, Interface, Game Launching, PS Emulation Settings, Controller Settings, Audio Settings, Language) instead of one flat list.
- **Ready-to-use defaults** — cover art, notifications and the PS2 logo are on out of the box; the menu starts in 4:3 with sound and menu vibration off, and storage devices ship off until enabled under Game Sources.

<a name="sections"></a>

## Full reference

Jump straight in, or use the search box up top to find any device, setting, or theme key instantly.

- [Getting Started First game, end-to-end](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)



- [USB / MX4SIO / iLink FAT32 \& exFAT mass devices](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)



- [MMCE SD2PSX / MemCard PRO2](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE)



- [SMB Network share](https://github.com/NathanNeurotic/RiptOPL/wiki/SMB)



- [Internal HDD APA/PFS \& exFAT (BDMA)](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)



- [PSX DVR (DESR) Experimental read-only DVR ISO loading; special Neutrino required](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR)



- [PC CARD CompactFlash Early Japanese PS2 models; experimental native core; hardware testing pending](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash)



- [Network Boot UDPBD \& UDPFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)



- [PS1 Games POPSTARTER \+ Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)



- [Neutrino Core Runtime path and launch arguments](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)



- [Coverflow \& PSBBN Flow Choose a cover-art theme and learn its controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)



- [HTTP ISO catalog and range streaming; development feature](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP)



- [RetroAchievements RA build and xeRAbora; hardware validation pending](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)



- [Favorites R3 to star · five L3 views](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites)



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

**[PS2-Servers](https://github.com/NathanNeurotic/PS2-Servers)** by **[Ripto](https://github.com/NathanNeurotic)** — all-in-one PC server launcher for **SMB, UDPFS, UDPBD and HTTP**.\
**[udpfs-server](https://github.com/YouKnow-sys/udpfs-server)** by **[YouKnow-sys](https://github.com/YouKnow-sys)** — the same idea from a phone: an **Android** app that shares folders and disk images to the PS2 over **UDPFS**, found by broadcast so there is no server address to type in on the console. Built on [udpfsd](https://github.com/pcm720/udpfsd) by [pcm720](https://github.com/pcm720); MIT licensed.\
**[OrbitPS2 Manager](https://github.com/Luden02/OrbitPS2-Manager)** by **[Luden](https://github.com/Luden02)** — cross-platform PC library manager for importing discs, artwork/screenshots, ZSO compression, per-game settings and VMC management.\
**[LUNA](https://github.com/dnunezx/LUNA)** by **[darkladark](https://github.com/dnunezx)** — *Lightweight Unified Neutrino Access*, a visual PS2 loader built on [NHDDL](https://github.com/pcm720/nhddl) and [Neutrino](https://github.com/ps2max32/neutrino), and our **#1 recommended alternative** if RiptOPL is more loader than you need. darkladark also contributes to RiptOPL: the PSBBN Flow theme adapts LUNA's Collection display (#733), keeping the normal R3 favorite action.\
**[RIPPS2](https://github.com/akilluminati47/RIPPS2)** by **[Akilluminati47](https://github.com/akilluminati47)** — a PS2-inspired front end developed in collaboration with RiptOPL, with a **web-theme beta** at **[akilluminati47.github.io/RIPPS2](https://akilluminati47.github.io/RIPPS2/)**. It now offers a downloadable PS2 ELF; consult its own releases and compatibility notes for current builds.\
**[OPL PS1 AIO Converter GUI](https://github.com/shaanhomebrew-cloud/OPL-PS1-AIO-Converter-GUI)** by **[shaan](https://github.com/shaanhomebrew-cloud)** — Windows all-in-one PS1/POPStarter preparation tool for BIN/CUE → VCD conversion and installation to USB, MX4SIO, MMCE, iLink, exFAT HDD, SMB and APA internal HDD.\
**[xeRAbora](https://github.com/hacan359/xerabora)** by **[hacan359](https://github.com/hacan359)** — the PC client for **RetroAchievements** on real PS2 hardware. Required client: **[v1.0.1](https://github.com/hacan359/xerabora/releases/tag/v1.0.1)** (alpha.17 or later). RiptOPL's RA build is paired with and requires **xeRAbora v1.0.1** (alpha.17 or later). xeRAbora runs rcheevos, talks to the RetroAchievements servers, unlocks achievements and builds the per-game watch list. Shipped as a shortcut inside `RIPTOPL-RetroAchievements-<version>.zip`; MIT licensed. RiptOPL’s RA stabilization on real hardware was driven by **[oMrRexD](https://github.com/oMrRexD)**, whose PRs #702–#705 fixed the ee\_core stack squeeze, MMCE DEV9 path, cold-launch networking and settings placement.\
**[OPL HTTP PC server](https://github.com/Docmine17/Open-PS2-Loader-HTTP)** by **[Docmine17](https://github.com/Docmine17)** — the PC side of RiptOPL’s **HTTP** protocol: a small static HTTP server with byte-range support that serves your `games.csv` catalog and streams the ISOs. RiptOPL works with it **unmodified** — no new API, no catalog conversion, no changed layout — with host conformance checks against the upstream server; PS2 hardware validation is still pending.\
**[PS2RD CHT Manager](https://github.com/TheRealNextria/PS2RD-CHT-Manager)** by **[TheRealNextria](https://github.com/TheRealNextria)** — PC manager for the PS2RD `.cht` cheat files RiptOPL reads from your device's `CHT` folder.\
**[Ember](https://github.com/Gageformer/Ember)** by **[Gageformer](https://github.com/Gageformer)** — a PS1 emulator running natively on the PS2, used as RiptOPL's second PS1 core alongside [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/). Ships as an `EMBER/` folder inside the release package, bundled unmodified under the Ember Public Beta Testing Licence (`EMBER/LICENSE-BETA.txt`); [releases](https://github.com/Gageformer/Ember/releases).\
**[BDM-UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases)** by **[Okeanos](https://github.com/Okeanos86)** — UDPFS Assault (release 1.0.1 of 2026-11-08), the [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) network VCD driver RiptOPL ships as `POPS/usbd.irx.udpfs`: it reads every VCD file, plays `.cue` \+ `.bin` games without conversion, writes VMC saves on the PC and can share one save folder between the discs of a game (`PATHMAP.INI`). Based on [israpps](https://github.com/israpps)' BDM Assault.\
**[POPStarter](https://www.psx-place.com/resources/popstarter.683/)** by **[krHACKen](https://www.psx-place.com/members/krhacken.98/)** — a PS1 launcher built around Sony's native **POPS** emulator for the PS2, used as RiptOPL's primary PS1 core alongside [Ember](https://github.com/Gageformer/Ember). POPStarter provides the compatibility and launch layer for running PS1 VCDs from USB, MX4SIO, MMCE, iLink, internal HDD, and SMB; RiptOPL's iLink handoff is wired but still awaiting a passing hardware retest. The official POPStarter r13 package contains no Sony emulator binaries, libraries, or BIOS files; those components must be supplied separately by the user. Official download, documentation, compatibility information, and releases are maintained on [PSX-Place](https://www.psx-place.com/resources/popstarter.683/).\
**[ORBIT Neutrino RA runtime](https://github.com/danielnuld/ps2-launcher/releases/tag/v1.0.2)** by **[Daniel (danielnuld)](https://github.com/danielnuld)** — the existing RA-capable [Neutrino](https://github.com/ps2max32/neutrino) runtime, bundled only in the RetroAchievements kit. Based on Neutrino by [Maximus32](https://github.com/rickgaiser) and [xeRAbora](https://github.com/hacan359/xerabora) protocol work by [hacan359](https://github.com/hacan359); AFL-3.0. Exact release, archive digest and source commit ship in `neutrino/ORBIT-RA.json`. Standard kits retain ordinary upstream Neutrino.\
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

Source: [index.html @ 9431f983c2d5](https://github.com/NathanNeurotic/RiptOPL/blob/9431f983c2d507b63967bca1ef70bdc8565840e1/index.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/index.html).
