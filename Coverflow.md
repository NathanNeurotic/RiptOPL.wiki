<a name="coverflow"></a>

# Coverflow \& PSBBN Flow

Coverflow is RiptOPL's optional built-in centered carousel view — centered cover art with an alpha-faded
reflection, animated scrolling between titles, and aspect-correct cover frames in both 4:3
and widescreen. It is a **view of the built-in `<OPL>` theme**: no theme files to copy. Pick it under **Settings → Interface → Theme View**, or hold **L3** for half a second on the main page; fresh settings use the List view.
For the Collection-style perspective fan, see [PSBBN Flow](#psbbn-flow) below.

**A view of \<OPL\>, not a THM folder theme**

List, Coverflow, PSBBN Flow and [Grid](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#grid) are the four [views](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#views) of the built-in `<OPL>` theme. Pick one under **Settings → Interface → Theme View**, apply and save, or hold **L3** for half a second on the main page to step to the next one. The theme list shows `<OPL>` and any custom `THM/` themes; a disk theme offers the views its author declared. A configuration that saved the former `<Coverflow>` or `<PSBBN Flow>` theme loads `<OPL>` with that view. The **Coverflow Settings** button in **Interface** tunes `Coverflow` elements; PSBBN Flow has its own fixed presentation. Fresh configurations start with `<OPL>` in the List view, a 4:3 menu and Auto video mode. Widescreen is a separate choice; Coverflow also works in 4:3. Existing saved settings take precedence. Views arrived in [RiptOPL #102](https://github.com/NathanNeurotic/RiptOPL/pull/102); NOT TESTED on hardware.

<a name="how-it-works"></a>

## How Coverflow works

When the Coverflow view is active, the game list view shows a row of
cover-art images centred on the screen. The currently selected title sits at the centre; side
covers fan out to the left and right. Below each cover a mirrored, alpha-faded reflection is
drawn automatically. Scrolling left or right slides the entire carousel with a smooth animation;
the selection lands on the new title when the animation completes.

Paired emulator captures: Korium and IncebtIon Beta-4052, using the same non-bootable documentation samples. [Capture notes and artwork credits](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

[![Five-cover carousel — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-five.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-five.png)

Five-cover carousel — Korium

[![Five-cover carousel — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/coverflow-five.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/coverflow-five.png)

Five-cover carousel — IncebtIon

[![Three-cover carousel — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-three.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-three.png)

Three-cover carousel — Korium

[![Three-cover carousel — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/coverflow-three.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/coverflow-three.png)

Three-cover carousel — IncebtIon

Covers are drawn inside a **two-layer frame**: a plastic-case layer (`case`)
sits over the raw cover art, and a second overlay layer (`case_overlay`) sits over
that, keeping the frame visually aligned regardless of cover art dimensions. The engine
keeps the frame **aspect-correct** automatically in both 4:3 and widescreen — it does
**not** apply an extra widescreen scale on top of what the PS2 already does, so covers
never warp when widescreen is toggled.

The element type driving the carousel is `type=Coverflow`. The built-in theme
defines three variants of this element:

| Block | Used for | Box size | Default cover |
| --- | --- | --- | --- |
| `main2` | PS2 games | 184 × 256 px (portrait) | `cover` |
| `appsMain2` | Apps | 184 × 184 px (square) | `coverapp` |
| `vcdMain2` | PS1 / VCD games | 184 × 184 px (square) | `cover` |

Apps and PS1 covers use a square box so the frame matches their square art; PS2 games use the
taller portrait box that matches a standard PS2 case.

On a **mixed** carousel — the Favorites **All in One** shelf, or a device page under
**PS2/PS1 Game Display \= Mixed** — more than one of these blocks is live at once, and each cover
is drawn from the block for its *own* media kind rather than one shape being stretched onto
all three. The cover **width** stays uniform so carousel spacing does not move; only the height
follows each row's aspect, and every cover stands on a common bottom edge, so portrait and square covers
share one baseline and their reflections start together. See
[Block families](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#block-families) for the full resolution rules.

<a name="psbbn-flow"></a>

## PSBBN Flow

Select **Settings → Interface → Theme View → PSBBN Flow** (theme `<OPL>`), apply and save, or hold **L3** for half a second on the main page until it appears.
The view adapts **dnunezx / [darkladark](https://github.com/dnunezx)**'s [LUNA](https://github.com/dnunezx/LUNA) Collection display from
[#733](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/733), as superseded by the original's
[#977](https://github.com/NathanNeurotic/Open-PS2-Loader/pull/977):
a large focal cover on the right, a diminishing tail of up to six neighbors on the left,
an outgoing foreground cover, a blue frame/footer and a 25-frame cubic glide.

[![PSBBN Flow — Korium](https://nathanneurotic.github.io/RiptOPL/assets/ui/psbbn-flow.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/psbbn-flow.png)

PSBBN Flow — Korium

[![PSBBN Flow — IncebtIon](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/psbbn-flow.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/incebtion/psbbn-flow.png)

PSBBN Flow — IncebtIon

It uses the same native sources, selected rows, folders, Favorites, per-game settings and
launch actions as Coverflow. **Left/Right browse covers; Up/Down change sources; R3 toggles Favorite.**
Choose the display through the Theme picker. There is no R3 display switch or separate Collection screen.

Artwork comes through the normal `ART/<startup>_COV` loaders and shared asynchronous
cache, including the existing archive and per-kind fallback handling. No `ART/PSBBN`
folder is needed. Portrait and square covers retain their proportions; missing covers use native
placeholders. See [artwork naming](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation#cover-art) for PS2, PS1 and app keys.

Theme and widescreen choices are independent, and the selection persists by name when disk themes
are discovered or removed. The built-in shares editable palette and audio settings with the other
built-ins. Coverflow's count, scale, duration and dimming settings tune the centered carousel;
PSBBN Flow retains its fixed perspective, distance shading and 25-frame animation.

Theme authors can use `type=PSBBNFlow` alongside a native `ItemsList`.
See [PSBBNFlow authoring](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes#psbbn-flow) for sizing, overlay and family rules.

<a name="coverflow-settings"></a>

## Coverflow Settings

Open **Interface** and press the **Coverflow Settings** button. These options affect `Coverflow` elements,
including those in custom themes. PSBBN Flow uses its fixed layout and animation. Four options are available:

| Setting | Options | What it does |
| --- | --- | --- |
| **Cover Count** | 3 / 5 | Number of covers shown simultaneously. **3** \= one centre \+ one each side; **5** \= one centre \+ two each side. This is now picked as the **Coverflow (3)** or **Coverflow (5)** entry of [Theme View](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings#theme-view) (or with a held L3); it is no longer a row of Coverflow Settings. [RiptOPL #199](https://github.com/NathanNeurotic/RiptOPL/pull/199). |
| **Center Scale** | None / Small / Medium / Large | How much the centre cover grows relative to the side covers. **None** \= all covers the same size. |
| **Animation Speed** | Off / Fast / Normal / Slow | Duration of the slide animation when the selection changes. **Off** \= instant snap (0 ms); **Fast** \= 100 ms; **Normal** \= 200 ms; **Slow** \= 400 ms. |
| **Dim Side Covers** | On / Off | When on, non-centre covers are drawn darker to focus attention on the selected title. |

These settings are saved to `settings_riptopl.cfg` under the keys
`coverflow_count`, `coverflow_scale`, `coverflow_anim`, and
`coverflow_dim`. They apply to *any* theme that uses a
`type=Coverflow` element — not just the built-in one.

<a name="cover-art"></a>

## Cover art

The carousel pulls cover art from the `ART/` folder on the active storage device
(same folder used by all OPL themes). Name your art files by Game ID:

```
ART/
  SLUS_012.34_COV.png   ← cover art (used by Coverflow and PSBBN Flow)
  SLUS_012.34_SCR.png   ← screenshot 1 (shown on the info page)
  SLUS_012.34_SCR2.png  ← screenshot 2
```

If no matching cover is found the carousel shows the built-in `cover` placeholder
instead. Art is loaded into a shared texture cache. The cache is pre-sized internally (the
built-in carousel uses a fixed slot count) and is not user-configurable.

**Art is shared across OPL builds**

Because all OPL-family builds use the same `ART/` folder layout, artwork you already
have for stock OPL, uOPL, or wOPL works with both RiptOPL flow themes without any changes.

<a name="theme-authoring"></a>

## Authoring a Coverflow theme

You can create your own theme that uses the `type=Coverflow` element — custom
background, fonts, colors, and overlay art, with the same live settings above. See
[Theme Engine](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes) for the full authoring reference, including:

- The `type=Coverflow` element properties (`default`, `overlay`,
  `overlay2`, `reflection`, `width`/`height`,
  overlay corners)
- The global `coverflow_cover_offset` key for horizontal nudging of the whole carousel
- Block family prefixes (`appsMain*`, `vcdMain*`, `favsMain*`, and the
  opt-in `favsVcdMain*` / `favsAppsMain*` for PS1 and app favorites) for per-view overrides
- The two-layer overlay system (`overlay` \+ `overlay2`) used by the
  built-in case frame

The built-in theme's source, `misc/theme_coverflow.cfg` in the repository, is a
complete working reference you can copy and modify.

<a name="cfg-reference"></a>

## Config key reference

The Coverflow Settings are stored in `settings_riptopl.cfg`. For completeness,
the underlying keys and their value ranges:

| Config key | Type | Values | Notes |
| --- | --- | --- | --- |
| `coverflow_count` | int | 3 or 5 | Visible covers in the carousel |
| `coverflow_scale` | int | 0 / 15 / 30 / 45 | Centre-cover grow amount (0 \= None, 15 \= Small, 30 \= Medium, 45 \= Large) |
| `coverflow_anim` | int (ms) | 0 / 100 / 200 / 400 | Slide duration (0 \= Off, 100 \= Fast, 200 \= Normal, 400 \= Slow) |
| `coverflow_dim` | bool | 0 / 1 | Dim non-centre covers |

**Where does the per-theme horizontal nudge live?**

The `coverflow_cover_offset` key is a **theme-level global property** — it lives
inside the theme's `conf_theme.cfg`, not in `settings_riptopl.cfg`. It shifts
the entire carousel left or right (range −1024 to 1024, default 0). The built-in
Coverflow view sets it to `0`. If you author a custom theme and
need to reposition the carousel horizontally, set this in your `conf_theme.cfg` — it does
not appear in the Coverflow Settings menu.

---

Source: [coverflow.html @ 53b3bb9abbe1](https://github.com/NathanNeurotic/RiptOPL/blob/53b3bb9abbe18c0e47fb634b0a49bae346b04d95/coverflow.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/coverflow.html).
