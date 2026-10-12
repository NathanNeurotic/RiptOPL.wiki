<a name="sdk-migration-status"></a>

**ps2build C\+\+ migration**

This repository is the C\+\+/ps2build transition of RiptOPL. These guides include the production project's full documentation; feature and hardware parity are still being validated. The release targets are **Korium**, **RetroAchievements** and **IncebtIon**, all on ps2build. Check the [migration ledger](https://github.com/NathanNeurotic/RiptOPL/blob/6988499b84e6049c7f544e4a8eff2769f58563a3/docs/UPSTREAM-PARITY-2026-10-12.md) before treating an imported production feature as verified here.

# Releases and packages

Three editions, one SDK: ps2build. GCC is the release compiler; GCC and LLVM are both checked in CI.

| Edition | Channel | Contents |
| --- | --- | --- |
| Korium | [rolling-korium](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-korium) | Standard loader with Korium Komblete graphics and layout. |
| RetroAchievements | [rolling-ra](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-ra) | Korium theme with the separate RetroAchievements runtime and PC client link. |
| IncebtIon | [rolling-incebtion](https://github.com/NathanNeurotic/RiptOPL/releases/tag/rolling-incebtion) | Standard loader with the original IncebtIon built-in theme. |

**Availability and validation**

A channel becomes downloadable after its release build, package verification and deliberate publication succeed. The migration does not inherit the production repository's hardware acceptance. Preview artifacts are available in [Rolling Release](https://github.com/NathanNeurotic/RiptOPL/actions/workflows/rolling-release.yml) runs.

<a name="install"></a>

## Installing

Use the edition's full install ZIP, extract it to the device root, and launch its app from `APPS/`. The accompanying PSU contains only the app and its direct metadata files for memory-card installation. Keep the bundled POPS, EMBER and neutrino folders beside APPS when using those cores; supply your own required BIOS/emulator components. See [Installation](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation) and [PS1 games](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games).

<a name="identity"></a>

## Identify a tested build

Report the edition, source commit, SDK component versions and compiler from `BUILD-MANIFEST.json`, plus your hardware, storage backend and relevant settings. Verify downloads against `SHA256SUMS.txt`. The in-loader version also names the edition. Older ps2dev/official pinned and rolling SDK choices belong to the [production repository's release history](https://github.com/NathanNeurotic/Open-PS2-Loader/releases).

<a name="source"></a>

## Source and licenses

Each channel includes a source snapshot, credits, licensing and the exact build manifest. Companion binaries retain their own licenses. Standard editions do not include the RA agent/client resources.

<a name="channels"></a>

<a name="rolling-assets"></a>

<a name="two-toolchains"></a>

<a name="test-artifacts"></a>

<a name="four-flavours"></a>

<a name="bundled-neutrino"></a>

<a name="how-to-pull"></a>

<a name="pipeline"></a>

<a name="getting-started"></a>

<a name="archive-availability"></a>

<a name="archive"></a>

<a name="building"></a>

<a name="ecosystem"></a>

<a name="external-tools"></a>

---

Source: [releases.html @ 72e3dd6575c0](https://github.com/NathanNeurotic/RiptOPL/blob/72e3dd6575c0ff602cf087e1c7b812428984c2b8/releases.html).
