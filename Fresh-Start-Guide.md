<a name="sdk-migration-status"></a>

**ps2build C\+\+ migration**

This repository is the C\+\+/ps2build transition of RiptOPL. These guides include the production project's full documentation; feature and hardware parity are still being validated. The release targets are **Korium**, **RetroAchievements** and **IncebtIon**, all on ps2build. Check the [migration ledger](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/docs/UPSTREAM-PARITY-2026-10-12.md) before treating an imported production feature as verified here.

<a name="fresh-start-defaults"></a>

# Fresh-start defaults

These defaults describe this C\+\+/ps2build repository when no saved master
configuration is loaded. Updating the ELF does not reset saved settings. A new
installation folder can still discover settings on another device.

| Setting | Fresh default | Where to change it |
| --- | --- | --- |
| Menu aspect ratio | 16:9; Widescreen on | Settings → Interface |
| Menu video mode | Auto | Settings → Interface |
| Theme | Built-in `<OPL>` | Settings → Interface → Theme |
| Coverflow | Optional built-in `<Coverflow>` theme | Settings → Interface → Theme |
| Cover and disc artwork | On | Settings → Interface → Artwork Settings |
| Notifications | On | Settings → Interface |
| PS2 logo | On | Settings → Game Launching |
| Sound effects, boot sound, background music | On; stored volume 90 | Settings → Audio Settings |
| Remember last played | Off | Settings → General \& System |
| Automatic VMC creation | Off | Settings → Game Launching |
| GameID barcode | Off | Settings → Interface |

Background music still needs a playable configured/default track. An enabled
setting alone does not supply music. Storage discovery and saved configuration
can affect the active presentation after initial defaults are applied.

Select **Theme: `<Coverflow>`** under **Settings → Interface**, apply, and save
to keep the carousel presentation. Coverflow supports both 4:3 and 16:9;
selecting it does not toggle widescreen. Use **Widescreen: Off** for a 4:3 menu.
The carousel starts with three covers, center scale 30, 200 ms animation and
side-cover dimming off. L1/R1 page moves animate only when selection changes,
including wraps; flat list themes keep their existing page behavior.

Existing `settings_riptopl.cfg` values override fresh defaults. The legacy
`conf_riptopl.cfg` can also be migrated. Inspect the active configuration location
before diagnosing a different appearance as a failed update; preserve settings
and saves instead of deleting them to force a reset.

Menu video settings do not force the same video mode in games. **Triangle \+ Cross**
at boot selects the explicit 480p menu-recovery override; **Triangle \+ Circle**
selects Auto/interlaced recovery. Use the override suitable for the connected display.

Implementation references: [settings table](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/src/core/settings.cpp),
[configuration loading](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/src/app/settingsio.cpp),
[initial theme](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/src/gfx/themes.cpp), [theme catalog](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/include/themecatalog.h),
and [carousel tuning](https://github.com/NathanNeurotic/RiptOPL/blob/f4988587fb5ff9cec244673eb76f6e350bf5c7b4/src/gfx/coverflow.cpp).

The original Open-PS2-Loader repository's newer guide describes 4:3, disabled
audio and center scale 45\. This branch retains 16:9, enabled audio and scale 30\.
Those are explicit migration differences, tracked in
[issue #20](https://github.com/NathanNeurotic/RiptOPL/issues/20); this documentation
update does not change runtime defaults or claim complete defaults parity.

**Detailed reference:** [Fresh-start defaults reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Fresh-Start-Defaults).

---

Source: [defaults.html @ 856841a0d449](https://github.com/NathanNeurotic/RiptOPL/blob/856841a0d449fbe9a537c103e0f4963c900613d6/defaults.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/defaults.html).
