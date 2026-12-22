#!/usr/bin/env python3
"""
Automated QA auditor for bilingual exam Cheat Sheet HTML files:
  1. Verifies embedded JavaScript syntax via `node --check` (if Node.js is installed)
  2. Verifies 100% of `<pre class="rc">` code blocks have a flush `<span class="rc-hd">` header
  3. Checks for accidental newlines right after `<span class="rc-hd">...</span>` inside `<pre>`
  4. Audits body `.vocab-hl` purple highlights vs bottom `.vocab-box` entries
  5. Optionally audits coverage of an exam/quiz English keyword checklist (`--keywords file.txt`)
"""

import argparse
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile


def check_js(html: str) -> tuple[bool, str]:
    m = re.search(r"<script>(.*?)</script>", html, re.S)
    if not m:
        return True, "No <script> block found"
    node = shutil.which("node")
    if not node:
        return True, "Skipped (node not installed)"
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
        tf.write(m.group(1))
        tmp_js = pathlib.Path(tf.name)
    try:
        proc = subprocess.run([node, "--check", str(tmp_js)], capture_output=True, text=True)
        if proc.returncode == 0:
            return True, "JS_OK"
        return False, proc.stderr.strip() or proc.stdout.strip()
    finally:
        tmp_js.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a bilingual exam Cheat Sheet HTML file.")
    parser.add_argument("html", type=pathlib.Path, help="Path to Cheat Sheet HTML file")
    parser.add_argument(
        "--keywords",
        type=pathlib.Path,
        default=None,
        help="Optional newline-delimited Quiz/Exam English keyword checklist (lines starting with # ignored)",
    )
    args = parser.parse_args()

    if not args.html.exists():
        print(f"ERROR: File not found: {args.html}", file=sys.stderr)
        return 1

    html = args.html.read_text(encoding="utf-8")
    ws = html.split('id="workspace"')[1].split("<script>")[0] if 'id="workspace"' in html else html

    failed = False

    # 1. JS syntax check
    js_ok, js_msg = check_js(html)
    print(f"[JS Check] {js_msg}")
    if not js_ok:
        failed = True

    # 2. Code block headers & newline hygiene
    pres = re.findall(r'<pre class="rc">(.*?)</pre>', ws, re.S)
    hds = [p for p in pres if '<span class="rc-hd">' in p]
    bad_newlines = [i + 1 for i, p in enumerate(pres) if re.search(r'<span class="rc-hd">(?:(?!</span>).)*?</span>[ \t]*\n', p)]
    print(f"[Code Blocks] Total: {len(pres)} | With .rc-hd header: {len(hds)} | Blank-line bugs: {len(bad_newlines)}")
    if len(pres) != len(hds):
        print("  WARNING: Some <pre class='rc'> blocks are missing <span class='rc-hd'>!", file=sys.stderr)
        failed = True
    if bad_newlines:
        print(f"  WARNING: Code block(s) {bad_newlines} have a newline right after </span> causing an extra blank line!", file=sys.stderr)
        failed = True

    # 3. Purple vocab cross-check
    hl_terms = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r'class="vocab-hl"[^>]*>(.*?)</span>', ws)]
    vb_en = re.findall(r'class="vb-en">(.*?)</span>', ws)
    vb_plain = re.findall(r'class="vb-en-plain">(.*?)</span>', ws)
    print(f"[Vocab Box] Body .vocab-hl spans: {len(hl_terms)} | Bottom .vb-en: {len(vb_en)} | Bottom .vb-en-plain: {len(vb_plain)}")

    # 4. Optional Quiz/Exam English keyword coverage
    if args.keywords:
        if not args.keywords.exists():
            print(f"ERROR: Keyword file not found: {args.keywords}", file=sys.stderr)
            return 1
        plain = re.sub(r"<[^>]+>", " ", ws)
        plain = plain.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        plain_l = re.sub(r"\s+", " ", plain).lower()

        kws = [
            ln.strip()
            for ln in args.keywords.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.strip().startswith("#")
        ]
        missing = [kw for kw in kws if kw.lower() not in plain_l]
        print(f"[Keyword Audit] Checked: {len(kws)} | Missing: {len(missing)}")
        for kw in missing:
            print(f"  MISSING: {kw}")
        if missing:
            failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
