# Design System & A4 Print Typography Standards

This reference encodes the exact visual architecture refined through real physical A4 printing tests for ultra-dense bilingual (Chinese + English) exam cheat sheets.

## 1. Page Geometry & Print Margins

| Parameter | Default (Dense A4) | Notes |
|---|---|---|
| Page Size | `210mm × 297mm` (Portrait) or `297mm × 210mm` (Landscape) | `@page { size: A4 portrait; margin: 0; }` |
| Sheet Padding (`--pad`) | `1.6mm` | Keep minimal — physical printers add their own hardware margin or auto-fit; large CSS margins cause double white borders. |
| Column Grid | 3 columns (`repeat(3, minmax(0, 1fr))`), `--gap: 1.75mm` | Each column is ~`66–67mm` wide in Portrait A4. |
| Base Font (`--fs`) | `5.66pt` (acceptable range `5.2pt–6.2pt`) | `Microsoft YaHei` / `PingFang SC` / `Segoe UI` / `Arial`. |
| Code Font (`--code-fs`) | `5.08pt` (`--fs - 0.58pt`) | `Consolas` / `Cascadia Mono` / `Courier New`. |
| Base Line Height (`--lh`) | `1.145` (tight columns `1.07–1.11`) | Tight enough for high density, open enough for zero ribbon overlap. |
| Page Headers / Footers | **NONE** | Never waste vertical millimeters on page titles, student headers, or page numbers unless explicitly required by the professor. |

### Single-Sided vs Double-Sided Layout
- **Single-Sided (1 page)**: Include only `#page1` (3 columns + optional `.sheet-bottom` bar). Verify PDF page count = **1**.
- **Double-Sided (2 pages)**: Include `#page1` (Front) and `#page2` (Back) with `page-break-after: always` on `.sheet` and `page-break-after: auto` on `.sheet-wrap:last-child .sheet`. Verify PDF page count = **2**.

---

## 2. Editorial Academic Color Palette

Use **pure white (`#ffffff`) card interiors** for maximum contrast when printed on standard laser/inkjet paper, paired with 6 harmonious, muted-rich module accents:

| Class | Palette Name | Header (`-h`) | Table Head (`-th`) | Border (`-bd`) | Typical Use |
|---|---|---|---|---|---|
| `.m1` | Slate Indigo | `#244075` | `#eaf0fa` | `#b5c6e4` | Foundations, Intro, Syntax |
| `.m2` | Pine Teal | `#136b65` | `#e6f4f2` | `#9ccfc9` | Visualization, Coding Pipelines |
| `.m3` | Royal Plum | `#5b3585` | `#f1ebf8` | `#cab6e2` | Descriptive Stats, Probability |
| `.m4` | Warm Ochre | `#965213` | `#fbf1e4` | `#e2c096` | Data Cleaning, Inference, Hypotheses |
| `.m5` | Classic Cobalt | `#1e54a3` | `#eaf1fc` | `#a8c2e9` | Linear Models, Diagnostics |
| `.m6` | Deep Rose | `#9b2243` | `#fbecef` | `#e3afbd` | Classification, Evaluation, Special Topics |

---

## 3. Zero-Overlap Inset Ribbon CSS (Critical!)

At `5.5–6.0pt` with tight line-heights (`1.08–1.15`), standard CSS `background-color` + `padding` on inline `<span>` elements bleeds into adjacent lines and visually covers descenders/ascenders of neighboring rows.

**Solution**: Draw every inline highlight using an inset vertical `linear-gradient` strictly inside the em-box (`19%–93%`) with `box-decoration-break: clone`:

```css
/* Past Quiz / Exam Core Points (Amber Ribbon + Bottom Rule) */
.qz {
  background-image: linear-gradient(
    to bottom,
    transparent 0%, transparent 19%,
    #fef0c7 19%, #fef0c7 86%,
    #d97706 86%, #d97706 93%,
    transparent 93%, transparent 100%
  );
  color: #78280b;
  font-weight: 700;
  padding: 0 1px;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}

/* Knowledge-Point Quick-Index Ribbon (Module Left Bar + Pastel Tint) */
.kw-b {
  font-weight: 800;
  padding: 0 2px 0 3px;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
  background-image: linear-gradient(to right, var(--m1-h) 0, var(--m1-h) 1.8px, #e6eefb 1.8px, #e6eefb 100%);
  background-size: 100% 74%;
  background-position: 0 58%;
  background-repeat: no-repeat;
}

/* Unfamiliar Vocabulary Purple Quick-Index (Links Body <-> Bottom Vocab Box) */
.vocab-hl {
  background-image: linear-gradient(
    to bottom,
    transparent 0%, transparent 19%,
    #e9d5ff 19%, #e9d5ff 87%,
    #9333ea 87%, #9333ea 93%,
    transparent 93%, transparent 100%
  );
  color: #581c87;
  font-weight: 700;
  padding: 0 1px;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
```

---

## 4. Code Block Flush Header Architecture

Every `<pre class="rc">` uses CSS custom properties (`--rc-py`, `--rc-px`) so its top bilingual title strip (`.rc-hd`) stretches flush edge-to-edge regardless of column-specific padding overrides:

```html
<pre class="rc"><span class="rc-hd"># English Phrase · 中文说明</span>first_line_of_code</pre>
```

> **CRITICAL HTML RULE**: Never put a literal newline between `</span>` and `first_line_of_code` inside `<pre>`! Because `.rc-hd` is `display: block` and `<pre>` has `white-space: pre-wrap`, a trailing newline renders an unwanted blank line.

---

## 5. Special High-Clarity Components

- **Core Definition Callout (`.def-box`)**: Warm amber border-left box for foundational exam definitions students frequently misread (e.g., exact definition of `p-value`).
- **Worked Calculation Box (`.ex-box`)**: Slate-blue dashed border box for step-by-step numerical examples so formulas and numbers stay visually distinct.
- **Stacked Formula List (`.fm.fm-list`)**: Soft green formula card with dashed `.fm-row` separators and inline `.frac` stacked fractions (`num` / `den`) for clean math rendering without external MathJax/KaTeX dependencies.
- **Headerless Purple Vocabulary Box (`.vocab-box`)**: Spans the bottom of the final page (`sheet-bottom`), with `white-space: nowrap` per `.vb-it` item so no English-Chinese pair breaks across lines. Terms highlighted in the body use `.vb-en` (purple badge); standalone exam vocabulary uses `.vb-en-plain`.
