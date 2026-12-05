## Update the chart

A chart opens clean. `updates` add the agent's own marks to it only for one
of these reasons; without one, what the agent wants to say goes in its reply.

1. **The user asks for marks on the chart.** They name one ("label the peak",
   "highlight Japan", "a line at $3", "shade the recession"), or describe a
   chart that has to tell its point on its own ("for a slide").
2. **The user asks about a chart already on screen.** The answer points at
   the chart: emphasise the rows, note the value, frame the range.
3. **A requested interaction needs a starting state.** "Look at one year,
   then slide along" opens on that year with `set-viewport`.
4. **A concrete question, pointed at lightly**, as below.

### Muted annotations

A question about particular values (a peak, a value at a date, a difference,
a crossing, a threshold, which items pass one) may point at its answer
without being asked. An overview question ("how did it move", "is there a
relationship") gets none.

- **The title says it; the annotation points.** The answer is in the title
  (and the reply). On the chart, only what directly answers the question: one
  mark, two for a difference or a crossing, one span, or one small set.
- **A label names what it points at.** A few words that still mean something
  on their own: the value and what identifies it ("$5.01 · Jun 13, 2022",
  "China 26, Russia 23"). Not a bare tag ("Peak", "Max"), not a sentence, not
  a repeat of the title or of a value label the chart already prints.
- **Room decides the form, not the chart type.** Where there is open space
  beside the answer, a short label. Where marks fill the space round it (a
  full grid of cells, a dense cluster, a bar that already prints its value),
  the highlight alone: `annotate-text` with `text: ""` draws the ring or
  outline and no caption. Many answers (more than three or four) get emphasis
  with no labels, and the list goes in the reply.
- **Light forms.** A mark: `annotate-text` with the default `highlight:
  'light'`, or `'strong'` for an outline. A span or band: one
  `annotate-region` under the marks, low opacity, a caption only when the
  title does not give the range and the plot has room above it. A small set:
  `set-style` with `state: 'emphasized'`, `emphasis: 'light'`, or an outline
  per member. A clear cluster: one `annotate-enclosure`, no caption when the
  legend names it. A value the question names: a plain `set-overlay` rule.
- **The answer is in view.** A pointer on a mark the reader cannot see is
  nothing. On a chart that scrolls or opens zoomed (a long heatmap, a wide
  calendar), narrow the data to the stretch that holds the answer, or open
  the viewport on it.
- **Not muted:** notes that tell a story, several shaded episodes, context the
  question did not ask about, `strong` or `exclusive` emphasis. Those need an
  ask (reason 1).

Text and paint come from the theme: notes take its annotation type, rings,
outlines and enclosures its `interaction.highlight`. Set them per update
(`value.style`, `value.highlightStyle`) only when the user asks.

### The state

After every build and every committed gesture, the MCP chart view sends the
agent the card's state in field terms: the chart after the reader's panel
edits, each op of your updates as applied (✓) or not and why (✗), what the
reader selected, hid or filtered, and the viewport. Read it before writing,
so an update does not undo what the reader set. The rows you were given are
the source of every value; nothing is computed that the chart cannot verify.

### Ops

| Op | It is for | Effect | Shape | Needs |
| --- | --- | --- | --- | --- |
| `set-style` | The marks the chart already draws: emphasize some, fade some, hide some, recolour some. A highlight is this op with `state: 'emphasized'`. | Emphasize the targets and recede the rest; recolour; fade; hide. `emphasis` sets how far the rest recede: `'light'` (default; they stay readable), `'strong'`, `'exclusive'` (only the targets read). | `{ op, targets: UpdateTarget[], value: StyleSpec }` | marks |
| `annotate-text` | One mark, a stretch of a line or area, a leg of a map route (`visual: { kind: 'path' }` on the row it leaves from), a slice or a region that should carry a note. | Set a caption beside it: plain words haloed in the page, a leader only where needed, never a card; `null` clears it. `highlight` marks what it names: `'none'`, `'light'` (default), `'strong'`, `'exclusive'` (the rest recede, so no separate `set-style` emphasis is needed). The caption takes the theme's annotation type (else the axis labels' face a size up); `style` sets one note's `fontSize`, `fontWeight` or `color`; `highlightStyle: { color, width }` its ring or outline, over the theme's `interaction.highlight`. `text: ""` draws the highlight alone (an outline or ring, no caption); with `text` omitted the chart words the note itself. For a boxed callout use `set-overlay` or `set-freeform-overlay`. `set-annotation` is its deprecated name; do not write it. | `{ op, target: UpdateTarget, value: { text, anchor?: 'segment' \| 'point', highlight?, style?: { fontSize?, fontWeight?, color? }, highlightStyle?: { color?, width? } } \| null }` | one resolved element |
| `annotate-region` | A stretch of the plot: a period, a band of values, a box, a run of categories. | Shade it, with an optional caption set on it; `null` clears it. | `{ op, name, value: { x?: [lo, hi] \| categories, y?: [lo, hi] \| categories, text?, color?, opacity?, layer?: 'under' \| 'over', placement?: 'top' \| 'bottom' \| 'left' \| 'right' \| 'center' \| 'above' \| 'below' } \| null }`; on a map `longitude: [west, east], latitude: [south, north]` in place of x and y | x or y scales, or a map (not a pie or radar) |
| `annotate-enclosure` | A group of marks that belong together: a cluster, a run of bars, a block of cells. | Outline each target group; one optional caption shared by them, with leaders to two or three outlines; `null` clears it. | `{ op, name, value: { targets: UpdateTarget[], text?, shape?: 'hull' \| 'rect' \| 'ellipse' \| 'circle', connect?: 'auto' \| 'all' \| 'none', color?, width? } \| null }` | marks |
| `set-viewport` | The range or region the chart should frame. | Frame a continuous domain. | `{ op, axes: 'x' \| 'y' \| 'xy', value: { x?: [lo, hi], y?: [lo, hi] } }`; on a multi-level map `value: { region: { key } }` | `navigate` or `brush-zoom` mounted on that axis |
| `set-order` | The order of the categories on a discrete axis. | Reorder the axis; list every category in the order wanted. | `{ op, scope: 'category', field, values: unknown[] }` | `drag-reorder` mounted on that axis |
| `set-overlay` | Marks the chart does not draw: a reference line, a threshold band, a forecast, a sketch of rows. | Draw new rows through the plot's own scales. | `{ op, name, value: { mark, data: { values }, encodings: { x?, y?, x2?, y2?, order?, color?, text? }, role, interactive?, projectable?, style? } \| null }`; on a map `longitude`, `latitude` (and `longitude2`, `latitude2` for a rule or rect) in place of x and y | x and y scales, or a map |
| `set-freeform-overlay` | A custom shape with no data behind it. | Draw SVG, or a clone of marks, over the plot. | `{ op, name, value: { coordinateSpace: 'plot' \| 'renderer', body: [{ type: 'svg', content } \| { type: 'clone', targets, transform?, opacity? }] } \| null }` | — |
| `set-data` | The rows the chart draws, for playback or a swap. | Replace every row; the rows carry every encoded field. | `{ op, source: 'main', value: { rows } }` | inline data |

`StyleSpec` is `{ state?, emphasis?, opacity?, visible?, fill?, stroke?,
strokeWidth?, mutedOpacity? }`. Two states matter from outside: `emphasized`
keeps the targets at full ink and recedes every other mark by `emphasis`
(`'light'` by default, `'strong'`, `'exclusive'`; `mutedOpacity` sets the level
outright); `normal` with `targets: []` clears the layer. `opacity` on the
targets fades a subset and leaves the rest alone; `opacity: 0` hides marks and
keeps the axes, where `visible: false` removes the rows and shrinks the scales.

Overlay marks are `line`, `point`, `rule`, `rect`, `text`. `encodings` name
fields of the overlay's own rows, projected through the chart's x, y, and
colour scales. `style` takes `stroke`, `strokeWidth`, `strokeDash` (lengths, or
`'dash'` / `'dot'`), `fill`,
`fillOpacity`, `opacity`, `pointRadius`, `fontSize`, `fontWeight`, `fontStyle` (`italic`), `textAlign`
(`start`, `middle`, `end`), `dx`, `dy`. A `line` takes its stroke and a `text`
its fill from the `color` encoding; a `point` takes `style.fill`. A `text` sits on
the data, so it draws a halo in the chart's background; `stroke` sets another
colour, `strokeWidth` its width, and `stroke: 'none'` drops it, as a faint
watermark wants.

Two ops need a preset the chart mounts: `set-viewport` needs `navigate` or
`brush-zoom` on that axis, `set-order` needs `drag-reorder`. The host says
which are mounted, or the state shows `viewport` and `categoryOrder`. On a
chart that mounts neither, say so and offer an emphasis; `set-data` replaces
what the chart shows and is not a frame. Legend values belong to
`legend-toggle`: no update hides or restores one, and a series fades with
`opacity` instead.

### Targets and values

A target is one of three forms:

```ts
{ select: { key: { Country: 'Japan' } } }                 // marks with these values
{ select: { where: { Region: { in: ['Asia', 'Europe'] }, Month: { range: ['2025-03', '2025-06'] } } } }  // a set of marks
{ visual: { kind: 'mark', role: 'mark' }, elements }      // elements from an event or the state
```

- A `where` describes a set, in the words filters use: each field `in` a list
  or within a `range` (ends included; `null` leaves an end open), and every
  field must hold. Use it for a period, a band of values, or several categories
  at once, where a key would need one target per row. `set-style` and an
  enclosure's targets take a `where`; a note or an order names one mark, so it
  takes a key.
- Use the annotation ops to put a message on the chart: a note
  (`annotate-text`) on a mark, a shaded region (`annotate-region`) over a
  stretch of the plot (two bounds on a continuous axis, `null` for the plot's
  end, or adjacent categories on a banded one), or an outline
  (`annotate-enclosure`) round a group of marks, each with optional text.
  Leave colour, shape and placement to the chart unless the request names
  them. A note marks its own target through `highlight`; do not pair it with
  a `set-style` emphasis to make the mark stand out. A stretch of a line or
  area that spans a period is a region, not a note on one segment.

- A selector key names fields the chart encodes (`x`, `y`, `color`, `detail`,
  `size`, …) and matches rows by equality, so `'2007'` and `2007` differ. One
  key may cover many marks (`{ Continent: 'Africa' }` takes every African
  mark); several fields narrow it; an annotation's key covers one. On a line
  or area chart, a key on the series field covers the whole line and a key on
  the x field covers the segment that starts at that row, so a run of segments
  is one target per row. The last row of a line starts no segment; its key
  takes the segment that ends there. A note on an x key marks the segment, for
  a change from one row to the next ("2019 → 2020: +4%"); `anchor: "point"`
  marks the row's own point, for its value ("Dec 2022: $0.87B"). A note on
  the last row is always at its point.
- Annotation text says what the chart does not ("Promotion launched", "Lowest
  in Q3"), not a value or label it already prints (`note_repeats_chart`). The
  title states the finding; a note puts its specifics on the mark, and names
  the mark where the chart does not (a dot on a scatter).
- A field the chart does not encode resolves to nothing. Encode the identity
  field (`detail` on a scatter), or pass elements from `event.target`,
  `state.selected`, or `context.available` through as `{ visual, elements }`,
  as they are: an element's `value` carries derived fields on a bar, pie,
  heatmap, or waterfall mark (a stack start, a sort index), so the element
  resolves where a key copied from it does not.
- A target that matches nothing is listed in the result as unresolved, and
  nothing nearby is taken in its place.

A key value, an overlay row, and a viewport bound hold what the parsed row
holds: a CSV `120` is the number `120`. A temporal field (`Year`,
`YearMonth`, `Date`, …) takes a date written the way the data writes it
(`"2014-01"`, `2014` on a `Year` field) or UTC epoch milliseconds. On a
discrete axis the value is the category. Overlay rows need the fields their
mark reads: `line`, `point`, `text` read `x` and `y`. A `rule` with only `x`
is a vertical line across the plot, and one with only `y` a horizontal
threshold; a `rect` with only `x` and `x2` is a full-height band, and one with
only `y` and `y2` a full-width band. With all four channels, `rule` and `rect`
run from (`x`, `y`) to (`x2`, `y2`). An overlay whose rows do not project is
reported as unsupported.

```json
{ "id": "agent", "ops": [
  { "op": "set-style", "value": { "state": "emphasized" },
    "targets": [{ "select": { "key": { "month": "2014-01" } } }, { "select": { "key": { "month": "2014-02" } } }] },
  { "op": "set-overlay", "name": "threshold", "value": { "mark": "rule", "role": "reference",
    "data": { "values": [{ "y": 1e9 }] }, "encodings": { "y": { "field": "y" } } } },
  { "op": "set-overlay", "name": "period", "value": { "mark": "rect", "role": "band",
    "data": { "values": [{ "start": "2022-11", "end": "2026-08" }] },
    "encodings": { "x": { "field": "start" }, "x2": { "field": "end" } }, "style": { "fillOpacity": 0.12 } } }
] }
```

### Layers

**Ids are layers.** One id holds one concern: the agent's update, a story
step, a linked selection. Use one stable id, such as `agent`, and send the
whole layer each time:

- An update with an id already retained replaces that layer, and carries only
  what it lists: an omitted viewport flies home, an omitted order returns to
  the input order, an omitted annotation disappears. The ops that should hold
  are repeated; the ops the request replaces are dropped.
- Layers compose in insertion order, and a replaced layer keeps its place:
  styles accumulate across layers; for an annotation, an order, a data swap,
  or an overlay name, the layer inserted last wins. One kind of op lives in
  one layer: a drag and a playback that both swap the rows write the same id.
- A canvas interaction retains its layer under its own `id`; a host may write
  or clear that layer by the id, as a Reset button does.
- A gesture reset (`click-none`, `escape`, `double-click`) clears preset
  layers only. A host layer stays until the host clears it, or until a layer
  with `set-style`, `targets: []`, `state: 'normal'` replaces it.
- After `set-data` the marks are new; a style layer is sent again with the
  data.

### Send it

Pass the layers as `updates`, a key of the chart input beside `data` and
`chart_spec` (not inside `chart_spec`), to `show` as part of `chart`, or to
`validate_chart` for the report without a card:

```json
{
  "data": { "values": [ ... ] },
  "chart_spec": { "chartType": "Bar Chart", "encodings": { "x": "region", "y": "revenue" } },
  "updates": [
    { "id": "agent", "ops": [
      { "op": "set-style", "targets": [{ "select": { "key": { "region": "East" } } }], "value": { "state": "emphasized" } },
      { "op": "annotate-text", "target": { "select": { "key": { "region": "West" } } }, "value": { "text": "Lowest in Q3" } }
    ] }
  ]
}
```

`show` opens the chart with the layers applied, with the same look as a
user action. To show the chart in a new state, call `show` again with the same
input and the layers wanted now. Each `show` opens a new card with
exactly those layers; earlier cards keep what they showed. The argument is state, and `interaction_spec` is behaviour, so
each stays where it is. The reader's own brush or selection does not survive
the new view; the context message reports it in field terms, and it is
carried as a layer when it still serves the reader.

A malformed layer or an invalid spec is an error, and `show` draws nothing
for it. Otherwise the report lists each op that will not apply, and why, led
by a count. The chart draws without a ✗ op: fix it in the layer (a key no row has,
an overlay encoding written as `"x": "start"` instead of `{ "field": "start" }`,
a viewport with no navigation preset) before you call `show`, or tell the
reader what is missing. The
reader's later brushes and clicks reach you with their next message, not in
the same turn.

## Worked examples

In each example `data` is a placeholder; the host binds real rows.

### Presets: a named gesture

User: "An interactive chart that I can brush." A line chart of `sales` by
`month`, one series.

```json
{ "interactions": [ { "type": "brush-x" } ] }
```

The user named one job, a brush along the period axis, and the row for it is
`brush-x`. Hover already reads the values.

### Presets: a goal on a category chart

User: "Which regions stand out? Let me look." A bar chart of `revenue` by
`region`, no colour field.

The reader singles out a region and compares orders. `click-highlight` singles
one out; `drag-reorder` lets the reader rank by hand. No colour field is
bound, so `legend-toggle` has nothing to work with. Both presets ask for a
different trigger, a click on a bar and a drag on an axis label.

```json
{
  "interactions": [
    { "type": "click-highlight" },
    { "type": "drag-reorder" }
  ]
}
```

### Presets: comparing a few series

User: "Make this interactive so I can compare the three regions month by
month." A line chart of `sales` by `month`, `color: region`.

The user asks for behaviour and names the job: comparing the series at one
month. `inspect-index` reads all three at the month under the pointer, which
the tooltip (one line at a time) does not. Nothing else was asked for.

```json
{ "interactions": [ { "type": "inspect-index" } ] }
```

### ChartUpdate: an agent points out rows

User: "Which Asian countries are past 80 years? Point them out." The chart on
screen is a scatter of `gdp` by `life` with `color: continent`,
`detail: country` and `navigate` on `y`, and the state says nothing is
emphasized. The agent finds Japan and Singapore in its rows and answers:

```json
{
  "id": "agent",
  "ops": [
    { "op": "set-style",
      "targets": [
        { "select": { "key": { "country": "Japan" } } },
        { "select": { "key": { "country": "Singapore" } } }
      ],
      "value": { "state": "emphasized" } },
    { "op": "annotate-text",
      "target": { "select": { "key": { "country": "Japan" } } },
      "value": { "text": "Japan, 82.6 years" } },
    { "op": "set-viewport", "axes": "y", "value": { "y": [70, 86] } }
  ]
}
```

`country` resolves because it is encoded on `detail`. The result returns
`applied` with two resolved targets; a key with `"Country"` would come back
unresolved, and the agent fixes the spelling before it describes the chart.

## Validation checklist

For an `interaction_spec`:

1. It parses as strict JSON and is a bare object with `interactions`.
2. Every entry has a reason (the user asked, the chart is linked, or the data
   needs it to be read) and a job the tooltip and legend do not do.
3. Every `type` is in the chart type's list from `list_chart_types`, and every
   option is under `options` with `id` on the entry.
4. `groupBy` and `seriesBy` are present where required, and name bound fields.
5. At most one entry owns the plot drag, the double-click, the legend click,
   and the retained mark focus.
6. The report notes no dropped or yielded entry.

For `updates` or a `ChartUpdate`:

1. Every `op` and `state` is one from the op table.
2. Every selector key names encoded fields with values that exist in the rows.
3. The update is the whole layer for its id; clearing uses `targets: []` with
   `state: 'normal'`.
4. Ops that need a mounted preset have it, or `unsupportedOps` has been read
   and acted on.
5. The result came back `applied` before you said what the chart shows.

## Preset options

`list_interaction_presets` returns every preset with what it needs from the
chart, its reset gestures, and every option it accepts under `options`, with
each option's type and note; `type` narrows it to one preset and `chartType`
to the presets a chart type supports. In code, the same options are the
factory's parameter type in `flint-chart/interactive`. `id` is never an
option: it sits on the entry. A `ResetGesture` is `click-none`,
`double-click`, or `escape`. `dimOpacity` is the opacity of the muted marks,
0.25 by default. A `guide` is `{ visible?, style? }`, or `false` to draw
nothing while the gesture runs.

