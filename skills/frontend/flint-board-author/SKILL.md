---
name: flint-board-author
description: "Use when several Flint charts should be read together in one view (a dashboard, KPI tiles over a trend, side-by-side comparison, overview with detail) or a board on screen should change. Do NOT use when a single chart or faceted chart answers the question (use flint-chart-author)."
source_repo: microsoft/flint-chart
license: MIT
---


# flint-board: several charts, one view

A board holds several Flint charts under one headline. The agent writes it as
one board spec and puts it on screen with `show({ "board": … })`, which opens a
new card below the conversation's latest message. `show` checks the spec
first: when something must be fixed it draws nothing and returns the fixes, so
there is no need to validate first. The server keeps nothing between calls:
the spec in the conversation is the board; to change it later, change the
spec and call `show` again.

A board is for when the user asks for several views read together: a
dashboard, an overview, KPI tiles, linked charts, or several charts named in
one turn. An open question is not a request for a board: it gets one chart
(the `flint-chart-author` skill), and the reply offers the next views. One view split by a category
(a panel per region, same measure) is one chart with `column` or `row`, not a
board. Two charts side by side need only a title; the headline, deck, KPI
tiles and links below are for a fuller board, used as far as it helps.

Each chart on a board is a full chart spec (`flint-chart-author`), plus an
`id` and a `layout`. This skill covers what a board adds: the headline, which
charts, where they sit, how they connect, and how they look as one piece.

Work through the steps in order, then call `show` once.

## Step 1 — write the headline

The board's `title` is what the reader takes away, or what the board is for,
in one line. Its `subtitle` is the deck: the data, its scope, period and
units. `source` is the footer: where the data comes from and when.

```
title:    "Europe carried the third-quarter recovery"
subtitle: "Monthly revenue by region and product line, Jan–Sep 2025, $m"
source:   "Source: finance ledger, closed books to 30 Sep 2025"
```

A monitoring board with no single finding names its purpose instead:
`"Operations at a glance"`. The card draws the title largest, so it is the
first thing read; every board gets one.

## Step 2 — choose the charts

Start from the questions the reader brings, one chart per question, and keep
the board to the charts that answer them: three to five KPI tiles and up to
six charts. More than that is two boards.

Each card has to answer something no other card on the board answers:

- Two charts of the same fields (the same measure by the same category, in
  another form or sort) are one chart.
- A KPI tile is for a number the reader steers by and no chart prints. A
  count of the rows ("12 albums") or a number a chart already shows at a
  glance is not a tile.
- Small data holds few questions. A table of a few dozen rows or less makes
  one or two charts, and tiles only where the user asked for them.
- An open request ("an overview", "a dashboard on …") takes the three or four
  questions the data answers best, not every one it can.

| The reader asks | Chart |
|---|---|
| How are we doing on the numbers we steer by? | `KPI Card` per number, with `goal` when there is a target |
| How did it move over time? | `Line Chart` (few series), `Area Chart` (parts of a total) |
| Which is largest, how do they rank? | `Bar Chart` sorted by value, `Bar Table` for many rows with labels |
| Which records are behind it? | `Table`: the rows as given, one column per field, `encodings: {}` |
| What is it made of? | `Stacked Bar Chart`, or `Pie Chart` with `innerRadius` for up to five parts |
| How do two measures relate? | `Scatter Plot` |
| Where? | `Choropleth`, `Map` |
| How is it spread? | `Histogram`, `Boxplot` |
| Each series' trend at a glance | `Sparkline` |

Pick the lead chart, the one the headline is about, and put it first after the
KPI tiles. The charts after it explain it: a breakdown, a ranking, a relation.

Give each chart its own data, aggregated to what it draws: a bar, a slice or
a cell is one row. Rows that repeat a category (monthly rows under a by-product
bar) draw as a stack of thin slices; sum them first, or set the measure's
`aggregate: "sum"`. A KPI tile takes
one row: `{ metric, value, goal }`. It draws progress only when `value` and
`goal` are both numbers. Pass raw numbers and declare the value field's unit
in `semantic_types`: the tile prints `{ "semanticType": "Amount", "unit": "USD" }`
as `$1.18M`, a `Percentage` of 0.378 as `37.8%`, and compacts amounts and
counts from 10,000 up. A value already scaled says so in `metric`
(`"Revenue, $m"`) and is not compacted again. A string `value` prints as given.

## Step 3 — give each chart a heading

Each chart draws its own `title` and `subtitle` in its theme, as on its own
card. Write the title as the chart's finding, one line at half width (a
wrapped title pushes its plot down), and the subtitle as its units:

```
title:    "Europe climbed every month after the April dip"
subtitle: "Revenue by region, $m"
```

A `KPI Card` names itself with its `metric` field and needs no title.

## Step 4 — place them

The board is a grid of `columns` (default 2 once it has two charts that are
not KPI tiles). Charts fill rows in the order given:

- **KPI Cards in a row** share one row, up to four; a short row spreads its tiles.
- **`layout.span`** is how many columns a chart takes. Time series, maps and
  Gantt charts take the full row by default; everything else takes one column.
  A row left short stretches to the full width.
- **`layout.height`** is `compact` (~130 px), `standard` (~280 px, the default)
  or `tall` (~420 px). A row takes its tallest chart's height, so the plots of
  a row line up. A time series alone in its row defaults to `tall`: Flint
  banks a line toward readable slopes, and the height is what lets it spread
  across the width.

| Shape | Layout |
|---|---|
| KPI row, lead trend, two explaining charts | tiles; trend (full row); two charts (one column each) |
| Side-by-side comparison | `columns: 2`, both charts `span: 1`, same height |
| Overview with its detail | detail `span: 2, height: tall`; overview strip below it `height: compact` |
| Many small series | one `Sparkline` chart, `height: compact` or `standard` |

On a narrow card each chart takes its own row; the layout needs no second version.
`layout` is the only size a board chart takes: leave `baseSize` and `canvasSize`
out of its `chart_spec`, which the board does not use.

**`view: "table"`** on a chart opens its cell on the table of the rows the chart
draws; the reader can switch it back. Use it when the numbers matter more than
the shape.
A `Table` is a table either way.

## Detailed Reference

For complete schemas, options, worked examples, and validation checklists, read `references/guide.md`.
