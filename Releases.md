# Releases and packages

Three editions and five release channels, one SDK: ps2build. Every channel is rebuilt from
`rebuild/main` and verified before it is published; channels can briefly differ while builds run, so match source commits from each
release's notes or `BUILD-MANIFEST.json`. GCC builds the Korium, RetroAchievements, IncebtIon and
RiptOPLite channels; RiptOPLLVM is a separate LLVM/Clang pre-release.

<a name="recommended"></a>

**Which download do I want?**

Take the **full install kit** of one edition:
[`RIPTOPL-Korium-<version>.zip`](#how-to-pull), `RIPTOPL-IncebtIon-<version>.zip` or, for achievements,
`RIPTOPL-RetroAchievements-<version>.zip`. The Korium, RetroAchievements and IncebtIon release notes open with a **Recommended download** line
that links that kit. Everything else on a release is optional: a loader ELF to update an existing install, a memory-card PSU,
variant, debug and bug-report builds, RiptOPLite single-device loaders and the LLVM pre-release.

<a name="channels"></a>

## Editions and channels

| Edition | Channel | Contents |
| --- | --- | --- |
| Korium | [rolling-korium](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-korium) | Standard loader with Korium Komblete graphics and layout. Also carries the variant and debug builds. |
| RetroAchievements | [rolling-ra](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra) | Korium theme with the RetroAchievements runtime, the [NULD (formerly ORBIT) Neutrino RA runtime v1.2.12](https://github.com/danielnuld/nuld/releases/tag/v1.2.12) (in place of upstream Neutrino) and the xeRAbora client shortcut, plus the same kit built with the IncebtIon theme. |
| IncebtIon | [rolling-incebtion](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-incebtion) | Standard loader with the IncebtIon built-in theme. Also carries the variant and debug builds. GitHub marks this channel as Latest. |
| RiptOPLite | [rolling-lite](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-lite) | One Korium loader per game device (USB, MX4SIO, iLink, HDD, SMB, UDPBD, UDPFS, MMCE), smaller and with less to load at start-up, plus a RetroAchievements ZIP per device. No install kit: it goes onto an existing Korium or RetroAchievements install. See [RiptOPLite](#riptoplite). |
| RiptOPLLVM | [rolling-llvm](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-llvm) | rebuild/main built with the LLVM/Clang toolchain: Korium and Korium RetroAchievements kits, their ELFs, PSUs, variant, debug and bug-report builds, and every RiptOPLite build. No IncebtIon. Marked pre-release, never Latest. See [RiptOPLLVM](#riptopllvm). |

**Development builds**

Every channel is a development build. Publication checks the source commit, clean state, SDK consistency, file inventory and checksums, but a passing build does not mean it has been tested on your console, storage and settings. Check the release notes for the exact commit. Builds that are not published yet are in the [Rolling Release](https://github.com/NathanNeurotic/RiptOPL/actions/workflows/rolling-release.yml) runs as workflow artifacts.

<a name="rolling-assets"></a>

## What each channel carries

| Asset | What it is |
| --- | --- |
| `RIPTOPL-Korium-<version>.zip`, `RIPTOPL-IncebtIon-<version>.zip`, `RIPTOPL-RetroAchievements-<version>.zip` | The full install kit: `APPS/` with the ready app, matching `ART/`, the app PSU, `POPS/` with every BDMA pair, the licensed `EMBER/` core, the official Neutrino release as `neutrino/` with RiptOPL's UDPFS config and i.LINK pair (the [NULD (formerly ORBIT) Neutrino RA runtime v1.2.12](https://github.com/danielnuld/nuld/releases/tag/v1.2.12) in the RetroAchievements kits), external-tool shortcuts, license, credits, the usmb2 licence and build manifest. |
| `RIPTOPL.ELF` (`RIPTOPL-RA.ELF` in RetroAchievements) | The exact loader used in that kit, under a name and link that never change. Use it to update an existing install. |
| `APP_RIPTOPL.psu` (`APP_RIPTOPL-RA.psu`) | The app's own files as one memory-card save, for a PS2 save manager. |
| `RIPTOPL-LANGS-<version>.zip` | Every translation and the font its script needs, one folder per language. See [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages). |
| `RIPTOPL-src-<version>.zip` | Git's source archive of the exact built commit. |
| `LICENSE-USMB2.txt` | The MIT licence of [usmb2](https://github.com/sahlberg/usmb2), by [Ronnie Sahlberg](https://github.com/sahlberg), which every loader embeds for SMB2 browsing (see [SMB](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#smb)). The kit and every bundle zip below carry the same text. A `LICENSE-LIBSMB2.txt` still listed on a release is left over from builds before the switch to usmb2; the current loader does not contain libsmb2. |
| `BUILD-MANIFEST.json`, `SHA256SUMS.txt` | Build identity and asset checksums. |

Every channel carries extra builds, built with its own theme, each as one folder per configuration with its own `RIPTOPL.ELF` and manifest,
built from the same commit and SDK as the kit:

- **Korium** and **IncebtIon**: `RIPTOPL-VARIANTS-<version>.zip` with `pademu0` (pad emulation compiled out), `ds5`
  (USB DualSense), `extras` (in-game screenshots and right-to-left languages) and `extras_ds5`; and
  `RIPTOPL-DEBUG-<version>.zip` with every debug and diagnostic configuration (`dtl`, `diag`,
  `debug`, `debug_uart`, `ingame_debug`, `iopcore_debug`, `eesio_debug`,
  `ingame_debug_uart`, `iopcore_debug_uart`, `ingamediag`).
- **RetroAchievements**: `RIPTOPL-RA-VARIANTS-<version>.zip` with `pademu0`, and the IncebtIon-theme kit as
  `RIPTOPL-RetroAchievements-IncebtIon-<version>.zip`, `RIPTOPL-RA-IncebtIon.ELF`,
  `APP_RIPTOPL-RA-IncebtIon.psu` and `RIPTOPL-RA-VARIANTS-IncebtIon-<version>.zip`. Inside that kit the app is still `APP_RIPTOPL-RA`.

The **Korium** and **IncebtIon** channels also carry `RIPTOPL-BUGREPORT-<version>.zip`: their `diag` build before compression, with a README on what to send. See [Launch diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics-Guide#bug-report-build).

Standard kits never include RetroAchievements resources. No BIOS or Sony emulator file is distributed.

<a name="riptoplite"></a>

## RiptOPLite: one loader per game device

[rolling-lite](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-lite) is for consoles that play from one device only. Each build is the Korium edition with
that device's game drivers alone; the memory card (MMCE) and network modules stay in every build, and the RetroAchievements builds also
keep everything RetroAchievements uses on any device.

| Device | Korium | RetroAchievements |
| --- | --- | --- |
| USB | `RIPTOPLITE-USB.ELF` | `RIPTOPLITE-RA-USB-<version>.zip` |
| MX4SIO | `RIPTOPLITE-MX4SIO.ELF` | `RIPTOPLITE-RA-MX4SIO-<version>.zip` |
| iLink | `RIPTOPLITE-ILINK.ELF` | `RIPTOPLITE-RA-ILINK-<version>.zip` |
| HDD (APA, exFAT, DESR DVR) | `RIPTOPLITE-HDD.ELF` | `RIPTOPLITE-RA-HDD-<version>.zip` |
| SMB | `RIPTOPLITE-SMB.ELF` | `RIPTOPLITE-RA-SMB-<version>.zip` |
| UDPBD | `RIPTOPLITE-UDPBD.ELF` | `RIPTOPLITE-RA-UDPBD-<version>.zip` |
| UDPFS (Files and IMG) | `RIPTOPLITE-UDPFS.ELF` | `RIPTOPLITE-RA-UDPFS-<version>.zip` |
| MMCE | `RIPTOPLITE-MMCE.ELF` | `RIPTOPLITE-RA-MMCE-<version>.zip` |

HTTP and PC Card CF have no lite build. A Korium lite ELF replaces `RIPTOPL.ELF` in an existing Korium install and needs
nothing else. RetroAchievements needs files outside the loader (NULD's Neutrino RA runtime, formerly ORBIT), so each RA lite download is a ZIP with the
ELF, `neutrino/`, the xeRAbora shortcut, licences, manifest and a README saying where each goes. A lite loader shares the full
loader's settings file and leaves the device settings it has no drivers for unchanged; it cannot read settings from such a device, so keep them
on its own device, a memory card or a USB stick. The channel also carries `BUILD-MANIFEST.json`, `SHA256SUMS.txt` and
`LICENSE-USMB2.txt`. See [RIPTOPLITE.md](https://github.com/NathanNeurotic/RiptOPL/blob/5c8a22c92b47b0001afbf523cc2a7e2cb7a27379/docs/RIPTOPLITE.md).

<a name="riptopllvm"></a>

## RiptOPLLVM: the LLVM pre-release

[rolling-llvm](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-llvm) builds `rebuild/main` with the GCC channels' SDK pin, using
the pinned ps2build LLVM/Clang toolchain and matching LLVM ports; its notes name the commit it was built from. It carries `RIPTOPL-Korium-<version>.zip`,
`RIPTOPL-RetroAchievements-<version>.zip`, `RIPTOPL.ELF`, `RIPTOPL-RA.ELF`, both PSUs,
`RIPTOPL-VARIANTS`, `RIPTOPL-DEBUG`, `RIPTOPL-BUGREPORT` and `RIPTOPL-RA-VARIANTS` zips,
all sixteen RiptOPLite builds, separate Korium and RetroAchievements language packs (`RIPTOPL-LANGS`, `RIPTOPL-RA-LANGS`),
a source snapshot, one `BUILD-MANIFEST.json` for every LLVM build and `SHA256SUMS.txt`. Every manifest must show
`compiler: llvm` before it publishes. It replaces no GCC asset or tag. Start with the GCC kits unless you want to test LLVM:
it has not been shown to behave the same as GCC on hardware.

<a name="install"></a>

## Installing

Use the edition's full install ZIP, extract it to the device root, and launch its app from `APPS/`. The accompanying PSU contains only the app and its direct metadata files for memory-card installation. Keep the bundled POPS, EMBER and neutrino folders beside APPS when using those cores; supply your own required BIOS/emulator components. See [Installation](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation) and [PS1 games](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games).

<a name="identity"></a>

## Identify a tested build

Report the edition, source commit, SDK component versions and compiler from `BUILD-MANIFEST.json`, plus your hardware, storage backend and relevant settings. Verify downloads against `SHA256SUMS.txt`. The in-loader version names the edition, and any nonstandard configuration. The older ps2dev/official pinned and rolling SDK flavours belong to the [legacy Open-PS2-Loader edition's release history](https://github.com/NathanNeurotic/Open-PS2-Loader/releases); they are not built here.

<a name="how-to-pull"></a>

## Stable download links

Every ZIP name ends with the build version, for example `RIPTOPL-Korium-v1.2.0-Beta-4229.zip`, and the release notes name that version at the top, so a download always says which build it is. The loader ELF, the app `.psu`, `LICENSE-USMB2.txt`, `BUILD-MANIFEST.json` and `SHA256SUMS.txt` keep fixed names, so these links always fetch the newest published build of that edition:

| Edition | Install kit | Loader only |
| --- | --- | --- |
| Korium | [`rolling-korium`](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-korium) → `RIPTOPL-Korium-<version>.zip` | [`RIPTOPL.ELF`](https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-korium/RIPTOPL.ELF) |
| IncebtIon | [`rolling-incebtion`](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-incebtion) → `RIPTOPL-IncebtIon-<version>.zip` | [`RIPTOPL.ELF`](https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-incebtion/RIPTOPL.ELF) |
| RetroAchievements | [`rolling-ra`](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra) → `RIPTOPL-RetroAchievements-<version>.zip` | [`RIPTOPL-RA.ELF`](https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-ra/RIPTOPL-RA.ELF) |
| RetroAchievements, IncebtIon theme | [`rolling-ra`](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra) → `RIPTOPL-RetroAchievements-IncebtIon-<version>.zip` | [`RIPTOPL-RA-IncebtIon.ELF`](https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-ra/RIPTOPL-RA-IncebtIon.ELF) |
| RiptOPLite | [`rolling-lite`](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-lite) → `RIPTOPLITE-RA-<DEVICE>-<version>.zip` (RA only) | `RIPTOPLITE-<DEVICE>.ELF` (fixed name, same `download/rolling-lite/` path) |
| RiptOPLLVM | [`rolling-llvm`](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-llvm) → `RIPTOPL-Korium-<version>.zip`, `RIPTOPL-RetroAchievements-<version>.zip` | [`RIPTOPL.ELF`](https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-llvm/RIPTOPL.ELF), [`RIPTOPL-RA.ELF`](https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-llvm/RIPTOPL-RA.ELF) |

For a script, fetch `SHA256SUMS.txt` from the channel, read the kit's current name from it and check the download against it, for example

```
curl -LO https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-korium/SHA256SUMS.txt
kit=$(grep -o 'RIPTOPL-Korium-v[^ ]*\.zip' SHA256SUMS.txt)
curl -LO "https://github.com/NathanNeurotic/RiptOPL/releases/download/rolling-korium/$kit"
sha256sum -c --ignore-missing SHA256SUMS.txt
```

<a name="bundled-neutrino"></a>

## Bundled Neutrino core

The Korium and IncebtIon kits carry the newest build of [ps2max32/neutrino](https://github.com/ps2max32/neutrino/releases)'s
`latest` development release at the time the kit was built (each channel's release notes name the included build, for example `v1.8.0-61-g7be8de2`), unmodified apart from RiptOPL's UDPFS config and i.LINK pair
(see [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)). It is newer than Neutrino v1.8.0, which is what text cheats under Neutrino need
(see [Cheats](https://github.com/NathanNeurotic/RiptOPL/wiki/Cheats#neutrino)). The RetroAchievements kits carry the [NULD (formerly ORBIT) Neutrino RA runtime v1.2.12](https://github.com/danielnuld/nuld/releases/tag/v1.2.12) instead, which is built on
Neutrino v1.8.0 (see [RetroAchievements](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)). An ELF-only update never changes the
`neutrino/` folder; copy it from the kit when the release notes say it changed.

<a name="test-artifacts"></a>

## Download a PR or Actions test build

A test build belongs to one GitHub Actions run and commit, separate from the release channels. Open the run you were given,
check its commit, sign in to GitHub and download the requested ZIP under **Artifacts**: `release-<edition>` is a
complete install kit, `variant-<edition>-<configuration>` is one configuration's ELF, manifest, licences and `CREDITS`,
and `lite-<device>` or `lite_ra-<device>` is one RiptOPLite build. The [RiptOPLLVM](https://github.com/NathanNeurotic/RiptOPL/actions/workflows/rolling-llvm.yml)
workflow has its own runs. Artifacts
expire; an expired one needs a new run. See [Test builds](https://github.com/NathanNeurotic/RiptOPL/wiki/Test-Builds)
for every artifact name and what a useful report contains.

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
python tools/build_edition.py korium
python tools/build_edition.py korium --configuration extras
```

The editions are `korium`, `ra`, `incebtion` and `ra_incebtion`, and
`lite` and `lite_ra` with `--device <device>` for RiptOPLite. Add `--toolchain llvm` for an LLVM build. See
[ROLLING\_RELEASE.md](https://github.com/NathanNeurotic/RiptOPL/wiki/Release-Reference) and
[Build configurations](https://github.com/NathanNeurotic/RiptOPL/wiki/Build-Configurations).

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

Source: [releases.html @ 626e3c3adfe3](https://github.com/NathanNeurotic/RiptOPL/blob/626e3c3adfe374bd24bb03b14cdf8f123a62f712/releases.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/releases.html).
