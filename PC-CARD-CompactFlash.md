# PC CARD CompactFlash (early Japanese PS2)

Experimental native CompactFlash game loading for Japanese SCPH-10000, SCPH-15000 and SCPH-18000 PC CARD consoles is ported from the original ([Open-PS2-Loader #955](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/955)). It is off by default and has not been verified on real consoles.

**Implementation is not a hardware pass**

Use a current release, or a specifically requested test artifact. Report the exact build and model; host tests and build CI do not establish game, IGR or adapter compatibility.

<a name="hardware"></a>

## Required hardware

Early Japanese PS2 with PC CARD and a compatible CF/ATA bridge. Eligible ROM versions 0100/0101/0120 are hints only; the driver must also verify controller revision `0x20`, idle/present media, CF CIS, ATA identity/capacity and a bounded MBR FAT32/exFAT partition. Expansion-bay PS2s, Slims, DTL TOOL and DESR DVR machines are not covered.

<a name="setup"></a>

## Experimental test instructions

1. Launch RiptOPL from a physical memory card or independent device. Avoid inheriting PC CARD ownership from another launcher.
2. Use MBR FAT32 or exFAT, with a known-good ISO under `DVD/` or `CD/`. Standard `ART/` and `CFG/` folder naming also applies.
3. Enable **PC CARD CF (experimental)** under Settings → Devices → Start modes. It defaults to off. For initial testing leave HDD and network sources disabled; save settings and cold-restart.
4. Use the distinct CF/BDM game source and the native PS2 core. Use a physical memory card; remove any assigned CF VMC.
5. Record cold/repeat boot, game/FMVs, Mode 6, IGR exit/relaunch, refresh and any adapter errors separately on each model.

<a name="limits"></a>

## Ownership and restrictions

- PC CARD CF and DEV9/HDD/network cannot simultaneously own the shared slot. Restart to release an established CF session.
- Read-only game driver. No CF-hosted VMC, CF automatic VMC, PS1/Ember/POPStarter, external Neutrino, live RA telemetry or DECI2 game debugging.
- Failed initialization is attempted once per request. Changing the CF toggle requests another attempt; Refresh does not, because the CF page only exists once the driver has loaded, and unrelated hotplug events do not continuously retry it.
- Physical media handling, repeated IOP resets, FMVs and IGR require console verification.

<a name="credits"></a>

## Source provenance and developer credit

The CF backend adapts [**mihhru/PS2CF**](https://github.com/mihhru/PS2CF) 1.0 (pinned reference SHA `9b6ed3702b59a87512426952e003125a5b4f0e3c`). Driver notices and licenses remain with the integrated source. No firmware, FMCB image, proprietary game data or GPL mymc code is imported.

Read the [technical notes](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CF-Reference) and the original's [review and test artifacts](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/955). For Sony DVR hardware use the separate [PSX DVR guide](https://github.com/NathanNeurotic/RiptOPL/wiki/PSX-DVR).

**Detailed reference:** [PC CARD CF implementation reference](https://github.com/NathanNeurotic/RiptOPL/wiki/PC-CARD-CF-Reference).

---

Source: [pc-card-cf.html @ feb31c9c90c9](https://github.com/NathanNeurotic/RiptOPL/blob/feb31c9c90c9eb6ac33a1ec5c2c896ac5629cb57/pc-card-cf.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/pc-card-cf.html).
