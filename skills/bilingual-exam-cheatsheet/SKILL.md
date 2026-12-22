---
name: bilingual-exam-cheatsheet
description: >-
  Build print-ready, ultra-dense, bilingual (Chinese comprehension + English exam terminology)
  A4 exam cheat sheets (single-sided 1-page or double-sided 2-page) for Chinese-speaking students
  taking English-taught university exams. Produces both an interactive, self-contained HTML editor
  workbench (with collapsible toolbar, semantic highlighters, live overflow detection, and export)
  and an exact 1-page or 2-page print-ready PDF with zero headers/footers. Use whenever a user
  asks to create, revise, audit, or optimize an exam cheat sheet, crib sheet, formula sheet, or
  A4 reference sheet from course slides, quizzes, assignments, or review notes.
---

# Bilingual Exam Cheat Sheet Builder

A complete, battle-tested workflow for transforming messy course materials (slides, quizzes, coding labs, and review annotations) into an **exam-ready A4 Cheat Sheet** tailored for Chinese-speaking learners taking English-language exams.

## Dual Deliverables (Always Produce Both)

1. **Interactive Editable HTML Workbench** (`*_A4_<Single|Double>Sided.html`): Single self-contained offline file (embedded base64 figures, zero CDN dependencies) with edit mode, collapsible toolbar (`Alt+H`), floating selection highlighter, live font/line-height/margin sliders, Portrait/Landscape A4 toggle, real-time page overflow detector, card mover, `localStorage` auto-save, and one-click HTML export.
2. **Print-Ready A4 PDF** (`*_A4_<Single|Double>Sided.pdf`): Exact **1 page** (single-sided) or **2 pages** (double-sided), zero browser headers/footers, vector text, 300 DPI embedded figures, edge-to-edge utilization (`1.6mm` default margin).

---

## End-to-End Workflow (6 Phases)

### Phase 1: Confirm Exam Spec & Gather Sources
Before writing HTML, establish:
1. **Page Budget**: A4 **single-sided (1 page)** or **double-sided (2 pages)**, Portrait (default, 3 columns) or Landscape (4 columns if requested).
2. **Exam Format**: MCQ count, calculation/formula weight, coding/output-reading weight, calculator rules.
3. **Source Inventory** (in priority order):
   - User's own study notes, highlights, and personal annotations (highest priority — respect explicit user notes and never silently overwrite manual edits).
   - Past quizzes / midterms / sample exams (extract **exact verbatim English exam phrasing** and high-frequency traps).
   - Official lecture slides, assignments, and coding labs (fill syllabus gaps not covered by past quizzes).

### Phase 2: Architect Information & Page Allocation
- **Strict Chronological Chapter Structure**: Organize by course chapters (`Ch.1`, `Ch.2`, ...) rather than noisy `Q1`/`Q2` lists.
- **Page & Column Budgeting**:
  - **Single-Sided (1 Page)**: 3-column `.grid-3` for core concepts/formulas/syntax + optional `.sheet-bottom` strip for key figures, code templates, or unfamiliar vocabulary.
  - **Double-Sided (2 Pages)**: Front (Page 1) = foundational concepts, syntax, EDA/early modules + optional 50/50 `.p1-bottom-split` (figures left / templates right); Back (Page 2) = advanced models, inference, diagnostics, full coding pipelines + compact headerless `.vocab-box` at bottom.
- **No Redundant Bloat**: Keep explanations ultra-concise (Chinese logic + English exam keywords). Reserve space for formulas, decision tables, output-reading guides, and complete end-to-end code templates.

### Phase 3: Apply the Bilingual Semantic Design System
Read [references/design-system.md](./references/design-system.md) and [references/content-standards.md](./references/content-standards.md) before generating HTML. Key non-negotiable rules:
- **Zero-Overlap Inset Ribbons**: Never use full-height `background-color` + vertical padding on inline spans at `5.5–6.0pt` print sizes. Always use `linear-gradient` inset ribbons (19%–90% vertical band) with `box-decoration-break: clone`.
- **6 Semantic Visual Channels**:
  - `.kw-b` — Knowledge-point quick-index ribbon (module-color left bar + pastel tint).
  - `.qz` — Past quiz/exam-tested core points (amber inset ribbon + bottom border).
  - `.code-hl` — Key/first-appearing syntax inside code blocks (yellow inset ribbon).
  - `.vocab-hl` ↔ `.vocab-box` — Purple quick-index linking unfamiliar English exam words to the bottom headerless purple glossary box.
  - `.trap` — High-risk traps / false exam statements (rose inset ribbon).
  - `.en` — Professional English terminology (cobalt blue).
- **Code Blocks (`<pre class="rc">`)**:
  - Every code block MUST start with a flush, single-line, module-colored bilingual header: `<span class="rc-hd"># English Phrase · 中文说明</span>` (with **no newline** after `</span>` inside `<pre>`).
  - Inline `#` comments MUST use clear, natural Chinese (avoid cryptic abbreviations) and highlight high-risk exam traps directly next to the relevant line.
  - Empirically verify non-trivial code snippets in the target runtime (R/Python/SQL/etc.) so zero runtime bugs ship on the sheet.
- **Figures**: Prefer native tool-rendered 300 DPI PNGs (e.g., R/Python plots with enlarged axis titles, tick labels, and concise callout boxes) embedded as base64 data URIs.

### Phase 4: Build from the Workbench Template
1. Start from [resources/workbench_template.html](./resources/workbench_template.html) (or wrap it in a Python builder script `build_cheatsheet.py` that embeds base64 PNGs cleanly).
2. Set the page mode:
   - **Single-sided**: Keep only `#page1` inside `#workspace` and remove the `#page2` `.sheet-wrap` block (the JS auto-detects 1 or 2 pages cleanly!).
   - **Double-sided**: Keep both `#page1` and `#page2`.
3. Bump `STORAGE_KEY` on every new build version and append prior keys to `LEGACY_KEYS` so user browser edits (if any) are migrated cleanly without caching stale layouts.

### Phase 5: Automated Audit & Headless Render
Run the bundled verification and rendering scripts (using a **fresh temporary browser profile** every time so `localStorage` never restores a stale DOM from an earlier build):

```bash
# 1. Audit JS syntax, 100% code-block headers, vocab links, and optional Quiz English checklist
python scripts/audit_cheatsheet.py path/to/cheatsheet.html --keywords path/to/quiz_keywords.txt

# 2. Render exact 1-page or 2-page PDF (zero headers/footers) + full editor PNG screenshot
python scripts/render_pdf.py path/to/cheatsheet.html path/to/cheatsheet.pdf --png preview.png --expected-pages 2
```

### Phase 6: Mandatory Visual Inspection & Polish Loop
Read [references/quality-checklist.md](./references/quality-checklist.md) and **visually inspect both `preview.png` and every page of the rendered PDF**:
1. Confirm top toolbar status pills are **GREEN (`96%–100% ✓`)** with **zero overflow (`0mm`)** and balanced column bottoms.
2. Check every code block for **zero mid-word wraps** and **zero single-character comment wraps**.
3. Check every table header and cell for **zero broken CJK words** (e.g., avoid `Predictive 预\n测` by stacking `<br>` cleanly) and **zero orphaned formula lines**.
4. Confirm embedded figures are large, crisp, and legible at printed A4 scale.
5. When making major revisions after a working version exists, preserve prior stable files (`v1`, `v2`, `v3`) rather than overwriting blindly.
