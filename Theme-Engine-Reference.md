# Theme engine: full authoring reference

Read [the current wiki guide](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes) or [the complete source reference](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md).

This page keeps older wiki links working. Detailed source sections are indexed below instead of duplicating a guide that can drift from its website version.

<a name="-contiguous-numbering-rule"></a>

- [ contiguous numbering rule](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#-contiguous-numbering-rule)

<a name="1-file-structure"></a>

- [1 file structure](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#1-file-structure)

<a name="10-a-note-on-coordinates--scaling"></a>

- [10 a note on coordinates  scaling](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#10-a-note-on-coordinates--scaling)

<a name="2-global-properties"></a>

- [2 global properties](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#2-global-properties)

<a name="3-common-element-properties"></a>

- [3 common element properties](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#3-common-element-properties)

<a name="4-image--overlay-properties"></a>

- [4 image  overlay properties](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#4-image--overlay-properties)

<a name="5-element-types"></a>

- [5 element types](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#5-element-types)

<a name="6-attribute-values"></a>

- [6 attribute values](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#6-attribute-values)

<a name="7-built-in-default-asset-names"></a>

- [7 built in default asset names](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#7-built-in-default-asset-names)

<a name="8-the-coverflow-element-this-fork"></a>

- [8 the coverflow element this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#8-the-coverflow-element-this-fork)

<a name="9-the-saveicon-element-this-fork"></a>

- [9 the saveicon element this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#9-the-saveicon-element-this-fork)

<a name="alternate-background-alt--this-fork"></a>

- [alternate background alt  this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#alternate-background-alt--this-fork)

<a name="attributeimage-badge-chosen-by-value"></a>

- [attributeimage badge chosen by value](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#attributeimage-badge-chosen-by-value)

<a name="attributetext-metadata-text"></a>

- [attributetext metadata text](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#attributetext-metadata-text)

<a name="block-families"></a>

- [block families](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#block-families)

<a name="button-hints-and-glyphs"></a>

- [button hints and glyphs](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#button-hints-and-glyphs)

<a name="colors-rrggbb"></a>

- [colors rrggbb](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#colors-rrggbb)

<a name="disctype-worked-example-issue-49"></a>

- [disctype worked example issue 49](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#disctype-worked-example-issue-49)

<a name="fallback-views"></a>

- [fallback views](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#fallback-views)

<a name="fonts"></a>

- [fonts](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#fonts)

<a name="global-coverflow-tuning-not-in-the-theme"></a>

- [global coverflow tuning not in the theme](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#global-coverflow-tuning-not-in-the-theme)

<a name="grid"></a>

- [grid](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#grid)

<a name="grid-element-properties"></a>

- [grid element properties](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#grid-element-properties)

<a name="list-extras"></a>

- [list extras](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#list-extras)

<a name="mixed-lists-the-page-picks-the-family-each-row-picks-its-own-cover"></a>

- [mixed lists the page picks the family each row picks its own cover](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#mixed-lists-the-page-picks-the-family-each-row-picks-its-own-cover)

<a name="one-file-themes-thm_nametar--this-fork"></a>

- [one file themes thm_nametar  this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#one-file-themes-thm_nametar--this-fork)

<a name="opl-theme-engine--authoring-reference"></a>

- [opl theme engine  authoring reference](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#opl-theme-engine--authoring-reference)

<a name="other-global-keys"></a>

- [other global keys](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#other-global-keys)

<a name="per-device-placement-devices--this-fork"></a>

- [per device placement devices  this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#per-device-placement-devices--this-fork)

<a name="per-theme-properties-in-conf_themecfg"></a>

- [per theme properties in conf_themecfg](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#per-theme-properties-in-conf_themecfg)

<a name="psbbn-flow"></a>

- [psbbn flow](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#psbbn-flow)

<a name="psbbnflow-element-properties"></a>

- [psbbnflow element properties](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#psbbnflow-element-properties)

<a name="sd-and-hd-layouts-_sd--_hd--this-fork"></a>

- [sd and hd layouts _sd  _hd  this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#sd-and-hd-layouts-_sd--_hd--this-fork)

<a name="text-element-extras"></a>

- [text element extras](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#text-element-extras)

<a name="using-riptopl-themes-on-regular-opl"></a>

- [using riptopl themes on regular opl](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#using-riptopl-themes-on-regular-opl)

<a name="views-multi-view-themes--this-fork"></a>

- [views multi view themes  this fork](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md#views-multi-view-themes--this-fork)


**Related guide:** [Themes](https://github.com/NathanNeurotic/RiptOPL/wiki/Themes).

---

Source: [docs/THEME_ENGINE.md @ 239c8a308350](https://github.com/NathanNeurotic/RiptOPL/blob/239c8a308350310d0a936244668d25db4f17ed26/docs/THEME_ENGINE.md).
