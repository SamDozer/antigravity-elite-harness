## Schema map

Use the source contract for exhaustive nested fields and enum values. These are
the authored blocks and their jobs:

| Block | Purpose |
| --- | --- |
| `ink` | Canvas, plot, panel, text, structural, series, status, and accent colors |
| `type` | Minimum size and role-based typography for headlines, axes, values, annotations, footnotes, and displays |
| `structure` | Semantic categorical/measure axes (and `axis.x`/`axis.y` to style the bottom and left axes by side; `placement` takes `opposite`, `leading`/`trailing`, or a screen side), grids, baseline, and frame. `axis.floating` (`omit`, `keep`, `rangeFrame`) says what the axis lines are where the values do not start at zero: a base that is not drawn there, the window's frame, or a frame spanning only the data (Tufte; Vega-Lite only); leave it unset unless the guide says. Each grid, `grid.zero`, `baseline` and `frame` is a presence or `{ presence, style, dash, weight, color }`; a grid may also take `layer: "front"` (over the marks). `grid.minor: { presence, divisions, on }` draws finer lines between the labelled ones |
| `marks` | Band width, strokes, interpolation, opacity, corners, outlines, points, connectors, intervals, summaries, and separators; `group: { gap, spacing }` (also `geometry.band.group`) for grouped bars — the gap between bars in a group and between groups, each a share of a bar's width or `"Npx"` |
| `labels` | Truncation, flush behavior, and the path category names that do not fit their band take. Leave `overflow` unset for the general path: a row of names `wrap` → `rotate90`; a run of times, dates, years or ranks `wrap` → `skip` (round values only) → `rotate90`. Set `overflow` only where the guide asks for something else, e.g. `["wrap", "rotate45", "rotate90"]` for 45° labels (steps: `wrap`, `skip`, `rotate45`, `rotate90`). Trimming is an add-on to every step, governed by `truncation` (`"never"` forbids it). Flint weighs each step whole and trimmed, at every size down to `type.minSize`, and takes the cheapest within the path's order. `fit` holds the thresholds: `minChars` (4), `turnedLimit` (px or `"40%"` of plot height), `gap` (em), `rowLimit` (px or % of chart width, for names down y). Names that fit are always flat; a row of names is never thinned |
| `legend` | Visibility, ordered placement choices, direction, title, swatches (`swatch`: `auto`, `square`, `circle`, `line`), redundancy suppression, and how several keys stand: `arrangement` (`row`/`stack`), `titlePosition` (`above`/`inline`) and `align` (`start`/`center`/`end`/`spread`), preferences the layout keeps unless the keys would overflow |
| `dataLabels` | Visibility, placement, and ink behavior for values on marks; `anchor` (`end`/`start`/`middle`) for labels inside bars, `fallback` (`perMark`/`allOutside`) when some bars are too short, `minContrast` for the ink inside a bar |
| `annotation` | Units, axis titles, number formatting, point emphasis, labels, and statistics. `numberFormat.compact` sets number compaction: `style` (k/M/B, K/M/B, k/m/b, k/m/bn), `per` (`scale`: one unit per axis, or `value`), `threshold`, `on` (`axis`, `labels`) and the semantic `types` it covers; values already in a scale (`m`, `bn`, "(millions)") are never compacted |
| `source` | How a chart's source line reads, when the chart gives one: `leadIn` (and its weight, style, case), `align`, `frame`, a `rule` above it, a house `credit` (`inline`/`end`/`nextLine`); set in `type.footnote` |
| `furniture` | The header around the title: rules, bands, tabs, wordmarks and logos, placed by `at` (`canvasTop`, `aboveTitle`, `besideTitle`, `belowTitle`) against a `frame` (`canvas`, `content`, `block`) |
| `facets` | Headers, frames, axis repetition, spacing, columns, and scale sharing |
| `layout` | Density, target width, title block, and band step |
| `chartDefaults` | Optional defaults keyed by registered chart type or `*`; caller values still win |
| `compileDefaults` | Preferred base size, canvas size, and supported assemble options |
| `interaction` | Tooltip format and semantic selection-boundary paint |
| `variants` | Conditional policy adaptations; variants may not change `ink` or `type` |

### High-value nested shapes

```json
{
  "ink": {
    "surface": { "source": "house", "canvas": "#ffffff", "plot": "#ffffff", "panel": "#f5f5f5" },
    "text": { "primary": "#111111", "secondary": "#444444", "muted": "#777777", "inverse": "#ffffff" },
    "structure": { "axis": "#222222", "grid": "#dddddd", "frame": "#cccccc", "rule": "#222222", "zero": "#222222", "connector": "#888888" },
    "series": {
      "single": "#0067b8",
      "categorical": ["#0067b8", "#d83b01", "#107c10"],
      "categoricalExtended": ["#0067b8", "#d83b01", "#107c10", "#5c2d91"],
      "overflow": "#777777",
      "sequential": { "stops": ["#e8f3fb", "#0067b8"], "space": "lab", "endpointsAgainstSurface": true },
      "diverging": { "stops": ["#0067b8", "#f5f5f5", "#d83b01"], "neutral": "#f5f5f5", "space": "lab", "endpointsAgainstSurface": true },
      "status": { "positive": "#107c10", "negative": "#d83b01", "neutral": "#777777" }
    },
    "accent": "#0067b8"
  }
}
```

`interaction.selectionBoundary` accepts `color`, `width`, `opacity`, `haloColor`, `haloWidth`, and `haloOpacity`. Omitted paint is grounded from the theme: foreground from `ink.accent` then primary text, and halo from the plot or canvas surface. Use explicit values only when the house has a distinct interaction treatment.

`interaction.highlight` accepts `color`, `width`, `haloColor`, and `haloWidth`: the paint of the ring round a dot, the outline round a bar, cell, slice or region an annotation names, and an enclosure's outline. Unset, they take the neutral annotation grey; an update's own `highlightStyle` (or an enclosure's `color` and `width`) overrides it.

This is a shape example, not a palette recommendation. Derive actual values
from the user's references.

Typography roles accept `family`, `size`, `weight`, `style`, `case`, and
`color`. Allowed weights are `regular`, `medium`, `semibold`, and `bold`.
Use available font families or defensible fallback stacks; do not claim a font
is available merely because it appears in an image.

Presence-driven policies use `omit`, `hairline`, `quiet`, `full`, or
`emphasised`. Density uses `compact`, `normal`, or `airy`. Read `types.ts`
before using less common enums.

## Translation guidance

- Map brand neutrals to surfaces, text hierarchy, and structure before mapping
  accent colors to data series.
- Treat categorical colors as an ordered identity set. Keep adjacent colors
  distinguishable and ensure the palette remains legible on the plot surface.
- Build sequential ramps with ordered lightness. Build diverging ramps around a
  meaningful neutral. Do not use categorical arrays as numeric ramps.
- Use status colors only for semantic positive, negative, and neutral meaning.
- Preserve readable contrast for primary text, axes, labels, and values.
- Translate recurring geometry into `marks`; do not encode a one-off shape from
  a single chart as global policy.
- Prefer semantic structure (`measure` versus `category`) over physical x/y
  assumptions.
- Keep the system coherent across line, bar, area, pie, matrix, distribution,
  multiseries, and faceted charts.
- Use `variants` only for real conditional policy and include `because` to state
  why the adaptation exists.

## Validation checklist

Before returning the JSON, verify:

- It parses as strict JSON.
- It is a bare object with `id` and `label`.
- Every top-level and nested key exists in `types.ts`.
- Every enum value and value type matches the source contract.
- It contains no chart data, fields, encodings, titles, or backend JSON.
- Text and structural ink remain readable against their surfaces.
- Categorical colors are distinguishable; ramps have ordered lightness and
  usable endpoints.
- Inherited arrays are intentionally replaced.
- The theme expresses reusable rules rather than one chart's decoration.
- The result can be pasted directly into Flint Theme Lab.
