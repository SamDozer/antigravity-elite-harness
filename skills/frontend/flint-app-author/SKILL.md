---
name: flint-app-author
description: "Use when the user asks for code that uses flint-chart: add Flint to a JS/TS app, React component, notebook or script; mount a chart with interactions; read selections with onChange; apply updates from code; link charts; or build bespoke gestures. Do NOT use when authoring chart specs solely for MCP rendering (use flint-chart-author)."
source_repo: microsoft/flint-chart
license: MIT
---


# flint-chart: Flint in an application

The chart input is the same `ChartAssemblyInput` the `flint-chart-author`
skill writes, and the `interaction_spec` and update ops are the
`flint-interaction-author` skill's. This skill is the code around them:
install, compile, mount, read the chart, link charts, and bespoke gestures.
Write code only when the user asks for it.

In code, data is a runtime value: load it with normal code (a real CSV
parser, never `line.split(',')`) and pass `data: { values: rows }`. Keep the
values as the data has them; `semantic_types` reads them.

## Install and compile

For MCP clients, the server can run with `npx`:

```bash
npx -y flint-chart-mcp
```

For JavaScript or TypeScript projects:

```bash
npm install flint-chart
```

- `npm install flint-chart` is the whole install: it comes with every backend
  (Vega-Lite, ECharts, Chart.js, Plotly). React is an optional peer, needed only
  for `flint-chart/react`.
- Draw with `<FlintChart backend="…">` from `flint-chart/react`, or `mountChart`
  from `flint-chart/interactive`; presets, update helpers and types come from
  `flint-chart/interactive` too.
- Compile with `assembleVegaLite`, `assembleECharts`, `assembleChartjs` or
  `assemblePlotly` from `flint-chart`; `renderSvg` from `flint-chart/render`
  draws a static SVG (Vega-Lite or ECharts).
- Only for an app bundled into one file (no code splitting): import
  `flint-chart/react/<backend>` or `flint-chart/interactive/<backend>`
  (`vegalite`, `echarts`, `chartjs`, `plotly`), which reaches no other backend,
  so the file carries one library.

Then compile with the requested backend:

```ts
import { assembleChartjs, assembleECharts, assembleVegaLite } from 'flint-chart';

const vegaLiteSpec = assembleVegaLite(input);
const echartsOption = assembleECharts(input);
const chartjsConfig = assembleChartjs(input);
```

Python support is planned for a later release. Until the PyPI package is
published, use the npm package or MCP server for released workflows.

## Mount

```ts
import { mountChart, navigate, legendToggle } from 'flint-chart/interactive';

const surface = mountChart(container, input, {
  backend: 'vegalite',
  renderer: 'svg',
  interactions: [navigate({ axes: 'x' }), legendToggle()],
  chartId: 'sales',
});
await surface.ready;
const warnings = await surface.warnings; // interactions the chart could not honour
// …
surface.destroy();
```

| Member | What it does |
| --- | --- |
| `ready`, `warnings` | Promises: the first render; the dropped or yielded interactions. Every call below waits for `ready` itself. |
| `applyUpdate(update, options?)` | Retains one update by id; replaces the layer with the same id. `options.transition.duration` animates a viewport. |
| `setUpdates(updates)` | Replaces every retained update. |
| `clearUpdate(id)` | Removes one layer. |
| `dispatch(id, payload)` | Runs an `externalInteraction` handler and applies what it returns. |
| `getState()` | What the chart shows now; `undefined` before `ready`. |
| `onChange(callback)` | Every change to that state, after the render; returns the unsubscribe. |
| `layout` | Once ready: `plot`, the plot box `{ width, height }` on a chart that draws one plot; `views`, each drawn view as `{ role, box: { x, y, width, height } }` (role `plot`, `text`, `tile` or `rule`; facet panels row by row); `block`, the box the views take with their axes and headers, without title and keys. Boxes are in pixels from the drawn chart's top left, read from what it drew, so they follow filters and resizes. `undefined` on charts with a category rail and on non-Vega-Lite backends. |
| `refresh()` | Re-projects overlays after the host rescales the chart. |
| `element`, `chartId` | The mount's root and the stable chart id. |
| `destroy()` | Removes listeners, the renderer, and the DOM. |

- `input` is a `ChartAssemblyInput`. Presets go in `input.interaction_spec` as
  JSON or in `options.interactions` as factory calls. Both may appear; spec
  entries mount first, and a code definition with a spec entry's `id`
  replaces it with an `interaction_overridden` info warning.
- A malformed `interaction_spec`, a repeated code `id`, or a code definition
  the chart cannot honour fails the mount with an error that names it. A spec
  entry the chart cannot honour is dropped with a warning instead.
- `options.availableSize: { width?, height? }` is the room the host gives the
  chart. It becomes the `canvasSize` ceiling on the sides given, so the chart
  lays out for that room rather than being scaled into it.
- `options.updates` holds retained updates present at the first render, for a
  chart that starts with a part hidden or framed.
- `renderer: 'svg'` for charts whose marks a host reads from the DOM, or under
  a few thousand marks; `'canvas'` for maps and dense charts.
- A `Year` or `Date` field makes a temporal axis whose rows hold `Date`s or
  ISO strings; a bare number such as `2013` reads as milliseconds after 1970.
  A `semantic_types` entry may be an object,
  `{ semanticType, intrinsicDomain: [lo, hi] }`; the intrinsic domain holds an
  axis still while the rows change.
- `options: { addTooltips: false }` on the input is the switch for the
  tooltip, for a chart whose hidden values it would give away.
- Build with a bundler. The interactive entry reaches every backend through
  lazy imports with no file extension; when `echarts`, `chart.js`, and
  `plotly.js-dist-min` are not installed, mark them external (esbuild
  `--splitting --external:echarts --external:chart.js --external:plotly.js-dist-min`;
  Vite `build.rollupOptions.external`).
- In React, use `<FlintChart>` from `flint-chart/react` rather than mounting
  in an effect; see "In React" below.

## In React

```tsx
import { FlintChart, type FlintChartHandle } from 'flint-chart/react';
import { clickHighlight } from 'flint-chart/interactive';

const chartRef = useRef<FlintChartHandle>(null);

<FlintChart
  ref={chartRef}
  spec={input}
  interactions={[clickHighlight({ targets: ['mark'] })]}
  width="100%"
  fit="relayout"
  onChange={(change) => setSelected(change.state.selected)}
  onError={(error) => report(error)}
/>;
```

| Prop | What it does |
| --- | --- |
| `spec` | The `ChartAssemblyInput`, `interaction_spec` included. A change of content remounts; rows compare by reference. |
| `interactions` | Factory calls added to the spec's entries, or `(fromSpec) => definitions` for the full list. A factory rebuilt with the same id and options keeps the chart; a changed option remounts it. |
| `updates` | Host updates, diffed by id. Passing even `[]` mounts the runtime on a chart with no interactions. |
| `width`, `height`, `fit` | The box. `fit` is `scale-down` (default; never scales up), `crop` (natural size, clipped), or `relayout` (the box becomes the layout room; a resize remounts once it settles, so a selection does not survive it). |
| `onChange`, `onInteraction` | The state after a change, and the raw gesture record. |
| `onRender`, `onWarnings`, `onError` | Each mount's render and warnings; a failed mount, shown in the box as a muted error. |
| `fallback` | Shown until the chart mounts. |
| `ariaLabel`, `chartId` | `ariaLabel` applies in place; a new `chartId` remounts. |

The ref's `FlintChartHandle` holds `surface` (the mounted surface or `null`),
`applyUpdate`, `clearUpdate`, `dispatch`, `getState`, and `refresh`. A remount
keeps the old chart on screen until the new one is ready.

## Read the chart

| `getState()` field | Holds |
| --- | --- |
| `selected` | The marks the chart emphasizes now, previews included. |
| `entries` | The same marks per update id, with `layer: 'retained' \| 'preview'`. |
| `hidden` | Legend values a `legend-toggle` hides, as `{ channel, value }`. |
| `viewport` | The domain on view after a pan or zoom; absent on a chart that does not navigate. |
| `categoryOrder` | The order of the reorderable axis now. |
| `windows` | Category rail windows, `{ start, count, total }` per channel. |

Each element's `value` is the mark in field terms: a bar's category and
measure, a legend item's `{ channel, field, domain }`, a histogram bar's
`{ field, range }`. The host owns the rows and queries them from the value and
the geometry.

`onChange` fires after every render with a `ChartChange`: `phase` (`preview`
while a gesture runs, `commit` for a committed change or a host call, `cancel`
when a gesture ends with nothing), `interactionId` and `action` (absent for a
host call and for a reset), the gesture's own `target` and `geometry`, and the
`state` after. An overlay or a data swap leaves no trace in the state, so the
host keeps that model itself.

```ts
const valuesOf = (elements: readonly SemanticElement[]) => elements.map((element) => element.value);

// A panel follows the gesture live, else shows what the chart shows.
surface.onChange(({ phase, target, state }) => {
  const hit = valuesOf(target?.elements ?? []);
  panel.show(phase === 'preview' && hit.length > 0 ? hit : valuesOf(state.selected));
});

// An agent context reads committed state only: values and ranges, never rows.
surface.onChange(({ phase, state, geometry }) => {
  if (phase !== 'commit') return;
  sendContext({ selected: valuesOf(state.selected), range: geometry?.domain, hidden: state.hidden, viewport: state.viewport });
});
```

The container also emits a bubbling DOM event, `flint-interaction`, for every
canvas interaction, before the chart reacts: `detail.chartId`,
`detail.interactionId`, and `detail.event`, the same `CanvasInteractionEvent`
a handler gets. It fires for a definition whose `handle` returns `null`, so it
is the path for a host that draws its own response to a gesture.

Things the surface holds fixed: no preset changes the layout, so a zoom never
recomputes the bar step, the ticks, or the domain (filter the rows and mount
again for that); the mute level is set at mount; Escape reaches a chart after
a press on it, and only that chart; a preset's toggle (`select`,
`click-highlight`) needs Shift, Ctrl, or Meta, and a plain second click
replaces; a press on an overlay path resolves to no mark, so a `click-none`
reset on the definition that drew the overlay clears it at that press.

## Apply updates and read the result

`applyUpdate`, `setUpdates` and `dispatch` take the same `{ id, ops }` layers
as the interaction skill's "Update the chart", and return what applied.
**The result.** `applyUpdate`, `setUpdates`, and `dispatch` return a
`ChartUpdateResult`: `{ status: 'applied' | 'partially-applied' |
'unsupported', resolvedTargets, unresolvedTargets, unsupportedOps }`. An
unresolved target has a wrong field or value; an unsupported op needs a
preset the chart does not mount. What the chart shows is what the result says
it shows: fix an unresolved key or drop an unsupported op before describing
the chart.

## Detailed Reference

For complete schemas, options, worked examples, and validation checklists, read `references/guide.md`.
