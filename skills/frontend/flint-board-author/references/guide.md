## Step 5 — connect them, where it helps

Link charts when a selection in one should show up in the others: the user
asks to filter or explore across them, or the board is a dashboard on shared
dimensions. Charts that only sit side by side need no `link_spec`, and no
interactions either: on a board, a chart's `interaction_spec` is what sends a
selection, so add one only to a linked chart, or where the user asked for that
behaviour on that chart. Connect by the fields they share, not chart by chart:

```json
"link_spec": { "fields": ["product", "region"] }
```

A link emphasises; it never filters. The matching marks stay at full ink and
the rest recede, while every total, axis and KPI tile stays as drawn. When the
user asks for a click to filter the other charts, link them and say in the
reply that the other charts highlight the selection rather than recompute.

The board holds one selection that every chart shares, a part per field: a
click on Asia sets `region` to Asia, a brush over March to June then adds
`month` from March to June, and every chart shows the marks that meet both
parts on the fields it carries; a chart that carries neither stays as drawn.
A new selection on a field the board already holds replaces that part. A click
on nothing in any chart, Escape, or the selection chip under the headline
clears the whole selection everywhere.

What a selection sets comes from the interaction that made it: a click on a
mark sets every connected field the mark carries, a series or group focus its
group field, a brush its axis field as a range, an axis highlight that axis's
field. A hover interaction (`hover-group-focus`, or `axis-highlight` with
`event: "hover"`) previews its part over the selection for as long as the
pointer stays.

Connect on the fields the reader thinks in: categories with about a dozen
values or fewer, and the dimension the board is about. A chart takes part as
far as it can:

- **It receives a field** when its marks carry it. Marks carry the fields the
  chart encodes; when a chart shows the field nowhere else, encode it on
  `detail` (`encodings.detail: "product"`). A bar chart of another category
  then splits each bar into segments of its colour, one per value, so a
  selection lights up that value's share of every bar; never move the field to
  `color` for this. Titles and subtitles say what a chart shows, never how it
  links.
- **It sends** when it also has an interaction that selects, in its
  `interaction_spec`; pick the one whose subject is what the reader will ask
  about:

  | Chart | Interaction |
  |---|---|
  | Bar, Stacked Bar, Pie, Heatmap, Choropleth, Map | `click-highlight` |
  | Line | `click-group-focus` (a series), `brush-x` (a period), `hover-group-focus` (a series, on hover) |
  | Scatter Plot | `select` (drag a region) |

- **`charts`** sets a chart apart: `{ "trend": { "receive": false } }` keeps an
  overview as drawn while it still sends; `send: false` keeps a chart's own
  selections to itself.

The report's `Links:` section says what each chart sends and receives, and
why a field is left out.

Colour does the quiet linking: charts that colour by the same field (on
`color`, or `group` on a grouped bar chart) get one value order, so a value
keeps one colour across the board. To fix the colours themselves, set `colors`
on the board, per field: `"colors": { "Category": { "Jewelry": "#c0392b" } }`.
Every chart that colours by the field takes them, whatever theme the board or
the reader picks; values left out take the palette. Pass the same map again in
a later turn so the next card keeps them.

## Step 6 — theme the board once

Set `theme_spec` on the board, not on the charts. Every chart takes it and
draws its own furniture (the Economist's red tab); the board's headline and
footer take its paper, ink and fonts, with the furniture above the headline.
Pick it with `list_themes` as for one chart.

## Step 7 — read the report

`show` returns the layout in one line, then at most two sections. It does not
repeat the spec.

- **Fix before it draws.** Nothing is on screen: errors (a chart that does
  not compile), rows drawn as slices (sum them first), a chart that has a
  linked field in its data but does not carry it, a link field fewer than two
  charts carry. Fix each in the spec and call `show` again with the whole
  spec. An item you cannot fix, such as an interaction a chart cannot take, is
  something to tell the user.
- **Noted.** The board is on screen and draws with these: warnings, update
  ops that will not apply, what linked charts leave out, and a review (a
  missing deck or chart title, more tiles or charts than a board reads well
  with). Change nothing now unless the user asks; mention what matters in the
  reply, and fix the rest the next time the spec changes.

`validate_board` gives the same report without drawing, for a host with no
card UI.

What the reader then does on the card reaches the model with their next
message: selections and link emphasis, one section per chart. The reader's
changes live on that card only, and the context says how to keep each one in
the next `show`:

- **A theme** picked in the bar applies to every chart. To keep it, pass that
  `theme_spec` on the board and leave it out of the charts.
- **An arrangement** made with **Edit layout** (moving, swapping, resizing
  charts on a 12-column grid). To keep it, pass the `grid` the context gives.
  `Layout:` then reads "the reader's grid". A chart added to the
  spec takes a place below the rest and a chart left out drops its place;
  leave `grid` out to lay the board out in rows again, only when the user asks
  for a new layout.

Leave out what the user asked to change, and keep the rest: a `show` without
them gives the reader back the agent's theme and rows.

## Worked example

The board spec, passed as it is as `board` to `show`:

```json
{
  "title": "Europe carried the third-quarter recovery",
  "subtitle": "Monthly revenue by region and product line, Jan–Sep 2025, $m",
  "source": "Source: finance ledger, closed books to 30 Sep 2025",
  "theme_spec": "economist",
  "charts": [
    { "id": "k-revenue", "data": { "values": [{ "metric": "Revenue, Q3 ($m)", "value": 38.6, "goal": 36 }] },
      "chart_spec": { "chartType": "KPI Card", "encodings": { "metric": "metric", "value": "value", "goal": "goal" } } },
    { "id": "k-margin", "data": { "values": [{ "metric": "Gross margin, %", "value": 37, "goal": 40 }] },
      "chart_spec": { "chartType": "KPI Card", "encodings": { "metric": "metric", "value": "value", "goal": "goal" } } },
    { "id": "trend", "data": { "url": "./flint-data/revenue-by-month.csv" },
      "semantic_types": { "month": "YearMonth", "region": "Category", "revenue": "Amount" },
      "chart_spec": { "chartType": "Line Chart", "title": "Europe climbed every month after the April dip",
        "subtitle": "Revenue by region, $m", "encodings": { "x": "month", "y": "revenue", "color": "region" } },
      "interaction_spec": { "interactions": [{ "type": "click-group-focus" }] } },
    { "id": "by-product", "data": { "url": "./flint-data/revenue-by-product.csv" },
      "semantic_types": { "product": "Category", "region": "Category", "revenue": "Amount" },
      "chart_spec": { "chartType": "Bar Chart", "title": "Analytics leads in every region",
        "subtitle": "Revenue by product, Jan–Sep, $m", "encodings": { "y": "product", "x": "revenue", "color": "region" } },
      "interaction_spec": { "interactions": [{ "type": "click-highlight" }] } },
    { "id": "margin", "data": { "url": "./flint-data/revenue-by-product.csv" },
      "semantic_types": { "product": "Category", "region": "Category", "revenue": "Amount", "margin": "Percentage" },
      "chart_spec": { "chartType": "Scatter Plot", "title": "Security earns the widest margin",
        "subtitle": "Revenue vs gross margin, by product and region",
        "encodings": { "x": "revenue", "y": "margin", "color": "region", "detail": "product" } } }
  ],
  "link_spec": { "fields": ["product", "region"] }
}
```

Rows: two KPI tiles; the trend across the row, tall; the bar chart and the
scatter side by side. A click on one segment of a product's bar lights that
product's points on the scatter and the segment's region on the trend; a click
on a region's line lights that region on the bars and the scatter.

## Checklist

- [ ] `title` says the finding or the purpose; `subtitle` says data, scope, period, units; `source` is set.
- [ ] Three to five KPI tiles at most, up to six charts, the lead chart first after the tiles.
- [ ] On a board of three or more charts or with KPI tiles, every chart but a tile has a one-line `title` and a units `subtitle`.
- [ ] `layout` set where the default is wrong: the lead chart wide, a comparison at equal spans and heights.
- [ ] If the charts are linked: `link_spec.fields` names the shared dimensions; each chart that should take part encodes them and, to send, has the interaction whose subject the reader asks about.
- [ ] `theme_spec` on the board only.
- [ ] `show` drew the board; what it noted is in the reply where it matters.
- [ ] In a later turn: the reader's theme and `grid` from the context are kept unless the user asked to change them.
