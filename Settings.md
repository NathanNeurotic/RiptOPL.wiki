**Experimental hardware features**

The [PSX DVR ISO reader](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR) (DESR hardware gating plus an opt-in switch) and [PC CARD CompactFlash](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash) for early Japanese PS2 consoles are in every edition. Both switches default to Off and neither has been tested on real hardware.

# Settings Reference

Every settings screen in RiptOPL, in the order the loader shows them. Each table lists the
rows exactly as they are labelled on screen, with their values and what they do. Rows that open another
screen are marked **\[sub-screen\]**. Per-game options are on the
[Per-game Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings) page.

**Where settings live**

RiptOPL's master settings use `settings_riptopl.cfg` (with migration from
`conf_riptopl.cfg`). That filename is separate from stock OPL's master config, but
`conf_network.cfg`, app lists, per-game configuration and support files can still be shared.
Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's own `OFAV`
format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if
you use them too. The settings home follows boot-directory discovery or **Custom Settings Path**;
do not assume it is always `mc0:/OPL/`.

**i Page return retention**

Opening Start or Settings remembers the game/source page you paused on. Returning keeps that page
selected while it is still visible; RiptOPL falls back to the first visible page only when the old
page was disabled or removed.

<a name="settings-index"></a>

## The Settings screen

**Settings** on the Start menu opens a screen titled **Settings** that lists nine pages, then
**Save Changes**.

Captured in PCSX2 using a sample library. [Capture details and artwork credits](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

[![Settings categories](https://nathanneurotic.github.io/RiptOPL/assets/ui/settings-overview.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/settings-overview.png)

Settings categories

| Page | What is on it |
| --- | --- |
| [Game Sources](#game-sources) | Which devices are enabled and how each one starts; MMCE Settings |
| [General \& System](#general-settings) | Last-played, folders, IGR path, settings home, Write Operations, the parental lock, prefix paths, caches |
| [Language](#language-settings) | Menu language and the separate OSD defaults handed to games |
| [Network](#network-settings) | Protocol, the PS2's address, the SMB and HTTP servers, POPSTARTER's network files |
| [Interface](#display-settings) | Library behaviour, font size, button legend and menu video |
| [Theme Settings](#theme-settings) | Theme, layout, artwork, colours and button glyphs |
| [Game Launching](#game-launching) | PS2 logo, default core, GSM defaults, Neutrino defaults |
| [PS Emulation Settings](#vcd-settings) | POPSTARTER and Ember, the PS1 list, BDMA driver equip |
| [Controller Settings](#controller-settings) | Scrolling, confirm button, stick sensitivity, menu vibration, pad emulation |
| [Audio Settings](#audio-settings) | Sound effects, boot sound, background music |

- **Cross** opens a page. On a page, **L1** and **R1** move to the previous and next page
  (wrapping round), and **OK** or **Cancel** return to the Index.
- **Save Changes** writes everything to storage. Leaving the Index with **Circle** or
  **Start** after changing something asks whether to save first.

<a name="device-settings"></a>



<a name="game-sources"></a>

## Game Sources

Which storage devices are enabled, and when each one starts. Every device ships **Off**, so a first
boot lands on the Start menu with no tabs: enable exactly the devices your console has. The network
protocol and addresses are on the [Network](#network-settings) page; prefix paths and cache
sizes are on [General \& System](#general-settings).

[![Game Sources](https://nathanneurotic.github.io/RiptOPL/assets/ui/game-sources.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/game-sources.png)

Game Sources

<a name="device-enable-modes"></a>

### Devices and start modes

| Option | Values | Description |
| --- | --- | --- |
| Default Menu | BDM Games / ETH Games / HDD Games / Apps / MMCE / Favorites | Which tab is shown first on boot. Default *Apps*. *ETH Games* means the network: it opens whichever page the chosen *Protocol* puts its games on (the UDPFS or HTTP page, or for UDPBD / UDPFS IMG the network drive's page if it has attached by the time the menu appears). |
| HDD (APA) Start Mode | Off / Manual / Auto | OPL's native APA/PFS HDD mode. Coexists with *Internal HDD (exFAT)*: one shared `ata_bd` stack serves both, and each drive is matched by its partition layout at mount time (APA is refused on an MBR/GPT/exFAT disk). See [Internal HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD). |
| MMCE Start Mode | Off / Manual / Auto | Startup mode for MMCE (SD2PSX / MemCard PRO2) game loading. See [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE). |
| MMCE Settings | \[sub-screen\] | Slot, IGR bootcard, GameID and timing options for MMCE. See [MMCE Settings](#mmce-settings) below. |
| BDM Devices Start Mode | Off / Manual / Auto | Startup mode for the Block Device Manager, which serves the four rows below. *Auto* starts immediately; *Manual* waits until you open the tab; *Off* registers no mass-device tab at all. |
| Internal HDD (exFAT) | Off / On | The internal HDD formatted exFAT (MBR or GPT), mounted through BDM as an **HDD Games** tab. See [Internal HDD](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD#exfat-bdm). |
| USB | Off / On | The USB mass-storage driver. See [USB / MX4SIO / iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink). |
| MX4SIO | Off / On | The MX4SIO SD-card adapter driver. |
| iLink | Off / On | The iLink (IEEE 1394\) mass-storage driver. |
| Network Connectivity | Off / Manual / Auto | Whether and when the network stack starts. *Off* (the default) leaves the network adapter alone; *Manual* waits until you open the tab; *Auto* starts immediately. What it connects to is the *Protocol* row below it. |
| Protocol | SMB / UDPFS / UDPBD / HTTP | Indented under Network Connectivity. The same setting as [Network → Protocol](#network-settings): changing it on either page changes both. Greyed while Connectivity is *Off*; the protocol you chose is kept and comes back when you turn Connectivity on again. *Access* (Files / IMG) stays on the Network page. |
| Applications Page Start Mode | Off / Manual / Auto | Startup mode for the Apps tab. See [Apps](https://github.com/NathanNeurotic/RiptOPL/wiki/Apps). |
| Favorites Page Start Mode | Off / Manual / Auto | Startup mode for the Favorites tab. *Off* hides the tab. See [Favorites](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites). |
| All Games List | Off / On | Off by default. The Favorites page becomes **All Games**: one list of every started device's PS2 games, PS1 games and apps. Device tabs whose games are on it step aside; a title on two devices shows each device's name. L3 cycles All, PS2, PS1, Apps, Favorites and Recent. Works with Favorites Page Start Mode Off. See [Game Library](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library). |
| Show Hidden Games | Off / On | Off by default. Lists the games hidden with **Hide Game**, so one can be shown again from its game menu. Each device keeps its own `hidden.txt`. See [Game Library](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library#hide-game). |

<a name="mmce-settings"></a>

### MMCE Settings

Opened from **MMCE Settings** on Game Sources. Settings for SD2PSX / MemCard PRO2 adapters; see
[MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE) for full detail.

| Option | Values | Description |
| --- | --- | --- |
| IGR Bootcard Slot(s) | NONE / 0 / 1 / BOTH | Slot(s) sent the "switch to bootcard" command on an in-game reset. See [In-Game Reset](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset). |
| Send GameID on Launch | Off / 0 / 1 / Both | Choose the card that receives the Game ID independently of the device that holds the game. 0 is physical Slot 1 and 1 is physical Slot 2\. See [MMCE](https://github.com/NathanNeurotic/RiptOPL/wiki/MMCE#gameid-wait). |
| Wait cycles after /ACK low | 0–5 | Extra wait cycles after the /ACK signal goes low. Lower values may improve performance but can make some adapters unstable. |
| Use timeout alarms | OFF / ON | MMCE timeout alarms. Off may help performance, but a timeout then freezes instead of failing cleanly. |
| MMCE Prefix Path | text (path) | Subfolder on the MMCE card that holds the OPL folder tree, instead of the card root. |

<a name="general-settings"></a>

## General \& System

Open **Date and Time** in the main menu, directly below **Check for Updates**. Enter the time manually or choose **Set from Internet**. The manual editor uses the console’s time zone and daylight-saving setting. Check for Updates offers to open it when the clock is unset.

One page: general behaviour first, then Write Operations and the parental lock, then prefix paths and
cache sizes.

| Option | Values | Description |
| --- | --- | --- |
| Remember Last Played Game | Off / On | Pre-selects the last launched game on the next boot. Off by default. |
| Auto Start | 0–9 (seconds) | Launches the last played game after this many seconds. Shown only when *Remember Last Played Game* is on; 0 disables the countdown. |
| Browse Folders in Game List | Off / On | Shows subfolders of `CD/` and `DVD/` as browsable entries. Off by default, and **not supported on every device**; see [Folder browsing](#folder-browsing). |
| IGR Path | text (path) | An ELF to boot after an in-game reset, instead of exiting to the PS2 browser; give it RiptOPL's own ELF to come back to RiptOPL. Keep it on the memory card (`mc0:`/`mc1:`) or a FAT32 USB drive (`mass:/…`): the post-reset loader cannot reach MMCE, so for MMCE chain through a memory-card loader such as PS2BBL. A USB path needs `USBD.IRX` and `USBHDFSD.IRX` in the card's `SYS-CONF` folder; if they are missing, RiptOPL offers to copy them the first time you launch a game on the OPL core from the menu (Auto Loading launches can't ask), and without them the reset drops to the PS2 browser. See [In-Game Reset](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset#where-reset-goes). |
| Exit To | PS2 Browser / OSDSYS (Skip Update) / OSDSYS (With Update) / BOOT2.ELF / BOOT.ELF | Controls the main menu’s Exit. OSDSYS (With Update) is the default. A BOOT choice searches `mc0:/BOOT/` then `mc1:/BOOT/` for the named ELF. If neither has the file, RiptOPL opens the PS2 Browser. See the [settings reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings-Map#general--system) for FMCB behavior. |
| Custom Settings Path | text (path) | Saves settings to a folder you choose, for example `mass0:/OPL`. Blank uses the folder RiptOPL booted from. The device is loaded on demand, so it need not be mounted when you type the path. |
| GSM Defaults (All Games) | \[sub-screen\] | The global GSM video settings every game inherits unless it sets its own. Also on Interface and Game Launching. See [GSM Video Modes](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM). |
| Write Operations | Off / On | Allows RiptOPL to rename and delete titles and create VMC images. On by default. It never allows edits to an APA partition table; see [Disk safety](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD#disk-safety). |
| Parental Lock Password | text (password) | Blank disables the lock. See [Parental lock](#parental-lock) below. |
| Debug Colors | Off / On | Coloured debug overlays, for developers. Off by default. |
| BDM Prefix Path | text (path) | Subfolder that holds the OPL folder tree on BDM devices (USB, MX4SIO, iLink, exFAT HDD), instead of the drive root. See [BDM Prefix](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink#prefix). |
| ETH Prefix Path | text (path) | The same for an SMB share or an NFS export. See [SMB](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#smb) and [NFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#nfs). |
| HDD Spindown | 0–20 (minutes) | Spins the internal HDD down after this many idle minutes. 0 disables it. Default 20\. |
| Cache Game List (HDD APA) | Off / On | Caches the APA HDD game list to speed up later scans. Off by default. |
| BDM Cache | 0–32 | Read-ahead cache size in sectors for BDM devices. Default 16\. Larger values can smooth streaming but use more IOP RAM. |
| HDD Cache | 0–32 | Read-ahead cache size for the APA HDD. Default 8\. |
| SMB Cache | 0–32 | Read-ahead cache size for SMB. Default 16\. |

<a name="prefix-paths"></a>

<a name="cache-storage"></a>



<a name="folder-browsing"></a>

### Folder browsing

With **Browse Folders in Game List** on, subfolders of `CD/` and `DVD/` appear in
the list as browsable entries instead of the loader flattening everything into one long list. It is
**off by default**.

- Folder rows sort to the **top** of the list, ahead of games, and are drawn with a trailing
  `/`. Within each group, entries sort by title.
- **Select** opens a folder; the **cancel** button goes back up a level. (Which face button that is
  depends on your Select button setting — see [Controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls).)
- A folder row has no info page and no per-game settings, so Square and Triangle do nothing on one.

**Supported devices only**

Folder browsing works on **BDM devices** (USB, MX4SIO, iLink, exFAT HDD and network-backed BDM slots), **MMCE**, and
**UDPFS in Files mode**. It does **not** apply to the APA/PFS HDD or the PS1/VCD list, which do not scan
a `CD`/`DVD` directory tree at all, **SMB is not
supported yet** — its paths use a different separator and it is deliberately deferred. Turning the setting
on simply has no effect on those pages.

<a name="parental-lock"></a>

### Parental lock

Set a password in **Parental Lock Password** and save. Leave the field blank to disable the lock. An
invalid password, such as the master override itself, is rejected.

<a name="parental-lock-behaviour"></a>

### What the lock actually gates

The master password guards **configuration and destructive actions**. Individual PS2 games can additionally require it at launch. The configuration gate protects:

- **Settings** and the per-game / per-app settings screens (Triangle on a title)
- **Rename** and **Delete** on a game entry
- **Network compatibility update** and **Start NBD Server**

**Lock an individual PS2 game**

Enable **Parental Lock** in that game's Compatibility settings and save. Each launch requires a fresh password, including Favorites and remembered launches. Unmarked games remain launchable. Test Changes and saving/removing a stored game lock also enforce authorization. See [per-game locks](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings#parental-lock).

<a name="parental-lock-usage"></a>

### Setting, using and clearing it

**To set one**, enter a password in the field above and save. **To remove one**, clear the field and
save — RiptOPL confirms with *"Parental lock disabled."*

**Entering the correct password** unlocks for the rest of the session: RiptOPL stops asking until the
next restart, so you are not re-prompted between one settings screen and the next.

**The master override *disables* the lock, it does not just unlock it**

Entering the master override at the prompt does not grant one-time access — it deletes the stored password
and writes the config immediately, showing *"Parental lock disabled."* After that there is no lock at
all until you set a new one. The master password also cannot be chosen as your own: trying to set it is
rejected with *"Error \- this password cannot be used."*

<a name="language-settings"></a>

## Language

One page for RiptOPL's menu language and the separate game-facing OSD defaults. Back and L1/R1 keep edits active; choose **Save Changes** on the Settings index to retain them after restarting.

| Option | Values | Description |
| --- | --- | --- |
| Language | *installed languages* | Changes RiptOPL's menus. English is built in; install extra `lang_*.lng` files and any matching fonts as described in [Languages](https://github.com/NathanNeurotic/RiptOPL/wiki/Languages). |
| OSD Defaults | \[sub-screen\] | Console language, screen size and video output handed to games by the OPL core. Per-game overrides remain in each game's settings. |

<a name="osd-settings"></a>

### OSD Settings

The PS2 system configuration a game sees as it boots: its language, screen size and video mode. Open it
globally from **Settings → Language → OSD Defaults**, or for one game from **OSD Settings** in the Triangle menu.
It does not change RiptOPL's menu language or the console's saved OSDSYS settings. This is an OPL core feature. See [Per-game Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings#osd-language).

| Option | Values | Description |
| --- | --- | --- |
| Settings Mode | Global / Per Game | Whether this game uses the global OSD settings or its own. Fixed to global when opened from OSD Defaults. |
| Enable | Off / On | Applies the overrides below. When off, the console's own settings are used. |
| OSD Language | Japanese / English / French / Spanish / German / Italian / Dutch / Portuguese / System Default | The language written into the system configuration handed to the game. |
| Screen Size | 4:3 / Full Screen / 16:9 / System Default | The TV aspect ratio handed to the game. |
| Video Mode | RGB / Y Cb/Pb Cr/Pr / System Default | The video output mode handed to the game. |

<a name="network-settings"></a>

## Network

What the network stack connects to. Whether it starts at all is **Network Connectivity** on
[Game Sources](#game-sources). Rows that do not apply to the selected protocol are greyed or
hidden.

<a name="network-ps2-ip"></a>

### Protocol and PS2 address

| Option | Values | Description |
| --- | --- | --- |
| Protocol | SMB / UDPFS / UDPBD / HTTP / NFS | Also shown, indented under Network Connectivity, on [Game Sources](#game-sources); it is one setting. Only one protocol can own the network adapter in a session. First activation can start live; changing an already loaded protocol needs a restart. UDPFS and UDPBD need a static PS2 IP. See [Network](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot) and [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP). |
| Access | Files / IMG | *Files* serves loose ISOs from a folder (`-bsd=udpfs`); *IMG* serves a disk image as a block device (`-bsd=udpfsbd`). Only UDPFS lets you choose: SMB, HTTP and NFS lock it to *Files*, UDPBD to *IMG*. |
| SMB Version | SMBv1 / SMB2/3 | Which SMB dialect OPL's core speaks, for browsing and in game. A new install starts on *SMB2/3*, which means SMB 2.0.2 or 2.1, with an unsigned SMB 3.0 fallback; a settings file from before this row keeps *SMBv1*. Greyed unless *Protocol* is SMB, but the value is kept. Changing it while an SMB driver is loaded offers a restart. Neutrino's experimental SMB path uses SMB 3.0 instead. See [SMB Version](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#smb-version). |
| Advanced Options | Off / On | Makes *Ethernet Link Mode* and the SMB *Port* editable. On by default in RiptOPL. |
| Ethernet Link Mode | Auto / 100Mbit Full-duplex / 100Mbit Half-duplex / 10Mbit Full-duplex / 10Mbit Half-duplex | Forces a link speed and duplex. *Auto* negotiates. |
| IP Address Type | Static / DHCP | How the PS2 gets its address. **UDPBD and UDPFS require Static**: they do not use the SMB stack, so DHCP is never resolved for them. While either is the Protocol, this row is locked to Static with the address fields enabled; your DHCP choice is kept as the SMB/NFS/HTTP preference and comes back when you switch protocol. |
| IP Address | four octets | The PS2's static IP address. |
| Mask | four octets | Subnet mask. |
| Gateway | four octets | Default gateway. |
| DNS Server | four octets | DNS server address. |

<a name="network-smb"></a>

### SMB Server (NFS Server)

While **Protocol** is NFS this section is headed **\- NFS Server \-** and shows only Address Type and
Address, then **NFS Export** and **NFS Writes**: NFS has no port, user or password.

| Option | Values | Description |
| --- | --- | --- |
| Address Type | IP / NetBIOS | Whether the server is addressed by IP or by NetBIOS name. |
| Address | text or four octets | Server IP or NetBIOS hostname. |
| Port | 0–65535 (default 445\) | SMB port. A new install starts on `445`, the standard port Windows, Samba and NAS shares use; a saved port is kept. The server and client must match. [PS2 Servers](https://github.com/NathanNeurotic/PS2-Servers) defaults to `1445` on its SMBv2 and SMBv3 cards and `1025` on its desktop SMBv1 card; enter the value its launcher displays. |
| Share | text (default `games`) | Share name on the server. With SMB Version on SMBv1, leave blank to list available shares; SMB2/3 cannot list shares, so type the name. |
| User | text (default `guest`) | SMB username. |
| Password | text | SMB password. Leave blank for guest authentication. |
| Ember Share | text | SMB only, optional: a second share on the same server (with the same User and Password) holding `EMBER/` and its `ART/`, mounted as `smb1:`. Blank keeps Ember games on Share; POPSTARTER always uses Share. |
| NFS Export | text (default `/`) | NFS only: the exported folder, for example `/srv/ps2`, or `/` for the whole server. NFS version 4.0 on TCP 2049\. See [NFS](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot#nfs). |
| Ember Export | text | NFS only, optional: a second export holding `EMBER/` and its `ART/`, as `/export` on the same server or `server:/export` on another. Blank keeps Ember games on NFS Export. |
| NFS Writes | Off / On | NFS only. *Off* (the default): read only, no Rename or Delete, no VMC on the export, game settings kept next to RiptOPL's own. *On*: writes where the server allows them. |

<a name="http-settings"></a>

### HTTP server

Shown only when **Protocol** is HTTP: **HTTP server** (IP), **HTTP port** (default 1100),
**HTTP base path** (default `/`) and **Test HTTP server**. They are separate from the SMB
fields, so pointing HTTP elsewhere never changes SMB. See [HTTP](https://github.com/NathanNeurotic/RiptOPL/wiki/HTTP).

<a name="network-retroachievements"></a>

### [RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/))

In the [RetroAchievements](https://github.com/NathanNeurotic/RiptOPL/wiki/RetroAchievements) build only, this page ends with
**[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) telemetry** and **[RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) badges**. They are shown whatever the
Protocol is: telemetry uses the network driver the game launch loads, not the menu's.

<a name="pops-network-settings"></a>

### POPSTARTER Network Settings

The **POPSTARTER Network Settings** row (also on [PS Emulation Settings](#vcd-settings))
opens POPSTARTER's own network files, `IPCONFIG.DAT` and `SMBCONFIG.DAT`, which PS1
games over SMB need. They are not RiptOPL's settings.

- The screen shows what those files contain. If none were found, it says so and leaves the fields blank.
- **Import from SMB POPS Directory** reads both files from the connected share's `POPS`
  folder. Nothing is written until you press OK.
- The fields are the PS2's IP address type, IP, mask and gateway, then the SMB server's address, port,
  share, user and password.
- OK writes only what you actually changed. On a first setup, with neither file on the card, saving the SMB values writes `IPCONFIG.DAT` too, as DHCP unless a complete static IP is entered.

**i Apply and reconnect immediately**

Confirming the Network
page applies the current values and begins a fresh SMB connection attempt immediately;
the explicit **Reconnect** action does the same without leaving the page. If the network page
already shows a failed connection, **Select / Refresh** retries it there, without reopening
settings or saving the whole configuration.

<a name="display-settings"></a>

## Interface

Controls what the library shows, menu readability, and video output.

[![Interface settings](https://nathanneurotic.github.io/RiptOPL/assets/ui/interface-settings.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/interface-settings.png)

Interface settings

| Option | Values | Description |
| --- | --- | --- |
| PS2/PS1 Game Display | Both (L3) / Mixed / PS2 / PS1 | *Both (L3)* keeps separate PS2 and PS1 pages toggled with L3. *Mixed* combines them and L3 cycles Mixed / PS2 / PS1. *PS2* or *PS1* fixes the filter to that type. APPS and Favorites use their own rules. See [PS1 Games](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games). |
| Applications Display | Mixed / Apps / PS1ELF (L3) | *Mixed* shows every ELF in one APPS list with L3 disabled. *Apps / PS1ELF (L3)* moves titles containing `[PS1]` to a second L3 page; launch behaviour is unchanged. |
| Video Mode | Auto / PAL / NTSC / … | Output mode for the **menu**. *Auto* follows the console. Besides the standard interlaced and progressive modes the list has the sharper 704-wide *HIRES* modes (the interlaced ones keep the menu inside a 4:3 safe area), 720p and 1080i (always 16:9), and 224p/256p. The two *FLICKER-FREE* 640-wide modes send the same 480i/576i signal but show the same lines in both fields, so thin lines and font edges stop strobing on a CRT, at the cost of half the vertical detail; the three *HIRES, FLICKER FILTER* modes at the end of the list instead show each line mixed half-and-half with the one below, keeping the full detail (new, not tested on hardware). H-POS, V-POS and Overscan are kept for each mode. After a change, **hold** Accept to keep the new mode; a tap does nothing, and Back or 10 seconds restores the old one (see [Keeping a new video mode](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls#keep-video-mode)). Games use GSM instead; see [GSM Video Modes](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM). |
| <a name="library-row"></a>Library | Pages / All Games List | *Pages* keeps a tab for every device; *All Games List* puts the games of every started device on one page. It works with every view and is the same `all_games` setting as **Game Sources → All Games List**. See [Game Library](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library#all-games-list). [RiptOPL #199](https://github.com/NathanNeurotic/RiptOPL/pull/199); NOT TESTED on hardware. |
| Show Legend | Off / On | Shows the button labels in the library and game information screens. |
| Font Size | 50–150% in 5% steps | Adjusts menu text and its spacing. The default is 100%, based on 17 px. Theme fonts at other sizes keep their own size. See the [font size reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors#menu-font-size). |
| Notifications | Off / On | Brief on-screen notices when a config, theme or language file loads, or a partition mounts. On by default. |
| Sort Games | Off / A to Z / Last played | *A to Z* (the default) sorts game lists by title. *Last played* puts the last 10 games played first, newest first, with the rest A to Z beneath. *Off* keeps the order they were found. Replaces Sort Games Alphabetically; an old On reads as A to Z. See [Game Library](https://github.com/NathanNeurotic/RiptOPL/wiki/Game-Library#recent-games-and-sort-games). |
| Automatic Refresh | Off / On | Re-scans for newly connected devices and adds their games without a manual refresh. Off by default. |
| Show CFG Titles in Game Lists | Off / On | Shows the `Title=` line from each game's CFG instead of its file name, and sorts by it. Off by default: every list refresh then reads every game's CFG, so large SMB, MMCE and MX4SIO libraries load slower. Display only: renames, favourites, art and launching keep the file name. See [Unicode game titles](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Game-Titles#cfg-titles). |
| PS1 Duplicates | Both / Ember / POPSTARTER | Chooses which entry to show when the same PS1 game exists for both loaders. |
| Show \[PS1\]/\[PS2\] Labels | Off / On | Starts each disc-game row with `[PS1]` or `[PS2]`, which helps in the *Mixed* view. Off by default. Display only: names, sorting, renames and favourites are unchanged, and app and folder rows are never labelled. |
| Widescreen | Off / On | Draws the menu for a 16:9 screen when On. Fresh configurations start Off (4:3); saved choices override this. Selecting either flow theme does not enable widescreen. |
| H-POS | −300–300 | Horizontal screen offset. |
| V-POS | −300–300 | Vertical screen offset. |
| Overscan | 0–100 | Shrinks the drawn area inward to compensate for overscan. |
| Show GameID Barcode (Pixel FX) | On (All) / On (POPSTARTER only) / On (PS2 only) / Off | Draws a game-ID barcode as a game launches, read by Pixel FX / RetroGEM / PS2Digital devices to switch profiles, for PS2 games, PS1 VCDs or both. Its PS1 half is the same setting as *RetroGEM Game ID* on PS Emulation Settings. |

**i Remembered L3 views**

Wherever L3 does something, the view you leave a page on is remembered across reboots: every device page,
the Favorites shelf and the APPS split side keep their own position. BDM pages save one position per device
type (USB, iLink, MX4SIO, exFAT HDD, UDPBD), so a device keeps its view when the `mass` slot numbers
swap between boots. Pressing L3 never writes to storage:
a position rides along with a write that already happens — launching a game, or saving settings — so
toggling and then powering off without doing either is the one case that is not kept. A remembered view
the display pickers above no longer allow is discarded, not forced.

<a name="theme-settings"></a>

## Theme Settings

Open Theme Settings from the Settings index or press **R1** from Interface. Artwork controls are on the page.

[![Theme Settings with the artwork controls](https://nathanneurotic.github.io/RiptOPL/assets/ui/theme-settings.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/theme-settings.png)

Theme Settings

| Option | Values | Description |
| --- | --- | --- |
| Theme | *built-in and installed themes* | A fresh configuration starts with `<OPL>`. A configuration that saved the former `<Coverflow>` or `<PSBBN Flow>` theme loads `<OPL>` with that view, and the next save writes `theme_view=`. Saved theme choices override the default. External themes are read from `THM/` on each device. See [Theme Engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes). |
| <a name="theme-view"></a>Theme View | Default / List / Coverflow (3) / Coverflow (5) / PSBBN Flow / Grid / Grid (7×2) | How the theme draws your games. `<OPL>` offers all of them; a disk theme offers the views its author declared (both Coverflow entries when it has a Coverflow view) and shows its default view for any other pick. Coverflow (3) and Coverflow (5) are the centered carousel with 3 or 5 covers; they are saved as `theme_view=coverflow` plus `coverflow_count=3` or `5`, so older configurations keep their count ([RiptOPL #199](https://github.com/NathanNeurotic/RiptOPL/pull/199), idea: [KrahJohlito](https://github.com/KrahJohlito)). **Default** uses the theme's own default (List for `<OPL>`). Holding **L3** for half a second on the main page switches to the next view the theme offers, in the order List, Coverflow (3), Coverflow (5), PSBBN Flow, Grid or Grid (7×2); save your settings to keep it. The choice is one setting for every theme (`theme_view=`). Both flow views use Left/Right to browse covers; Grid moves one cover with Left/Right and one row with Up/Down. All keep R3 as Favorite. See [Coverflow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow), [PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow#psbbn-flow) and [Grid](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#grid) and [multi-view themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#views). [RiptOPL #102](https://github.com/NathanNeurotic/RiptOPL/pull/102); NOT TESTED on hardware. |
| Layout Settings | \[sub-screen\] | See [Layout Settings](#coverflow-settings). |
| <a name="alt-background"></a>Alternate Background | Off / On | Shows the theme's second background (`alt=` in its `conf_theme.cfg`) instead of its default one, so one theme can ship two looks. A theme without `alt=` looks the same either way. Saved as `theme_alt_bg=`. See [alternate background](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#alt-background). Idea: [KrahJohlito](https://github.com/KrahJohlito). [RiptOPL #220](https://github.com/NathanNeurotic/RiptOPL/pull/220); NOT TESTED on hardware. |
| User Wallpaper | Off / On | Uses `wallpaper.png` from the settings folder behind the library. See the [wallpaper requirements](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors#theme-selection). |
| Colors | \[sub-screen\] | See [Colors](#colors-settings). |
| Button Glyphs | Theme / Built-in / Standard / White | The button pictures in the hint bar. *Theme* (the default) uses the theme's own glyphs, or the set its `glyph_set` key names; the others replace them on every theme. Standard and White are additional built-in sets (credit: [akilluminati47](https://gitlab.com/akilluminati247)). See [Theme Engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#hint-glyphs). |
| List Title and Description | Theme / On / Off | Controls the extra CFG title and description in supported list layouts. Theme uses the theme author’s default. |
| Boot Theme Wait | 0–10 seconds | Time to wait at startup for the drive holding the saved theme. 0 opens the menu immediately. |

<a name="coverflow-settings"></a>

### Layout Settings

These options tune `Coverflow` elements, including custom themes, and can be edited before selecting a theme. The number of covers is no longer a row here: pick **Coverflow (3)** or **Coverflow (5)** under [Theme View](#theme-view). PSBBN Flow retains its fixed perspective layout, distance shading and 25-frame animation. See [Coverflow \& PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow) for full detail.

| Option | Values | Description |
| --- | --- | --- |
| Grid Layout | Theme / 4 x 2 / 5 x 2 / 3 x 2 Large / 6 x 3 Compact | The covers per page in the Grid view. *Theme* keeps the theme's own layout; the others replace it, with wider twins on a 16:9 picture (up to 8 columns and 24 covers a page). Credit: [akilluminati47](https://gitlab.com/akilluminati247); [RiptOPL #196](https://github.com/NathanNeurotic/RiptOPL/pull/196). NOT TESTED on hardware. |
| Center Scale | None / Small / Medium / Large | How much the center cover is enlarged relative to the side covers (stored as 0 / 15 / 30 / 45). *None* draws every cover the same size. |
| Animation Speed | Off / Fast / Normal / Slow | Duration of the sliding animation when scrolling through the carousel: *Off* \= instant snap (0 ms), *Fast* \= 100 ms, *Normal* \= 200 ms, *Slow* \= 400 ms. |
| Dim Side Covers | Off / On | Darkens the covers to the left and right of the centered selection. |

<a name="artwork-settings"></a>

### Artwork controls on Theme Settings

| Option | Values | Description |
| --- | --- | --- |
| Cover Art | Off / On | Loads cover art. When off, no art images are loaded even if present. On by default. |
| Logo Artwork | Off / On | Shows LGO images such as `<ID>_LGO.png`, including theme placeholders and LGO list decorators. Independent of ICO disc art and the game-launch PS2 Logo. On by default. |
| Disc Artwork | Off / On | Shows the theme's disc art: every image keyed on the `ICO` suffix (`<ID>_ICO` in `ART/`), including the theme's own placeholder for it. Turn it off to hide the disc while keeping covers and backgrounds. On by default. |
| Background Art | Off / On | Shows a game's background image (`<ID>_BG` in `ART/`) when the theme uses one. On by default. |
| 3D Save Icons | Off / On | Shows a save icon where the theme has a spot for it (the List and Coverflow views of `<OPL>` do; its PSBBN Flow view does not place one). PS2 titles use the assigned VMC first, then memory cards. PS1 titles read the 2D save icon from POPSTARTER's SLOT0.VMC/SLOT1.VMC or Ember's MC1.vmc/MC2.vmc in the game's save folder; those cards appear after the emulator creates them. Off by default. Themes place it with the [SaveIcon element](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#saveicon). |
| Cover Art .tar Archive | Off / On | Also reads art from an `ART/art.tar` archive alongside the loose image files. Off by default. |
| Art Delay | 0 (Instant) / 2 (Fast) / 5 (Medium) / 8 (Standard) | How many frames the cursor must rest on a title before its art starts loading. *0*, the default, loads straight away; a higher value skips art for titles you scroll past. |

<a name="colors-settings"></a>

### Colors

| Option | Values | Description |
| --- | --- | --- |
| Text Color | colour picker | Normal UI text. |
| Selected Color | colour picker | Selected/highlighted UI text. |
| Dialog Color | colour picker | Background tint of dialog boxes. |
| Game Title Color | colour picker | Game titles in the list. |
| Background Color | colour picker | Background of the main UI. |
| Plasma Blend Color | colour picker | Low-end blend colour of the animated plasma background. |
| Reset Colors | \[button\] | Resets the colours to RiptOPL's own built-in defaults (the navy `<OPL>` scheme), not the active theme's. |

<a name="game-launching"></a>

## Game Launching

What happens as a game starts, and the global defaults per-game settings fall back to.

| Option | Values | Description |
| --- | --- | --- |
| PS2 Logo | Off / On | Shows the PS2 logo before a game, when the disc logo is valid and matches the console's region. On by default. |
| App Handoff Path | Legacy (`massN:`) / Typed (`usb0:`, `ata0:`) | Device prefix spelling in `argv[0]` passed to launched ELF apps on BDM devices (`app_handoff_path`; non-BDM apps unaffected). Default *Legacy*. |
| Create VMC on First Launch | Off / On | Launching a PS2 game with nothing in VMC slot 1 creates an 8 MB card on the game's own device, named as the VMC screen suggests (every disc of a multi-disc game shares one), assigns it and saves it before the game starts. An existing card of that name is reused; Back during creation cancels the launch. Skips PS1 and app rows, HTTP, and the internal APA HDD under Neutrino. Off by default, because it moves those games' saves off the physical card. See [Virtual Memory Cards](https://github.com/NathanNeurotic/RiptOPL/wiki/Virtual-Memory-Cards#assigning). |
| Default Loader Core | \<OPL\> / Neutrino | Global default only for sources that support both cores. *\<OPL\>* (the default) is the native core; *Neutrino* chains the external `neutrino.elf`. UDPBD and UDPFS (Files and IMG) use Neutrino unless the game says \<OPL\>; SMB / HTTP always use \<OPL\>. A per-game choice overrides the global default only where that source supports both. See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino). |
| Neutrino Defaults | \[sub-screen\] | The global Neutrino settings. See [Neutrino Defaults](#neutrino-defaults). |
| <a name="in-game-menu"></a>In-Game Menu (Beta) | Off / On | Off by default. With it on, the reset combination pauses an OPL-core game under a panel with Resume, Cheats, Achievements ([RetroAchievements](https://retroachievements.org/) ([XeRAbora](https://hacan359.github.io/xerabora/)) editions), Exit Game and Power Off instead of leaving at once. Credit: [akilluminati47](https://gitlab.com/akilluminati247). See [In-Game Menu](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset#in-game-menu). NOT TESTED on hardware. |
| GSM Defaults (All Games) | \[sub-screen\] | The global GSM settings. See [GSM Video Modes](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM). |

<a name="neutrino-defaults"></a>

### Neutrino Defaults

Opened from Game Launching. Games whose per-game pickers are *Default* follow these, and the arguments here go to every Neutrino launch.

| Option | Values | Description |
| --- | --- | --- |
| Neutrino Path | text (full path) | Where `neutrino.elf` is. *\<not set\>* (the default) looks on the active game's device, then `mc0:`/`mc1:`; a path you set is tried first, on any device, and falls back the same way when it is unavailable. Device aliases such as `usb:/`, `ata:/`, `mmce:/`, `hdd:/` and `smb:/` are accepted. For MMCE \+ GameID switching, keep Neutrino on `mmceN:` (or the MMCE Prefix Path), not the same slot's `mcN:`. Replaces the old *Neutrino Device* picker. See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino#neutrino-device). |
| Neutrino Video | Off / 240p / 480p / 1080i x1 / 1080i x2 / 1080i x3 | Default Neutrino `-gsm` video mode for games whose per-game picker is *Default*. Off by default. |
| Neutrino GSM Compatibility | Off / Type 1 (GSM/OPL) / Type 2 / Type 3 | Field-flipping fix for games that shake or tear under a forced Neutrino video mode: the `:c` half of `-gsm`. Greyed until a Neutrino Video mode is set. Off by default. |
| Auto Boot ELF (-elf) | Off / On | Passes the game's boot ELF to Neutrino, for example `-elf=cdrom0:\SLUS_123.45;1`, so Neutrino can find a per-title config. On by default; a Boot ELF you set in the arguments takes precedence. See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino#launch-args). |
| Show Launch Arguments | Off / On | Just before a Neutrino launch hands over, shows every argument Neutrino will receive. **Accept** launches; **Back** stays in the menu. Auto Loading never asks. Off by default. See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino#show-args). |
| Neutrino Advanced Arguments | \[sub-screen\] | The structured global Neutrino arguments editor. These apply to every Neutrino game; per-game arguments add on top. Prefix a flag with `$` to disable it without deleting it. See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino). |

**Neutrino Path spellings and upgrades**

The editor takes the whole path and scrolls, so there is no 31-character limit any more. Typed
aliases (`usb:/`, `ata:/`, `mx4sio:/`, `ilink:/`) search
every mounted device of that family; `mass0:/` means exactly that slot. An old
*Memory Card* or *HDD (APA)* picker choice becomes the matching path when you upgrade.
The full rules are in [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino#neutrino-device).



<a name="vcd-settings"></a>

## PS Emulation Settings

PS1 games: both cores (POPSTARTER and Ember), the PS1 list, and the BDMA driver equip. See
[PS1 Games](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games).

| Option | Values | Description |
| --- | --- | --- |
| POPSTARTER.ELF Path | text (full path) | Where `POPSTARTER.ELF` is. *\<not set\>* (the default) looks in the VCD's own `POPS` folder, then `mc0:`/`mc1:`; APA HDD VCDs use `__common/POPS`. A path you set is tried first, on any device, and falls back the same way when it is unavailable. The editor takes the whole path. Replaces the old *POPSTARTER.ELF Device* picker, whose device choice becomes the matching path when you upgrade. SMB PS1 VCDs also use an `SB.<name>.ELF` selector. |
| RetroGEM Game ID | Off / On | Controls the PS1 half of Show GameID Barcode (Pixel FX). Fresh settings turn the PS1 half On and the PS2 half Off, which the Interface picker shows as *On (POPSTARTER only)*; use that picker to select PS1, PS2, both or neither. |
| Ember Display Mode | Default / 240p / 480i / 480p | Output mode Ember uses, written to `settings.txt` in the launching device's `EMBER` folder. *480p* needs component or HDMI (composite shows no picture), so choosing it asks first. RiptOPL used to label 480i as "480p"; it has always written 480i. |
| Ember Timing | Default / Auto / NTSC / PAL | Ember's timing standard, written to the same `settings.txt`. |
| Ember Dithering | Default / On / Off | Ember's dithering, written to the same `settings.txt`. |
| Ember Shading | Default / 15-bit / 24-bit (experimental) | Ember's colour depth, written to the same `settings.txt`. 24-bit is experimental and can cause issues in some games. |
| Ember Controller | Default / Auto / Analog / D2A | Ember's controller mode, written to the same `settings.txt`. Usually best set per game with **Triangle → Ember Game Settings**, which overrides this row. For all five Ember rows, *Default* leaves a hand-written value alone, and changing a row back to *Default* removes it. See [Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#ember). |
| VCD Games List Settings | \[sub-screen\] | See [below](#vcd-list-settings). |
| POPSTARTER Network Settings | \[sub-screen\] | POPSTARTER's own network files, needed for PS1 over SMB. See [POPSTARTER Network Settings](#pops-network-settings). |
| VCD BDMA Apply on Launch | Off / On | On by default. Launching a PS1 VCD then equips its matching exFAT driver on the memory card first, and *BDMA Source* and *BDMA Mode* are hidden. Turn it off to manage those yourself. |
| BDMA Source | USB / MX4SIO / MMCE / HDD / iLink | Which device's `POPS/` folder holds the loose BDMAssault driver files. Shown only when *VCD BDMA Apply on Launch* is off. |
| BDMA Mode | USB (FAT32) / USB (exFAT) / MX4SIO (exFAT) / MMCE (exFAT) / HDD (exFAT) / iLink | The block-device driver POPSTARTER loads. Changing it copies the matching pair from the source device's `POPS/` folder to the memory card; FAT32 uses POPSTARTER's built-in driver. Shown only when *VCD BDMA Apply on Launch* is off. |
| USB BDMA Driver | Ask / exFAT / fat32 | For PS1 VCDs launched from a USB stick only. The PS2 cannot tell a fat32 stick from an exFAT one, so POPSTARTER's driver has to be chosen: *Ask* prompts on every USB VCD launch; *exFAT* or *fat32* pins the answer. |

<a name="vcd-list-settings"></a>

### VCD Games List Settings

Opened from PS Emulation Settings or Interface.

| Option | Values | Description |
| --- | --- | --- |
| Hide PS1 Game ID (VCD list) | Off / On | On by default. Hides a leading game-ID prefix (e.g. `SLUS_005.51.`) from PS1 names, for display and sorting. Launch, cover art and favorites are unchanged. |
| First disc only (multi-disc PS1) | Off / On | On by default. Lists only Disc 1 of a multi-disc game (POPSLoader style), hiding `(Disc 2)`, `(CD 2)` and so on. All discs stay available for in-game swapping, and Favorites are not filtered. |
| Display PP.\<ID\>.POPS partition games (HDD) | Off / On | APA HDD only: lists one-game partitions named `PP.<ID>.POPS.<name>` (e.g. `PP.SCES-01492.POPS.MEDIEVIL`) as PS1 games. Other `PP.*` partitions stay hidden. |

<a name="controller-settings"></a>

## Controller Settings

| Option | Values | Description |
| --- | --- | --- |
| Scrolling Speed | Slow / Medium / Fast | List scrolling speed. Default Medium. |
| Select Button | Circle / Cross | Which face button confirms. The default follows the console: Circle on Japanese consoles, Cross elsewhere. Saved preferences override it; follow the on-screen hints. |
| Analog X-Axis Sensitivity | Off / Low / Medium / High | How readily the left stick moves the cursor horizontally. *Off* stops the stick navigating on that axis. Default Low. |
| Analog Y-Axis Sensitivity | Off / Low / Medium / High | The same for the vertical axis. |
| Controller Vibration in Menus | Off / On | A short vibration when moving the cursor, confirming or going back. Needs a DualShock in analog mode. On by default. |
| Controller Emulation | \[sub-screen\] | The global **Pad Emulator Settings**: DualShock 3/4 over USB or Bluetooth, multitap emulation, per-port emulation and vibration, pairing, and the Fake DS3 workaround. See [PADEMU](https://github.com/NathanNeurotic/RiptOPL/wiki/PADEMU). |
| Controller Macros | \[sub-screen\] | The global **Pad Macro Settings**: analog slow-down per stick, axis invert, and turbo button speed. |

<a name="audio-settings"></a>

## Audio Settings

| Option | Values | Description |
| --- | --- | --- |
| Sound Effects | Off / On | UI navigation sound effects. Off by default, as in stock OPL. |
| Boot Sound | Off / On | Plays a sound when RiptOPL starts. Off by default. |
| Background Music | Off / On | Streams background music. Off by default; when on, it uses a selected game's per-game track when available, then falls back to theme music (see below). |
| Sound Effects Volume | 0–100 | Volume of UI sound effects. |
| Boot Sound Volume | 0–100 | Volume of the boot sound. |
| Background Music Volume | 0–100 | Volume of background music. |
| Default Theme Music | text (path) | The music file to play when the game has no track and the theme has no music of its own. The built-in `<OPL>` theme then tries [`bgm.ogg` in RiptOPL's own folder](#audio-files). |

<a name="audio-files"></a>

### Where the audio comes from

**Background music is Ogg Vorbis** (`.ogg`). RiptOPL streams it rather than loading it into
memory, so a long track costs no extra RAM.

<a name="per-game-bgm"></a>

#### Per-game music

With Background Music enabled, RiptOPL first checks for a loose file in the selected game's source
`ART/` folder: `<source-prefix>ART/<startup-key>_BGM.ogg`. For example, with a source prefix of `mass0:/` and a startup key of
`SLUS_203.12`, the full path is `mass0:/ART/SLUS_203.12_BGM.ogg`.

The key is the exact source startup/name key for the selected row, not the displayed CFG title.
PS2 games normally use their startup ID. PS1 VCD/Ember games use the source's VCD name key rather
than the disc serial, even when PS1 cover art is configured to use disc IDs. Use the
`_BGM.ogg` suffix and extension exactly as shown, especially on case-sensitive sources.

Place the track as a standalone file in the source's `ART/` folder. Per-game BGM does not
read `.ogg` entries from `ART/art.tar`; that archive is for artwork images. Where a
source exposes an alternate ART root, such as an NFS Ember export, RiptOPL checks that root as a
fallback. Favorites, Apps and HTTP lists do not have a per-game ART path and use theme music instead.

RiptOPL waits until the selected game has stayed highlighted for at least 45 menu frames (about 0.75
seconds at 60 fps) before switching, so scrolling does not restart the music on every row. The
existence check and the switch run on the I/O worker, so the menu keeps drawing.

The music follows the game artwork: **Cover Art** must be on and the active theme must show game
artwork. A PS1 game's track is also picked up whenever the screen shows that game's details, as the
info page does, even with Cover Art off.

If the game has no track, or the file is not valid Ogg Vorbis, RiptOPL plays the first of these that
opens:

1. `<theme>/sound/bgm.ogg` — a disk theme's own music.
2. The **Default Theme Music** path set above.
3. `bgm.ogg` in RiptOPL's own folder — **the built-in `<OPL>` theme only**, in
   every view. On an APA hard disk home (`__common/OPL` or `+OPL`) the file is
   `THM/bgm.ogg`; on every other device it sits directly in the folder RiptOPL started from. A disk
   theme never falls through to this.

That order is why a disk theme with its own `sound/bgm.ogg` ignores your Default Theme Music
setting: when the game has no track of its own, the theme wins. To hear your own track with every game,
pick a theme that ships no music of its own and add no per-game tracks.

The track plays through the console's `audsrv`, which only has converters for some sample rates:
44.1, 48, 32, 22.05 and 11.025 kHz in mono or stereo, and 24 or 12 kHz in stereo only. A file at any
other rate, such as 16 kHz, plays no music at all; the menu carries on silently. That goes for a
per-game track too: nothing from the list above is played in its place. Re-encode the file at
44.1 kHz if in doubt.

**Sound effects are PS2 ADPCM** (`.adp`, 44.1 kHz), supplied by the theme in its
`sound/` folder. There are eight:

| File | Played when |
| --- | --- |
| `boot.adp` | RiptOPL starts (the Boot Sound setting) |
| `cursor.adp` | Moving the cursor |
| `confirm.adp` | Confirming |
| `cancel.adp` | Going back |
| `message.adp` | A message or dialog appears |
| `transition.adp` | Changing screen |
| `bd_connect.adp` | A block device is connected |
| `bd_disconnect.adp` | A block device is removed |

All three built-in themes use effects embedded in the ELF and read nothing from the card. A disk theme
supplying only some of the eight falls back to the built-in sound for the rest. See
[Theme Engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes).

<a name="per-game-reference"></a>

## Per-game Settings (quick reference)

Press **Triangle** on a game to open its menu. Each screen is documented in full on the
[Per-game Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings) page.

- **Game Settings** — Loader Core, DMA Mode, Game ID, Custom ELF, compatibility Modes 1–7, and the Neutrino overrides (Neutrino Launch Args, Neutrino Video, Neutrino GSM Compatibility, Neutrino Filesystem). See [Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino).
- **Cheat Settings** — PS2RD Cheat Engine, its mode, and PS2RD Cheat Image. Global or per-game. See [Cheats](https://github.com/NathanNeurotic/RiptOPL/wiki/Cheats).
- **Configure GSM** — GSM Selector, forced video mode, H-POS and V-POS, Emulate FIELD Flipping. Global or per-game. OPL core only. See [GSM Video Modes](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM).
- **Configure VMC** — VMC Slot 1 and Slot 2 assignment, image creation and deletion, and keeping a physical card in a slot. See [VMC](https://github.com/NathanNeurotic/RiptOPL/wiki/Virtual-Memory-Cards).
- **Controller Emulation** and **Controller Macros** — per-game pad emulation and macros. See [PADEMU](https://github.com/NathanNeurotic/RiptOPL/wiki/PADEMU).
- **OSD Settings** — OSD language, screen size and video mode. See [OSD Settings](#osd-settings) above.
- **Save Changes**, **Test Changes** and **Remove Settings** — save this game's settings, launch with them unsaved, or delete them.
- On a PS1 title the menu is shorter: **Global PS Emulation Settings**, **Ember Game Settings** (Ember titles only: this game's Ember Timing, Dithering, Shading and Controller, written to its `settings.txt` when you press OK) and **Rename**. See [Ember](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#ember).
- **Rename** and **Delete** — only with *Write Operations* on, and never for PS2 games on the internal HDD. See [Disk safety](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD#disk-safety).

**Which settings are greyed out under the Neutrino core?**

OPL-only features are unavailable when a game is set to use the Neutrino core. In the per-game
**Game Settings** screen the following are greyed (shown with a *"Not used with Neutrino"*
hint): Modes 4 and 6 (Skip Videos and Disable IGR), and the Configure GSM and Controller Emulation /
Controller Macros screens. Cheat Settings stays: Neutrino runs cheats too, and only its PS2RD Cheat
Image row is greyed. Modes 1/2/3/5 stay active because they map
directly to Neutrino's `-gc=` flag. Mode 7 is Neutrino-only and is available (passes
`-gc=7` to Neutrino). DMA Mode, Game ID, Custom ELF, and VMC settings remain active regardless
of core. See [Per-game Settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Per-Game-Settings).

**Detailed reference:** [Folders, parental lock and audio](https://github.com/NathanNeurotic/RiptOPL/wiki/Interface-Behaviors).

**Startup behavior:** [Autolaunch and global settings](https://github.com/NathanNeurotic/RiptOPL/wiki/Autolaunch).

---

Source: [settings.html @ 1b383aedf2a5](https://github.com/NathanNeurotic/RiptOPL/blob/1b383aedf2a55882ffd41ae7c13a838e9f0de62e/settings.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/settings.html).
