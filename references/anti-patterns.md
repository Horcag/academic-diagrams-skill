# Layout & Typography Anti-Patterns

Verification checklist of recurring failure modes in programmatically generated technical diagrams.

| # | Defect | Failure Mode | Correction |
|---|---|---|---|
| 1 | **Single-poster overload** (>15 nodes, mixed abstraction levels) | Unreadable print scale (<6 pt), tangled routing | Split into a 3–5 figure cascade with <= 9 primary entities per diagram |
| 2 | **Diagonal zoom-in whiskers** | Cluttered crossings over connectors and wasted canvas | Give the zoomed subsystem its own dedicated figure |
| 3 | **Arrows crossing text** (especially N-to-1 fan-in) | Obscures labels and breaks visual hierarchy | Route strictly orthogonally via a shared bus bar with perpendicular ports |
| 4 | **Raw ASCII math** (`y^(0)`, `N_loc`, `x_i`) | Reads like unformatted source code | Typeset with serif italic + `<tspan dy>` subscripts and superscripts |
| 5 | **Web/UI card styling** (`rx >= 8`, drop shadows, pill badges) | Visually noisy in print publications | Pure `#FFFFFF` ground, `rx="0"`, zero shadows, native engineering primitives |
| 6 | **Rotated `-90°` text** | Hard to read on printed pages | Keep all labels horizontal; use horizontal bands for cross-cutting barriers |
| 7 | **Leaked prompt/meta terms** (`Focal`, `Step 1`, `Overview block`) | Confuses technical reviewers | Audit every label; retain only domain-justified terminology |
| 8 | **Terminology drift** | Contradicts the accompanying manuscript or specification | Verify every technical term against the primary text before export |
| 9 | **Asymmetric or redundant legends** | Explains one color class while omitting another, or repeats direct labels | Prefer direct in-place labels; limit keys to non-obvious line/hatch encodings |
| 10 | **Prose paragraphs inside figures** | Duplicates document body and crowds geometry | Move explanations to surrounding text; keep labels concise |
| 11 | **Opaque masks clipping neighboring elements** | Cuts letters or erases dashed zone borders | Leave >= 36–42 px inter-zone spacing so connector labels sit in open whitespace |
| 12 | **Asymmetric container padding** (`left != right`) | Creates visible dead margins and off-center stacks | Compute inner widths explicitly (`inner_w = zone_w - 2 * pad`) |
| 13 | **Coincident marker lines and box borders** | Vertical reference/finish lines vanish on top of box outlines | Offset reference lines by >= 6–8 px from adjacent box edges with `stroke-width >= 1.8` |
| 14 | **Half-labeled uniform hardware/node grids** | Labeling only first and last tiles while leaving middle cells blank looks unfinished | Number every tile consistently or collapse omitted tiles with an explicit `...` |
| 15 | **Fallback glyph misalignment on `→` / math symbols** | Missing glyphs in `Arial` / `Liberation Sans` pull mismatched fallback fonts | Use `IBM Plex Sans` + `IBM Plex Mono` + `STIX Two Text` (native Cyrillic, arrows, and math) |
| 16 | **Uninspected raster exports** | Coordinates appear valid in code while text overflows in rendering | Always visually inspect every rendered PNG before delivery |
