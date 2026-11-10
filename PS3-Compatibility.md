# PS3 Backward Compatibility

The inherited OPL support targets hardware backward-compatible PS3 models. Current RiptOPL changes still need testing on the specific console, firmware, entry point and game source.

<a name="supported-hardware"></a>



<a name="hardware"></a>

## Supported hardware scope

| PS3 models | Mainboard | PS2 hardware |
| --- | --- | --- |
| CECHA / CECHB | COK-001 | EE \+ GS hardware |
| CECHC / CECHE | COK-002 / COK-002W | GS hardware; EE emulated by the PS3 |

Identify the CECH model on the console label; drive capacity alone is unreliable after upgrades. See [PS3 Developer Wiki's compatibility table](https://www.psdevwiki.com/ps3/PS2_Compatibility) and [COK board references](https://www.psdevwiki.com/ps3/COK-00x). Later non-BC models use a different software-emulation path; this guide does not claim RiptOPL support for them.

<a name="supported-modes"></a>

<a name="supported-storage-modes"></a>



<a name="storage"></a>

## Inherited storage modes

Upstream OPL documents USB, SMB and CFW-dependent HDD modes for BC PS3. These are inherited support paths, not a current RiptOPL hardware test matrix. A source working on PS2 does not establish that its exFAT, VMC, GSM or networking implementation works in the PS3's PS2 environment.

**Do not format a PS3 system disk as a PS2 APA drive.** The internal-HDD instructions for an ordinary PS2 are not a PS3 installation procedure. Use the documentation for your actual PS3 firmware and PS2 execution environment.

<a name="swap-magic-ps2-disc"></a>

<a name="other-disc-based-entry-points-ps2-ode-game-exploit-etc"></a>

<a name="custom-firmware-cfw-with-the-latest-cobra-payload--recommended"></a>



<a name="entry-point"></a>

## Getting an entry point

You need a working way to launch a PS2 ELF on the BC console. Upstream mentions Swap Magic and recommends CFW with Cobra; HDD mode requires CFW. Consult that firmware/launcher project's current instructions rather than assuming every disc exploit or ODE exposes the same devices. See [upstream OPL's PS3 notes](https://github.com/ps2homebrew/Open-PS2-Loader#ps3-bc).

<a name="known-limitations"></a>



<a name="limitations"></a>

## Validation and bug reports

MMCE, MX4SIO, iLink, UDPFS/UDPBD, HTTP, Neutrino and RA are not established PS3 compatibility claims here. Start with the native OPL core and a known-working setup. A report should name CECH model, firmware/Cobra version, ELF entry point, RiptOPL edition and commit (from `BUILD-MANIFEST.json`), source, game and failure stage. Compare the same setup against a known-good build. See [report details](https://github.com/NathanNeurotic/RiptOPL/wiki/Troubleshooting#report-details).

---

Source: [ps3-bc.html @ 3956af632caa](https://github.com/NathanNeurotic/RiptOPL/blob/3956af632caaa48e9bf02460b3567346509195a2/ps3-bc.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/ps3-bc.html).
