# Pre-Flight Quality Verification Checklist

Run through every item below before declaring an exam cheat sheet ready for printing.

## 1. Automated Verification (`scripts/audit_cheatsheet.py` & `scripts/render_pdf.py`)
- [ ] **Exact PDF Page Count**: Matches target (`1` for single-sided, `2` for double-sided). Zero blank trailing pages, zero browser headers/footers.
- [ ] **JavaScript Syntax Check**: Embedded `<script>` passes `node --check` with zero errors.
- [ ] **100% Code-Block Header Coverage**: Every `<pre class="rc">` contains a `<span class="rc-hd"># ...</span>` bilingual header.
- [ ] **Quiz / Past-Exam English Keyword Coverage**: If a keyword checklist is available, run `--keywords` and confirm **0 missing** high-frequency English terms.
- [ ] **Clean Headless Profile**: Always render PDF & PNG screenshots using a **brand-new / wiped temporary browser `--user-data-dir`** so `localStorage` never restores a stale cached DOM from an earlier build!

## 2. Visual Inspection (Editor PNG + Every Page of Rendered PDF)
- [ ] **Status Pills Green**: Top toolbar shows `P1 正面: 95%–100% ✓` (and `P2 背面: 95%–100% ✓` for double-sided), with **0.0mm overflow**.
- [ ] **Column Bottom Balance**: All 3 columns on each page end roughly level with no awkward 15mm+ empty holes and no cards touching/overlapping the `.sheet-bottom` panel.
- [ ] **Zero Ribbon Overlap**: Check dense lines with `.qz`, `.kw-b`, `.trap`, `.vocab-hl` — no background ribbon covers upper/lower row text.
- [ ] **Zero Awkward Wraps**:
  - No single-character CJK splits in table column 1 (e.g., `Predictive 预\n测` → stack cleanly with `<br>`).
  - No 1-character comment wraps in code blocks (e.g., `# 关闭科学计\n数`).
  - No mid-word identifier breaks in code blocks (e.g., `legend.positio\nn="top"`).
  - No lonely orphaned terms on line 2 of a compact formula box.
- [ ] **Figure Legibility**: All axis titles, ticks, legends, and annotations on embedded PNGs are crisp and readable at 100% A4 print scale.
- [ ] **Interactive Workbench Sanity**: Confirm `STORAGE_KEY` was incremented from the previous build and old keys are in `LEGACY_KEYS` (preserving any user edits if applicable).

## 3. Physical Print Guidance (Share with User)
- **Paper**: A4 (`210 × 297 mm`), color printing strongly recommended (semantic color coding relies on color contrast).
- **Duplex**: Double-sided flip on **Long Edge** (for 2-page sheets).
- **Scale & Quality**: **100% / Actual Size** (or "Fit to Printable Area" if printer lacks borderless support), **Standard/High Quality (≥ 600 DPI)**, **Draft/Eco Mode OFF**, **Print as Image OFF**, **Background Graphics ON**, **Headers/Footers OFF**.
