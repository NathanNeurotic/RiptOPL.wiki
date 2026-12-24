# Install \& First Boot

The RiptOPL menu and OPL core are in `RIPTOPL.ELF`. Neutrino and PS1 launching also need their companion folders. Extract the installable package, choose a loader, and copy the files needed by your source/core.

<a name="what-is-riptopl-elf"></a>

## What is RIPTOPL.ELF?

RiptOPL is the C\+\+ rewrite of [Open PS2 Loader](https://github.com/ps2homebrew/Open-PS2-Loader),
built with one SDK, ps2build, into a single PS2 ELF. It is the main line of this project; the C codebase lives on as the
[legacy Open-PS2-Loader edition](https://github.com/NathanNeurotic/Open-PS2-Loader). The standard loader includes
GSM video-mode handling (including the forced-progressive 1080p mode), DS3/DS4 pad emulation (PADEMU), Virtual Memory Cards,
PS2RD cheats and parental controls in one file. **In-game screenshots (IGS) and right-to-left (RTL) language support are not in
the standard loader**; they belong to the `extras` configuration. USB DualSense support is the `ds5`
configuration. Ready-made loaders for both are in the RiptOPL channel's `RIPTOPL-VARIANTS-<version>.zip` (see
[Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases)). The 1080p picker is gated behind a triple confirmation, and holding **Triangle \+ Cross**
during console boot forces 480p for the menu only, on displays and connections that accept it.

**Private config, shared data**

RiptOPL's master settings use `settings_riptopl.cfg` (with migration from
`conf_riptopl.cfg`). That filename is separate from stock OPL's master config, but
`conf_network.cfg`, app lists, per-game configuration and support files can still be shared.
Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's own `OFAV`
format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if
you use them too. The settings home follows boot-directory discovery or **Custom Settings Path**;
do not assume it is always `mc0:/OPL/`.

<a name="release-channels"></a>

## Which package to install

- **Most installations:** download the recommended full `RIPTOPL-<version>.zip` kit from the [latest stable release](https://github.com/NathanNeurotic/RiptOPL/releases/latest). The [rolling build](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling) is for development testing.
- **[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) (experimental):** download the matching `RIPTOPL-RetroAchievements-<version>.zip` kit from the [latest stable release](https://github.com/NathanNeurotic/RiptOPL/releases/latest), or the [RetroAchievements rolling release](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra) for development testing. Follow the [RA setup guide](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements).
- **Smaller custom loader:** once the full kit is installed, use the [RiptOPLite picker](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases#riptoplite) to include only the optional features you need. USB and standard memory cards are always included.

Extract the kit to the root of your chosen device. The app is in `APPS/APP_RIPTOPL/` or `APPS/APP_RIPTOPL-RA/`. To install the app on a memory card, import the kit's matching `.psu` with a PS2 save manager. The PSU holds the app files. Put any companion folders required by your selected cores on supported storage.

**Updating an existing installation**

From a retired Korium, IncebtIon or RiptOPLLVM channel, install the current full kit once to move to the new channel. Back up your settings and saves. Copy updated `POPS/`, `EMBER/` and `neutrino/` files from the matching kit if you use those cores.

The standard RiptOPL and [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) main menus offer **Check for Updates** when launched from a memory card or USB/exFAT drive. You need internet access and the correct console clock. The updater checks the loader ELF against the published SHA-256. Companion updates come from the kit. See [Check for Updates](https://github.com/NathanNeurotic/RiptOPL/wiki/Check-For-Updates) for the SHA-256 verification and recovery steps.

**What is inside the install kit?**

Each full install kit contains:

- `APPS/APP_RIPTOPL/` (`APP_RIPTOPL-RA/` in the [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) kit): the ready-to-install app,
  `RIPTOPL.ELF` with its icons, `title.cfg` and music. Copy the folder into a device's `APPS/`.
- `APP_RIPTOPL.psu`: the same app as one memory-card save for a PS2 save manager. It holds only the app folder's own files.
- `ART/`: the app's matching artwork for the device's `ART/` folder.
- `POPS/`: the single folder for [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) support. It contains `POPSTARTER.ELF`, the SMB modules,
  `PATCH_5.BIN` and every loose BDMA `usbd.irx.*` / `usbhdfsd.irx.*` pair, including
  `.ilink` and [Okeanos](https://github.com/Okeanos86)'s `.udpfs` pair, plus optional `IPCONFIG.DAT` / `UDPFSCONFIG.DAT`
  examples and upstream notices. See [POPS UDPFS setup](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#pops-udpfs). No BDMA pair is embedded in
  `RIPTOPL.ELF`. Only `POPS.ELF`, Sony's PS1 emulator, is not distributed here.
- `EMBER/`: the bundled Ember PS1 core, unmodified and ready for your own BIOS and games.
- `neutrino/`: the official Neutrino release, extracted as a drag-and-drop folder (`neutrino.elf` \+
  `config/` \+ `modules/`) with RiptOPL's UDPFS config added
  (see [Credits](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits)). The [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) kit carries the [NULD (formerly ORBIT) Neutrino RA runtime v1.4](https://github.com/danielnuld/nuld/releases/tag/v1.4)
  instead (see [RetroAchievements](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements)); an ELF-only update does not install it. It is used by per-game Neutrino launching and
  **network boot (UDPBD/UDPFS)**. Copy the **whole folder**; see step 3 below.
- `BUILD-MANIFEST.json`, `LICENSE`, `CREDITS` and `README.md`.
- Five `.url` shortcuts: [PS2-Servers](https://github.com/NathanNeurotic/PS2-Servers),
  [udpfs-server](https://github.com/YouKnow-sys/udpfs-server),
  [OrbitPS2 Manager](https://github.com/Luden02/OrbitPS2-Manager),
  [OPL PS1 AIO Converter GUI](https://github.com/shaanhomebrew-cloud/OPL-PS1-AIO-Converter-GUI) and
  [PS2RD CHT Manager](https://github.com/TheRealNextria/PS2RD-CHT-Manager). The tools themselves are not embedded.
  The [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) kit adds a shortcut to the xeRAbora client.

Translations are a separate asset, `RIPTOPL-LANGS-<version>.zip` (see [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages)). Every channel
also publishes the loose loader, the app `.psu`, `RIPTOPL-src-<version>.zip` (the exact built commit),
`BUILD-MANIFEST.json` and `SHA256SUMS.txt`.



<a name="install"></a>

## Getting RIPTOPL.ELF onto your PS2

RiptOPL requires a way to boot unsigned ELFs on the PS2. The two most common are **FreeMcBoot (FMCB)** on a memory card and **FreeHDBoot (FHDB)** on an internal HDD; FreeDVDBoot is a separate disc-based entry point. Any method that can launch an ELF works.

### 1\. Download the package

Go to the [Releases page](https://github.com/NathanNeurotic/RiptOPL/releases), pick an [edition](#release-channels), and download its install kit: `RIPTOPL-<version>.zip` or `RIPTOPL-RetroAchievements-<version>.zip`. Unzip it locally.

### 2\. Copy the loader to your boot location

For the standard kit, the loader is `APPS/APP_RIPTOPL/RIPTOPL.ELF`. The simplest standard install is to copy the whole `APPS/APP_RIPTOPL/` folder into a device's `APPS/` or import `APP_RIPTOPL.psu` onto a memory card. For the [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) kit, use `APPS/APP_RIPTOPL-RA/RIPTOPL-RA.ELF`, the matching `APPS/APP_RIPTOPL-RA/` folder and `APP_RIPTOPL-RA.psu` instead. Point your launcher at the ELF from the package you downloaded. Where the ELF goes depends on your boot method:

- **FMCB** — copy `RIPTOPL.ELF` to a folder on a device that your launcher can access, such as a USB drive or memory card, then add a FMCB menu entry pointing to it. A common convention is `mass:/APPS/RIPTOPL/RIPTOPL.ELF` or `mc0:/RIPTOPL/RIPTOPL.ELF`.
- **FHDB** — copy into an HDD partition the same way FHDB expects its launch targets.
- **Other launchers** — place the ELF wherever that launcher is configured to find it; RiptOPL has no path requirements of its own.

The ELF filename itself does not matter to RiptOPL, only to your launcher's menu entry.

### 3\. (Optional) Place the Neutrino folder

Copy the bundled `neutrino/` folder (drag-and-drop: `neutrino.elf` \+ `config/` \+ `modules/`, with RiptOPL's UDPFS config added) to a location RiptOPL can keep available through the launch handoff. For ordinary non-MMCE setups, `mc0:/neutrino/` or `mc1:/neutrino/` is supported. **For MMCE games with GameID card switching, put the folder on the MMCE game device**: `mmce0:/neutrino/` / `mmce1:/neutrino/`, or under your configured MMCE Prefix Path. The automatic lookup probes the active game's prefix and device root before the memory cards. If Neutrino resolves from `mcN:` on the MMCE slot, RiptOPL shows a warning and sends the ID anyway, so the card switch can take the loader away before the handoff finishes. To use a copy anywhere else, set **Settings → PS2 Games → Neutrino → Neutrino Path** to its full path. See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino).

### 4\. Prepare your storage device

OPL expects a specific folder layout on whichever device(s) you plan to load games from. You do not need to create these by hand — RiptOPL auto-creates them once you enable that device — but it helps to know what they are:

```
DVD/      ← DVD5 and DVD9 ISO images
CD/       ← CD-based game images (blue-bottom discs)
ART/      ← cover art images
CFG/      ← per-game settings files
VMC/      ← Virtual Memory Card images
THM/      ← themes
LNG/      ← language / translation files (see Languages)
CHT/      ← PS2RD cheat files
APPS/     ← homebrew ELF files (see Apps)
```

For the **APA/PFS internal HDD**, a usable configured data partition takes priority, followed by existing `+OPL` (root), then `__common/OPL/`. No partition is created; see [HDD setup](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD#apa-opl-partition). For **exFAT HDD** (BDMAssault) and all other folder-based devices (USB, MMCE, MX4SIO, iLink, SMB), the folders live at the root of the device.

**Auto-creation on device enable**

When you enable a device mode in OPL settings and exit back to the game list, OPL automatically creates any missing folders on that device. Nothing is created on a fresh first boot, because every device ships off. You do not need to pre-create `DVD/`, `ART/`, etc. manually — just enable the device, save settings, and the directories will appear.

<a name="unicode-titles"></a>

## Optional: Unicode/Japanese game titles

For Japanese UTF-8 game titles with English menus, RiptOPL can load `font_CJK.ttf` from the same directory as `settings_riptopl.cfg`. Restart to enable. The font is user-supplied; read [the installation guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Game-Titles) for naming, builds and memory limits.

<a name="first-boot"></a>

## First boot walkthrough

### Launch RIPTOPL.ELF

Boot through FMCB, FHDB, or your chosen launcher. On a fresh install you land on the **start menu** — no game-list tabs exist yet, because every device ships off. Enable a device and its tab appears, drawn by the built-in `<OPL>` theme until you pick another (such as [Coverflow or PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)), once you have games in the right folders.

### Enable your device

Navigate to **Settings → Devices → Start modes**. Enable the storage device(s) you want to use. Nothing is on by default: turn **USB** on and set the BDM tab's start mode to **Manual** or **Auto**, then save. Games in `DVD/` and `CD/` appear after the first scan. For SMB, HDD, MMCE, MX4SIO, iLink, or network boot, enable the corresponding toggle and fill in any required details (IP address for SMB/network boot, etc.).

### Save settings

Go to **Settings → Save Changes** (or the equivalent save action in the settings screen). This writes `settings_riptopl.cfg` to the config path and auto-creates the device folders. From this point on, RiptOPL remembers your preferences across boots.

### Launch a game

Back on the main list, your games appear under the device tabs. Highlight a title and press the confirm button: **Cross**, or **Circle** on Japanese consoles. It is configurable, so follow the on-screen hints. The game boots via OPL's built-in core by default. To use Neutrino instead, open **Game Settings → Loader Core → Neutrino** for that title. See [Per-game Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings).

<a name="opinionated-defaults"></a>

## Fresh-start defaults

These are the values RiptOPL uses when no saved settings are found. Existing saved settings override them, and updating the ELF does not reset them. See
[Defaults](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Guide) for the full list and how to get the widescreen carousel look.

| Setting | Default | Where to change |
| --- | --- | --- |
| Menu aspect ratio | 4:3 (Widescreen off) | Display → Screen |
| Theme | \<OPL\> (built-in) | Theme \& Artwork → Theme |
| Theme View | Default (List for \<OPL\>); Coverflow, PSBBN Flow and Grid are optional views | Theme \& Artwork → Theme, or hold L3 |
| Cover Art | On | Theme \& Artwork → Artwork |
| Per-game background art | On | Theme \& Artwork → Artwork |
| Notifications (popups) | On | Display → Text |
| PS2 Logo | On | PS2 Games → Starting |
| Sound effects, boot sound, background music | Off (stored volume 90\) | Sound |
| Controller Vibration in Menus | Off | Controller |
| Confirm button | Cross; Circle on Japanese consoles | Controller |
| USB, iLink, MX4SIO, Internal HDD (exFAT) | Off | Devices → Start modes |
| Every start mode (HDD, MMCE, BDM devices, network, Apps, Favorites) | Off | Devices → Start modes |
| Video mode | Auto | Display → Screen (menu only) |
| Write Operations (rename, delete, VMC creation) | On | Devices → Drives |
| Show GameID Barcode (Pixel FX) | On (POPSTARTER only): PS1 half On, PS2 half Off | Display → Screen |
| Network Connectivity | Off | Devices → Start modes |

**Start modes**

A fresh install ships with every device **Off**, so no device tabs appear until you enable one under Settings → Devices. Once a device is enabled, pick its start mode: **Manual** keeps the tab visible and only populates the game list when you navigate to that tab and explicitly trigger a scan — no automatic background scanning on boot — while **Auto** scans that tab when OPL starts.

<a name="config-file"></a>

## Config file: settings\_riptopl.cfg

RiptOPL's master settings use `settings_riptopl.cfg` (with migration from
`conf_riptopl.cfg`). That filename is separate from stock OPL's master config, but
`conf_network.cfg`, app lists, per-game configuration and support files can still be shared.
Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's own `OFAV`
format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if
you use them too. The settings home follows boot-directory discovery or **Custom Settings Path**;
do not assume it is always `mc0:/OPL/`.

If you previously used an older RiptOPL build that saved as `conf_riptopl.cfg`, the new build automatically migrates your settings the next time it saves — you do not need to rename anything manually.

<a name="from-official-opl"></a>

### Coming from official OPL

RiptOPL does **not** read official OPL's `conf_opl.cfg` (changed 2026-10-29, [RiptOPL #190](https://github.com/NathanNeurotic/RiptOPL/pull/190)). When the place RiptOPL reads its settings from has no RiptOPL settings, it starts from its own defaults, even with official OPL's file beside it, and the first save writes `settings_riptopl.cfg`; official OPL's file is never written. The files the two loaders share, such as `conf_game.cfg`, `conf_network.cfg`, the apps list and last played, are still read, so after swapping `RIPTOPL.ELF` in for `OPNPS2LD.ELF` (in a PSBBN, OSDMenu or HDD-OSD launcher, or a plain memory card or USB install) the global game settings and the network setup carry over. Set the device start modes and menu options once in RiptOPL's [Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings) and save. NOT TESTED on hardware.

**Auto Loading** (a game started straight from PSBBN, OSDMenu or another launcher) reads the same settings
home as the menu, so global game settings apply the same way, and it starts the game on the core you chose: the game's own **Loader Core**, or the **Default Loader Core** when the game is set to Default, Neutrino included. If such a launch cannot go ahead, because the ISO
is missing or the device cannot be used, RiptOPL opens its menu instead of stopping on a black screen.

The config file is discovered and written in this priority order (first found wins on read; saves always go back to the same path it was read from):

- The folder `RIPTOPL.ELF` was launched from (its working directory) — this is the config home
- Only when the boot path cannot be determined does OPL fall back, in a fixed sequence, starting with the `config.path` redirect pointer file in the current working directory (the Krah bootstrap — it stores the directory of the last saved config and is rewritten on every save)
- then `mc0:` / `mc1:` explicitly, then the boot device (`mass:` or `hdd:`), then MMCE, then BDM devices, then the BDM/internal HDD (`hdd0:__common/OPL/`)

**Everything else** — cover art (`ART/`), themes (`THM/`), VMC images (`VMC/`), per-game config files (`CFG/`), and `favourites.bin` — lives in the shared `OPL/` folder structure and is read and written by any OPL-family build that understands those formats. RiptOPL will import an existing `favourites.bin` from wOPL or uOPL on first launch.

<a name="cover-art"></a>

## Cover art at a glance

All artwork lives in **one place**: the `ART/` folder on the device the item is on. There is
no second location and no fallback folder — if a cover is not appearing, the filename is what to check, not
the path.

Only the **key** — the part before the suffix — changes with the kind of item:

| Item | Key | Example |
| --- | --- | --- |
| PS2 game | The game ID | `ART/SLUS_012.34_COV.png` |
| PS1 game (VCD, POPSTARTER) | The VCD's name | `ART/Spyro 2 (Ripto's Rage)_COV.png` |
| PS1 game (Ember) | The PS1 disc ID | See [PS1 Games](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games) |
| App | The boot ELF filename | `ART/MYAPP.ELF_COV.png` |

The suffix says which image it is — `_COV` is the cover, `_SCR` and
`_SCR2` are screenshots, `_BG` a background, `_ICO` an icon. Which of them a
given theme actually draws is up to that theme; see [Theme Engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes) for authoring, and
[Coverflow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow) for what the optional carousel theme uses.

**Many small files can be slow to open**

On a slow device a folder of loose images costs one file open per cover. **Cover Art .tar Archive**
(*Settings → Theme \& Artwork → Artwork*, off by default) is an opt-in loader that also reads art from a single
`ART/art.tar` alongside the loose files. See the [Settings Reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings).

<a name="next-steps"></a>

## Next steps

- [Getting Started End-to-end first game guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Getting-Started)



- [USB / MX4SIO / iLink FAT32 \& exFAT mass devices](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)



- [Internal HDD APA/PFS \& exFAT (BDMA)](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)



- [Neutrino Core External core per-game \+ network boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)



- [Releases Editions, asset list, checksums](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases)



- [Settings Reference Every menu option explained](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings)

---

Source: [install.html @ 19392577b63c](https://github.com/NathanNeurotic/RiptOPL/blob/19392577b63c9cac3635349b785cf375ad8e7dad/install.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/install.html).
