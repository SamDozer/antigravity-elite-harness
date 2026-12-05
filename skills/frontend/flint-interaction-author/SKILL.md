---
name: flint-interaction-author
description: "Use when a Flint chart should carry notes, shaded regions, outlines, emphasis or reference lines (updates), or respond to the reader (highlight, zoom, brush, legend toggle, reorder, filter). Do NOT use when writing JS/TS application mounting or bespoke gesture code (use flint-app-author) or authoring static chart specs (use flint-chart-author)."
source_repo: microsoft/flint-chart
license: MIT
---


# flint-chart: interactions and updates on a chart

Two things go beside a chart input, and both are optional:

- `interaction_spec`: behaviour, what the reader can do. `{ "interactions": [ { "type": <preset>, "options"?: { … } } ] }`.
- `updates`: state, marks the agent leaves on the chart (notes, emphasis, a
  shaded range, a reference line). A list of `{ "id", "ops": [ … ] }` layers.

A gesture's handler and an agent write the same layers, so when the request
is for something the reader can do themselves, give them the gesture; when it
is a point the agent makes, write the update. The chart itself is the
`flint-chart-author` skill. Everything here runs on the Vega-Lite backend; a
static render and the other backends ignore both. Code (mounting, `onChange`,
linking charts in an app, a gesture no preset gives) is the `flint-app-author`
skill; on an MCP board, charts connect through `link_spec` (the
`flint-board-author` skill).

Use only the names in this skill and in `list_interaction_presets`. When the
request asks for a behaviour no preset gives, say which preset comes closest
and what it leaves out.

## Add interactions

### When

A mounted chart already shows each mark's values in a tooltip, and a click on
a legend item dims the other groups. Add behaviour only for a reason:

1. **The user asks for it**, by naming a gesture ("brush a period", "zoom",
   "toggle the legend") or by describing what the chart should do ("click a
   line so it stands out", "slide along the years", "let me pick the year").
   "Make it interactive" is an ask with nothing named: one or two presets
   that fit the chart.
2. **The chart works with other charts** on a board: behaviour is what
   connects the views.
3. **The data needs it to be read**: more detail than the chart can show at
   its size (a long dense series, a crowded cluster, a map) that the reader
   will want to see closer. Shape the chart first (an aggregate, a scale, a
   filter); behaviour is a way to move closer (`navigate`, `brush-zoom`). Many
   series is not this reason: fewer series is a shaping choice, and picking
   them apart waits for the user to ask.

Otherwise add nothing. A question about the data is answered by the chart and
the reply, and a chart shown in a live view has asked for nothing.

### Pick presets

Take the preset whose gesture the user named, or whose purpose meets what
they described, one per job and as few jobs as the reason holds: one or two
entries for most charts, none added to round out a set.
`list_interaction_presets` with `chartType` lists the presets the type
supports, what each needs, its reset and every option.

| Preset | Gesture | What it is for |
| --- | --- | --- |
| **Single one thing out** | | |
| `click-highlight` | Clicks a mark, a legend item, or an axis label; it stays emphasised and the rest mute. Shift-click adds. | Keeps one mark, series, or category in focus against the rest while the reader looks at it; in an app, the selection the app reads. |
| `click-group-focus` | Clicks a mark; every mark in its group stays emphasised. `groupBy` names the group field. | Follows one group (a country's line, a species' points) across the chart from any of its marks. |
| `hover-group-focus` | Hovers a mark; its group stands out until the pointer leaves. `groupBy` names the group field; `emphasis` is `"auto"` (a line widens and the rest stay as drawn; points, bars, and slices dim the rest), `"highlight"`, or `"spotlight"`. | Picks one group out of many overlapping ones at a glance, without a click. |
| `axis-highlight` | Clicks (or with `event: "hover"`, hovers) a discrete axis label; that category's marks emphasise. | Picks a whole row or column, a category or a month, through its axis label. |
| **Read values** | | |
| `inspect` | Moves over the plot; a guide follows the pointer and the nearest mark on the chosen axes reads out. `mode` picks the axes and a comparison (`"x>"` reads every mark past the pointer). | Reads exact positions on guides: a crosshair on one or both axes, or every mark past a threshold. One mark's values are already in the tooltip. |
| `inspect-index` | Moves along the index axis; every series reads out at that position on one guide, each value labelled in its series colour and the position named at the axis. `show: "single"` reads one series and switches it through the legend; `seriesBy` names the series field when the chart draws one series at a time; `displayValue: false` keeps the guides and drops the labels. | Reads several series at the same position side by side, on one guide. With one series it repeats the tooltip. |
| **Focus a region** | | |
| `select` | Drags a rectangle; the marks inside emphasise. `mode: "stateful"` keeps the rectangle on screen to move and resize. | Picks out the marks in an area of a two-dimensional spread, to see which they are. |
| `lasso-select` | Draws a freehand region; the marks inside emphasise. | Picks out an irregular cluster that a rectangle would not fit. |
| `brush-x`, `brush-y` | Drags an interval along one axis; the marks in it emphasise. `mode: "stateful"` keeps the interval on screen to move and resize. On a polar chart the x brush is a sector. | Marks a period or a value range, to see what falls in it. |
| `brush-angle` | Drags an angular sector on a pie, donut, rose, or radar; the slices in it emphasise. | Takes adjacent slices of a part-to-whole chart together. |
| `linked-brush` | Drags a region; the groups inside emphasise in every chart that mounts the same preset. `groupBy` names the shared field; `mode: 'stateful'` keeps the rectangle on screen to move or resize. | Connects charts: groups picked in one show in every chart that shares the field. |
| **Move the view** | | |
| `navigate` | Drags to pan; wheels or pinches to zoom a continuous axis. `axes` limits it; `pan: false` leaves the plot drag free. On a map it moves the projection; on a globe (a world Choropleth with `projection: "orthographic"`) a drag turns the sphere and the zoom stays centred. On a map, `geometry.domain.focus` names the region at the centre. | Moves through a chart that holds more detail than fits at its size: a long series, a dense cluster, a map. |
| `brush-zoom` | Drags a rectangle; the chart flies into it. | Jumps into one stretch or box of a dense chart, and back out. |
| **Reduce or rearrange** | | |
| `legend-toggle` | Clicks a legend item; its series hides or returns. Hidden series are a setting and survive every reset. | Takes series out of view and brings them back, so the rest read without them. |
| `drag-reorder` | Drags a discrete axis label to a new place; the categories reorder. | Lets the reader set the order of the categories. |
| `filter-controls` | Picks values in controls beside the chart; the rows that fail are removed, or muted with `mode: "highlight"`. One control per listed field. | Switches the chart between subsets of a field it does not draw: a year, a group, a scenario. |
| **Mark for the reader** | | |
| `click-annotate` | Clicks a mark; a note with its value pins to it. | Leaves the values of chosen marks written on the chart, where there is room beside them for a note. |
| **Hand a gesture to the app** | | |
| `double-activate` | Double-clicks a mark; the mark activates and the host reads it. | Hands a mark to the app as an action, apart from selecting it. |
| `long-press` | Holds a mark (500 ms); the mark activates. The touch spelling of the same activation. | The same hand-off, on touch. |
| `context-activate` | Right-clicks or long-presses a mark; the host receives a context target and draws its own menu. | Hands a mark to a menu the app draws. |
| `context-menu` | The reader picks marks and a menu of the app's actions opens beside them; picking one emits `menu-select` with the item's id and the marks. `gesture` picks how: `rectangle` (default), `lasso`, `brush-x`, `brush-y`, `click`, `right-click`, `long-press`. `items` is required: `[{ "id", "label" }]`. One entry; it brings its own selection. | Offers the app's actions on the marks the reader picks, in a menu Flint draws. |
| **Read without a pointer** | | |
| `accessible-navigation` | Tabs into the chart and walks titles, axes, legends, facet headers, series, and marks with the arrow keys; Enter goes a level in, and inside a level Tab steps through it before moving on. Each step says what the element is and emphasises its data. Space on a focused element runs the click presets. | Makes the chart readable from the keyboard and a screen reader. |

Within a family the rows answer neighbouring questions, so one chart takes
one of them: `inspect` reads the marks near the pointer, `inspect-index` reads
every series at one index; `select` takes an area, `brush-x` a period, `lasso`
a shape; `navigate` moves continuously, `brush-zoom` jumps into a box;
`double-activate`, `long-press`, and `context-activate` are three spellings of
"hand this mark to the app" for a mouse, a finger, and a menu.

**`filter-controls`.** It draws real controls beside the chart and changes the
rows the chart shows, so it answers a request that names a field to filter by
("filter by region", "one year at a time", "let me pick the group"), or a data
column the chart does not encode whose values are versions of the same chart:
a year in a snapshot scatter, a population group, a scenario. A field the
chart already draws has its own preset: the colour field `legend-toggle`, a
continuous axis `brush-x` or `navigate`, a category on an axis
`click-highlight`; and the measure the chart plots is the chart. List `fields`
explicitly, one or two, three at most: unlisted, the preset picks up to four
categorical and temporal fields itself. One entry per chart. A fixed subset
belongs in the data, and slices side by side are a facet in the
`flint-chart-author` skill.

### Conflicts

Each trigger has one owner; a later entry that asks for a taken trigger
yields it with an `info` warning, or is dropped with a warning when it
cannot work without it. Four triggers are shared:

| Trigger | Asked for by | Free it with |
| --- | --- | --- |
| The plot drag | `navigate` with pan on, every region preset, `brush-zoom`, `drag-reorder` | `"pan": false` on `navigate` beside one region preset |
| The double-click | `double-activate`, and any entry whose `reset` holds `double-click` (`navigate` and `brush-zoom` by default) | `"reset": ["escape"]` on `navigate` or `brush-zoom` |
| The legend click | `legend-toggle`, `click-highlight`, `inspect-index` with `show: "single"` | `"targets": ["mark"]` on `click-highlight` |
| The retained mark focus | `click-highlight`, `click-group-focus` | one of them |

`accessible-navigation` takes no pointer trigger, so it sits beside any
entry. The data confirms what the chart type cannot promise. An entry that fails one
of these at mount is dropped with a warning:

- `legend-toggle` needs a colour field bound to a discrete legend.
- `navigate` and `brush-zoom` need a continuous, unfaceted axis.
- `drag-reorder` needs a discrete axis in the bound encodings.
- `inspect-index` needs an index axis, which it finds itself: the temporal
  axis, else the discrete axis beside a measure, else x. A horizontal bar
  chart reads along y with no option; `axis` overrides the choice. `seriesBy`
  names the series field when the chart draws one series at a time.
- `click-group-focus`, `hover-group-focus`, and `linked-brush` need `groupBy`,
  a bound field.

### Write and validate

Every entry is `{ "type": <preset>, "id"?: <string>, "options"?: { ... } }`:
options nest under `options` (`reset` is one of them, set only to free a
trigger), and `id` sits on the entry, needed only when one preset appears
twice.

```json
{
  "interactions": [
    { "type": "click-highlight", "options": { "targets": ["mark"] } },
    { "type": "legend-toggle" }
  ]
}
```

`show` checks it as it draws (`validate_chart` without a card).
An unknown `type`, an option beside `type`, an `id` inside `options` or a
missing required option is an error. A dropped or yielded entry is a warning
that names the entry and what it needed:

```
Interaction "legend-toggle" requires a discrete legend; Bar Chart has none. The interaction was dropped.
```

Fix or drop what it warns about.

## Detailed Reference

For complete schemas, options, worked examples, and validation checklists, read `references/guide.md`.
