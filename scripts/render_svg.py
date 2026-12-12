#!/usr/bin/env python3
"""Deterministic SVG -> 300 DPI PNG / vector PDF renderer via headless Chromium.

Usage:
  uv run --with pillow python3 scripts/render_svg.py diagram.svg
  uv run --with pillow python3 scripts/render_svg.py diagram.svg --out diagram.png --scale 2 --dpi 300
  uv run --with pillow python3 scripts/render_svg.py diagram.svg --pdf diagram.pdf
  uv run --with pillow python3 scripts/render_svg.py fig1.svg fig2.svg --out-dir build/
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image


def parse_svg_size(svg_text: str) -> tuple[int, int]:
    root = ET.fromstring(svg_text)
    num = re.compile(r"([0-9]+(?:\.[0-9]+)?)")
    mw = num.search(root.attrib.get("width", ""))
    mh = num.search(root.attrib.get("height", ""))
    if mw and mh:
        return int(round(float(mw.group(1)))), int(round(float(mh.group(1))))
    vb = root.attrib.get("viewBox", "").strip().split()
    if len(vb) == 4:
        return int(round(float(vb[2]))), int(round(float(vb[3])))
    raise ValueError("SVG must define numeric width/height or viewBox attributes.")


def find_chromium_binary() -> Path | None:
    env_bin = os.environ.get("CHROME_PATH")
    if env_bin and Path(env_bin).is_file():
        return Path(env_bin)

    pw_roots = [
        Path.home() / ".cache" / "ms-playwright",
        Path.home() / "Library" / "Caches" / "ms-playwright",
        Path(os.environ["LOCALAPPDATA"]) / "ms-playwright" if os.environ.get("LOCALAPPDATA") else None,
    ]
    patterns = [
        "chromium-*/chrome-linux64/chrome",
        "chromium-*/chrome-linux/chrome",
        "chromium-*/chrome-mac/Chromium.app/Contents/MacOS/Chromium",
        "chromium-*/chrome-win/chrome.exe",
    ]
    for root in pw_roots:
        if root and root.is_dir():
            for pat in patterns:
                matches = sorted(root.glob(pat), reverse=True)
                if matches:
                    return matches[0]

    for cmd in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome", "msedge"):
        found = shutil.which(cmd)
        if found:
            return Path(found)
    return None


def build_html(svg_text: str, width: int, height: int) -> str:
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        f"@page {{ size: {width}px {height}px; margin: 0; }}"
        "html, body { margin: 0; padding: 0; background: #fff; overflow: hidden; }"
        "svg { display: block; }"
        "</style></head><body>"
        f"{svg_text}"
        "</body></html>"
    )


def render_png_binary(chrome: Path, html: str, width: int, height: int, scale: int, out_png: Path, dpi: int) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        html_p = Path(tmp) / "diagram.html"
        raw_p = Path(tmp) / "raw.png"
        html_p.write_text(html, encoding="utf-8")
        subprocess.run(
            [
                str(chrome),
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                "--default-background-color=ffffff",
                f"--window-size={width},{height}",
                f"--force-device-scale-factor={scale}",
                f"--screenshot={raw_p}",
                html_p.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        img = Image.open(raw_p).convert("RGB").crop((0, 0, width * scale, height * scale))
        out_png.parent.mkdir(parents=True, exist_ok=True)
        img.save(out_png, dpi=(dpi, dpi), optimize=True)


def render_pdf_binary(chrome: Path, html: str, out_pdf: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        html_p = Path(tmp) / "diagram.html"
        html_p.write_text(html, encoding="utf-8")
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                str(chrome),
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={out_pdf.resolve()}",
                html_p.as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


def render_playwright(html: str, width: int, height: int, scale: int, out_png: Path | None, dpi: int, out_pdf: Path | None) -> None:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=scale)
        page.set_content(html, wait_until="load")
        if out_png is not None:
            with tempfile.TemporaryDirectory() as tmp:
                raw_p = Path(tmp) / "raw.png"
                page.screenshot(path=str(raw_p), clip={"x": 0, "y": 0, "width": width, "height": height})
                out_png.parent.mkdir(parents=True, exist_ok=True)
                Image.open(raw_p).convert("RGB").save(out_png, dpi=(dpi, dpi), optimize=True)
        if out_pdf is not None:
            out_pdf.parent.mkdir(parents=True, exist_ok=True)
            page.pdf(path=str(out_pdf), width=f"{width}px", height=f"{height}px", margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, print_background=True)
        browser.close()


def main() -> int:
    parser = argparse.ArgumentParser(description="Render SVG diagrams to print-ready PNG (300 DPI) and/or vector PDF.")
    parser.add_argument("svgs", nargs="+", type=Path, help="One or more input SVG files")
    parser.add_argument("--out", "-o", type=Path, default=None, help="Output PNG path (single input only)")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory for batch rendering")
    parser.add_argument("--pdf", type=Path, default=None, help="Optional vector PDF output path (single input only)")
    parser.add_argument("--also-pdf", action="store_true", help="Also emit sibling .pdf files during batch rendering")
    parser.add_argument("--scale", type=int, default=2, help="Device scale factor (default: 2 -> 1920px for W=960)")
    parser.add_argument("--dpi", type=int, default=300, help="PNG DPI metadata (default: 300)")
    args = parser.parse_args()

    if len(args.svgs) > 1 and (args.out is not None or args.pdf is not None):
        print("Error: --out and --pdf accept a single SVG input; use --out-dir / --also-pdf for batch mode.", file=sys.stderr)
        return 1

    chrome = find_chromium_binary()
    for svg_path in args.svgs:
        if not svg_path.is_file():
            print(f"Error: file not found: {svg_path}", file=sys.stderr)
            return 1

        svg_text = svg_path.read_text(encoding="utf-8")
        width, height = parse_svg_size(svg_text)
        html = build_html(svg_text, width, height)

        if args.out_dir is not None:
            out_png: Path | None = args.out_dir / svg_path.with_suffix(".png").name
            out_pdf: Path | None = (args.out_dir / svg_path.with_suffix(".pdf").name) if args.also_pdf else None
        else:
            out_pdf = args.pdf
            out_png = args.out if args.out is not None else (None if args.pdf is not None else svg_path.with_suffix(".png"))

        if chrome is not None:
            if out_png is not None:
                render_png_binary(chrome, html, width, height, args.scale, out_png, args.dpi)
                print(f"PNG {out_png} ({width * args.scale}x{height * args.scale} px @ {args.dpi} DPI, {out_png.stat().st_size} B)")
            if out_pdf is not None:
                render_pdf_binary(chrome, html, out_pdf)
                print(f"PDF {out_pdf} ({width}x{height} px vector, {out_pdf.stat().st_size} B)")
        else:
            try:
                render_playwright(html, width, height, args.scale, out_png, args.dpi, out_pdf)
            except Exception as exc:
                print(
                    "Error: No Chromium binary found and Playwright fallback failed.\n"
                    "Install Chromium once via: uv run --with playwright playwright install chromium\n"
                    f"Details: {exc}",
                    file=sys.stderr,
                )
                return 2
            if out_png is not None:
                print(f"PNG {out_png} ({width * args.scale}x{height * args.scale} px @ {args.dpi} DPI, {out_png.stat().st_size} B)")
            if out_pdf is not None:
                print(f"PDF {out_pdf} ({width}x{height} px vector, {out_pdf.stat().st_size} B)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
