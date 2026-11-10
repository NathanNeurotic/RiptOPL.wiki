# Troubleshooting

Step-by-step fixes for the most common RiptOPL problems — boot hangs, blank screens, video mode locks, white-screen game failures, BDMA driver errors, and PS1/VCD list issues.

**i Still stuck after reading this page?**

Report RiptOPL regressions in [our issue tracker](https://github.com/NathanNeurotic/RiptOPL/issues).
Include version/SHA, edition and configuration, console model, game ID, source/protocol, core, steps, settings and any
known-good build comparison. The [upstream OPL forum](https://www.psx-place.com/threads/open-ps2-loader-game-bug-reports.19401/) remains a community resource. For PS1 internals (IGR, cheats, multi-disc, config table), see the sister
[POPStarter docs](https://nathanneurotic.github.io/POPSLoader/).

<a name="freeze-logo"></a>

## OPL freezes on the logo or grey screen

**Symptom:** RiptOPL hangs at the animated logo or a grey screen on every boot — the game list never appears.

**First isolation check:** Try skipping saved configuration. A bad config is one possible cause; a startup screen alone does not identify the failing subsystem.

### Skip config on boot

Power on your PS2 and immediately hold `START` while RiptOPL initializes. Keep it held until the interface appears. This tells OPL to skip loading the saved config and boot with defaults instead. Expect to land on the **start menu with no game-list tabs** — that is what the defaults look like, since every device ships off — not on a game list.

### Open and re-save settings

With the loader running (config skipped), open **Settings** and configure the options you need — at minimum, enable the device mode(s) you use. Then **Save** so a fresh, valid `settings_riptopl.cfg` is written.

### Verify the fix

Reboot OPL normally (without holding any buttons). If it reaches the game list or settings screen without freezing, the bad config has been replaced. If it still freezes, record the exact build and active settings location and report the result; do not assume the file lives on the memory card.

**Why does RiptOPL have its own config file?**

RiptOPL's master settings use `settings_riptopl.cfg` (with migration from
`conf_riptopl.cfg`). That filename is separate from stock OPL's master config, but
`conf_network.cfg`, app lists, per-game configuration and support files can still be shared.
Favorites import from uOPL/wOPL is **one-way**: the next write saves RiptOPL's own `OFAV`
format to `favourites.bin`, which those loaders cannot read back. Keep an original copy if
you use them too. The settings home follows boot-directory discovery or **Custom Settings Path**;
do not assume it is always `mc0:/OPL/`.



<a name="white-screen"></a>

## Game stops on a white screen

A white or black launch screen alone does not diagnose fragmentation or a corrupt dump. Record
the build/SDK, console, game ID, source and core before changing anything.

1. Check the image against a known-good dump and verify that the copy completed.
2. Try the title with game overrides disabled, checking inherited global defaults as well.
3. If the loader reports a fragment-limit error, try a fresh sequential copy with sufficient free
   space. OPL's BDM table is shared across game image parts; Neutrino counts ISO and VMC fragments
   together against its 64-entry block-device budget.
4. Compare a known-good build on the same setup and report where the launch stops.

Back up all data before considering a reformat. Do not reformat solely because of a screen colour.
A successful retry after several changes does not establish which change fixed it.

<a name="no-display"></a>

## No display on boot (blank or black screen)

Hold `Triangle` \+ `Cross` while RiptOPL initializes to force **480p for the menu**.
The display and connection must accept that signal. On a TV that only takes interlaced signals (a CRT,
for example), hold `Triangle` \+ `Circle` instead: it forces **Auto**, the region's
interlaced mode. Once visible, select a suitable mode under **Interface**, save, and retry. Holding
`START` skips saved configuration and uses defaults.

Changing the video mode can't strand you this way: keeping a new mode takes a **hold** of Accept
(about 2 seconds, until the bar fills), and Back or 10 seconds without an answer restores the previous
mode. See [Keeping a new video mode](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls#keep-video-mode).

<a name="game-video"></a>

### Menu works, but launching a game loses the picture

The menu recovery combo does not clear per-game GSM settings. Open the affected game's settings
and disable/change its GSM override, or its Neutrino video options for that core. Check global video
defaults too. Retry with the game's normal output before adding overrides again.

<a name="hdd-code-402"></a>

## Internal HDD — code 402, 500, or "Formatted: NO"

**Code 402:** the HDD answered, but its APA partition table can't be read. wLaunchELF shows the same
disk as **"Connected: YES / Formatted: NO"**. Your games are almost certainly still on it.
**Do not format it.** Stop using the disk, then follow the recovery steps under
[Internal HDD — Disk safety and code 402](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD#disk-safety). Code **401** means the
drive did not answer at all.

**Code 500:** a drive was not mounted because its sectors are not 512 bytes, as on a 4Kn drive.
This applies to any USB, iLink, MX4SIO or internal exFAT drive: RiptOPL only reads 512-byte sectors.
Ordinary 512e drives are unaffected.

**Delete is missing on the HDD, or Rename on an HDD PS2 game:** by design. RiptOPL does not edit
the APA partition table, so the HDD library is managed from a PC with HDL-Dump.

<a name="vcd-list-empty"></a>

## PS1/VCD — "my VCDs don't show up" (works elsewhere)

**Symptom:** A device lists PS2 games fine (or works in another loader), but its PS1 view is empty — or a listed VCD does nothing when selected.

Work down this ladder; each step isolates a different stage:

### Does the device page appear at all?

If not, it's the device enables, not VCD. Every device ships **OFF** on a fresh install, so check **Game Sources** first: USB/MX4SIO/iLink need their own toggles on *and* **BDM Devices Start Mode** set to Manual or Auto, and the **internal exFAT** page additionally needs **Internal HDD (exFAT)** ON. The two internal-HDD backends are **no longer mutually exclusive** — APA (HDD start mode) and exFAT/BDM-ATA may both be enabled at once, since one shared ATA stack serves both, so leaving APA on does not suppress the exFAT page.

### Do PS2 ISOs list from the device?

If yes, the filesystem/mount layer is proven working, so "but it works in another loader" adds no new information past this step. Every edition is built with the same SDK, so there is no toolchain flavour to compare. Report the exact in-app version string, which names the edition and any nonstandard configuration, and compare against another configuration from the same release only when asked.

### Check PS2/PS1 Game Display

**Both (L3)** switches separate PS2 and PS1 views. **Mixed** combines them and L3 cycles Mixed / PS2 / PS1. The locked **PS2** and **PS1** modes intentionally make L3 fully inert; choose PS1 to pin the PS1 view without L3.

### Check the folder — on BDM devices, the root, not your games prefix

On BDM devices (USB, MMCE, MX4SIO, iLink, exFAT HDD), VCDs are scanned from `<device-root>:/POPS/*.VCD`. The game-folder prefix (`usb_prefix` etc.) is deliberately **not** applied, because POPSTARTER itself only reads `/POPS` at the root. On those devices a `POPS` folder inside your games subfolder will never be found. Ember games follow the same rule there: `<device-root>:/EMBER/games/<Game Name>/`. On SMB both `POPS` and `EMBER` sit in the share's game folder, under the ETH prefix if one is set. On an APA HDD, VCDs sit at the root of a `__.POPS` (or `__.POPS0`…`__.POPS9`) partition and Ember games in `EMBER/games/` on a `__.EMBER` (or `__.EMBER0`…`__.EMBER9`) partition.

### Check the filename

Basenames longer than **160 characters** and the reserved name **POPSTARTER.VCD** are skipped at scan (the debug log says which) — previously they listed but could never launch (a dead ✕ button). Rename the file.

### Fails only after selecting a game?

Then scanning is fine and the handoff is the suspect: is `POPSTARTER.ELF` present in `/POPS` (or `__common/POPS` on APA)? On exFAT the BDMA equip below is best-effort — a failed equip toasts but the launch still proceeds and may land on the OSD.

<a name="ps2-folders-unreadable"></a>

## PS2 list empty — "Could not open the CD or DVD folder"

**Symptom:** A USB, MX4SIO, iLink, UDPBD or internal exFAT page shows no PS2 games (its PS1 view may be fine),
and RiptOPL says *Could not open the CD or DVD folder in mass0: (error 5), so that device lists no PS2 games.
Press SELECT on its page to try again.*

RiptOPL tried to open both the `CD` and the `DVD` folder at the path it names, neither
would open, and there is no `ul.cfg` either. The path is the device plus your **BDM Prefix Path**,
if you set one (`mass0:OPL/`, for example). An empty or missing folder on a healthy device does
*not* cause this: RiptOPL creates `CD` and `DVD` the first time it sees a device, and
an empty folder is simply an empty list.

### Read the error number

**5** — input/output error: the device refused the read. Usually a failing card or stick, a damaged
filesystem, or a device dropping off the bus. **2** — the folder is not there and could not be created
(a full or read-only device, or a Prefix Path pointing somewhere that cannot be created). **13** — access
denied. **0** — the driver failed without saying why. Any other number: include it in your report.

### Check the path it names

If it includes a BDM Prefix Path, make sure that folder exists on that device and holds your
`CD`/`DVD` folders. PS1 games are read from the device root, which is why that view can
still work.

### Check the device on a PC

For error 5, run a filesystem check (or reformat and re-copy) before anything else.

### Press Select to try again

RiptOPL does not keep retrying on its own. It used to rescan such a page every couple of seconds for as long
as it was up, rebuilding Apps and Favorites each time, which made L3 and everything else wait on every page.
Now it scans once, tells you, and waits for you.

<a name="ilink-handoff-status"></a>

## iLink — revision 2692 handoff failures

**Test control:** These results come from the legacy C loader (Open-PS2-Loader). On an SCPH-39001 with the
same IEEE 1394 HDD, Ember launched in all four of its revision 2692 SDK builds. Native OPL, Neutrino, and POPSTARTER
did not. Both pinned and rolling builds from both SDK lineages failed, so the result is not isolated to one compiler
image. RiptOPL's C\+\+ builds have **NOT been tested** on iLink hardware.

- **What Ember proves:** RiptOPL can enumerate and read the iLink disk, select the title, and
  transfer control while keeping the live stack. This rules out a blanket menu-side iLink or drive
  visibility failure.
- **Neutrino:** revision 2692 sent `-bsd=ilink` but did not auto-send
  `-qb`. The post-2692 build corrects that source-confirmed RiptOPL-side mismatch so its
  inherited-stack handoff enters Neutrino's load environment directly. Hardware retest must still
  establish whether that mismatch was the complete cause.
- **POPSTARTER:** after a failed attempt, confirm
  `mc?:/POPSTARTER/bdma_config.txt` contains exactly `ilink`,
  `usbd.irx` is 48,500 bytes (SHA-256
  `5EA4818BA1CF5207F6D7CADB4C13B5AFA88C37C260750C21155B079A8C18F369`), and
  `usbhdfsd.irx` is 23,452 bytes (SHA-256
  `145CF1C0AF130EA7AC5CEC6696AA7E60B5C66A2AC46B8DEA94DB17BB3B911BCC`). A mismatch is on
  RiptOPL's external-equip leg; exact files narrow the failure to POPSTARTER/BDMA after handoff.
- **Native OPL:** the existing iLink alias and dependency corrections are present, but the
  revision 2692 failures show they were not sufficient. No regular IOP module is replaced by this
  follow-up. The next useful control is current official OPL on the same console, adapter, disk, and
  ISO; that separates an upstream iLink reinitialization limitation from a RiptOPL regression.

<a name="bdma-module-not-found"></a>

## BDMA — "module files not found on source device"

**Symptom:** You have set a **BDMA Mode** (e.g. `USB (exFAT)`, `MX4SIO (exFAT)`, `HDD (exFAT)`, or `iLink`) and a **BDMA Source**, but when you save or apply the equip RiptOPL reports that the module files were not found on the source device.

**Cause:** The BDMA module files (`.irx` driver pair for the chosen variant) are missing from or in the wrong location on the source device. RiptOPL does not embed these files — you supply them from the release's `POPS/` folder.

### Locate the module files

The BDMA module files ship loose inside the RiptOPL release archive; none is embedded in `RIPTOPL.ELF`. Find the `POPS/` folder in the release zip — it contains the driver variants for each equip mode, including `usbd.irx.ilink` \+ `usbhdfsd.irx.ilink` for iLink.

### Copy them to the correct location

Place the module files in a `POPS/` folder at the root of whichever device you have set as the **BDMA Source** — USB, MX4SIO, MMCE, iLink, or Internal HDD. The path must be exactly:

```
POPS/        ← folder at device root
  POPSTARTER.ELF
  <module files for your chosen variant>
```

### Note: the source must match the device's driver

RiptOPL resolves the **BDMA Source** by its block-device **driver**, not by scanning the whole `massN:` namespace. A **USB** source reads only `usb` slots; **MX4SIO** reads only `mx4sio` slots; **iLink** reads only `ilink` slots; and **Internal HDD** reads only the `ata` (exFAT) HDD. Set the source to match the driver of the device where the loose pair actually lives.

### Re-apply the equip

With the files in place, open **Settings → PS Emulation Settings** — the BDMA rows are on that page, not on General \& System — set **BDMA Source** / **BDMA Mode**, and save. (The two manual pickers are hidden while **VCD BDMA Apply on Launch** is ON, because that option equips automatically; turn it off to set them by hand.) RiptOPL will copy the modules to `mc?:/POPSTARTER/` and record the equipped state in a marker file (compatible with POPSLoader).

**What exactly does "equipping" BDMA do?**

POPSTARTER's built-in path handles ordinary USB FAT32; the other supported block transports use matching external modules. When you change BDMA Mode or Source and save, RiptOPL copies the chosen suffixed pair from your source device's `POPS/` folder to `mc?:/POPSTARTER/`, removing the variant suffix on the card. For example, `*.ilink` becomes plain `usbd.irx` \+ `usbhdfsd.irx`. Setting **BDMA Mode** back to `USB (FAT32)` removes the external pair so POPSTARTER falls back to its built-in driver. SMB is excluded because it is network-only and has no block device to equip.



<a name="vcd-list-not-showing"></a>

## PS1 / VCD list not showing after a settings change

**Symptom:** You have VCD files on a device but after changing **PS2/PS1 Game Display**, enabling a device, or changing BDMA settings, the PS1 list is empty or appears stuck on PS2.

**Fix:** First distinguish a pinned view from missing content:

- If **PS2/PS1 Game Display** is **PS2** or **PS1**, L3 is completely disabled by design — no hint, sound, notification, pause, or response. Choose **Both (L3)** or **Mixed** on either **Interface** or **PS Emulation Settings** to enable an L3 ring.
- Under **Both (L3)**, L3 switches PS2 / PS1. Under **Mixed**, it cycles Mixed / PS2 / PS1. A setting change queues the affected lists automatically; a separate restart is not required.
- If the PS1 list still appears empty, confirm the `*.VCD` files are in a `POPS/` folder at the device root (USB / MMCE / MX4SIO / iLink), in the share's game folder on SMB (under the ETH prefix if one is set), or, for the internal APA HDD, inside the correct `__.POPS` / `__.POPS0`–`__.POPS9` partitions. Ember games belong in `EMBER/games/<Game Name>/` (on APA, inside a `__.EMBER` / `__.EMBER0`–`__.EMBER9` partition), and a game folder with no `.cue`, `.exe` or `.bin` at its top level is skipped. Files in any other location are not scanned.
- For exFAT HDD, confirm **Internal HDD (exFAT)** is enabled in **Game Sources** and that the HDD has mounted — the game list should show an **HDD Games** entry. VCDs on the exFAT HDD live in `massN:/POPS/`, Ember games in `massN:/EMBER/games/`.

**PS1 over UDPFS versus UDPBD**

UDPFS Files lists uppercase `POPS/*.VCD` alongside [Ember](https://github.com/Gageformer/Ember). [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) needs [Okeanos](https://github.com/Okeanos86)'s `.udpfs` pair on the memory card, its network files in `mc?:/SYS-CONF/` (missing ones are copied there at launch from the server's `POPS/`), and a same-subnet server that allows writes. Its VCD handoff has not been tested on a real console. UDPBD and UDPFS IMG remain Ember-only for PS1. See [POPS UDPFS setup](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#pops-udpfs).

**i Favorites always has four views**

Press L3 on Favorites to cycle **PS2 → PS1 → ELF → All in One**. This independent ring is not
pinned or disabled by PS2/PS1 Game Display. The page opens on PS2 and then comes back to whichever
shelf you last left it on.

<a name="unicode-titles"></a>

## Japanese game names show squares or garbled characters

Install an appropriate `font_CJK.ttf` beside the active `settings_riptopl.cfg`, not just the `LNG/` directory, and fully restart. Fonts don't convert Shift-JIS filenames to UTF-8. See [Unicode title troubleshooting](https://github.com/NathanNeurotic/RiptOPL/wiki/Unicode-Game-Titles).

<a name="quick-reference"></a>

## Quick-reference button combos

Boot combos only. For every button RiptOPL responds to — the game list, menus, and the in-game
[In-Game Reset](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset) combinations — see [Controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls).

| Problem | Boot combo | Effect |
| --- | --- | --- |
| Freeze on logo / grey screen (bad config) | `START` | Skips config load; boots with defaults |
| Blank / black screen (unsupported video mode) | `Triangle + Cross` | Forces 480p for the menu only; requires a compatible display/connection |
| Blank / black screen on an interlaced-only TV (CRT) | `Triangle + Circle` | Forces Auto, the region's interlaced mode, for the menu only |
| Menu works; game video fails | No boot combo clears game overrides | Disable/change GSM or Neutrino video settings and check global defaults |

<a name="more-help"></a>

## More help

- [PS1 Games (VCD) Full setup guide for POPSTARTER and BDMA](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)



- [Neutrino Core Troubleshoot Neutrino launch failures](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino)



- [Network SMB / UDPFS / UDPBD setup and common errors](https://github.com/NathanNeurotic/RiptOPL/wiki/Network-Boot)



- [GSM Video Modes Game launches but the screen goes black?](https://github.com/NathanNeurotic/RiptOPL/wiki/GSM)



- [In-Game Reset Cannot quit a game from the pad?](https://github.com/NathanNeurotic/RiptOPL/wiki/In-Game-Reset)



- [Controls Every button, plus the 480p boot recovery combo](https://github.com/NathanNeurotic/RiptOPL/wiki/Controls)



- [Settings Reference Every option explained](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings)



- [POPStarter docs PS1 config, IGR, cheats, multi-disc](https://nathanneurotic.github.io/POPSLoader/)



- [Bug report thread Report game-specific compatibility issues](https://www.psx-place.com/threads/open-ps2-loader-game-bug-reports.19401/)

<a name="vmc-errors"></a>

## VMC creation or layout errors

1. Back up any existing card. Record the exact error text and whether it appears during creation, after progress finishes, or during launch.
2. Check that the game's device has a writable `VMC/` directory and enough space. For network cards, verify the server/share allows writes.
3. Use the current rolling release before comparing MMCE behavior; its unsupported-query fix does not prove that a USB card is contiguous.
4. Record the core (OPL or Neutrino), transport and filesystem. New native BDM cards request a contiguous reservation before formatting; existing cards still need a valid single extent. Neutrino's game and card mappings instead share a 64-fragment budget, and its prompt can skip the named VMC for a physical card. See [VMC layout checks](https://github.com/NathanNeurotic/RiptOPL/wiki/Virtual-Memory-Cards#fragmentation).
5. If retrying changes the result, include the before/after error, card filename and whether reboot brings it back. Avoid recreating a card containing the only copy of your saves.

<a name="report-details"></a>

## Details to include in a bug report

```
PS2 MODEL:
OPL VERSION:
LOADER (MMCE, HDD, SMB, UDPFS, ETC):
CORE (OPL / Neutrino / POPSTARTER / Ember):
FILESYSTEM:
SETTINGS CHANGED:
VMC ENABLED/DISABLED:
PADEMU ENABLED/DISABLED:
EXACT ERROR AND REPRODUCTION STEPS:
```

Attach `DIAG.TXT` too: open **Drive Status** from the main menu and press **Save Diagnostics**.
It writes what RiptOPL noted about the pads, drives, MMCE cards, the boot and the last launches to the settings
folder. See [Launch Diagnostics](https://github.com/NathanNeurotic/RiptOPL/wiki/Launch-Diagnostics-Guide#drive-status-and-diagtxt).

Report a RiptOPL UI, configuration or handoff regression in [RiptOPL's tracker](https://github.com/NathanNeurotic/RiptOPL/issues). If the game failure also reproduces in standalone Neutrino with the same arguments and files, report it to [Neutrino](https://github.com/ps2max32/neutrino/issues) and link the related report. Include a known-good version comparison when available; a black screen alone does not identify the responsible component.

<a name="setup-setup-questions-and-reporting-launch-failures"></a>

## Setup questions and reporting launch failures

<a name="setup-which-build-should-i-download"></a>

## Which build should I download?

Every RiptOPL build uses one SDK, ps2build, so there is no toolchain flavour to choose. Pick an edition: **Korium** (the default theme), **IncebtIon** (the IncebtIon theme) or **RetroAchievements** (Korium with the achievements runtime and its own kit). The Korium and IncebtIon releases also carry `RIPTOPL-VARIANTS-<version>.zip` (pad emulation off, DualSense and extras builds) and `RIPTOPL-DEBUG-<version>.zip` (debug and diagnostic builds).

Use builds from the same release when comparing behavior. Record the complete version string, which names a nonstandard configuration; a successful build does not prove that it boots on your console. Keep the disk, configuration and selected core unchanged during a comparison. A failure in one configuration is evidence to investigate, not proof by itself of a defect in that configuration.

<a name="setup-does-browser-mean-the-memory-card-browser"></a>

## Does Browser mean the memory-card browser?

Exiting to **Browser** hands control to the PS2's **OSDSYS** system interface. Seeing OSDSYS is expected. The eventual screen also depends on the console's installed boot/menu modifications. This option does not launch wLaunchELF's file browser. If you want a particular homebrew menu, configure its ELF as the exit target instead.

<a name="setup-why-is-another-language-unavailable"></a>

## Why is another language unavailable?

English is built in. Other menu languages need the matching `lang_*.lng` files and, when required, their fonts on an enabled, readable source. Keep the language pack aligned with your build: older packs can lack new strings, which fall back to English. Apply the interface language and save settings to retain it across boots. This is separate from a game's language setting and the console's OSDSYS language.

<a name="setup-neutrino-worked-then-returned-to-osdsys"></a>

## Neutrino worked, then returned to OSDSYS

Follow [the complete Neutrino installation and path guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Neutrino). RiptOPL may remain in `APPS/`; moving its own folder to the card root is not a general fix. An explicit Neutrino path must point to an ELF accompanied by its complete installation.

Record the exact build, game, game device, Neutrino installation path/version, selected core, VMC state and forced video setting. Include any displayed error and whether failure occurs before or after Neutrino takes control. Compare with forced video off and physical memory cards only after recording the original settings. A reset alone cannot distinguish an ELF handoff problem, runtime module failure, game incompatibility or unsupported launch option.

<a name="setup-more-noise-at-startup"></a>

## More noise at startup

Enabling an internal HDD source can initialize and spin up the disk even if another source is the startup page. Describe whether the noise comes from the HDD, optical drive or fan, and which sources are enabled. A report of increased noise alone does not identify a software regression or justify changing disk power behavior.

<a name="setup-what-do-neutrinos-1080i-x1-x2-and-x3-mean"></a>

## What do Neutrino's 1080i x1, x2 and x3 mean?

All three select **1080i output**. They change the display scaling, rather than making the game render at a new resolution or frame rate. In Neutrino's scaling code, the nominal horizontal mapping uses factors of 1, 2 and 3 respectively (640, 1280 and 1920 relative to its 640-wide baseline); x1 also halves its target framebuffer/display height before calculating the scaling. These numbers describe the output mapping, not newly rendered game detail. The result depends on the game's framebuffer/field mode and your display's handling of interlaced output.

Start with forced video **Off** when diagnosing a launch or display failure, and choose a preset per game after establishing a working baseline. x3 is not a 1080p mode and is not universally the best choice. See [Neutrino's scaling implementation](https://github.com/ps2max32/neutrino/blob/7be8de2798c99af433c91993e021746a54d6800d/ee/ee_core/src/gsm_api.c).

<a name="setup-riptopl-neutrino-and-other-frontends"></a>

## RiptOPL, Neutrino and other frontends

Neutrino is a game-loading core; RiptOPL can launch it or use OPL's native core. LUNA is another frontend for Neutrino. Choosing a frontend and choosing a core are separate decisions. Consult each project's own release and supported-device documentation before moving a working setup; a different frontend is not automatically a fix for a storage or runtime problem.

---

Source: [troubleshooting.html @ 560ffd69dd47](https://github.com/NathanNeurotic/RiptOPL/blob/560ffd69dd4701c90e7c5b9010f58c55dd6ba921/troubleshooting.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/troubleshooting.html).
