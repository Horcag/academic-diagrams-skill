---
name: academic-diagrams
description: "Generate print-ready technical, architectural, algorithmic, data-structure, UML sequence, and deployment diagrams in textbook / IEEE-TikZ style (vector SVG rendered to 300 DPI PNG or vector PDF for A4 papers, manuals, and engineering documentation)."
license: MIT
compatibility: "Agent Skills runtimes (Antigravity, Claude Code, Codex CLI, Cursor) or standalone Python 3.10+ with Chromium/Playwright and Pillow."
---

# Academic Diagrams

Specification and deterministic rendering pipeline for print-grade technical illustrations (architecture, data partitioning, execution models, UML 2.5 sequence diagrams, timelines, and deployment topologies) calibrated for A4 engineering publications, textbooks, and standards-compliant reports.

## Design Contract

1. **Single abstraction level per figure.**
   - Cap each diagram at ~9 primary structural entities.
   - Replace multi-tier posters and diagonal zoom-in lines with an ordered cascade: macro overview -> data layout -> internal execution mapping -> interaction/synchronization sequence -> deployment topology.
2. **Domain-native geometric primitives.**
   - Use sharp `rx="0"` geometry on a `#FFFFFF` canvas without drop shadows, decorative pills, or UI badges.
   - Represent technical objects directly: contiguous tiled cells for arrays/buffers/packets, curly braces for index ranges, horizontal shared-bus bars with perpendicular taps, UML 2.5 `loop`/`alt` frames and activation bars, and hatched intervals for overhead or contention.
3. **Publication typography.**
   - Labels: `IBM Plex Sans` (fallback `DejaVu Sans`).
   - Mathematical variables and formulas: `STIX Two Text` italic (fallback `Liberation Serif`) with explicit `<tspan dy>` subscripts and superscripts — never raw ASCII (`x_i`, `y^(0)`, `N_loc`).
   - Identifiers, types, and protocols: `IBM Plex Mono` (fallback `DejaVu Sans Mono`).
4. **Terminology consistency.**
   - Match all labels against the target specification, textbook, or source code. Avoid unverified calques, mixed-language slang, and meta-labels leaked from design prompts.
5. **Direct labeling and minimal text.**
   - Label structures directly in place. Reserve legends strictly for non-obvious line styles or hatch patterns.
   - Keep prose explanations, numeric benchmark tables, and figure numbers (`Figure N` / `Рисунок N`) in the host document, not inside the SVG.

## Procedure

1. **Scope and decompose.** Define the exact set of figures so every figure communicates one mechanism clearly. Lock terminology and mathematical symbols before writing code.
2. **Load references.** Read [`references/style-guide-a4.md`](references/style-guide-a4.md) for dimensions, contrast-verified palette, stroke weights, and UML semantics, and [`references/anti-patterns.md`](references/anti-patterns.md) for layout failure modes.
3. **Author vector SVG.** Generate deterministic SVG via a Python script (see [`examples/service_pipeline.py`](examples/service_pipeline.py)). Enforce orthogonal routing, symmetric container padding, and sufficient inter-zone gaps so connector labels never require masks that clip dashed borders.
4. **Render.** Export to `300 DPI` PNG (or exact-size vector PDF) via [`scripts/render_svg.py`](scripts/render_svg.py):
   ```bash
   uv run --with pillow python3 scripts/render_svg.py figure.svg --out figure.png --scale 2 --dpi 300
   uv run --with pillow python3 scripts/render_svg.py figure.svg --pdf figure.pdf
   ```
5. **Visual verification.** Inspect every rendered PNG before delivery against six gates:
   - zero text overlaps, border clipping, or arrow crossings over labels;
   - symmetric inner margins and balanced whitespace;
   - print legibility at `165 mm` A4 width (body labels >= `10 px`, indices >= `8.5 px` at `W=960`);
   - grayscale survivability (color always paired with stroke pattern, hatch, arrowhead shape, or direct text);
   - exact mathematical typography and domain terminology;
   - no prose blocks, asymmetric legends, or duplicate captions inside the image.
   Fix coordinate defects in the generator script, re-render, and re-inspect until all gates pass.

## Quantitative Plots

Use `matplotlib` (or equivalent plotting libraries) reading directly from raw CSV/JSON data for quantitative charts (scaling curves, distributions, stacked breakdowns) rather than drawing plots by hand in SVG. Export at `300 DPI` with explicit axis units, locale-correct decimal separators, legends outside the data region, and consistent series styling across figures.
