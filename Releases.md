# Download RiptOPL

Choose Latest Stable for a first install. For a smaller build with the features you choose, open the [RiptOPLite picker](#riptoplite).

<a name="channels"></a>

## Full kits and standalone loaders

Install the full ZIP to get the matching companion files. Use the standalone ELF to replace the loader in an existing installation of the same edition.

<a name="how-to-pull"></a>

<table class="full-downloads">&#10;<thead>&#10;<tr><th scope="col">Build</th><th scope="col">Full kit (ZIP)</th><th scope="col">Standalone ELF</th></tr>&#10;</thead>&#10;<tbody>&#10;<tr><th scope="row">Standard Stable</th><td><a href="https://github.com/NathanNeurotic/RiptOPL/releases/latest">Latest stable release</a></td><td><a href="https://github.com/NathanNeurotic/RiptOPL/releases/latest/download/RIPTOPL.ELF">Standard Stable ELF</a></td></tr>&#10;<tr><th scope="row">Standard Rolling</th><td><a href="https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling">Latest rolling release</a></td><td><a href="https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling/RIPTOPL.ELF">Standard Rolling ELF</a></td></tr>&#10;<tr><th scope="row"><a href="https://retroachievements.org/">RetroAchievements</a> (<a href="https://hacan359.github.io/xerabora/">XeRAbora</a>) Rolling</th><td><a href="https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra">RetroAchievements releases</a></td><td><a href="https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-ra/RIPTOPL-RA.ELF">RetroAchievements ELF</a></td></tr>&#10;</tbody>&#10;</table>

Using the [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) kit? Follow the [PC companion setup](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements).

<a name="riptoplite"></a>

## Choose a RiptOPLite download

Downloads use the current rolling RiptOPLite release. USB and standard PS2 memory cards are always included. Select the optional capabilities you need; the loader hides settings for features it does not include.

<a name="lite-selector"></a>

<a name="lite-modular"></a>

Optional features

USB games and standard PS2 memory cards are included. Leave every box clear for Core, or select the features you want.

**Networking** Network game loading (SMB, NFS, UDPFS, UDPBD, HTTP), tools and in-app updates.

**Internal HDD** ATA/exFAT and APA/PFS storage.

**MX4SIO** SD card in an MX4SIO adapter.

**i.LINK / FireWire** IEEE 1394 drive on a compatible PS2.

**PSX / PC Card CF** PC Card CompactFlash and PSX DESR support. DVR game loading also needs Internal HDD and a DVR-capable Neutrino.

**MMCE** Game loading from compatible memory-card adapters.

[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/))
 Unpacked ELF (UNPAKT)

<a name="lite-network-required"></a>

Networking is automatically included and required for [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)).

<a name="lite-filename"></a>

 

<a name="lite-status"></a>

<a name="lite-ra-note"></a>

Use the RA ZIP for the matching runtime. The ELF and PSU are for installations that already have it.

<a name="lite-zip"></a>

Find RA ZIP on GitHub


<a name="lite-elf"></a>

Download ELF


<a name="lite-psu"></a>

Download PSU

<a name="lite-rolling-release"></a>

[Rolling Lite assets](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-lite)

**Upgrading from a legacy single-device Lite build?** Single-device builds are retired. An installed one still updates in place with Check for Updates: it receives the modular build with the same features (its device, Networking and MMCE). USB, SMB, UDPFS, UDPBD and MMCE builds become NM, MX4SIO becomes NXM, i.LINK becomes NIM and Internal HDD becomes NHSM (with DESR DVR). After the update, enable your game source once in Game Sources. To change features, pick them above and replace your ELF using its original filename; your app folder and settings stay. [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) users should also install the matching runtime from the RA ZIP.

A standard Lite ELF can replace `RIPTOPL.ELF` in an existing RiptOPL installation. Keep the companion folders for any cores you use. [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) needs files outside the loader (NULD's Neutrino RA runtime, formerly ORBIT), so each RA lite download is a ZIP with the
ELF, `neutrino/`, the xeRAbora shortcut, licences, manifest and a README saying where each goes. A lite loader shares the full
loader's settings file and leaves the device settings it has no drivers for unchanged; it cannot read settings from such a device, so keep them
on its own device, a memory card or a USB stick. A Lite build with Networking has Check for Updates and updates to the same build;
a build without Networking has no updater, so get a newer one here. The channel also carries `BUILD-MANIFEST.json`, `SHA256SUMS.txt`
(what the updater reads), `SHA256SUMS-ALL.txt` (every file) and `LICENSE-USMB2.txt`. See [RIPTOPLITE.md](https://github.com/NathanNeurotic/RiptOPL/blob/9d8faaf240ea1cdcd945d2478206b576a35d8bbe/docs/RIPTOPLITE.md).

<a name="rolling-assets"></a>

## What each channel carries

Both full kits include the matching app under `APPS/`, artwork, a PSU app save, `POPS/` drivers, `EMBER/`, the bundled Neutrino runtime, licenses and credits. Both channels publish the packed ELF, source snapshot, language pack, build manifest and SHA-256 checksums. Sony BIOS and emulator files must be supplied separately where required.

- **RiptOPL:** `RIPTOPL-VARIANTS-<version>.zip` contains `pademu0`, `ds5`, `extras` and `extras_ds5`. `RIPTOPL-DEBUG-<version>.zip` contains diagnostic configurations. `RIPTOPL-BUGREPORT-<version>.zip` contains the unpacked diagnostic loader and reporting instructions.
- **[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)):** `RIPTOPL-RA-VARIANTS-<version>.zip` contains `pademu0` and unpacked loader builds. Use the runtime packaged with the RA release.

For the supported options and exact toolchains, see [Build configurations](https://github.com/NathanNeurotic/RiptOPL/wiki/Build-Configurations) and the [release contract](https://github.com/NathanNeurotic/RiptOPL/wiki/Release-Reference).

<a name="riptopllvm"></a>

## Moving from an earlier edition

Older Korium, IncebtIon and RiptOPLLVM installations use earlier channel names. Switch once by downloading and installing the full current kit manually. Back up your settings and saves first. Copy the companion folders with the new kit so the installed loader, Neutrino and POPStarter drivers agree. The standard RiptOPL kit now uses LLVM/Clang.

<a name="install"></a>

## Installing and updating

Use [Install \& First Boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation) to copy the app and companion files. Standard RiptOPL and [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) can check their own channels from the main menu after that first manual migration. The updater replaces the ELF. Read the release notes to see when to update the companion folders separately.

<a name="identity"></a>

## Identify a tested build

Report the source commit, edition, configuration and compiler from `BUILD-MANIFEST.json`, plus your PS2 model, storage device, launch core and exact result. Verify the download with its channel's `SHA256SUMS.txt`.

<a name="bundled-neutrino"></a>

## Bundled Neutrino core

The standard kit uses the [Neutrino development release](https://github.com/ps2max32/neutrino/releases/tag/latest) selected at packaging time, with RiptOPL's UDPFS configuration; its i.LINK pair is Neutrino's own, unchanged (older kits before 2026-12-05 carried RiptOPL's modified pair). The [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) kit uses [NULD v1.2.14](https://github.com/danielnuld/nuld/releases/tag/v1.2.14) (formerly ORBIT). Use each kit's own `neutrino/` folder. See [Neutrino](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino) and [RetroAchievements](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements).

<a name="test-artifacts"></a>

## Download a PR or Actions test build

Open the supplied Actions run and verify the commit. Under Artifacts, `release-riptopl-attempt<run>` and `release-ra-attempt<run>` contain their full kits. Variant and Lite artifacts carry individual loader builds. Test artifacts expire. See [Test builds](https://github.com/NathanNeurotic/RiptOPL/wiki/Test-Builds) for artifact names and report details.

<a name="changes"></a>

## What changed

Each channel's release notes list the ten newest changes in the build and link the full history, so they are always current for that build.
Read them on the [releases list](https://github.com/NathanNeurotic/RiptOPL/releases), or see the [rebuild/main history](https://github.com/NathanNeurotic/RiptOPL/commits/rebuild/main)
for everything merged since the last publish.

<a name="archive"></a>

## Older builds

Each channel holds only its newest build. The [MEGA rolling archive](https://mega.nz/folder/74pRHKRB#9SLDkrkvZAbeKO4Qvxg9LQ)
keeps historical builds of the legacy C edition; automatic archiving of the C\+\+ editions is not set up, so keep a copy of a build
you may want to return to.

<a name="building"></a>

## Building it yourself

With ps2build installed, run from the repository root:

```
python tools/assets.py fetch
python tools/assets.py lang
python tools/build_edition.py riptopl
python tools/build_edition.py riptopl --configuration extras
```

Build `riptopl` for the standard LLVM loader, `ra` for GCC [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)), or
`lite` and `lite_ra` with `--device <device>` for RiptOPLite. See
[ROLLING\_RELEASE.md](https://github.com/NathanNeurotic/RiptOPL/wiki/Release-Reference) and
[Build configurations](https://github.com/NathanNeurotic/RiptOPL/wiki/Build-Configurations).

<a name="external-tools"></a>

**External Tools \& Services**

**[PS2-Servers](https://github.com/NathanNeurotic/PS2-Servers)** by **[Ripto](https://github.com/NathanNeurotic)** — all-in-one PC server launcher for **SMB, NFS, UDPFS, UDPBD and HTTP**.\
**[udpfs-server](https://github.com/YouKnow-sys/udpfs-server)** by **[YouKnow-sys](https://github.com/YouKnow-sys)** — the same idea from a phone: an **Android** app that shares folders and disk images to the PS2 over **UDPFS**, found by broadcast so there is no server address to type in on the console. Built on [udpfsd](https://github.com/pcm720/udpfsd) by [pcm720](https://github.com/pcm720); MIT licensed.\
**[OrbitPS2 Manager](https://github.com/Luden02/OrbitPS2-Manager)** by **[Luden](https://github.com/Luden02)** — cross-platform PC library manager for importing discs, artwork/screenshots, ZSO compression, per-game settings and VMC management.\
**[RIPPS2](https://gitlab.com/akilluminati247/RIPPS2)** by **[Akilluminati47](https://gitlab.com/akilluminati247)** — a PS2 front end and loader affiliated with RiptOPL, with its own interface, game libraries, Memory Files browser and save tools. Built on the RiptOPL legacy C tree; see its [releases](https://gitlab.com/akilluminati247/RIPPS2/-/releases) for current PS2 builds.\
**[OPL PS1 AIO Converter GUI](https://github.com/shaanhomebrew-cloud/OPL-PS1-AIO-Converter-GUI)** by **[shaan](https://github.com/shaanhomebrew-cloud)** — Windows all-in-one PS1/POPStarter preparation tool for BIN/CUE → VCD conversion and installation to USB, MX4SIO, MMCE, iLink, exFAT HDD, SMB and APA internal HDD.\
**[xeRAbora](https://github.com/hacan359/xerabora)** by **[hacan359](https://github.com/hacan359)** — the PC client for **[RetroAchievements](https://retroachievements.org/)** on real PS2 hardware. Client: **[v2.5.0](https://github.com/hacan359/xerabora/releases/tag/v2.5.0)**; v2.4.0 and v1.0.1 (alpha.17 or later) also work. RiptOPL's RA build reads both clients' watch lists. After updating both the loader and client, run **RA: check game support** again for every game you play. xeRAbora runs rcheevos, talks to the [RetroAchievements](https://retroachievements.org/) servers, unlocks achievements and builds the per-game watch list. Shipped as a shortcut inside `RIPTOPL-RetroAchievements-<version>.zip`; MIT licensed. RiptOPL’s RA stabilization on real hardware was driven by **[oMrRexD](https://github.com/oMrRexD)**, whose PRs #702–#705 fixed the ee\_core stack squeeze, MMCE DEV9 path, cold-launch networking and settings placement.\
**[OPL HTTP PC server](https://github.com/Docmine17/Open-PS2-Loader-HTTP)** by **[Docmine17](https://github.com/Docmine17)** — the PC side of RiptOPL’s **HTTP** protocol: a small static HTTP server with byte-range support that serves your `games.csv` catalog and streams the ISOs. RiptOPL works with it **unmodified** — no new API, no catalog conversion, no changed layout — with host conformance checks against the upstream server; PS2 hardware validation is still pending.\
**[PS2RD CHT Manager](https://github.com/TheRealNextria/PS2RD-CHT-Manager)** by **[TheRealNextria](https://github.com/TheRealNextria)** — PC manager for the PS2RD `.cht` cheat files RiptOPL reads from your device's `CHT` folder.\
**[Ember](https://github.com/Gageformer/Ember)** by **[Gageformer](https://github.com/Gageformer)** — a PS1 emulator running natively on the PS2, used as RiptOPL's second PS1 core alongside [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/). Ships as an `EMBER/` folder inside the release package, bundled unmodified under the Ember Licence 1.0 (`EMBER/LICENSE.txt`); [releases](https://github.com/Gageformer/Ember/releases).\
**[BDM-UDPFS Assault](https://github.com/Okeanos86/BDMAssault/releases)** by **[Okeanos](https://github.com/Okeanos86)** — UDPFS Assault (release 1.0.1 of 2026-11-08), the [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) network VCD driver RiptOPL ships as `POPS/usbd.irx.udpfs`: it reads every VCD file, plays `.cue` \+ `.bin` games without conversion, writes VMC saves on the PC and can share one save folder between the discs of a game (`PATHMAP.INI`). Based on [israpps](https://github.com/israpps)' BDM Assault.\
**[POPStarter](https://www.psx-place.com/resources/popstarter.683/)** by **[krHACKen](https://www.psx-place.com/members/krhacken.98/)** — a PS1 launcher built around Sony's native **POPS** emulator for the PS2, used as RiptOPL's primary PS1 core alongside [Ember](https://github.com/Gageformer/Ember). POPStarter provides the compatibility and launch layer for running PS1 VCDs from USB, MX4SIO, MMCE, iLink, internal HDD, and SMB; RiptOPL's iLink handoff is wired but still awaiting a passing hardware retest. The official POPStarter r13 package contains no Sony emulator binaries, libraries, or BIOS files; those components must be supplied separately by the user. Official download, documentation, compatibility information, and releases are maintained on [PSX-Place](https://www.psx-place.com/resources/popstarter.683/).\
**[NULD (formerly ORBIT) Neutrino RA runtime](https://github.com/danielnuld/nuld/releases/tag/v1.4)** by **[Daniel (danielnuld)](https://github.com/danielnuld)** — the existing RA-capable [Neutrino](https://github.com/ps2max32/neutrino) runtime, bundled only in the [RetroAchievements](https://retroachievements.org/) kit. Based on Neutrino by [Maximus32](https://github.com/rickgaiser) and [xeRAbora](https://github.com/hacan359/xerabora) protocol work by [hacan359](https://github.com/hacan359); AFL-3.0. Exact release, archive digest and source commit ship in `neutrino/ORBIT-RA.json`. Standard kits retain ordinary upstream Neutrino.\
**[Neutrino](https://github.com/ps2max32/neutrino)** by **[rickgaiser](https://github.com/rickgaiser)** — a small, fast, modular PS2 device emulator, and RiptOPL's second PS2 loader core alongside OPL's own. Ships as a ready-to-use `neutrino/` folder inside each installable ZIP (drag-and-drop to `mc?:/neutrino/`), under the **AFL-3.0** licence; [releases](https://github.com/ps2max32/neutrino/releases).\
**[PSUManager](https://git.techwritescode.dev/techwritescode/PSUManager)** by **[techwritescode](https://github.com/techwritescode)** — the CC0 PS2 save-container implementation used by RiptOPL release tooling to independently validate `APP_RIPTOPL.psu` and `APP_RIPTOPL-RA.psu`. The exact upstream core and license used by CI are preserved in `third_party/PSUManager/`.

<a name="source"></a>

## Source and licenses

Each channel includes a source snapshot, credits, licensing and the exact build manifest. Companion binaries retain their own licenses. Every loader embeds [usmb2](https://github.com/sahlberg/usmb2) by [Ronnie Sahlberg](https://github.com/sahlberg), used under the MIT licence, so every kit and bundle zip carries its licence, and each channel publishes the same file beside the standalone loader.

<a name="two-toolchains"></a>

<a name="four-flavours"></a>

<a name="pipeline"></a>

<a name="getting-started"></a>

<a name="archive-availability"></a>

<a name="ecosystem"></a>

**Detailed reference:** [Rolling release reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Release-Reference).

---

Source: [releases.html @ 71ce36f9f10d](https://github.com/NathanNeurotic/RiptOPL/blob/71ce36f9f10d8c463e58752bb5b487b8923dd48c/releases.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/releases.html).
