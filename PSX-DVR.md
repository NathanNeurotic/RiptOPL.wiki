# PSX DVR (DESR) Game Loading

RiptOPL contains an **experimental, read-only ISO discovery path** for Sony's PSX DESR digital video recorders. PS2 game launches are handed to a **separately installed DVR-capable Neutrino**. This is not ordinary PlayStation 2 internal HDD loading.

**Implemented; hardware testing pending**

RiptOPL carries the original's DVR support ([Open-PS2-Loader #947](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/947)). Host tests verify integration behavior, but actual DESR-5000 and DESR-7000 cold boot, discovery, launching and return-to-menu behavior remain **unverified**. Do not format or modify a recorder's disk to test this feature.

<a name="hardware"></a>

## Hardware and DVR storage

RiptOPL checks the DVR capability bit `SPD_CAPS_DVR` before initializing SDK DVRP drivers. On ordinary PS2s it skips this path. The DVR's `dvr_hdd0:`, `dvr_pfs0:` and `dvr_pfs1:` namespaces are separate from normal `hdd0:` APA/HDLoader games. The scanner searches the DVR data-partition roots, `DVD/`, and `CD/` for ISO files; mounts are read-only.

<a name="setup"></a>

## Experimental setup

### Start with a DESR and a current RiptOPL build

Enable the ordinary HDD game source so its HDD tab is available. The DVR scanner requires the hardware capability check to pass.

### Install the complete DVR-enabled Neutrino

Get [pcm720's `bsd-dvr` branch](https://github.com/pcm720/neutrino/tree/bsd-dvr). Keep its layout: beside `neutrino.elf`, put `bsd-dvr.toml` in `config/` (or next to the ELF) and `dvrdrv.irx`, `dvrfile.irx` and `dvrfile_fhi.irx` in `modules/`. RiptOPL checks for all four before it hands over and refuses the launch if one is missing. The regular Neutrino bundled with RiptOPL generally does not include this backend.

### Set Neutrino Path and launch

Select that external `neutrino.elf` in RiptOPL's **Neutrino Path** setting. Refresh the HDD list; select a discovered DVR ISO manually. The handoff uses `-bsd=dvr -dvd=dvr_pfsN:/path/file.iso`. Do not pass `-qb`, which bypasses the required PSX-mode transition. Active `-bsd=` and `-bsdfs=` overrides are also refused before teardown, including a redundant `-bsd=dvr`; the loader owns this backend.

**Explicit opt-in required**

Enable **DESR DVR ISOs (experimental)** under Settings → Devices → Start modes as well as the HDD source. The switch defaults to Off and cannot bypass the DESR hardware check.

<a name="limits"></a>

## Current limitations

- Read-only discovery: no partition creation, formatting, renaming, deletion or DVR-side writes.
- 128-title scan limit; overlong paths rejected. Previously valid lists survive unreadable scans.
- Only [pcm720](https://github.com/pcm720)'s DVR-capable external [Neutrino](https://github.com/ps2max32/neutrino) can launch these entries. No embedded OPL HDD-core fallback.
- No claimed PS1 VCD, DVR virtual memory cards, DVR write support or automatic launch of remembered DVR entries.
- Pending physical testing: DESR partition identity, initial/repeated boot, game-ID extraction, module startup and successful Neutrino handoff.

<a name="credits"></a>

## Credits and further reference

Thanks to [**pcm720**](https://github.com/pcm720/neutrino/tree/bsd-dvr) for the DVR Neutrino backend, [**ps2dev / PS2SDK contributors**](https://github.com/ps2dev/ps2sdk) for DVRP modules, and [**wLaunchELF\_R3Z and its LaunchELF predecessors**](https://github.com/saildot4k/wLaunchELF_R3Z) for DVR device-init precedent. See [DVR and DTL credits](https://github.com/NathanNeurotic/RiptOPL/wiki/Credits#dvr-tool) and the [implementation notes](https://github.com/NathanNeurotic/RiptOPL/wiki/DESR-DVR-Reference).

Sony's **DTL-T10000 development TOOL** units are a different hardware family. DTL-oriented OPL/wOPL variants are valuable work, but should **not** be mistaken for DESR DVR support.

<a name="testing"></a>

## Responsible testing

Report DESR model, firmware, RiptOPL SHA, Neutrino `bsd-dvr` revision, driver-start results, mounted partition labels, ISO path and cold/repeated-launch outcome. Protect the recorder's original disk; RiptOPL does not require flashing DVRPwned firmware.

- [Internal HDD Standard PS2 APA/PFS and exFAT](https://github.com/NathanNeurotic/RiptOPL/wiki/Internal-HDD)

- [PC CARD CompactFlash Separate experimental early-console backend](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CompactFlash)

**Detailed reference:** [DESR DVR implementation reference](https://github.com/NathanNeurotic/RiptOPL/wiki/DESR-DVR-Reference).

---

Source: [psx-dvr.html @ bcb5d769a671](https://github.com/NathanNeurotic/RiptOPL/blob/bcb5d769a6715da7a2f79959f9c44a453cdb7b5b/psx-dvr.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/psx-dvr.html).
