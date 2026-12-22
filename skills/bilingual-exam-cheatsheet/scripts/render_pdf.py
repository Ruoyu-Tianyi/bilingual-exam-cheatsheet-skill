#!/usr/bin/env python3
"""
Render a self-contained Cheat Sheet HTML file to an exact 1-page or 2-page
A4 PDF (zero headers/footers) and optional full-page PNG preview using
headless Chrome or Microsoft Edge with a fresh temporary profile.

Using a clean temporary --user-data-dir is critical so localStorage from
earlier builds never restores a stale DOM during rendering.
"""

import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse


def find_browser(preferred: str | None = None) -> str:
    candidates: list[str] = []
    if preferred:
        candidates.append(preferred)

    if sys.platform.startswith("win"):
        candidates.extend([
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        ])
    elif sys.platform == "darwin":
        candidates.extend([
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        ])
    else:
        for cmd in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
            found = shutil.which(cmd)
            if found:
                candidates.append(found)

    for path in candidates:
        if path and os.path.exists(path):
            return path

    raise FileNotFoundError(
        "No supported headless browser (Chrome or Edge) found. "
        "Pass --browser /path/to/chrome_or_edge."
    )


def count_pdf_pages(pdf_path: pathlib.Path) -> int:
    data = pdf_path.read_bytes()
    return len(re.findall(rb"/Type\s*/Page\b", data))


def to_file_uri(path: pathlib.Path) -> str:
    resolved = path.resolve()
    return resolved.as_uri()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render bilingual exam Cheat Sheet HTML to A4 PDF (+ optional PNG)."
    )
    parser.add_argument("html", type=pathlib.Path, help="Path to input HTML file")
    parser.add_argument("pdf", type=pathlib.Path, help="Path to output PDF file")
    parser.add_argument("--png", type=pathlib.Path, default=None, help="Optional PNG screenshot path")
    parser.add_argument("--browser", type=str, default=None, help="Explicit path to Chrome or Edge")
    parser.add_argument(
        "--expected-pages",
        type=int,
        choices=[1, 2],
        default=None,
        help="Verify PDF has exactly 1 (single-sided) or 2 (double-sided) pages",
    )
    parser.add_argument(
        "--window-size",
        type=str,
        default="1150,2480",
        help="Viewport W,H for PNG screenshot (default: 1150,2480; use 1150,1300 for 1-page)",
    )
    args = parser.parse_args()

    if not args.html.exists():
        print(f"ERROR: HTML file not found: {args.html}", file=sys.stderr)
        return 1

    browser = find_browser(args.browser)
    args.pdf.parent.mkdir(parents=True, exist_ok=True)
    if args.png:
        args.png.parent.mkdir(parents=True, exist_ok=True)

    uri = to_file_uri(args.html)
    tmp_dir = tempfile.mkdtemp(prefix="cheatsheet_render_")
    try:
        common = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={tmp_dir}",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=3000",
        ]

        # 1. Print to A4 PDF (zero headers/footers)
        pdf_cmd = common + [
            f"--print-to-pdf={args.pdf.resolve()}",
            "--no-pdf-header-footer",
            uri,
        ]
        subprocess.run(pdf_cmd, check=True)

        pages = count_pdf_pages(args.pdf)
        print(f"PDF: {args.pdf} ({args.pdf.stat().st_size:,} bytes, {pages} page(s))")

        # 2. Optional full-page PNG screenshot for visual inspection of overflow pills
        if args.png:
            png_cmd = common + [
                f"--window-size={args.window_size}",
                f"--screenshot={args.png.resolve()}",
                uri,
            ]
            subprocess.run(png_cmd, check=True)
            print(f"PNG: {args.png} ({args.png.stat().st_size:,} bytes)")

        if args.expected_pages is not None and pages != args.expected_pages:
            print(
                f"ERROR: Expected {args.expected_pages} PDF page(s), got {pages}!",
                file=sys.stderr,
            )
            return 2

        return 0
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
