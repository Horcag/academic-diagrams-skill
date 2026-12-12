#!/usr/bin/env python3
"""Minimal reproducible example: generic partitioned data-processing pipeline.

Demonstrates A4 print calibration (W=960 -> 1920 px @ 300 DPI), rx=0 textbook
geometry, tiled batch cells, orthogonal routing, and IBM Plex + STIX Two math.
"""
from pathlib import Path

W = 960
H = 282

SANS = "'IBM Plex Sans', 'DejaVu Sans', Arial, sans-serif"
SERIF = "'STIX Two Text', 'Liberation Serif', 'Times New Roman', serif"
MONO = "'IBM Plex Mono', 'DejaVu Sans Mono', monospace"

BLK = "#111827"
SLATE = "#374151"
GRAY = "#6B7280"
BORDER = "#1F2937"
BORDER_LIGHT = "#9CA3AF"
BG_LIGHT = "#F8FAFC"

BLUE = "#1E40AF"
BLUE_FILL = "#EAF1FA"
GREEN = "#166534"
GREEN_FILL = "#EBF5ED"
RUST = "#9A3412"


def cells(x: float, y: float, n: int, cw: float, ch: float, fill: str, stroke: str) -> str:
    parts = [
        f'<rect x="{x + i * cw:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="0.95"/>'
        for i in range(n)
    ]
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{n * cw:.1f}" height="{ch:.1f}" fill="none" stroke="{stroke}" stroke-width="1.45"/>')
    return "\n  ".join(parts)


def build_svg() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="arr-blue" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="7" markerHeight="6" orient="auto">
      <path d="M 0 0.5 L 10 4 L 0 7.5 L 2.2 4 z" fill="{BLUE}"/>
    </marker>
    <marker id="arr-rust" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="7" markerHeight="6" orient="auto">
      <path d="M 0 0.5 L 10 4 L 0 7.5 L 2.2 4 z" fill="{RUST}"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>

  <!-- Worker pool container (symmetric inner padding: x=268..692, center=480) -->
  <rect x="268" y="24" width="424" height="236" fill="{BG_LIGHT}" stroke="{BORDER_LIGHT}" stroke-width="1.2" stroke-dasharray="5,3"/>
  <rect x="336" y="14" width="288" height="20" fill="#FFFFFF"/>
  <text x="480" y="28" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{SLATE}" text-anchor="middle">Пул обработчиков (<tspan font-family="{SERIF}" font-style="italic" font-size="14">p</tspan> узлов)</text>

  <line x1="276" y1="142" x2="684" y2="142" stroke="{BORDER_LIGHT}" stroke-width="1.0" stroke-dasharray="3,3"/>
  <text x="480" y="54" font-family="{SANS}" font-size="11" font-weight="700" fill="{GRAY}" text-anchor="middle">Слой приёма и буферизации</text>
  <text x="480" y="248" font-family="{SANS}" font-size="11" font-weight="700" fill="{GREEN}" text-anchor="middle">Вычислительное ядро узла</text>

  <!-- Left coordinator -->
  <rect x="20" y="56" width="144" height="148" fill="{BLUE_FILL}" stroke="{BLUE}" stroke-width="1.4"/>
  <rect x="20" y="56" width="144" height="28" fill="#DCE8F8" stroke="{BLUE}" stroke-width="1.4"/>
  <text x="92" y="75" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{BLK}" text-anchor="middle">Координатор</text>
  <text x="92" y="102" font-family="{SANS}" font-size="11" fill="{SLATE}" text-anchor="middle">входной поток</text>
  {cells(46, 112, 4, 24, 16, "#FFFFFF", BLUE)}
  {cells(46, 132, 4, 24, 16, "#FFFFFF", BLUE)}
  <text x="40" y="124" font-family="{SERIF}" font-style="italic" font-size="12.5" fill="{BLK}" text-anchor="end">X</text>
  <text x="40" y="144" font-family="{SERIF}" font-style="italic" font-size="12.5" fill="{BLK}" text-anchor="end">Y<tspan font-style="normal" dy="-4" font-size="8.5">(0)</tspan></text>
  <text x="92" y="168" font-family="{SANS}" font-size="10.8" fill="{SLATE}" text-anchor="middle">размер <tspan font-family="{SERIF}" font-style="italic" font-size="13">N</tspan> записей</text>
  <text x="92" y="187" font-family="{MONO}" font-size="10" fill="{BLUE}" text-anchor="middle">shards[0..p−1]</text>

  <!-- Dispatch arrow -->
  <line x1="164" y1="94" x2="294" y2="94" stroke="{BLUE}" stroke-width="1.7" marker-end="url(#arr-blue)"/>
  <rect x="174" y="68" width="84" height="18" fill="#FFFFFF"/>
  <text x="216" y="81" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{BLUE}" text-anchor="middle">dispatch</text>
  <text x="216" y="112" font-family="{SANS}" font-size="10.8" fill="{SLATE}" text-anchor="middle">пакеты <tspan font-family="{SERIF}" font-style="italic" font-size="12.5">N</tspan>/<tspan font-family="{SERIF}" font-style="italic" font-size="12.5">p</tspan></text>

  <!-- Buffers -->
  <rect x="298" y="68" width="128" height="50" fill="#FFFFFF" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="362" y="89" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{BLK}" text-anchor="middle">Входная очередь</text>
  <text x="362" y="107" font-family="{MONO}" font-size="10.2" fill="{SLATE}" text-anchor="middle">in_buf[k]</text>

  <rect x="534" y="68" width="128" height="50" fill="#FFFFFF" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="598" y="89" font-family="{SANS}" font-size="11.8" font-weight="700" fill="{BLK}" text-anchor="middle">Выходной буфер</text>
  <text x="598" y="107" font-family="{MONO}" font-size="10.2" fill="{SLATE}" text-anchor="middle">out_buf[k]</text>

  <!-- Stage handoffs -->
  <line x1="362" y1="118" x2="362" y2="170" stroke="{RUST}" stroke-width="1.6" marker-end="url(#arr-rust)"/>
  <rect x="370" y="128" width="86" height="30" fill="{BG_LIGHT}"/>
  <text x="372" y="142" font-family="{SANS}" font-size="10.8" font-weight="700" fill="{RUST}">I/O (чтение)</text>
  <text x="372" y="155" font-family="{MONO}" font-size="9.8" fill="{SLATE}">read_batch</text>

  <rect x="330" y="174" width="300" height="54" fill="{GREEN_FILL}" stroke="{GREEN}" stroke-width="1.6"/>
  <text x="480" y="196" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{BLK}" text-anchor="middle">Преобразование (<tspan font-family="{SERIF}" font-style="italic" font-size="14">Q</tspan> шагов)</text>
  <text x="480" y="216" font-family="{SERIF}" font-size="13.8" fill="{GREEN}" text-anchor="middle"><tspan font-style="italic">y</tspan><tspan dy="3" font-size="9.5">i</tspan><tspan dy="-3"> ← </tspan><tspan font-style="italic">f</tspan>(<tspan font-style="italic">x</tspan><tspan dy="3" font-size="9.5">i</tspan><tspan dy="-3">, </tspan><tspan font-style="italic">y</tspan><tspan dy="3" font-size="9.5">i</tspan><tspan dy="-3">),  сложность </tspan><tspan font-style="italic">O</tspan>(<tspan font-style="italic">QN</tspan>/<tspan font-style="italic">p</tspan>)</text>

  <line x1="598" y1="174" x2="598" y2="122" stroke="{RUST}" stroke-width="1.6" marker-end="url(#arr-rust)"/>
  <rect x="604" y="128" width="82" height="30" fill="{BG_LIGHT}"/>
  <text x="606" y="142" font-family="{SANS}" font-size="10.8" font-weight="700" fill="{RUST}">I/O (запись)</text>
  <text x="606" y="155" font-family="{MONO}" font-size="9.8" fill="{SLATE}">write_batch</text>

  <!-- Aggregate arrow -->
  <line x1="662" y1="94" x2="792" y2="94" stroke="{BLUE}" stroke-width="1.7" marker-end="url(#arr-blue)"/>
  <rect x="700" y="68" width="84" height="18" fill="#FFFFFF"/>
  <text x="742" y="81" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{BLUE}" text-anchor="middle">collect</text>
  <rect x="698" y="100" width="88" height="16" fill="#FFFFFF"/>
  <text x="742" y="112" font-family="{SANS}" font-size="10.5" fill="{SLATE}" text-anchor="middle">сборка ответа</text>

  <!-- Right aggregator -->
  <rect x="796" y="56" width="144" height="148" fill="{BLUE_FILL}" stroke="{BLUE}" stroke-width="1.4"/>
  <rect x="796" y="56" width="144" height="28" fill="#DCE8F8" stroke="{BLUE}" stroke-width="1.4"/>
  <text x="868" y="75" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{BLK}" text-anchor="middle">Агрегатор</text>
  <text x="868" y="102" font-family="{SANS}" font-size="11" fill="{SLATE}" text-anchor="middle">сборка и сверка</text>
  {cells(822, 114, 4, 24, 18, "#FFFFFF", BLUE)}
  <text x="815" y="127" font-family="{SERIF}" font-style="italic" font-size="12.5" fill="{BLK}" text-anchor="end">Y</text>
  <text x="868" y="158" font-family="{SERIF}" font-size="13" fill="{BLK}" text-anchor="middle">|<tspan font-style="italic">Y</tspan> − <tspan font-style="italic">Y</tspan><tspan dy="-4" font-size="8.5">ref</tspan><tspan dy="4">| ≤ </tspan><tspan font-style="italic">ε</tspan></text>
  <text x="868" y="182" font-family="{SANS}" font-size="10.8" fill="{SLATE}" text-anchor="middle">контроль точности</text>
</svg>"""


if __name__ == "__main__":
    out = Path(__file__).with_suffix(".svg")
    out.write_text(build_svg(), encoding="utf-8")
    print(f"Wrote {out}")
