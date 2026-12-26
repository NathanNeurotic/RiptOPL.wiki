# MMCE (SD2PSX / MemCard PRO2)

MMCE — **Memory Card Mass Storage Emulation** — lets OPL load PS2 games from an SD card inserted
into a device (SD2PSX or MemCard PRO2) sitting in the PS2's memory-card slot. The protocol was created by
**[bbsan2k](https://github.com/bbsan2k)**; OPL's MMCE driver builds directly on that work. The device mounts as `mmce0:` or
`mmce1:` and uses the same folder layout as USB.

**MMCE vs MX4SIO**

Both SD2PSX and MemCard PRO2 appear in OPL as MMCE devices (the [bbsan2k](https://github.com/bbsan2k) protocol). **MX4SIO** is a different
SD-in-memory-card-slot adapter that uses a separate OPL driver and mounts into the BDM `massN:`
namespace alongside USB. If your adapter does not expose the MMCE protocol, see the
[USB / MX4SIO / iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink) page instead.

<a name="quick-start"></a>

## Quick start

### Prepare the SD card

Format the SD card as **FAT32** or **exFAT** with an MBR partition table. Create the standard OPL folder
tree at the card root: `DVD/`, `CD/`, `ART/`, `CFG/`, `VMC/`,
`THM/`, `CHT/`, `APPS/`, and `EMBER/` (Ember PS1 games). Copy PS2 game ISOs into `DVD/` (DVD-format
titles) or `CD/` (CD-format titles). Defragment game files — ideally copy to PC, reformat, copy back.
Up to 64 fragments per file are tolerated since OPL v1.2.0 beta rev1893, but contiguous files are strongly
preferred for reliability.

### Seat the device and boot

Insert the SD2PSX or MemCard PRO2 (with the SD card loaded) into a memory-card slot. Boot the PS2 and launch
RiptOPL. OPL will detect the MMCE device automatically when MMCE Start Mode is set to **Auto**.

### Turn MMCE on

Open **Settings → Devices → Start modes**. Find the **MMCE Start Mode** option and set it to
**Auto** (detects and mounts on boot) or **Manual** (shows the MMCE tab but only mounts when you navigate
to it). Save settings. The **MMCE Games** tab appears in the game list once the device is detected.

### Launch a game

Navigate to the **MMCE Games** tab, select a title, and press the confirm button. Cover art, per-game
settings, VMC, and cheats all work identically to USB.

<a name="folder-layout"></a>

## Folder layout

MMCE uses the same folder structure as USB and other folder-based devices. OPL creates any missing folders
automatically on first launch.

| Folder | Contents |
| --- | --- |
| `DVD/` | PS2 DVD-format game ISOs / ZSOs |
| `CD/` | PS2 CD-format game ISOs / ZSOs |
| `POPS/` | PS1 `*.VCD` files \+ `POPSTARTER.ELF` |
| `ART/` | Cover art images |
| `CFG/` | Per-game config files |
| `VMC/` | Virtual memory card images |
| `THM/` | Themes |
| `CHT/` | Cheat files |
| `APPS/` | Homebrew ELFs |
| `LNG/` | Language packs |
| `EMBER/` | Ember PS1 emulator, BIOS, settings, and game folders |

Physical Slot 1 is `mmce0:/` and physical Slot 2 is `mmce1:/`. In
`conf_apps.cfg`, reference ELFs on the MMCE card as `mmce:APPS/MYAPP.ELF`.

<a name="device-settings"></a>



<a name="game-sources"></a>

## Where the MMCE settings live

**MMCE Start Mode** is in **Settings → Devices → Start modes**, alongside the other device start
modes. Everything else is on the **MMCE Settings** screen, opened from the **MMCE Settings** row just
below it: **IGR Bootcard Slot(s)**, **Send GameID on Launch**,
**Wait cycles after /ACK low**, **Use timeout alarms** and **MMCE Prefix Path**.

<a name="start-mode"></a>

### MMCE Start Mode

Controls when OPL loads the MMCE driver and shows a library page for each detected MMCE card.

| Value | Behaviour |
| --- | --- |
| **Off** | MMCE driver not loaded; no MMCE tab. Default. |
| **Manual** | Tab is shown; driver loads when you navigate to the MMCE tab for the first time. |
| **Auto** | Driver loads at boot and the tab is shown immediately if a device is detected. |

Every device ships **Off**: a fresh install boots to the start menu with no tabs, and
you enable exactly what your rig has. A saved config overrides the shipped default on load.

<a name="slot"></a>

### Using both memory-card slots

RiptOPL detects both MMCE cards automatically and shows their games on separate pages, like separate USB devices. Open the page for the card that holds the game. The save-card target is set independently in **Send GameID on Launch**.

<a name="prefix-path"></a>

### MMCE Prefix Path

*(On the **MMCE Settings** screen.)* An optional sub-path appended after the device root before OPL looks for game folders.
Useful when your SD card serves multiple purposes and you want to keep OPL files in a subdirectory — for example, setting the prefix to
`OPL` causes OPL to look for games in `mmce0:/OPL/DVD/` instead of
`mmce0:/DVD/`. Leave blank (the default) to use the root of the SD card.

<a name="gameid-wait"></a>

### Send GameID on Launch

Choose **1** for Slot 1, **2** for Slot 2, **Both** for both cards, or **Off** (the default). For example, launch an ISO from Slot 2 and choose **1** to switch the save card in Slot 1 to the game's profile. The adapter must be configured to accept Game ID changes.

RiptOPL sends the ID and starts the game, whichever device the game is on, on both PS2 cores and for Ember
games. It does not wait for the card to switch, and apps start without asking the card at all. POPSTARTER
games do not send the ID, because POPSTARTER loads its drivers from the memory card.

One kind of launch can still wait: a PS2 game stored on the MMCE card itself, with either core, if the card does not
answer at that moment or a VMC set for the game cannot be opened. The wait is shown on screen, and
**START** ends it. See [Launch Diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics-Guide). Credit for the busy
wait: [akilluminati47](https://gitlab.com/akilluminati247).

<a name="igr"></a>

## IGR Bootcard Slot(s)

MMCE devices support **In-Game Reset (IGR)** — they can send a "switch to bootcard" command to the device on
reset, allowing you to return to your boot exploit (e.g. FMCB) rather than the PS2 BIOS when you press the reset
button inside a game.

The **IGR Bootcard Slot(s)** setting controls which slot receives the IGR command when the console resets.

| Value | Behaviour |
| --- | --- |
| **Off** | No command is sent on reset. |
| **1** | The card in memory-card Slot 1 goes back to its boot card on reset. |
| **2** | The card in memory-card Slot 2 goes back to its boot card on reset. |
| **Both** | Both cards do (default). |

**IGR only works when MMCE mode is enabled**

The MMCE IGR module (`mmceigr.irx`) is loaded alongside the MMCE driver on reset whenever IGR Bootcard
Slot(s) is set to anything other than **Off**. If MMCE Start Mode is Off but you still want IGR, set the
Slot(s) value — OPL will load the MMCE driver at launch specifically to support it.

<a name="load-bootcard"></a>

### Load MMCE BootCard

**Load MMCE BootCard** in the Start menu does the same at once, without a reset. It switches the cards
chosen under **IGR Bootcard Slot(s)**, or both while that is Off, and says *BootCard loaded*, or
*No MMCE card answered* if there is none. Use it after leaving a game, before an app that should see
your boot card's files. The row is there while the MMCE page or **Send GameID on Launch** is on.

<a name="advanced-settings"></a>

## Advanced MMCE Settings

These settings tune the low-level timing and locking behaviour of the MMCE driver. RiptOPL ships
known-good defaults — **Wait cycles after /ACK low \= 5** and **Use timeout alarms \= On** — which run cleanly on the vast
majority of SD2PSX and MemCard PRO2 hardware. The aggressive 0-cycles \+ alarms-OFF pairing is the perf extreme the
in-app hints warn about (a slow late-slim SD2PSX can lose the very first SIO2 handshake and freeze at the first
read), so the fork even has a one-time migration that lifts an existing 0/0 config back to 5/ON. Adjust these only
if you are experiencing instability or timeouts.

<a name="wait-cycles"></a>

### Wait Cycles after /ACK low

Extra wait cycles inserted after the MMCE /ACK line goes low, giving slower SD cards or cards with marginal
signal quality more time to settle before the driver continues. Values: **0** through **5** (default **5**).
Lower values may improve performance but can cause instabilities; increase if you see read errors or hangs.

<a name="use-alarms"></a>

### Use Timeout Alarms

When **ON** (the default), the driver uses hardware alarm interrupts to implement MMCE operation timeouts.
When **OFF**, timeouts are handled without alarms — which may marginally improve performance, but removes the
driver's only SIO2 timeout, so a genuine MMCE timeout can result in a hard freeze rather than a graceful error.
Leave this **ON** (the shipped known-good default) so an occasional card hang converts into a recoverable
timeout error rather than a freeze.

<a name="ps1-vcd"></a>

## PS1 games on MMCE

MMCE supports PS1 games exactly like USB. Place `*.VCD` files and `POPSTARTER.ELF`
in the `POPS/` folder on the SD card. **PS2/PS1 Game Display** controls whether MMCE shows
separate PS2 / PS1 views, a combined list, or one locked type; L3 is available only in **Both (L3)**
and **Mixed**. See [PS1 Games (VCD)](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games) for the full setup walkthrough and cover-art
fallback chain.

POPStarter's MMCE BDMA driver reads the first present MMCE. With both connected, launch a POPStarter title from Slot 1\. For a Slot 2 POPStarter title, remove the Slot 1 MMCE before launching. Ember can use either slot with both connected.

RiptOPL reads and installs the BDMA module pair under `mc0:/POPSTARTER/` whenever a card occupies Slot 1\. It uses `mc1:/POPSTARTER/` when Slot 1 is empty. See [BDMA equip](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#bdma).

<a name="neutrino"></a>

## Neutrino on MMCE

Per-game [Neutrino](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino) is fully supported for games stored on MMCE. Copy the
**complete** bundled `neutrino/` folder to the MMCE game device, not just
`neutrino.elf`. With a blank MMCE Prefix Path, use
`mmce0:/neutrino/` or `mmce1:/neutrino/`. If you use a prefix such as
`OPL`, the resolver also probes that game prefix first — for example
`mmce0:/OPL/neutrino/` — before the bare `mmceN:` root.

**MMCE \+ GameID: do not rely on an mcN: Neutrino install**

When **Send GameID on Launch** is enabled, the MMCE device switches the emulated memory-card
view for the selected game. If the Neutrino install is on that same slot's `mcN:` view,
the switch can take `neutrino.elf`, `config/` and `modules/` away before
the handoff finishes. RiptOPL shows a warning and sends the ID anyway. The MMCE mass-storage path
`mmceN:` is not affected by the card switch: keep Neutrino there, or on another device, and both
Neutrino and the per-game card work.

With **Neutrino Path** left at *\<not set\>*, RiptOPL checks the active game's
prefix and bare device root, then `mc0:`/`mc1:`, so a copy on the MMCE game
device is found first. To use one specific copy, set Neutrino Path to its full path, for example
`mmce0:/neutrino/neutrino.elf`; it is tried before the automatic lookup. See
[Neutrino Core](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino#neutrino-device).

**USBExtreme (.ul) and ZSO on MMCE**

USBExtreme multi-chunk format (`ul.*`) and ZSO compressed images are both supported on MMCE, subject
to the same rules as USB. ZSO is only compatible with OPL's built-in core — Neutrino cannot launch ZSO files.
See [ZSO Format](https://github.com/NathanNeurotic/RiptOPL/wiki/ZSO) for details.

<a name="notes"></a>

## Notes \& tips

- MMCE and the built-in memory-card emulation on the same device share the memory-card slot. If your SD2PSX
  or MemCard PRO2 is also acting as a virtual memory card, OPL can still use it as a game source — the drivers
  co-exist.
- Game files should be **defragmented**. The easiest method: copy all files to PC, reformat the SD card,
  copy all files back. Up to 64 fragments per file are supported, but performance degrades with fragmentation.
- If games larger than 4 GB must fit on a FAT32-formatted card, use the USBExtreme split format (tools:
  OPLUtil, USBUtil).
- Cover art, per-game settings, VMC, and cheats work identically to USB — OPL looks in the same relative
  folders under the MMCE root (or the Prefix Path subdirectory if set).
- The config file (`settings_riptopl.cfg`) can be stored on the MMCE card. OPL probes MMCE before
  BDM devices during config discovery, so an MMCE-resident config is found reliably.
- MMCE is **not** MX4SIO. If your adapter uses the MX4SIO driver (rather than the [bbsan2k](https://github.com/bbsan2k) MMCE protocol),
  it mounts as `massN:` via BDM — enable it with the USB/MX4SIO toggle under Settings → Devices, not the
  MMCE Start Mode. See [USB / MX4SIO / iLink](https://github.com/NathanNeurotic/RiptOPL/wiki/USB-MX4SIO-and-iLink).

**What is the MMCE protocol and how does it differ from MX4SIO?**

MMCE (Memory Card Mass Storage Emulation) is a protocol created by **[bbsan2k](https://github.com/bbsan2k)** for SD-card adapters that
plug into the PS2's memory-card slot. The device presents itself as a mass-storage device to a dedicated IOP
driver (`mmcedrv.irx`) using a custom command set that OPL speaks natively. The SD2PSX and MemCard
PRO2 both implement this protocol.

**MX4SIO** is a different, older SD-in-memory-card adapter (four-bit SPI) that is driven by a BDM block
device module and mounts into the `massN:` namespace shared with USB and iLink. The two protocols are
entirely distinct — each requires its own driver, and the device you own determines which one to enable in OPL.



**Why does OPL probe MMCE before BDM during config load?**

The config-discovery order in RiptOPL checks both memory cards first (mc0/mc1), then the device OPL booted from (only if it booted from BDM or an APA HDD), then MMCE, then BDM (USB, MX4SIO, iLink), then exFAT (BDM) HDD, then APA HDD. MMCE is tried before BDM because in
practice users who boot from an MMCE card want their config found there, and MMCE devices tend to respond
quickly. If no config is found on any device, OPL falls back to defaults and creates a new config on the first
save.

---

Source: [mmce.html @ c97ede3a0f4c](https://github.com/NathanNeurotic/RiptOPL/blob/c97ede3a0f4c34b00eda54ef3ee7160ce4e0e479/mmce.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/mmce.html).
