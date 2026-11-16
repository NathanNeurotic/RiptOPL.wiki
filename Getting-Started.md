**Special hardware?**

If you have a Sony PSX DESR recorder or an early Japanese PS2 with a PC CARD slot, review [PSX DVR](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR) and [PC CARD CompactFlash](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash) first. Both paths are experimental, and CompactFlash is implemented but awaits hardware validation.

# Getting Started

From nothing to your first game running — pick a storage device, place your files, enable the device, and launch. Follow the USB walk-through after your homebrew launcher is ready.

**Already installed RiptOPL?**

If `RIPTOPL.ELF` is already on your PS2 and booting, skip ahead to
[Pick a device](#pick-a-device). If you still need to get the ELF onto your console, start with
[Install \& First Boot](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation) first.

<a name="what-you-need"></a>

## What you need

- A PlayStation 2 (any model) or a backward-compatible PlayStation 3\.
- A way to launch homebrew ELFs — Free McBoot (FMCB), Free HD Boot (FHDB), a modchip, or equivalent.
- At least one storage option: USB drive, MMCE / MX4SIO SD card, iLink storage, SMB network share, or an internal HDD.
- A complete RiptOPL install kit — download `RIPTOPL-Korium-<version>.zip` (or `RIPTOPL-IncebtIon-<version>.zip`, or the RetroAchievements kit) from the [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases) page.
- At least one PS2 game image in ISO or ZSO format.

**Which release should I download?**

RiptOPL publishes three editions, each rebuilt from `rebuild/main` on every push: **Korium** (`rolling-korium`, the Korium Komblete theme), **IncebtIon** (`rolling-incebtion`, the IncebtIon theme) and **RetroAchievements** (`rolling-ra`, Korium or IncebtIon theme with the RA runtime). They are development builds and may occasionally be unstable. Each edition's install kit (`RIPTOPL-Korium-<version>.zip`, `RIPTOPL-IncebtIon-<version>.zip`, `RIPTOPL-RetroAchievements-<version>.zip`) contains the ready app `APPS/APP_RIPTOPL/`, its artwork, one canonical `POPS/` folder (every loose BDMA pair, including the iLink `.ilink` pair), `EMBER/`, and an extracted `neutrino/` folder. No duplicate release-root `POPSTARTER/` folder or embedded BDMA pair is used. Translations are the separate `RIPTOPL-LANGS-<version>.zip` asset. See [Releases](https://github.com/NathanNeurotic/RiptOPL/wiki/Releases) for details.



<a name="pick-a-device"></a>

## Pick a device

Choose a source that matches your hardware and game core:

| Device | What it needs | Where to go next |
| --- | --- | --- |
| **USB** | USB drive formatted FAT32 or exFAT, plugged into the PS2's USB port | [USB / MX4SIO / iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) |
| **MX4SIO** | MX4SIO adapter \+ SD card in the memory-card slot (FAT32 or exFAT) | [USB / MX4SIO / iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) |
| **MMCE** | SD2PSX, MemCard PRO2, or compatible MMCE device in the memory-card slot | [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE) |
| **iLink** | IEEE 1394 (FireWire) SBP2 storage device | [USB / MX4SIO / iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) |
| **SMB** | A network share on a PC or NAS (SMB2/3 or SMBv1: pick it with the **SMB Version** setting in Network; a new install starts on SMB2/3. The experimental Neutrino SMB path uses SMB 3.0 on port 445); PS2 needs a network adapter | [SMB](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#smb) |
| **NFS** | An NFS version 4.0 export on a PC or NAS, read-only unless **NFS Writes** is On; PS2 needs a network adapter. New, not tested on hardware | [NFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#nfs) |
| **Internal HDD (APA)** | Internal ATA HDD formatted with APA/PFS — classic PS2 HDD setup | [Internal HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD) |
| **Internal HDD (exFAT)** | Internal ATA HDD formatted exFAT — BDM path, same folder layout as USB | [Internal HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD) |
| **Network boot (UDPBD / UDPFS)** | PS2 network adapter \+ a PC running the server; Neutrino by default (UDPBD and UDPFS can also use the OPL core) | [Network](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) |

**Simplest first-time choice**

A USB drive is the fastest path to a first working game. Use FAT32 for files below 4 GiB, or exFAT for large single images, plug it in, and follow the steps below.

<a name="folder-structure"></a>

## The OPL folder structure

All folder-based devices — USB, MX4SIO, MMCE, iLink, SMB, and an exFAT HDD — share the same directory layout, at the root of the device (or inside a subfolder, if you set a prefix). **RiptOPL creates these folders automatically** the first time it boots and you enable a device — you do not need to create them by hand.

```
DVD/        PS2 DVD games (ISO or ZSO files)
CD/         PS2 CD games (ISO, ZSO — blue-bottom discs)
ART/        Cover art images (game-id_COV.png, game-id_ICO.png, etc.)
CFG/        Per-game configuration files (saved by OPL automatically)
VMC/        Virtual Memory Card images (8 MB – 64 MB .bin files)
THM/        Theme folders
LNG/        Translation files
CHT/        PS2RD cheat files (.cht)
IMG/         PS2RD prebuilt cheat image files (game-id.img)
APPS/       Homebrew ELF applications
```

**APA/PFS HDD is different**

An APA-formatted internal HDD stores games as HDLoader partitions, **not** as files in `DVD/` or `CD/`. The `CFG/`, `ART/`, `VMC/`, `THM/`, `CHT/`, `LNG/`, and `APPS/` folders still apply, but they live in the OPL data partition: at the root of `+OPL`, or in `OPL/` on `__common`. See [Internal HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD#apa-opl-partition) for how the partition is chosen.

### Supported game image formats

- **ISO** — standard disc image. Local FAT32 files must be below 4 GiB; exFAT permits larger files. SMB does not inherit the PS2 drive's FAT32 limit. See the source/core guides for restrictions.
- **ZSO** — compressed image for native OPL sources that support it; unavailable for HTTP and Neutrino. See [ZSO Format](https://github.com/NathanNeurotic/RiptOPL/wiki/ZSO).
- **USBExtreme / ul.\*** — split files for the native OPL core. Keep `ul.cfg` and every `ul.*` part at the library root, outside `CD/` and `DVD/`. See [USBExtreme setup](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink#usbextreme).
- **HDLoader partitions** — APA/PFS HDD only; installed with hdl-dump or OPL's NBD server.

<a name="walk-through"></a>

## Walk-through: USB to first launch

These steps use USB as the example — the pattern is identical for every folder-based device.

Paired emulator captures: Korium and IncebtIon Beta-4052, using the same non-bootable documentation samples. [Capture notes and artwork credits](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

[![Enable USB in Game Sources — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/game-sources.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/game-sources.png)

Enable USB in Game Sources — Korium

[![Enable USB in Game Sources — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/game-sources.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/game-sources.png)

Enable USB in Game Sources — IncebtIon

### 1\. Prepare the drive

Format your USB drive as **FAT32** (single files below 4 GiB; larger games need splitting) or **exFAT** (large single ISO files). Use the default allocation unit size when formatting exFAT. Create a `DVD` folder at the root of the drive (or let RiptOPL create it when you turn USB on in step 3), then copy your game ISO into it:

```
USB root
└── DVD/
    └── My Game Title.iso
```

For games larger than 4 GB on a FAT32 drive, use USBExtreme / USBUtil to split them into `ul.*` files plus `ul.cfg` at the library root instead. On exFAT you can use a plain ISO regardless of size.

### 2\. Plug in and boot RiptOPL

Connect the USB drive to the PS2's USB port, then launch `RIPTOPL.ELF` from your homebrew launcher (FMCB, FHDB, or equivalent). On a fresh install, RiptOPL boots to the main start menu (all storage backends ship off by default until enabled). The first boot also creates any missing OPL folders on the drive automatically.

### 3\. Enable USB in Game Sources

On a fresh install, enable your storage options under **Game Sources**:

1. Press **Start**, choose **Settings**, then open **Game Sources**.
2. Turn **USB** on, and set **BDM Devices Start Mode** to **Auto** (or **Manual**).
3. Press **OK** to return to the Settings screen, then choose **Save Changes**. The confirm button is **Cross**, or **Circle** on Japanese consoles; it is configurable, so follow the on-screen prompt.

The game list refreshes and your title should now appear in the active theme. Fresh settings use
`<OPL>`, 4:3 and Auto menu video mode. For an optional cover-art view, choose
**Coverflow**, **PSBBN Flow** or **Grid** under **Settings → Interface → Theme View** (or hold L3 on the main page), apply and save.
Enable Widescreen separately if you want 16:9. Existing saved settings override these defaults.

### 4\. Launch a test game

Select your game using the D-pad or left stick: up/down in the built-in OPL list, or left/right
in Coverflow or PSBBN Flow. R3 remains Favorite in either flow theme. See [PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow#psbbn-flow). Press the on-screen confirm button to launch it (**Cross**, or **Circle** on Japanese consoles).
OPL loads the game using its built-in OPL core by default. If the game boots successfully, you are done.

If the game freezes or does not boot, open **Game Settings** for that title (highlight it, press **Triangle**) and try enabling compatibility modes one at a time. See [Per-game Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings) for a full explanation of the compatibility flags.

### 5\. Save your settings

After a successful launch, go back to the main menu (press **Start**) and choose **Save Changes**. This writes `settings_riptopl.cfg` to your storage device so RiptOPL remembers your configuration on every subsequent boot.

<a name="config-location"></a>

**Where the config file lives**

RiptOPL's master settings use `settings_riptopl.cfg` (with migration from
`conf_riptopl.cfg`). That filename is separate from stock OPL's master config, but
`conf_network.cfg`, app lists, per-game configuration and support files can still be shared.
Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's own `OFAV`
format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if
you use them too. The settings home follows boot-directory discovery or **Custom Settings Path**;
do not assume it is always `mc0:/OPL/`.

Japanese game titles with English menus? See [Unicode game title activation](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Game-Titles).

<a name="next-steps"></a>

## Where to go next

You have a working game. Here are the most common things to set up next:

- [USB / MX4SIO / iLink Filesystem tips, fragmentation, large drives](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink)



- [MMCE SD2PSX and MemCard PRO2 setup](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE)



- [Internal HDD APA/PFS and exFAT HDD setup](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)



- [Network SMB, UDPFS and UDPBD over LAN](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)



- [Coverflow \& PSBBN Flow Choose a cover-art theme and learn its controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)



- [Per-game Settings Compat modes, Neutrino, VMC, cheats](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings)



- [PS1 Games POPSTARTER VCD setup](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)

**Can I use RiptOPL alongside stock OPL or wOPL on the same memory card?**

Yes, with shared-file precautions. See [where the config file lives](#config-location) above and [the settings-home reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation#config-file). Back up favorites before the one-way import.



**Do I need Neutrino to play games?**

No. RiptOPL ships with OPL's built-in core, which handles the vast majority of PS2 games without any extra setup. Neutrino is an optional external core you can assign per game for titles that benefit from it — for example, those that need its compatibility modes or network-boot features (UDPBD / UDPFS). See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino) for details. Current installable kits require the complete Neutrino bundle. Copy that folder to a supported location; the loose loader update does not install it.



**My game list is empty after enabling a device. What do I check?**

First confirm the game files are in the correct folder on the device: `DVD/` for DVD images, `CD/` for CD images. OPL is **case-sensitive** — `dvd` is not the same as `DVD`. Also check that the image extension is `.iso` or `.zso`, and that the drive is plugged in before RiptOPL boots. For FAT32 drives, games over 4 GB must be in USBExtreme format. See [Troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting) for further diagnostic steps.

---

Source: [getting-started.html @ b4dd92b5f119](https://github.com/NathanNeurotic/RiptOPL/blob/b4dd92b5f119d7047a616513a6b947ad9a0c87cf/getting-started.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/getting-started.html).
