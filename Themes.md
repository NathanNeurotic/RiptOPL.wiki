# Theme Engine

A RiptOPL/OPL theme is a folder of images, fonts and one text file — `conf_theme.cfg` —
that lays out the whole UI on a virtual **640×480** canvas. This page is the complete authoring
reference: every block family, every element type, every property and value token the parser in
`src/gfx/themes.cpp` actually understands, including this fork's **Coverflow** carousel, **PSBBN Flow** fan and the
**two-layer overlay** system. Nothing here is invented — if a key isn't listed, the engine ignores it.

**Make one in your browser**

The [**Theme Creator**](https://nathanneurotic.github.io/RiptOPL/theme-creator.html)
builds a theme with a live preview of all four views. Add your own pictures and fonts, drag elements into place, and download a
theme folder (or one-file `.tar`) ready to copy into `THM/`. Nothing is uploaded.

**i Mental model**

A theme is a flat, ordered list of
**elements**. Each element has a `type=` and a handful of position/size properties. OPL draws
them back-to-front in file order, scales the 640×480 canvas to the real video mode, and (with
`scaled=1`) corrects for widescreen and the PS2's non-square pixels automatically. Anything a
theme doesn't supply falls back to OPL's embedded default assets.

<a name="file-structure"></a>

## 1 · File \& folder structure

Themes live in the `THM` support folder. Each theme is its *own* sub-folder whose name
**must start with `thm_`** (in any letter case: `THM_` and `Thm_` work too, and on a case-sensitive UDPFS server a `thm` or `Thm` support folder is found as well); the loader strips that prefix to form the name you see in the theme
picker. Inside the folder, all the artwork/fonts sit alongside a single `conf_theme.cfg`.

```
THM/
  thm_MyTheme/
    conf_theme.cfg      ← the layout (this page)
    background.png      ← background, fonts, case art, screenshots… (any names you reference)
    case.png
    myfont.ttf
```

RiptOPL provides four **built-in** layouts you can study as references without copying any files:
the List, the optional Coverflow carousel, the optional PSBBN Flow fan and the optional [Grid](#grid). They are the four [views](#views) of the built-in `<OPL>` theme. See [PSBBN Flow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow#psbbn-flow).
Their sources are `misc/conf_theme_OPL.cfg`, `misc/theme_coverflow.cfg`,
`misc/theme_psbbn_flow.cfg` and `misc/theme_grid.cfg` in the repository — the traditional layouts and PSBBN Flow authoring example are documented below.

Fresh configurations use a 4:3 menu and Auto video mode. Pick the Coverflow, PSBBN Flow or Grid view under **Settings → Theme Settings → Theme View** (or hold L3 on the main page)
and, if wanted, Widescreen under **Settings → Interface**, then apply and save.
An ELF update retains saved theme and display choices. See [Fresh-start defaults](https://github.com/NathanNeurotic/RiptOPL/wiki/Installation#opinionated-defaults).

`conf_theme.cfg` is a plain key/value file with exactly two kinds of line:

- **Global (top-level) properties** — bare `key=value` lines, written before any block.
- **Element blocks** — a `blockname:` header line followed by indented `key=value` lines.

```
# lines beginning with '#' are comments — comment a whole block to disable it
bg_color=#182580          # a global property

main0:                    # an element block
    type=Background
    pattern=BG
```

**i Block keys are flattened**

Internally a block property
`foo` under block `main0` is read as the key `main0_foo`. You almost always
write the indented form above, but knowing this explains the flat tables in §3–§4 — every "property" is just a
`<block>_<property>` key.

<a name="block-families"></a>

## 2 · Block families \& the contiguous-numbering rule

Element block names carry a **family prefix** plus an index — e.g. `main0`, `main1`,
`appsMain2`, `vcdInfo3`. Each family targets one screen/view. The base families are
`main<N>` (the games **list/menu** page) and `info<N>` (the game
**info** page). On top of those, this fork adds three **per-slot override** families. For every slot
`N` the engine looks for the family's block; if it's *absent* it falls back down a fixed
chain — so you override only what differs and inherit the rest.

| Family (main / info) | Drawn on | Per-slot fallback chain |
| --- | --- | --- |
| `main0…` / `info0…` | The **games** list / info — the base layout | *(none — this is the base)* |
| `appsMain0…` / `appsInfo0…` | The **apps** device list / info | → `mainN` / `infoN` |
| `favsMain0…` / `favsInfo0…` | The **Favorites** tab list / info | → `mainN` / `infoN` |
| `vcdMain0…` / `vcdInfo0…` | A device's **PS1 / VCD** view (toggle with **L3**), plus every PS1 row's cover and info wherever it appears | main: → `appsMainN` → `mainN` · info: → `infoN` |
| `favsVcdMain0…` / `favsVcdInfo0…` *(opt-in)* | The **Favorites PS1** view, plus PS1 covers and info on the Favorites **All in One** shelf | main: → `vcdMainN` → `appsMainN` → `mainN` · info: → `vcdInfoN` → `infoN` |
| `favsAppsMain0…` / `favsAppsInfo0…` *(opt-in)* | The **Favorites ELF** view, plus app covers and info on the Favorites **All in One** shelf | main: → `favsMainN` → `mainN` · info: → `favsInfoN` → `infoN` |

The parser reads as many base `main<N>` blocks as you define, then for each slot
`0…N` resolves every family against that chain. Practically:

- A theme with *only* `main*`/`info*` blocks looks identical on the games, apps,
  Favorites and PS1 views — every family inherits the base.
- Define `appsMain5` to give the **apps** cover its own (square) box while games keep their
  portrait box; everything else still inherits `main*`.
- The **VCD/PS1** main family falls back to `appsMain` *before* `main`, so a
  PS1 disc with no `vcdMain` blocks automatically uses the square apps box (jewel-case art is square),
  while `vcdInfo` falls back to the rich game `info` page.
- The **Favorites per-kind** families (`favsVcd*`, `favsApps*`) are **opt-in**: a family
  exists only if the theme declares at least one of its blocks. They give PS1 and app favorites their own layout,
  list and cover proportions without touching the device pages. Undeclared slots fall back to the blocks those
  Favorites views used before. A **cover** is taken from them only where you declared it, so an undeclared cover
  keeps today's square PS1 or app cover rather than a copy of `favsMain`'s portrait case, and it is only
  used where the page draws the same kind (a declared Coverflow styles a carousel, never an ItemCover panel). Their lists take
  none of the four global list slots, and PS1 / app favorites keep sharing their existing cover caches.

### Mixed lists: the page picks the family, each row picks its own cover

A **mixed** list holds more than one kind of media at once — the Favorites **All in One** shelf, and a
device page under **PS2/PS1 Game Display \= Mixed**. The page as a whole still renders from one family (the base
`main*` on a Mixed device page, `favsMain*` on Favorites): the background, the texts and the
`ItemsList` belong to the *page*, so they stay put while you scroll.

The **cover** does not. A PS2 case is portrait, a PS1 case and an app box are square, and forcing one shape
on all three stretches whichever kinds are not the page's own. So the cover element — the `ItemCover`
panel, the `Coverflow` carousel or `PSBBNFlow` fan — is resolved **per row, by media kind**:

| Row | Cover drawn from |
| --- | --- |
| PS2 disc game | the page's own family — `main2` on a device page, `favsMain2` on Favorites |
| PS1 / VCD | `vcdMain*` → `appsMain*` → `main*`; on Favorites, a cover declared in `favsVcdMain*` first |
| App / ELF | `appsMain*` → `main*`; on Favorites, a cover declared in `favsAppsMain*` first |

Only the cover is redirected — its `width`/`height`, `overlay`/`overlay2`
and `default` placeholder. Everything else on the page is untouched, and on a single-kind page the row's
kind *is* the page's kind, so nothing is redirected at all. The same rule picks the info screen's cover from
the matching `*Info*` family. In a Coverflow carousel the cover **width** stays uniform (so spacing
stays even) and only the height follows each row's own element aspect.

**Two cover caches on a mixed list**

The games, apps and Favorites
families share one cover-art cache (deduplicated by `pattern`), while the **PS1/VCD view keeps its
own** — separate PS2 and PS1 views reuse the device's game *list* indices, so a shared cache would thrash
covers on every toggle. A mixed list therefore draws from **two** caches at once, PS1 rows from the VCD one and
everything else from the shared one, and both are warmed.

**Contiguous-numbering rule**

Blocks are read **in order from 0
and the engine stops at the first gap.** If you define `main0`, `main1`,
`main3` (skipping `main2`), then `main3` is **never read**. When you delete
a block, **renumber** the ones after it so there are no holes. The same applies inside each `info*`
sequence. (A commented-out block counts as a deletion — re-number around it.)

**Why does a `Background` have to be element 0?**

The first element of a list **must** be the `Background` (the engine inserts a default plasma
background if you forget). Likewise only the first `ItemsList` becomes the games list, the second the
apps list, the third the Favorites list and the fourth the PS1/VCD list — so order matters beyond just draw
order. The PS1/VCD slot is optional: define only three lists and the PS1 view falls back to the games list,
sharing its cover cache. Give it a fourth and it gets its own.


<a name="views"></a>

### Views (multi-view themes) — *this fork*

One `conf_theme.cfg` can describe several **views** of the main and info pages: `list`,
`coverflow`, `psbbn` and `grid`. The user picks a view
under **Settings → Theme Settings → [Theme View](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings#theme-view)**, or holds **L3** for half a second on the
main page to switch to the next view the theme offers (a tap on L3 still cycles the library view). Idea and design:
[KrahJohlito](https://github.com/KrahJohlito). Added in [RiptOPL #102](https://github.com/NathanNeurotic/RiptOPL/pull/102); NOT TESTED on hardware.

The unprefixed blocks are the **base**. A block named `<view>.<block>` replaces that block in that
view only, and every block a view does not declare is inherited from the base:

```
views=list,coverflow           # the views this theme offers
default_view=list              # used until the user picks one

main2:                         # base (List): a cover panel
	type=ItemCover
	default=cover

coverflow.main2:               # Coverflow: the carousel replaces block 2
	type=Coverflow
	default=cover
	reflection=1
coverflow.appsMain2:           # families work inside a view too
	type=Coverflow
	default=coverapp
coverflow.main1_enabled=0      # hide a base block in this view only
coverflow.main9:               # or add blocks after the base list's last block (here main8)
	type=StaticText
	value=Coverflow
coverflow.coverflow_cover_offset=12   # a theme-wide key for this view only
```

**How a block is chosen.** For slot `N` of a family in view `V`, the first block present wins:
`V.<family>N`, then `V.` plus each step of that family's fallback chain (for example
`V.mainN`), then the base chain (`<family>N`, …, `mainN`). So `coverflow.main2`
also replaces `appsMain2` in Coverflow unless the theme adds `coverflow.appsMain2`. A view block replaces the
**whole** base block; it does not merge single keys from it. `_enabled=0` counts as present, which is how a view
hides a base block. The [contiguous numbering rule](#block-families) applies to the merged list.

| Key | Value | Meaning |
| --- | --- | --- |
| `views` | comma list of `list`, `coverflow`, `psbbn`, `grid` | The views the theme offers, and only those. Holding L3 always steps through them in the fixed order list, coverflow, psbbn, grid, whatever order `views=` lists them in. Absent: **every** view; a view the theme does not declare is built for it (see [Fallback views](#fallback-views)). The theme's own view, its default, is the first `PSBBNFlow`, `Coverflow` or `Grid` element among the base's contiguous `mainN` blocks (psbbn, coverflow or grid), else list; `appsMain`, `vcdMain` and `favsMain` blocks do not count. |
| `default_view` | a view name | The view used until the user picks one, and when the user's pick is not offered. Absent, or naming a view the theme does not offer: the theme's own view if `views=` offers it, else the first offered view in the order list, coverflow, psbbn, grid. |
| `<view>.inherit` | `0` | That view never falls back to the base blocks: it brings its whole main and info layout. |
| `<view>.<global key>` | as the key | Overrides `use_default`, `use_real_height`, `coverflow_cover_offset` and the colour keys in that view. |

- Make the base the List view. Stock OPL and other forks ignore the prefixed blocks, so they still load the theme as a list.
- The user's Theme View choice is one setting for every theme (`theme_view=`). A theme that does not offer it (it limits itself with `views=`) shows its `default_view`.
- Only the active view is built. Switching views reloads the theme, so it costs no extra memory.
- Names stay within 47 characters; the longest prefixed key, `coverflow.favsVcdMain12_reflection_offset`, is 41\.
- The built-in `<OPL>` theme offers List, Coverflow, PSBBN Flow and Grid. Each still lives in its own file
  (`misc/conf_theme_OPL.cfg`, `misc/theme_coverflow.cfg`, `misc/theme_psbbn_flow.cfg`, `misc/theme_grid.cfg`), which are good
  references for a view's blocks.

Full reference: [THEME\_ENGINE.md, Views](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference#views-multi-view-themes--this-fork).

<a name="fallback-views"></a>

### Fallback views — *this fork*

A theme without `views=` offers all four views, even when it only describes one. When the user picks a view the
theme does not declare, it is built from the theme's own layout. The background, colours, fonts, menu icons, hints, text and
the whole info page stay the theme's. Only the **presenter** is swapped, for the one in the built-in `<OPL>`
theme's file for that view (`misc/theme_coverflow.cfg`, `misc/theme_psbbn_flow.cfg`,
`misc/theme_grid.cfg`, or `misc/conf_theme_OPL.cfg` for List). Design: [KrahJohlito](https://github.com/KrahJohlito). Added in
[RiptOPL #183](https://github.com/NathanNeurotic/RiptOPL/pull/183); NOT TESTED on hardware or with community themes.

- In each of `main`, `appsMain`, `vcdMain`, `favsMain`, `favsVcdMain` and
  `favsAppsMain`, the first `ItemCover`, `Coverflow`, `PSBBNFlow` or `Grid` block
  becomes that file's presenter for the family, in the same slot (so it draws at the same depth). Any further one is hidden.
- An `ItemsList` without `devices=` keeps its font and colours but takes that file's list position and size
  (the title strip in Coverflow and Grid, the right-hand column in PSBBN Flow, the left panel in List).
- A theme with no cover at all gets the presenter after its last `mainN` block. Apps and PS1 pages get the file's own
  `appsMain`/`vcdMain` presenter in the same slot unless the theme put a block there.
- Info blocks and the theme's own `<view>.` blocks are never touched. The theme's static art is not moved, so a
  built view can overlap it. To keep a theme to the views it was designed for, list them in `views=`.

<a name="sd-hd-layouts"></a>

### SD and HD layouts (`_sd` / `_hd`) — *this fork*

One `conf_theme.cfg` can carry a 4:3 layout and a 16:9 layout, so a theme no longer needs separate SD and
HD/widescreen packages. Ideas: [KrahJohlito](https://github.com/KrahJohlito) (uOPL/wOPL's `wsX` key) and [Berion](https://www.psx-place.com/members/berion.1431) (`_sd`/`_hd`
suffixes that fall back to the plain key). Added in [RiptOPL #181](https://github.com/NathanNeurotic/RiptOPL/pull/181); NOT TESTED on hardware.

Add `_hd` to **any** key for the value used while **Settings → Interface → Widescreen** is on, or
`_sd` for the value used while it is off. A key without a variant for the current mode keeps its plain value, so a
theme without these keys looks exactly as before:

```
main3:
	type=AttributeImage
	attribute=#Compatibility
	x=420
	y=300
	x_hd=455          # 16:9: closes the gap the narrower 16:9 badges leave
	y_hd=310          # Y can differ too
	wsX=455           # uOPL/wOPL spelling of x_hd; also read (x_hd wins if both are given)

bg_color_hd=#101018              # globals work the same way
coverflow.main2_y_hd=250         # and so do view-prefixed keys
main9_type_hd=StaticText         # an element that only exists in 16:9
```

| Key | Value | Meaning |
| --- | --- | --- |
| `<key>_hd` | as `<key>` | Used instead of `<key>` while Widescreen is on. |
| `<key>_sd` | as `<key>` | Used instead of `<key>` while Widescreen is off. Handy for a theme authored 16:9-first. |
| `wsX` (in a block) | as `x` | The uOPL/wOPL key: the element's x in 16:9. Same as `x_hd`; `x_hd` wins if both are given. Negative values count from the right edge, as for `x`. |
| `hd_autofit` | `0` / `1` | `1`: in 16:9, keep the 4:3 layout's proportions automatically (below). Default `0`. Works as `<view>.hd_autofit` too. |

**Precedence.** The variant replaces its plain key before anything else reads the file, so the view rules above still apply
on top: `coverflow.main2_x_hd` → `coverflow.main2_x` → `main2_x_hd` → `main2_x`.

**`hd_autofit=1`.** In 16:9 OPL draws scaled widths at 3/4 but leaves x where it was, which opens gaps between
neighbouring elements (badge rows, a cover beside its case). With `hd_autofit=1` each element's x becomes
`320 + (x − 320) × 3/4`: the whole 4:3 composition shrinks horizontally about the screen centre, so edges, centres and
the gaps between elements keep their 4:3 shape whatever the alignment, and text/list boxes narrow to match their already-narrower
text. It is the one placement that can be computed exactly; spreading a layout across the extra 16:9 width depends on the
designer's intent, which is what `_hd` keys are for. Left alone: elements with their own `x_hd`/`wsX`,
the background and anything as wide as the screen, `Coverflow`/`PSBBNFlow`/`Grid` (they lay themselves
out for 16:9 already), and `scaled=0` images.

- Switching Widescreen in Settings reloads a theme that has any `_sd`/`_hd`/`wsX`/`hd_autofit` keys, once the settings page is closed. Other themes are not reloaded.
- Keep the plain keys as your 4:3 layout: stock OPL and other forks ignore the variants and use them.
- The background stays one setting for both modes unless the theme gives its keys `_hd` variants.
- Names stay within 47 characters including the suffix; `coverflow.favsVcdMain12_reflection_offset_hd` is 44\.

Full reference: [THEME\_ENGINE.md, SD and HD layouts](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference#sd-and-hd-layouts-_sd--_hd--this-fork).

<a name="alt-background"></a>

### Alternate background (`alt=`) — *this fork*

A theme can ship a second background in the same `conf_theme.cfg`, and the user picks it with
**Settings → Theme Settings → Alternate Background** (Off by default). Idea: [KrahJohlito](https://github.com/KrahJohlito) ("one theme, a toggle switch").

```
alt=bg_night              # top level: the alternate picture for every Background element

main0:
	type=Background
	default=background    # Alternate Background off (and in stock OPL)
	alt=background_dark   # Alternate Background on; beats the top-level alt= for this element
	alt_hd=background_dark_wide   # SD/HD variants work as for any key
```

| Key | Value | Meaning |
| --- | --- | --- |
| `alt` (in a block) | image name, as `default` | Used instead of the element's `default` while Alternate Background is on. Works on any element with `default=` (a `StaticImage` logo too) and in `<view>.` blocks. |
| `alt` (top level) | image name | The alternate picture for every `Background` element (base and `<view>.` blocks) that has no `alt=` of its own, and the Background OPL adds when a theme has none. |

- With the setting off, or in a theme without any `alt` key, nothing changes. Stock OPL and other forks ignore `alt=`.
- A `Background` with `alt=` but no `default=` shows the plasma while the setting is off and the picture while it is on.
- `alt_hd=`/`alt_sd=` pick the picture per display mode, and [fallback views](#fallback-views) pick it up too.
- Per-game background art still replaces the theme's picture while a game with art is selected.
- Changing the setting reloads only a theme that has an `alt` key, once the settings page is closed.

Full reference: [THEME\_ENGINE.md, Alternate background](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference#alternate-background-alt--this-fork). [RiptOPL #220](https://github.com/NathanNeurotic/RiptOPL/pull/220); NOT TESTED on hardware.

<a name="global-properties"></a>

## 3 · Global properties

These go at the *top* of the file, outside any block.

### Colours (`#RRGGBB`)

| Key | Applies to |
| --- | --- |
| `bg_color` | Plasma / background tint (the gradient's HIGH end) |
| `plasma_blend_color` | Plasma gradient LOW end — defaults to black, which reproduces the historical look |
| `text_color` | Default element text colour |
| `ui_text_color` | UI text (menus, buttons, hints) |
| `sel_text_color` | Selected-item text colour |

Colours are 8 bits per channel in hex; alpha is fixed internally (the parser sets it for you).

### Fonts

| Key | Value | Notes |
| --- | --- | --- |
| `default_font` | font file path | The theme's main font; falls back to the built-in font if the file is missing. |
| `font1` … `font15` | font file path | Extra fonts; each defaults to `default_font` if not set. |
| `default_font_size` | int (px) | Size for the default font (defaults to the system default if ≤ 0). |
| `font1_size` … `font15_size` | int (px) | Per-font sizes. |
| `default_font_weight` | 100–900 | Draws the default font heavier. A variable font follows its `wght` axis within its range. A static font, or a weight past a variable font's range, has its outlines grown in code (about 1 px at 18 px for every 300 units). Omit the key for the font's own weight. From [RIPPS2](https://gitlab.com/akilluminati247/RIPPS2) build 114\. |
| `font1_weight` … `font15_weight` | 100–900 | The same, per font. |

Reference a font from an element with `font=N` (0 \= default). `font1=builtin` is
not a real token: the parser builds the path `<theme>/builtin`, that file doesn't exist, so the
load fails and the slot falls back to the embedded default font. The built-in Coverflow view relies
on this file-not-found fallback (and for the built-in Coverflow view the font keys aren't parsed at
all, since font loading is skipped for buffer-loaded built-in themes).

### Other global keys

| Key | Value | Meaning |
| --- | --- | --- |
| `use_default` | 0 / 1 | Use OPL's embedded default assets for anything the theme omits (default 1). |
| `use_real_height` | 0 / 1 | Lay out against the real screen height instead of the virtual 480\. |
| `use_settings_bg` | 0 / 1 | Load the theme's own `settings_bg.png` behind the settings menus instead of the plasma. Theme-supplied only — there is no embedded default, so the built-in themes leave the plasma in place. |
| `coverflow_cover_offset` | int (clamped −1024…1024, default 0\) | Horizontal nudge for the Coverflow carousel (see §9). |
| `cover_ps1_spine` | int, 0–40 (default 13\) | Percent of a PS1 cover's width cut off its left logo strip when **Cover Shape** draws it in a PS2 case. |
| `cover_ps2_band` | int, 0–40 (default 11\) | Percent of a PS2 cover's height cut off its top logo band when **Cover Shape** draws it in a PS1 case, or when **Cover Art** is Crop. |
| `cover_crop_height` | int, 50–100 (default 89\) | With **Cover Art** set to Crop, the height every cover is drawn at, as a percent of a PS2 case's height. |
| `badge_set` | `ripps2` | A disk theme draws RiptOPL's built-in badge pictures (`AttributeImage`) for any badge it does not ship. Without it a disk theme draws only its own badge files. |

<a name="hint-glyphs"></a>

### Button hints and glyphs

These keys come from [RIPPS2](https://gitlab.com/akilluminati247/RIPPS2) ([akilluminati47](https://gitlab.com/akilluminati247), build 90). A theme that sets none of them draws the hint bar
exactly as before. NOT TESTED on hardware.

| Key | Value | Meaning |
| --- | --- | --- |
| `glyph_set` | `theme` / `builtin` / `standard` / `white` | The button pictures every hint draws. `theme` (the default) uses the theme's own glyph PNGs, with the built-in ones filling gaps when `use_default=1`. `builtin` uses the built-in glyphs. `standard` and `white` are two sets built into the ELF, drawn from [RIPPS2](https://gitlab.com/akilluminati247/RIPPS2)'s Adapt and Grunge themes. **Settings → Theme Settings → Button Glyphs** overrides this on every theme; its **Theme** choice follows this key. |
| `hints_hide` | hint list | Hints the theme leaves off the bar, e.g. `hints_hide=star,view`. |
| `hints_order` | hint list | These hints come first, in this order. The rest follow in the order the page adds them. Example: `hints_order=run,info,menu`. |
| `hints_labels` | 0 / 1 | `0` draws the glyphs alone, without the labels. `1` (the default) draws a glyph and its label. |
| `hints_layout` | `row` / `column` | `column` draws one hint a line, down from the `HintText` element's `x`/`y`. A column that would run off the bottom ends on the last line instead. `row` is the default. |
| `hints_spacing` | int, 12–96 (default 28\) | The line pitch of a column. |

A hint list names hints by what they do: `menu`, `run`, `info`, `options`,
`refresh`, `star` (Favorite) and `view` (the L3 view toggle). Their buttons work too:
`start`, `select`, `r3`, `l3`, `cross`, `circle`,
`square` and `triangle`. Separate the names with commas or spaces. Unknown names are skipped,
and a name given twice keeps its first place. The glyph slots a set replaces are cross, circle, square, triangle,
start, select, L1, R1, L3, R3, left and right.

**i Tinting the plasma**

The plasma background is a gradient
between two colours: `plasma_blend_color` is the **low** end and `bg_color` the
**high** end. A key the theme leaves out follows **Settings → Colors**, whose RiptOPL defaults are
`#0C3AA8` (high) over `#00020A` (low), a near-black blue. Set
`plasma_blend_color=#000000` for the classic black low end, or set both to tint the whole
gradient.

<a name="common-properties"></a>

## 4 · Common element properties

Every element block starts with `type=<ElementType>` (see §5). Almost all of them also
accept these positioning/appearance properties:

| Property | Type | Notes |
| --- | --- | --- |
| `x` | int or `POS_MID` | Horizontal position. **Negative \= measured from the right edge.** `POS_MID` \= horizontal centre. |
| `y` | int or `POS_MID` | Vertical position. **Negative \= measured from the bottom edge.** `POS_MID` \= vertical centre. |
| `width` | int or `DIM_INF` | `DIM_INF` \= full screen width. |
| `height` | int or `DIM_INF` | `DIM_INF` \= full screen height. |
| `aligned` | 0 / 1 | `0` \= anchor top-left; `1` \= centre the element on (x, y). |
| `scaled` | 0 / 1 | `0` \= raw pixels; `1` \= ratio-correct (handles widescreen \+ pixel aspect). Use `1` for images you want undistorted. |
| `color` | `#RRGGBB` | Text/tint colour. Defaults to `text_color`. |
| `font` | 0 … 15 | Font index (see §3). Default 0\. |
| `reflection` | 0 / 1 | Draw a mirrored, alpha-faded reflection beneath the element (used by `Coverflow`). Default 0\. |
| `reflection_offset` | int (clamped −1024…1024) | Shift the reflection vertically (e.g. to clear a case base). |
| `enabled` | 0 / 1 | Set `0` to skip the element without deleting the block. Default 1\. |
| `devices` | name list | **This fork.** Show the element only on the listed device pages — honoured by `MenuIcon`, `ItemsList` and `HintText` (ignored elsewhere). See [Per-device placement](#per-device-placement). |

**Value tokens:** `POS_MID` and `DIM_INF` (above), and `#RRGGBB` for
colours. Negative `x`/`y` anchor to the right/bottom edge — let those and the tokens do the
work instead of hard-coding resolution-specific numbers.

<a name="element-types"></a>

## 5 · Element types

Set with `type=`. Elements marked **(item)** redraw whenever you move the selection.

| `type=` | Renders |
| --- | --- |
| `Background` | Full-screen background. With `pattern=BG` it draws the plasma; with a `default=` image it draws that. Must be the first element of its list (auto-added if you omit it). |
| `StaticImage` | A fixed image from `default=` (supports overlays). |
| `StaticText` | Fixed text from `value=`. |
| `AttributeText` **(item)** | Game metadata text — see `attribute=` in §6. |
| `GameCountText` **(item)** | The number of items in the current list. |
| `GameImage` **(item)** | Dynamic art from `pattern=` (cover / screenshot / icon …) with a `default=` fallback. |
| `AttributeImage` **(item)** | A badge image chosen by a game attribute — see §6. |
| `MenuIcon` | The current device/menu icon. |
| `MenuText` | The current menu name, with left/right arrows when there are sibling menus. |
| `ItemsList` **(item)** | The scrolling list of games/apps. First one \= games list, second \= apps, third \= Favorites, fourth \= PS1/VCD. Auto-added if omitted. A list with `devices=` is a per-device *override* and doesn't count toward those slots. |
| `ItemIcon` **(item)** | A per-item icon element (a `GameImage` bound to the `ICO` cache). |
| `ItemCover` **(item)** | The selected item's cover (a `GameImage` bound to the `COV` cache), with optional overlay. |
| `ItemText` **(item)** | The selected item's startup filename. |
| `HintText` | Button hints for the list screen. |
| `InfoHintText` | Button hints for the info screen. |
| `LoadingIcon` | The animated loading spinner (only one per theme). |
| `BdmIndex` | The block-device (BDM) mode indicator — shows which mass device slot is active. |
| `Coverflow` **(item)** | **This fork:** a centred cover-art carousel (see §9). |
| `PSBBNFlow` **(item)** | **This fork:** Collection perspective fan with native menus and COV art. See [PSBBNFlow properties](#psbbn-flow). |
| `SaveIcon` **(item)** | **This fork:** the selected PS2 game's own 3D save icon, spinning (see §10). Draws nothing unless the user turns on **3D Save Icons**. |

Elements are drawn in the order the theme declares them, with one exception: every `ItemText`
is moved to the end of its screen's list, so the selected item's startup filename is never painted over
by art declared after it.

Images keyed on the **`ICO`** suffix — an `ItemIcon`, a `GameImage` with
`pattern=ICO`, or an `ItemsList` with `decorator=ICO` — are the theme's disc art.
The user can hide them with **Disc Artwork** (*Settings → Theme Settings*, on by
default), and that removes the element's `default=` image as well, so plan a layout that still
reads without them. Art keyed on any other suffix, such as `COV` covers and `BG`
backgrounds, is unaffected; a `Background` with `pattern=ICO` is hidden too.

**Logo Artwork** independently gates `LGO` images, theme placeholders and LGO decorators, including custom Coverflow patterns. It is On by default and does not control the game-launch PS2 Logo. See [artwork controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings#artwork-settings).

### Text-element extras

| Property | Used by | Notes |
| --- | --- | --- |
| `value` | `StaticText` | The literal string to show. |
| `attribute` | `AttributeText`, `AttributeImage` | The metadata key (§6). |
| `display` | text | `0` \= always show label \+ value; `1` \= only when the value exists; `2` \= value only (no label). |
| `wrap` | text | `1` \= word-wrap within `width`/`height`. |
| `title` | `AttributeText` | Override the auto-localised label for the attribute. |

<a name="text-room"></a>

### Long text never draws over other elements — *this fork*

When a theme loads, each single-line text element (`StaticText`, `AttributeText`,
`ItemText`, the game count) and each `ItemsList` works out how far its text can run
on its row before it reaches another element of the same screen, or the screen edge. Longer text scrolls
inside that space, one character at a time, pausing at each end. In a list only the highlighted row
scrolls; the other rows end in "…".

- An element the text **starts inside** (a banner or panel you draw the text on) does not count; only
  what the text would run **into** does.
- A `width` you set still limits the text. It now scrolls there instead of being cut off.
- Centred text gets the same room on both sides. `wrap=1` text keeps wrapping as before.
- An image with no `width`/`height` is sized from its `default` image; a
  cover (`GameImage`) with neither is treated as 140×200.
- If the space works out smaller than about three characters, the element is drawn exactly as before.

### List extras

| Property | Used by | Notes |
| --- | --- | --- |
| `decorator` | `ItemsList` | A `GameImage` `pattern` name (e.g. `ICO`) to draw as a small per-row icon next to each entry. |

<a name="per-device-placement"></a>

### Per-device placement (`devices=`) — *this fork*

Normally one `MenuIcon`, one `ItemsList` and one `HintText` serve
**every** device page, so they share a single position. `devices=` lets a theme place them
differently per device: an element with the key draws **only** on the listed pages, and an unfiltered
element of the same type automatically stands down there (no key needed on it), staying the default
everywhere else.

```
# The shared icon spot, used by every page not claimed below.
main3:
type=MenuIcon
x=POS_MID
y=400

# On the MMCE and APA-HDD pages, pin the icon top-right instead.
main4:
type=MenuIcon
devices=mmce,hdd
x=-40
y=24
```

**Device names** (comma-separated, case-insensitive):

| Name | Page |
| --- | --- |
| `usb` | USB mass storage (any slot) |
| `ilink` | iLink / FireWire |
| `mx4sio` | MX4SIO |
| `hdd_bd` | Internal HDD, exFAT (BDM) |
| `hdd` | Internal HDD, APA/PFS |
| `eth` | Network (SMB) |
| `smb` | Alias of `eth` |
| `mmce` | MMCE / memory-card emulator |
| `udpbd` | UDPBD network boot |
| `udpfs` | UDPFS network boot |
| `app` | The Apps tab |
| `fav` | The Favorites tab |
| `bdm` | The generic BDM page before its driver is identified (auto/manual start) |

Rules worth knowing:

- **Only `MenuIcon`, `ItemsList` and `HintText`** honour the key; on
  other element types it parses but has no effect.
- Matching follows the page's **visible device icon**, so a BDM page counts as
  `usb`/`mx4sio`/… once its driver is identified, and as `bdm` before that. In
  the PS1/VCD (L3) view the page keeps the device's identity — filters keep working there via the
  `vcdMain*` family.
- A filtered `ItemsList` is an **override**: it does not consume one of the theme's
  ItemsList slots (games/apps/favs/VCD, claimed in file order), and navigation/paging automatically follows
  whichever list is drawn. Give it its own `x`/`y`/`height` (its row count
  comes from `height`); `decorator=` works as usual.
- **Keep one unfiltered `ItemsList`.** If *every* list in the theme carries
  `devices=`, OPL adds a plain default list (373×316 at 42,42) on the pages nothing covers —
  navigation always needs a list — and it won't match your layout.
- Unknown device names are logged and skipped; if nothing valid remains, the element behaves as if the
  key were absent (shared placement) rather than disappearing.
- Two filtered elements of the same type may list different devices; listing the **same** device
  twice draws both — that's an authoring error, not a picker.
- Themes without the key are untouched — the filter only activates when `devices=`
  appears.

<a name="regular-opl-compat"></a>

### Using RiptOPL themes on regular OPL

RiptOPL themes are designed to load on regular/upstream OPL and degrade gracefully — one theme can
serve both. Regular OPL's parser never aborts on fork content: keys it doesn't know
(`devices=`, `reflection_offset`, `overlay2`,
`plasma_blend_color`, the entire `favsMain*`, `vcdMain*`, `favsVcdMain*`
and `favsAppsMain*` families…) are
simply never read, and unknown element types (`Coverflow`, `PSBBNFlow`) are skipped without stopping the
parse. What to expect there:

- **Invisible:** all pure-key extras above — regular OPL renders the theme as if they weren't
  written.
- **Cosmetic:** `aligned=2` renders centered; `#Size`/`#DiscType`/`#System`
  attributes, the Coverflow carousel and the PSBBN Flow fan are silently absent.
- **Ugly but harmless:** `devices=` layouts — regular OPL draws *every*
  `MenuIcon`/`HintText` block on *every* page (overlapping), and treats a
  second `ItemsList` as the apps list while still drawing it on the games screen. Per-device
  layouts are effectively RiptOPL-only.
- **The one rule:** **always include one plain (unfiltered) `ItemsList`**. A theme
  with none — e.g. a Coverflow-only theme, or one where every list carries `devices=` —
  *crashes regular OPL on the first scroll* (a latent upstream bug in its default-list repair;
  RiptOPL fixed it on our side). Ship the plain list and the theme is safe everywhere.

<a name="image-overlay"></a>

## 6 · Image \& overlay properties (incl. the two-layer system)

Image-type elements (`StaticImage`, `GameImage`, `Background`,
`AttributeImage`, `ItemCover`, `Coverflow`, `PSBBNFlow`) add these:

| Property | Type | Notes |
| --- | --- | --- |
| `default` | asset name | The image to draw / fall back to (a built-in name from §8, or a file in the theme folder). |
| `pattern` | cache suffix | For dynamic art: `COV` (cover), `SCR` / `SCR2` (screenshots), `ICO` (icon), `BG` (background), … |
| `count` | int | Number of cache slots for `pattern` (the engine forces a minimum of 2 for `COV`). |
| `overlay` | asset name | An optional frame drawn *around* the image (a case / bezel). This is **layer 1**. |
| `overlay_ulx`, `overlay_uly` | int | Upper-left corner of the inlaid art inside the overlay. |
| `overlay_urx`, `overlay_ury` | int | Upper-right corner. |
| `overlay_llx`, `overlay_lly` | int | Lower-left corner. |
| `overlay_lrx`, `overlay_lry` | int | Lower-right corner. |
| `overlay2` | asset name | An optional **second** overlay (layer 2\) painted over `overlay`. It shares the element's position/size and takes **no corners of its own**. |

The four overlay corners describe where the *inner* art sits within the overlay frame, in the
element's own coordinate space (relative to `width`/`height`). They scale with the drawn
element, so the cover window tracks the art at any size. Omitted corner keys default to `0`.

**i The two-layer overlay (RiptOPL)**

The draw order is
**cover → `overlay` → `overlay2`**. A single asymmetric frame would force the cover
off-centre; splitting the frame into two layers over a *centred* cover avoids that shift. The fork's
graphics use it as: the cover, then `case` (the transparent plastic / case frame, layer 1), then
`case_overlay` (foliage / decoration, layer 2). Both layers are de-duplicated across every element
that names the same asset, so re-using a layer costs no extra VRAM. `overlay2` is drawn as a plain
pixmap over the cover composite — it never takes corner coordinates.

<a name="attributes"></a>

## 7 · `attribute=` values

Captured in RIPPCSX2 using a sample library. [Capture details and artwork credits](https://github.com/NathanNeurotic/RiptOPL/wiki/UI-Captures).

[![Info page displaying matching SCR artwork](https://nathanneurotic.github.io/RiptOPL/assets/ui/info-okami.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/info-okami.png)

Info page displaying matching SCR artwork

### AttributeText (metadata text)

For `type=AttributeText`, set `attribute=` to a metadata key. The label is
auto-localised (override it with `title=`):

| `attribute=` | Shows |
| --- | --- |
| `Title` | Game title |
| `Genre` | Genre |
| `Developer` | Developer / publisher |
| `Release` | Release date |
| `Description` | Long description (use `wrap=1` \+ a `width`/`height` box) |
| `#Size` | Install size — the value is auto-suffixed with `MiB` |

### AttributeImage (badge chosen by the game's value)

For `type=AttributeImage`, set `attribute=` to one of the keys below. OPL reads the
game's current value for that attribute; where the glyph comes from depends on the theme:

- **Built-in `<OPL>` theme** — draws the embedded glyph whose internal name equals the
  value: `#System=PS2` → `PS2`, `#Media=CD` → `CD`,
  `#Format=ISO` → `ISO`. Attributes with no embedded glyph (e.g. `#DiscType`)
  draw nothing here.
- **Disk theme** — loads `<value>_<attribute>.png` from the theme folder
  (*value first*, the same `<name>_<suffix>` shape as cover art
  `<id>_COV.png`): `PS2_#System.png`, `CD_#Media.png`,
  `PS2DVD_#DiscType.png`. A `default=` gives the fallback badge.

**Disk-theme filename order**

The file is
`<value>_<attribute>`, *not* `<attribute>_<value>` —
`PS2DVD_#DiscType.png` is correct, `#DiscType_PS2DVD.png` is never read. The
`#` is a literal filename character, and the extension must be lower-case `.png`
(the PS2 HDD's filesystem is case-sensitive). These
badges are populated on **every device** — USB/BDM, SMB, MMCE and the internal HDD/HDL (and their PS1/VCD
lists).

| `attribute=` | Axis | Value(s) OPL sets | Disk-theme file |
| --- | --- | --- | --- |
| `#System` | Console (FR #49) | `PS1`, `PS2` | `PS1_#System.png`, `PS2_#System.png` |
| `#Media` | Disc type | `CD`, `DVD` (`APP` for homebrew) | `CD_#Media.png`, `DVD_#Media.png` |
| `#DiscType` | Console \+ media (issue #49) | `PS1CD`, `PS2CD`, `PS2DVD` | `PS1CD_#DiscType.png`, `PS2CD_#DiscType.png`, `PS2DVD_#DiscType.png` |
| `#Format` | Image format | `ISO`, `ZSO`, `UL`, `ELF`, `HDL`, `VCD` | `ISO_#Format.png`, … |
| `Vmode` / `Aspect` / `Scan` / `Players` / `Rating` | Compatibility (value *is* the full glyph name) | `Vmode_ntsc`, `Aspect_w`, `Scan_480p`, `Players_2`, `Rating_3`, … | `<value>_<attribute>.png` |

**i `#DiscType` — one disc glyph per kind**

`#System`
says PS1 vs PS2 and `#Media` says CD vs DVD, but PS1-CD and PS2-CD both report `#Media=CD`,
so a single `#Media` glyph can't tell them apart. `#DiscType` (issue #49) collapses console
\+ media into one token. There are no built-in `#DiscType` glyphs — supply your own in the theme
folder (`PS1CD_#DiscType.png` / `PS2CD_#DiscType.png` / `PS2DVD_#DiscType.png`)
and give the element a **contiguous** `mainN`/`infoN` index (the parser stops at the
first gap). FR #49 also surfaces `#System`/`#Media` on the *main* page, not just
the info page.

<a name="default-assets"></a>

## 8 · Built-in `default=` asset names

You can point `default=` or `overlay=` at any of OPL's embedded textures — no file
needed. (For a theme folder, a same-named file overrides the built-in.)

| Group | Names |
| --- | --- |
| Covers / art | `cover`, `coverapp`, `disc`, `screen`, `screens` (screenshot overlay), `missing` |
| Case overlays | `case` (shared frame, layer 1), `case_overlay` (layer 2, over `case`), `apps_case` (legacy apps-only frame) |
| Device icons | `usb`, `mmce`, `hdd`, `eth`, `app`, `usb_bd`, `ilk_bd`, `m4s_bd`, `hdd_bd` |
| BDM indicators | `Index_0` … `Index_4` |
| Buttons | `cross`, `circle`, `triangle`, `square`, `left`, `right`, `select`, `start` |
| Loading frames | `load0` … `load7` |
| Boot logo | `logo`, `logo0` … `logo6` (animated frames) |
| Backgrounds | `psbbn_bg` (built-in PSBBN background) |
| Format icons | `ELF`, `HDL`, `ISO`, `ZSO`, `UL` |
| Media / console | `APP`, `CD`, `DVD`, `PS1`, `PS2` |
| Aspect / Scan / Vmode / Rating | the badge sets listed in §7 |

`settings_bg` is theme-supplied only (no embedded default). Legacy `Device_*` indicators
were removed in this fork — use the device icons and `Index_*` above.

<a name="coverflow"></a>

## 9 · The Coverflow element

`type=Coverflow` (this fork) renders the game/app list as a centred cover carousel with a
reflection and slide animation. It behaves like a `GameImage` — it uses the same `COV`
cover cache and `overlay`/corner system — but draws 3 or 5 covers fanned out around the selection.
Either a `Coverflow` or `PSBBNFlow` element enables flow navigation on the main
browse pages. **Layout Settings** tunes only the `Coverflow` renderer.

[![Built-in five-cover view](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-five.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/coverflow-five.png)

Built-in five-cover view

### Per-theme properties (in `conf_theme.cfg`)

| Property | Notes |
| --- | --- |
| `default` | Fallback cover when a game's art is missing (e.g. `cover`, or `coverapp` for the apps list). |
| `overlay` \+ `overlay_*` corners | The case art drawn around each cover (e.g. `case`). The corners place the cover *inside* the case window; the engine auto-centres the visible frame and keeps it aspect-correct in both 4:3 and 16:9. |
| `overlay2` | The second case layer (e.g. `case_overlay`), drawn over each cover composite. |
| `reflection` | `1` to draw the mirrored reflection below each cover. Tune with `reflection_offset`. |
| `x`, `y`, `width`, `height` | Carousel position and per-cover size. `width`/`height` should match your case art's pixel size so the overlay corners line up; they also set the box **aspect**. |

**Don't double-correct widescreen**

The carousel applies the
widescreen / pixel-aspect correction itself at draw time, exactly like the stock cover path. Author your covers'
aspect via the element's `width`:`height` only — never try to pre-stretch them. Games use a
PS2-case **portrait** box (184×256); apps and PS1/VCD covers use a **square** box (184×184) to match their
square art. Define a `vcdMain` Coverflow block to give PS1 covers their own square element; omit it and
PS1 games reuse `appsMain` (see §2). More than one of these blocks is live at once on a
**mixed** list, where each row's cover picks the one for its own media kind — so a theme that
overrides `favsMain2` should size it as its **PS2** cover and define `vcdMain2` /
`appsMain2` for the other two kinds, rather than leaving the whole shelf on one shape. To give PS1 or app
*favorites* a carousel of their own, declare a Coverflow block in `favsVcdMain*` or
`favsAppsMain*`: the Favorites PS1 / ELF view draws it, and the All in One shelf uses its cover shape for
those rows. A Coverflow block in **any** family makes the whole theme a Coverflow theme (Left/Right steps
through the list on every browse page), so do this in a theme that already uses Coverflow.

A minimal three-family Coverflow setup (the shape the built-in Coverflow view uses):

```
main2:
    type=Coverflow
    default=cover
    reflection=1
    y=197
    width=184
    height=256        # portrait PS2 case
    overlay=case
    overlay2=case_overlay
    overlay_ulx=0    overlay_uly=0    overlay_urx=184  overlay_ury=0
    overlay_llx=0    overlay_lly=256  overlay_lrx=184  overlay_lry=256
appsMain2:
    type=Coverflow
    default=coverapp
    reflection=1
    y=239
    width=184
    height=184        # square apps box
    overlay=case
    overlay2=case_overlay
    overlay_ulx=0    overlay_uly=0    overlay_urx=184  overlay_ury=0
    overlay_llx=0    overlay_lly=184  overlay_lrx=184  overlay_lry=184
vcdMain2:
    type=Coverflow
    default=cover
    reflection=1
    y=239
    width=184
    height=184        # square PS1 jewel-case box
    overlay=case
    overlay2=case_overlay
    overlay_ulx=0    overlay_uly=0    overlay_urx=184  overlay_ury=0
    overlay_llx=0    overlay_lly=184  overlay_lrx=184  overlay_lry=184
```

### Global Coverflow tuning (NOT in the theme)

These live in `settings_riptopl.cfg` and are exposed in **Settings → Theme Settings → Layout Settings**. They can be edited before selecting a theme and affect `Coverflow` elements. PSBBN Flow uses its fixed layout and animation. They apply to *any* Coverflow theme and are clamped on load:

| Config key | Values | Effect |
| --- | --- | --- |
| `coverflow_count` | 3 or 5 | Number of covers shown (anything else is forced to 3). |
| `coverflow_scale` | px (0…1000) | How much the centre cover grows over the side covers. |
| `coverflow_anim` | ms (0…5000) | Slide-animation duration; `0` \= instant, no animation. |
| `coverflow_dim` | 0 / 1 | Dim the non-centre covers. |

The per-theme horizontal nudge `coverflow_cover_offset` is the one Coverflow knob that *does*
live in the theme (a global key — see §3). For the in-menu walkthrough of these settings, see
[Coverflow](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow).

<a name="psbbn-flow"></a>

## The PSBBNFlow element

Use `type=PSBBNFlow` for the perspective fan. Keep a native `ItemsList` in the same
family for the title row and navigation. Device, app, PS1 and Favorites families inherit
and override slots using the usual contiguous-numbering rules. Adding either flow type
rotates Left/Right and Up/Down on every main browse page in that theme, including pages
with a plain list; info and settings controls keep their normal layout.

[![Built-in PSBBN Flow view](https://nathanneurotic.github.io/RiptOPL/assets/ui/psbbn-flow.png)](https://nathanneurotic.github.io/RiptOPL/assets/ui/psbbn-flow.png)

Built-in PSBBN Flow view

| Property | PSBBNFlow behavior |
| --- | --- |
| `x` | Right edge of the focal square slot; default is screen width minus 37\. Negative values anchor to the right edge. |
| `y` | Top of the focal slot; default 75\. Negative values anchor relative to the bottom edge. |
| `width` | Focal slot size, capped to the renderer's viewport-dependent limit. Defaults to that limit. The renderer preserves portrait/square cover proportions inside the slot. |
| `pattern`, `default`, `count` | Native artwork suffix (default `COV`), missing-art asset and cache capacity. `count` controls cache slots, not the visible tail length. |
| `overlay`, `overlay2`, overlay corners | Native frame layers, scaled with each cover. Author corners against the element's `width` / `height`. |
| `font` | Font for the selected-row/total counter. |

The fan draws up to six neighboring covers and an outgoing foreground cover. Its blue wash,
frame/footer, cubic 25-frame animation and distance shading belong to this renderer.
`coverflow_count`, `coverflow_scale`, `coverflow_anim`, `coverflow_dim` and
`coverflow_cover_offset` affect `Coverflow` only. `PSBBNFlow` fixes centered alignment and
aspect correction, supplies no mirrored reflection, and uses `width` for the square slot;
generic `height`, `aligned`, `scaled`, `color` and `reflection` do not change those choices.

A minimal custom theme, with normal app and PS1 fallbacks:

```
main0:
    type=Background
    pattern=BG
main1:
    type=PSBBNFlow
    default=cover
appsMain1:
    type=PSBBNFlow
    default=coverapp
vcdMain1:
    type=PSBBNFlow
    default=cover
main2:
    type=ItemsList
    x=54
    y=-77
    width=450
    height=24
```

The built-in configuration adds device text, hints, a loading icon and an info-page layout.
See [`misc/theme_psbbn_flow.cfg`](https://github.com/NathanNeurotic/RiptOPL/blob/622f95811e6dd5d958928c9d5e7cefd2c889d81b/misc/theme_psbbn_flow.cfg) for the full example.

<a name="grid"></a>

## The Grid element

Use `type=Grid` for the page's covers in rows and columns. The selected cover is drawn 12% larger and last,
over its neighbours, inside a soft glow and a 2-pixel frame in the selected-text colour; the others are a step darker under
a vignette. Left/Right step one cover; Up/Down step one row and keep the column (a short last row takes its last cover).
With the device sidebar, they wrap between the first and last rows; with `<block>_devices=0`, they switch device page from the top or bottom row. L1/R1 turn a whole page, the cursor keeping its place on it (on a short last page, a place past the last cover takes
the last cover), and wrap at either end as they do in the list; with every cover on one page they do nothing. The grid shows whole pages: the page holding the selection stays still while the cursor moves on it,
a new page slides in as the old one slides out (at Coverflow's Animation Speed; Off turns the slide off), and a short last
page keeps its covers in their cells from the top. A position counter (`12/40`) sits under the grid's lower right
corner.

The devices sit in a slim sidebar on the left, one glyph each, the page on screen lit. Left from the grid's first column
opens it into a drawer with the devices' names; Up/Down there only moves the highlight. Cross activates an inactive highlighted
device and returns to its covers; on the active device it only returns to the covers. Right or Circle also returns without activation. Hold the right stick to one side for half a second and the selected case turns
over to its back cover (`COV2`), the way the stick leans; it stays turned until the stick turns it home.
*Settings → Theme Settings → Layout Settings → Grid Layout* swaps the theme's shape for 4 × 2, 5 × 2, 3 × 2 Large or
6 × 3 Compact (6 × 2, 7 × 2, 5 × 2 and 8 × 3 on a 16:9 picture), and *Dim Side Covers* there makes the vignette full
strength. Idea: [KrahJohlito](https://github.com/KrahJohlito) (multi-view themes); the pages, slide, selection, vignette, case flip, sidebar, tiles and layouts
follow [RIPPS2](https://gitlab.com/akilluminati247/RIPPS2)'s grid ([akilluminati47](https://gitlab.com/akilluminati247)).
Added in [RiptOPL #121](https://github.com/NathanNeurotic/RiptOPL/pull/121); NOT TESTED on hardware. Sidebar, slide, flip, vignette, tiles and Grid Layout: [RiptOPL #196](https://github.com/NathanNeurotic/RiptOPL/pull/196); NOT TESTED on hardware.

| Property | Grid behaviour |
| --- | --- |
| `x`, `y` | Centre of the whole grid; default is the screen centre. |
| `width`, `height` | One cover; default 80 × 112\. In widescreen the cover and the column pitch narrow with the aspect correction. |
| `<block>_rows`, `<block>_columns` | Grid shape, read from the theme's **first** `Grid` block only (navigation needs one column count): default 3 rows of 4, at most 8 columns and 4 rows, and never more than 24 covers (rows are dropped first). Grid Layout, when set, replaces them. |
| `<block>_spacing` | Gap between covers in pixels, from the first `Grid` block; default 16\. |
| `pattern`, `default`, `count` | Native artwork suffix (default `COV`), missing-art asset and cache capacity, as for `Coverflow`. |
| `overlay`, `overlay2`, overlay corners | Native frame layers, scaled with each cover. Author corners against the element's `width` / `height`. |
| `font` | Font for the position counter. |
| `<block>_counter` | `0` hides the position counter; default `1`. From the first `Grid` block. |
| `<block>_title` | `1` draws the selected title on its own line under the grid, centred and kept clear of the counter; default `0`. From the first `Grid` block. |
| `<block>_title_y`, `<block>_title_font` | That line's centre (default: just under the grid) and font slot (default `0`). |
| `<block>_devices` | `0` drops the device sidebar: Up on the top row and Down on the bottom row then switch device page, as Up/Down do in Coverflow, and Left on the first column goes to the last cover of the row above. Default `1`. From the first `Grid` block. |
| `<block>_vignette` | The other covers' vignette: `0` off, `1` weak (default), `2` full. From the first `Grid` block. |
| `<block>_coverless` | A game with no cover art: `default` shows the `default` image (the default), `name` a glass tile with its name, `serial` a glass tile with the serial its case prints (`SLUS-20482`; the name when it has none). From the first `Grid` block. |
| `<block>_flip` | `0` turns the case flip off; default `1`. Each `Grid` block with it keeps a few back covers (`COV2`) in memory. |

For a 16:9 picture, give the grid its own shape with the SD/HD keys (`_sd` / `_hd`): a cover
draws at three quarters of its width there, so more columns fit, e.g. `columns_hd=6`. The built-in Grid view shows
4 × 2 covers of 107 × 150, and 6 × 2 on 16:9, with serial tiles for games without art.

Keep a one-row `ItemsList` in the same family for the selected title. Left/Right step covers and Up/Down step rows
on the pages whose family has a `Grid` element (a family without one, such as `appsMain` falling back to
`main`, uses the family it falls back to); other pages keep their own navigation.

```
main0:
    type=Background
    default=psbbn_bg
    aligned=0
    width=DIM_INF
    height=DIM_INF
main1:
    type=Grid
    default=cover
    rows=3
    columns=4
    spacing=12
    y=250
    width=80
    height=111
main2:
    type=ItemsList
    y=60
    height=24
```

`rows=` written inside the block is the same key as `main1_rows` (the parser prefixes it). Full reference:
[THEME\_ENGINE.md, Grid](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference#grid); the built-in view is `misc/theme_grid.cfg`.

<a name="saveicon"></a>

## 10 · The SaveIcon element

**This fork.** `type=SaveIcon` draws the selected PS2 game's own save icon — the 3D model the PS2
browser shows — spinning, and moving too when the icon is animated. It comes from:

1. the game's **per-game VMC** (slot 1, then slot 2\) when one is assigned and switched on, else
2. the **memory cards** in the console: the newest save of that game on either card. Slot 2 is skipped while
   MX4SIO is enabled, because that is where an MX4SIO sits.

`x`/`y`/`aligned` place the element and `width`/`height`
(64×64 by default) give the box the whole icon fits in, at every angle of its turn; `scaled=1` (the
default) narrows it on a 16:9 screen like any image. Lighting comes from the save's own `icon.sys`.

It draws **nothing** while the user's **3D Save Icons** setting is off (*Settings → Theme Settings*, off by default), on an app row, or when the game has no readable
save. A theme can place it unconditionally, but should not put anything under it that depends on it being there. The
cards are read only once the cursor has rested on a game for a quarter of a second, on the worker that also loads
cover art.

```
main19:
	type=SaveIcon
	x=-128
	y=86
	width=64
	height=52
```

The List and Coverflow views of `<OPL>` place one: List above the cover and Coverflow under the
centre cover, and both between the two screenshots of the info page. The built-in PSBBN Flow
layout does not place a SaveIcon; custom PSBBN Flow themes can add one.

For a PS1 row, the same element draws the card's 2D icon rather than a PS2 3D model. It reads POPSTARTER's `SLOT0.VMC`/`SLOT1.VMC` in the VCD save folder or Ember's `MC1.vmc`/`MC2.vmc` in the game folder. No icon is expected before a save exists. See [PS1 save icons](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games#save-icons).

<a name="coordinates"></a>

## 11 · Coordinates \& scaling

### Author on 640×480

All positions/sizes are written for a virtual 640×480 canvas. OPL
scales that to the active video mode at draw time — you never hard-code 480p vs. 1080i numbers.

### Use `scaled=1` for undistorted art

With `scaled=1`, image
*widths* are corrected for widescreen and the PS2's non-square pixels, so a square stays square in both
4:3 and 16:9. Positions are *not* aspect-scaled, so layouts simply fill the wider screen naturally.

### Anchor to edges, not pixels

Negative `x`/`y` anchor to the
right/bottom edge; `POS_MID` centres; `DIM_INF` fills. Prefer these over magic numbers so
a layout survives resolution changes.

<a name="worked-examples"></a>

## 12 · Worked examples

### An info-page metadata label

```
info3:
    type=AttributeText
    attribute=Title       # the game's title…
    color=#ffffff
    display=0             # 0 = always show "Title: <value>"
    aligned=0            # anchor top-left at (x,y)
    x=33
    y=70
```

Switch `display=2` to drop the "Title: " label and print the value alone; add
`wrap=1` with a `width`/`height` box for a long `Description`.

### A framed cover with the two-layer case

```
main5:
    type=ItemCover         # selected game's cover, COV cache
    default=cover         # fallback when art is missing
    x=-128                # 128px in from the right edge
    y=240
    overlay=case          # layer 1: plastic case frame
    overlay2=case_overlay # layer 2: foliage/decoration, over the cover
    overlay_ulx=0    overlay_uly=0
    overlay_urx=184  overlay_ury=0
    overlay_llx=0    overlay_lly=256   # cover window = full 184×256 of the frame
    overlay_lrx=184  overlay_lry=256
```

### A screenshot with a bezel overlay

```
info14:
    type=GameImage
    pattern=SCR           # first screenshot cache
    default=screen
    x=189
    y=-150               # 150px up from the bottom
    scaled=1             # any non-zero = ratio-correct (same as 1)
    width=200
    height=150
    overlay=screens       # 1px inset bezel around the shot
    overlay_ulx=1    overlay_uly=1    overlay_urx=199  overlay_ury=1
    overlay_llx=1    overlay_lly=149  overlay_lrx=199  overlay_lry=149
```

<a name="complete-sample"></a>

## 13 · A complete, annotated sample theme

This is the shipped default `<OPL>` theme (`misc/conf_theme_OPL.cfg`), annotated.
It is a full, valid `conf_theme.cfg` — copy it into `THM/thm_MyTheme/`, edit, and you have
a working theme. Note the contiguous numbering and the single `appsMain5` override that swaps the
games' portrait cover box for the apps' square one.

```
# ── Global colours ───────────────────────────────────────────────
bg_color=#182580          # plasma tint
sel_text_color=#ffffff    # selected list row
text_color=#324d9e        # default text
ui_text_color=#00FFFF     # menus / hints

# ── Games LIST page (main*) ──────────────────────────────────────
main0:                    # element 0 MUST be the Background
    type=Background
    pattern=BG            # plasma background
main1:
    type=StaticImage
    default=psbbn_bg     # embedded background art
    aligned=0
    scaled=0
    width=DIM_INF         # fill the screen
    height=DIM_INF
main2:
    type=StaticImage
    default=ip            # small corner image
    x=-132               # 132px in from the right
    y=20
    aligned=0
    width=16
    height=16
main3:
    type=MenuIcon         # current device icon
    x=0                   # (add devices=mmce,hdd,… to place this per device — see §5)
    y=0
    aligned=0
    scaled=0
    width=DIM_INF
    height=DIM_INF
main4:
    type=ItemsList        # the scrolling game list (first ItemsList = games)
    x=30
    y=70
    aligned=0
    width=400
    height=350
main5:
    type=ItemCover        # selected cover, with the two-layer case frame
    default=cover
    x=-128
    y=240
    overlay=case          # layer 1 (plastic case)
    overlay2=case_overlay # layer 2 (over the cover)
    overlay_ulx=0    overlay_uly=0
    overlay_urx=184  overlay_ury=0
    overlay_llx=0    overlay_lly=256   # portrait 184×256 window
    overlay_lrx=184  overlay_lry=256
appsMain5:                # APPS override of slot 5: square cover box
    type=ItemCover
    default=coverapp
    x=-128
    y=-198               # 198px up from the bottom
    overlay=case
    overlay2=case_overlay
    overlay_ulx=0    overlay_uly=0
    overlay_urx=184  overlay_ury=0
    overlay_llx=0    overlay_lly=185   # square 184×185 window
    overlay_lrx=184  overlay_lry=185
main6:
    type=LoadingIcon      # animated spinner (one per theme)
    x=-320
    y=-240
main7:
    type=BdmIndex         # active mass-device slot indicator
    x=7
    y=-35
    width=4
    height=32

# ── Game INFO page (info*) ───────────────────────────────────────
info0:
    type=Background
    pattern=BG
info1:
    type=StaticImage
    default=psbbn_bg
    aligned=0
    scaled=0
    width=DIM_INF
    height=DIM_INF
info2:
    type=StaticImage
    default=ip
    x=-132
    y=20
    aligned=0
    width=16
    height=16
info3:
    type=AttributeText    # Title:
    attribute=Title
    color=#ffffff
    display=0
    aligned=0
    x=33
    y=70
info4:
    type=AttributeText    # Developer:
    attribute=Developer
    color=#ffffff
    display=0
    aligned=0
    x=33
    y=89
info5:
    type=AttributeText    # Size: (auto-suffixed " MiB")
    attribute=#Size
    color=#ffffff
    display=0
    aligned=0
    x=33
    y=108
info6:
    type=AttributeText    # word-wrapped description box
    attribute=Description
    display=0
    color=#ffffff
    aligned=0
    x=33
    y=127
    width=590
    height=60
    wrap=1
info7:
    type=AttributeImage   # disc badge (CD/DVD/APP)
    attribute=#Media
    default=APP
    width=32
    height=16
    x=55
    y=-252
info8:
    type=AttributeImage   # format badge (ISO/ELF/…)
    attribute=#Format
    default=ELF
    width=32
    height=16
    x=86
    y=-252
info9:
    type=AttributeImage   # video-mode badge
    attribute=Vmode
    default=missing
    width=32
    height=16
    x=117
    y=-252
info10:
    type=AttributeImage   # aspect badge
    attribute=Aspect
    default=missing
    width=32
    height=16
    x=148
    y=-252
info11:
    type=AttributeImage   # scan-mode badge
    attribute=Scan
    default=missing
    width=32
    height=16
    x=179
    y=-252
info12:
    type=AttributeImage   # players badge
    attribute=Players
    default=missing
    width=32
    height=16
    x=210
    y=-252
info13:
    type=AttributeImage   # rating badge
    attribute=Rating
    default=no_Rating
    x=-76
    y=-252
    width=128
    height=16
info14:
    type=GameImage        # screenshot 1, with a 1px bezel overlay
    pattern=SCR
    default=screen
    x=189
    y=-150
    scaled=2              # any non-zero = ratio-correct (same as 1)
    width=200
    height=150
    overlay=screens
    overlay_ulx=1    overlay_uly=1    overlay_urx=199  overlay_ury=1
    overlay_llx=1    overlay_lly=149  overlay_lrx=199  overlay_lry=149
info15:
    type=GameImage        # screenshot 2
    pattern=SCR2
    default=screen
    x=-191
    y=-150
    width=200
    height=150
    overlay=screens
    overlay_ulx=1    overlay_uly=1    overlay_urx=199  overlay_ury=1
    overlay_llx=1    overlay_lly=149  overlay_lrx=199  overlay_lry=149
```

<a name="see-also"></a>

## See also

- [Coverflow \& PSBBN Flow Choose a cover-art theme and learn its controls](https://github.com/NathanNeurotic/RiptOPL/wiki/Coverflow)



- [PS1 / PS1 view Where the vcdMain family is used](https://github.com/NathanNeurotic/RiptOPL/wiki/PS1-Games)



- [Favorites The favsMain/favsInfo family](https://github.com/NathanNeurotic/RiptOPL/wiki/Favorites)



- [Settings Reference Selecting \& applying a theme](https://github.com/NathanNeurotic/RiptOPL/wiki/Settings)



- [POPStarter docs ↗ PS1 internals: config table, IGR, cheats, multi-disc](https://nathanneurotic.github.io/POPSLoader/)

<a name="udpfs-artwork"></a>

## Artwork on UDPFS shares

For UDPFS Files mode, place game artwork in the share's `ART/` directory using the normal title-ID and artwork-suffix naming convention described above. On a case-sensitive server, RiptOPL's #888 resolver recognizes ASCII case variants such as `art/`. It prefers canonical `ART/` when populated, or a populated alternative when canonical ART is empty. Keep one artwork directory to avoid ambiguous split collections.

This resolves the directory spelling, not every filename's case. Match the game startup ID and expected suffix exactly on case-sensitive shares. An interrupted directory index is discarded so ordinary file lookup can continue. If artwork remains missing, verify that the server shares the intended root, the files are present and readable, and the same files load from another device. Include the RiptOPL commit and server version in the report.

**Detailed reference:** [Theme engine: full authoring reference](https://github.com/NathanNeurotic/RiptOPL/wiki/Theme-Engine-Reference).

---

Source: [themes.html @ 2b83cc96127e](https://github.com/NathanNeurotic/RiptOPL/blob/2b83cc96127e3719d5edf9bb9a0a4f06fdabf154/themes.html).
[Read on the documentation website](https://nathanneurotic.github.io/RiptOPL/themes.html).
