![RiptOPL](https://nathanneurotic.github.io/RiptOPL/assets/riptopl.png)

# RiptOPL Documentation

COVERFLOW 3D
NEUTRINO CORE
FAVORITES
PS1 POPSTARTER \+ EMBER

UDPBD \& UDPFS
APA \& EXFAT

[Launch your first game](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)
[Browse the full reference](#sections)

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

<a name="luna"></a>

**Featured Alternative: LUNA**

[![LUNA logo](https://nathanneurotic.github.io/RiptOPL/assets/luna-logo.png)](https://github.com/dnunezx/LUNA "Visit LUNA on GitHub (Lightweight Unified Neutrino Access)")

**[LUNA](https://github.com/dnunezx/LUNA)** (*Lightweight Unified Neutrino Access*) by
**[darkladark](https://github.com/dnunezx)** is a visual loader built on NHDDL and Neutrino for
**lightweight, customized Neutrino gameplay**. If RiptOPL is more loader than you need, start there.
darkladark also contributes to RiptOPL itself; see [Credits](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits#darkladark).

<a name="ripps2"></a>

**Our Daughter Project: RIPPS2**

**[RIPPS2](https://github.com/akilluminati47/RIPPS2)** by
**[akilluminati47](https://github.com/akilluminati47)** is our daughter project:
a PS2-inspired front end with a **[web-theme beta available now](https://akilluminati47.github.io/RIPPS2/)**.
The project is still alpha; a custom OPL theme and `RIPPS2.elf` are planned next,
with features intended to be on par with RiptOPL.

<a name="ps2build-cpp"></a>

**Planned Collaboration: ps2build C\+\+ Edition**

A **ps2build C\+\+ edition** is planned in collaboration with
**[techwritescode](https://git.techwritescode.dev/techwritescode/PSUManager)**.

<a name="additions"></a>

## What RiptOPL adds on top of OPL

- **Fresh-start defaults** - built-in `<OPL>`, 16:9 and Auto menu video; saved settings override defaults. See [verified defaults](Fresh-Start-Guide).
- **Coverflow theme (optional)** — a centered cover-art carousel with reflection, animated scrolling, a
  configurable cover count, and aspect-correct covers in 4:3 and widescreen. Tunable live under **Coverflow Settings**.
- **Favorites tab** — press **R3** to star any game; a virtual Favorites page gathers starred games from
  every device. Imports an existing uOPL / wOPL `favourites.bin`.
- **Neutrino external core (per-game)** — hand a game to an external `neutrino.elf` instead of OPL's
  built-in core, with a **Device** picker and a structured **Launch Args** screen.
- **Network boot** — stream games from a PC over the LAN as their own list via **UDPBD** or **UDPFS** (Neutrino).
- **PS1 games — two cores, flexible display** — **POPSTARTER** (`*.VCD`) and
  **Ember** (`*.cue`) share one PS1 library, while **PS2/PS1 Game Display** offers
  separate L3 views, a combined Mixed list with filters, or a locked PS2/PS1 list. UDPFS Files lists Ember and uppercase VCDs;
  UDPBD and UDPFS IMG remain Ember-only; [POPS UDPFS](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#pops-udpfs) uses Okeanos’s separate USB-first BDMA driver; APA HDD supports `__.EMBER` and `__.EMBER0`–`9`.
- **Category settings layout** — organised category pages (Game Sources, General \& System, Network, Interface, Game Launching, PS Emulation Settings, Controller Settings, Audio Settings) instead of one flat list.
- **Ready-to-use defaults** — widescreen, cover art, notifications and the PS2 logo are on out of the box, sound effects and boot sound also start on, and enabled music needs a playable track; storage devices ship off by default until enabled under Game Sources.

<a name="sections"></a>

## Full reference

Jump straight in, or use the search box up top to find any device, setting, or theme key instantly.

- [Getting Started First game, end-to-end](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)



- [USB / MX4SIO / iLink FAT32 \& exFAT mass devices](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)



- [MMCE SD2PSX / MemCard PRO2](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE)



- [SMB Network share](https://github.com/NathanNeurotic/RiptOPL/wiki/SMB)



- [Internal HDD APA/PFS \& exFAT (BDMA)](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)



- [Network Boot UDPBD \& UDPFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)



- [PS1 Games POPSTARTER \+ Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)



- [Neutrino Core Device \+ Args pickers](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)



- [Coverflow Optional cover carousel](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)



- [HTTP ISO catalog and range streaming; development feature](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP)



- [RetroAchievements RA build and xeRAbora; hardware validation pending](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)



- [Favorites R3 to star · four L3 views](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites)



- [Theme Engine Author your own themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes)



- [Languages Install and pick a UI language](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages)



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
**[udpfs-server](https://github.com/YouKnow-sys/udpfs-server)** by **[YouKnow-sys](https://github.com/YouKnow-sys)** — the same idea from a phone: an **Android** app that shares folders and disk images to the PS2 over **UDPFS**, found by broadcast so there is no server address to type in on the console. Built on [udpfsd](https://github.com/pcm720/udpfsd) by pcm720; MIT licensed.\
**[OrbitPS2 Manager](https://github.com/Luden02/OrbitPS2-Manager)** by **[Luden](https://github.com/Luden02)** — cross-platform PC library manager for importing discs, artwork/screenshots, ZSO compression, per-game settings and VMC management.\
**[LUNA](https://github.com/dnunezx/LUNA)** by **[darkladark](https://github.com/dnunezx)** — *Lightweight Unified Neutrino Access*, a visual PS2 loader built on NHDDL and Neutrino, and our **#1 recommended alternative** if RiptOPL is more loader than you need. darkladark also contributes to RiptOPL: its Collection cover-art screen came from LUNA (#733).\
**[RIPPS2](https://github.com/akilluminati47/RIPPS2)** by **Akilluminati47** — our daughter project: a PS2-inspired front end with a **web-theme beta** at **[akilluminati47.github.io/RIPPS2](https://akilluminati47.github.io/RIPPS2/)**. A custom OPL theme and `RIPPS2.elf` are planned next; the project is still alpha, but we recommend it as an alternative with features intended to be on par with RiptOPL.\
**[OPL PS1 AIO Converter GUI](https://github.com/shaanhomebrew-cloud/OPL-PS1-AIO-Converter-GUI)** by **[shaan](https://github.com/shaanhomebrew-cloud)** — Windows all-in-one PS1/POPStarter preparation tool for BIN/CUE → VCD conversion and installation to USB, MX4SIO, MMCE, iLink, exFAT HDD, SMB and APA internal HDD.\
**[xeRAbora](https://github.com/hacan359/xerabora)** by **[hacan359](https://github.com/hacan359)** — the PC client for **RetroAchievements** on real PS2 hardware. Recommended client: **[v0.1.0-alpha.17](https://github.com/hacan359/xerabora/releases/tag/v0.1.0-alpha.17)**. RiptOPL's RA build supports **xeRAbora v0.1.0-alpha.17** and its snapshot-only Mode 6 behavior. xeRAbora runs rcheevos, talks to the RetroAchievements servers, unlocks achievements and builds the per-game watch list. Shipped as a shortcut inside `RIPTOPL-RetroAchievements-*.zip`; MIT licensed. RiptOPL’s RA stabilization on real hardware was driven by **[oMrRexD](https://github.com/oMrRexD)**, whose PRs #702–#705 fixed the ee\_core stack squeeze, MMCE DEV9 path, cold-launch networking and settings placement.\
**[OPL HTTP PC server](https://github.com/Docmine17/Open-PS2-Loader-HTTP)** by **[Docmine17](https://github.com/Docmine17)** — the PC side of RiptOPL’s **HTTP** protocol: a small static HTTP server with byte-range support that serves your `games.csv` catalog and streams the ISOs. RiptOPL works with it **unmodified** — no new API, no catalog conversion, no changed layout — with host conformance checks against the upstream server; PS2 hardware validation is still pending.\
**[PS2RD CHT Manager](https://github.com/TheRealNextria/PS2RD-CHT-Manager)** by **[TheRealNextria](https://github.com/TheRealNextria)** — PC manager for the PS2RD `.cht` cheat files RiptOPL reads from your device's `CHT` folder.\
**[Ember](https://github.com/Gageformer/Ember)** by **[Gageformer](https://github.com/Gageformer)** — a PS1 emulator running natively on the PS2, used as RiptOPL's second PS1 core alongside POPSTARTER. Ships as an `EMBER/` folder inside the release package, bundled unmodified under the Ember Public Beta Testing Licence (`EMBER/LICENSE-BETA.txt`); [releases](https://github.com/Gageformer/Ember/releases).\
**[BDM-UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases)** by **[Okeanos](https://github.com/Okeanos86)** — POPSTARTER-specific BDMA drivers with read-only UDPFS fallback for VCDs, based on israpps' BDM Assault.\
**[POPStarter](https://www.psx-place.com/resources/popstarter.683/)** by **krHACKen** — a PS1 launcher built around Sony's native **POPS** emulator for the PS2, used as RiptOPL's primary PS1 core alongside Ember. POPStarter provides the compatibility and launch layer for running PS1 VCDs from USB, MX4SIO, MMCE, iLink, internal HDD, and SMB; RiptOPL's iLink handoff is wired but still awaiting a passing hardware retest. The official POPStarter r13 package contains no Sony emulator binaries, libraries, or BIOS files; those components must be supplied separately by the user. Official download, documentation, compatibility information, and releases are maintained on [PSX-Place](https://www.psx-place.com/resources/popstarter.683/).\
**[Neutrino](https://github.com/rickgaiser/neutrino)** by **[rickgaiser](https://github.com/rickgaiser)** — a small, fast, modular PS2 device emulator, and RiptOPL's second PS2 loader core alongside OPL's own. Ships as a ready-to-use `neutrino/` folder inside each installable ZIP (drag-and-drop to `mc?:/neutrino/`), under the **AFL-3.0** licence; [releases](https://github.com/rickgaiser/neutrino/releases).\
**[PSUManager](https://git.techwritescode.dev/techwritescode/PSUManager)** by **techwritescode** — the CC0 PS2 save-container implementation used by RiptOPL release tooling to independently validate `APP_RIPTOPL.psu` and `APP_RIPTOPL-RA.psu`. The exact upstream core and license used by CI are preserved in `third_party/PSUManager/`.

**What's the difference between OPL, RiptOPL, and wOPL?**

**Open PS2 Loader (OPL)** is the canonical, community-maintained loader at
[ps2homebrew/Open-PS2-Loader](https://github.com/ps2homebrew/Open-PS2-Loader). **wOPL** — KrahJohlito's
continuation of his earlier **uOPL** (Unofficial Open PS2 Loader) — is the fork where much of the modern
Coverflow / Favorites / Neutrino work originated. **RiptOPL**
is a downstream "agglomeration" fork that brings those features together with opinionated defaults and additional device
support, with a separate master settings filename and shared support files (favorites migration is one-way). It is a labor of love, **not** a replacement for upstream — please support the
canonical project.

**Detailed reference:** [Complete repository guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Repository-Guide).

---

Source: [index.html @ 0a6143cd8956](https://github.com/NathanNeurotic/Open-PS2-Loader/blob/0a6143cd89562c78e4daf88c171f5166e10478c6/index.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/index.html).

POPS UDPFS section update: [C++ source @ 4157d5a23eb5](https://github.com/NathanNeurotic/RiptOPL/blob/4157d5a23eb51d377635188b811b74883e927e41/docs/VCD.md) and [Pages @ fdda817f7cd4](https://github.com/NathanNeurotic/RiptOPL/tree/fdda817f7cd4f98864d8ee5138bdf1e20827a1f1). Other content retains its imported source reference above.

Defaults guidance update: [C++ source @ f4988587fb5f](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/docs/DEFAULTS.md) and [Pages @ 856841a0d449](https://github.com/NathanNeurotic/RiptOPL/tree/856841a0d449fbe9a537c103e0f4963c900613d6). Other imported content and provenance remain preserved.
