# Style Guide — A4 Print Technical Diagrams

Reference specification for canvas calibration, color roles, typography, stroke weights, and structural primitives.

## 1. Canvas & Export Calibration

| Parameter | Value | Notes |
|---|---|---|
| Logical SVG width `W` | `960` px | Maps to `165 mm` A4 printable width (`30 mm` left + `15 mm` right margins) |
| Logical SVG height `H` | `260–720` px | Fits cleanly with a figure caption on a single A4 page |
| Raster scale (`--scale`) | `2` | `1920 px` output width -> `300 DPI` at ~`163 mm` |
| Vector output (`--pdf`) | Exact `W × H` | Borderless vector PDF via Chromium `@page` sizing for LaTeX/Typst |
| Ground fill | `#FFFFFF` | Pure white print surface; no background tint, dot grid, or drop shadows |
| Corner radius | `rx="0"` | Sharp architectural/textbook lines |

## 2. Print Palette (3 Semantic Roles + Neutral Ink)

All foreground tokens pass WCAG AA (>= 4.5:1) against `#FFFFFF` and remain distinguishable in monochrome print when combined with stroke styles, hatching, or direct labels.

| Role | Stroke / Ink | Soft Fill | Semantic Assignment |
|---|---|---|---|
| Primary ink | `#111827` | `#FFFFFF` | Primary labels, headers, core outlines |
| Secondary slate | `#374151` | `#EDF0F4` | Secondary annotations, neutral component lanes |
| Muted gray | `#6B7280` | `#F8FAFC` | Zone backgrounds, auxiliary metadata |
| Structural border | `#1F2937` | — | Component frames, axes, synchronous arrows |
| Guide line | `#9CA3AF` | — | Dashed zone frames, lifelines, track dividers |
| **Role 1 — Blue** | `#1E40AF` | `#EAF1FA` | Control plane, networking, client/coordinator, collective I/O |
| **Role 2 — Green** | `#166534` | `#EBF5ED` | Execution units, compute stages, active processing |
| **Role 3 — Rust** | `#9A3412` | `#FDF2E9` | Bottlenecks, bus/I/O transfers, synchronization barriers, overhead |

Limit any diagram to these three semantic hues. Encode additional states via dashing (`5,3`, `3,3`) or 45-degree diagonal hatching (`<pattern>`).

## 3. Typography Stack

```text
SANS  = "'IBM Plex Sans', 'DejaVu Sans', Arial, sans-serif"
SERIF = "'STIX Two Text', 'Liberation Serif', 'Times New Roman', serif"
MONO  = "'IBM Plex Mono', 'DejaVu Sans Mono', monospace"
```

- `IBM Plex Sans` / `IBM Plex Mono` (SIL OFL) provide native Cyrillic, Latin, tabular digits, and optically centered inline arrows (`→`, `←`, `↔`), avoiding baseline and stroke-weight mismatches caused by fallback glyphs in `Arial` / `Liberation Sans`.
- `STIX Two Text` (SIL OFL) provides IEEE/AMS/SIAM standard mathematical serif italics and operators (`⌊ ⌋`, `⌈ ⌉`, `≤`, `∈`, `·`, `−`) compatible with Times New Roman body text.

| Element | Stack | Size (at `W=960`) | Weight |
|---|---|---|---|
| Panel header (`а)`, `б)` / `(a)`, `(b)`) | `SANS` | `12.5–13` | `700` |
| Component title | `SANS` | `11.5–13` | `700` |
| Callouts, brace labels, legend items | `SANS` | `10–11` | `400–700` |
| Mathematical expressions | `SERIF` | `12.5–14.5` | `italic` (variables) / `400` (operators) |
| Subscripts / superscripts | `SERIF` | `8.5–9.5` | `400` (`<tspan dy="3">` / `dy="-4"`) |
| API, protocol, and code symbols | `MONO` | `9.5–11` | `400–700` |

## 4. Strokes & UML 2.5 Connectors

| Element | `stroke-width` | Dash | Arrowhead |
|---|---|---|---|
| Zone container | `1.1–1.2` | `5,3` | None |
| Standard node | `1.2–1.4` | Solid | None |
| Focal stage / barrier | `1.5–1.6` | Solid (`5,3` for barrier) | None |
| Synchronous call / transfer | `1.4–1.8` | Solid | Filled triangle |
| Asynchronous dispatch | `1.4` | `4,3` | Open V-head (`polyline`) |
| Return / sync completion | `1.3–1.4` | `4,3` | Filled triangle |
| Lifeline / timing guide | `0.9–1.0` | `4,3` | None |

## 5. Structural Primitives

- **Tiled buffer / array strip:** zero-gutter `<rect>` cells wrapped in a `1.45 px` outer border, with top index ticks and curly braces for partitions.
- **Curly braces:** cubic Bezier paths (`up`, `down`, `right`) grouping contiguous spans without extra wrapper boxes.
- **Shared bus bar:** horizontal or vertical rectangle with strictly perpendicular ports — replaces diagonal fan-in crossings.
- **Global barrier band:** full-width horizontal dashed band spanning all lifelines in sequence diagrams (never rotated `-90°`).
- **Hatched overhead interval:** 45-degree diagonal `<pattern>` fill for context switches, lock contention, or serialization stalls.
