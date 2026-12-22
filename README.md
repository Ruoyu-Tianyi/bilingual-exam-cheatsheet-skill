# Bilingual Exam Cheat Sheet Skill (`bilingual-exam-cheatsheet`)

An open-source Agent Skill for building **ultra-dense, print-ready, bilingual (Chinese comprehension + English exam terminology) A4 exam cheat sheets** — supporting both **A4 single-sided (1 page)** and **A4 double-sided (2 pages)** — with a built-in **offline HTML interactive editor workbench** and **exact 1/2-page PDF export**.

专为**中英双语学习者应对全英文学科考试**沉淀的 Agent Skill：把课件、历次 Quiz、作业与个人复习批注，系统化提炼为 **A4 单面或双面高密度小抄**，同时交付**零依赖离线可编辑 HTML 工作台**与**无页眉页脚高清打印 PDF**。

---

## Key Features / 核心特点

- **Dual Output (Editable HTML + Print-Ready PDF)**:
  - Self-contained offline HTML workbench with collapsible editor toolbar (`Alt+H`), floating selection highlighter, live font/line-height/margin sliders, **A4 Single-Sided (1p) / Double-Sided (2p)** toggle, **Portrait / Landscape** toggle, real-time overflow detector (`100% ✓` green / `+X.Xmm` red warning), card drag/reorder controls, `localStorage` auto-save, and one-click HTML export.
  - Print-ready exact 1-page or 2-page A4 PDF with zero headers/footers, vector text, and 300 DPI embedded base64 figures.
- **Zero-Overlap Bilingual Semantic Design System**:
  - 6 harmonious editorial module color themes (`.m1`–`.m6`) with pure white card interiors for crisp laser/inkjet printing.
  - Inset `linear-gradient` highlight ribbons (`box-decoration-break: clone`) that **never cover adjacent lines** even at `5.5–6.0pt` print sizes:
    - **Knowledge-Point Index** (`.kw-b`), **Quiz/Past-Exam Verbatim Core Points** (`.qz`), **Code Key Syntax** (`.code-hl`), **Purple Unfamiliar Vocab Quick-Index** (`.vocab-hl` ↔ bottom `.vocab-box`), **High-Risk Traps** (`.trap`), and **English Terminology** (`.en`).
- **Exam-Grade Code Blocks & Native Figures**:
  - Every `<pre class="rc">` block carries a flush, module-colored `# English Phrase · 中文说明` single-line header bar + clear natural-Chinese inline `#` caveat comments.
  - Guidelines for embedding native 300 DPI R/Python plots with print-legible axis labels and callouts.
- **Automated QA & Clean-Profile PDF Rendering**:
  - `scripts/audit_cheatsheet.py`: Validates embedded JS syntax (`node --check`), 100% code-block header coverage, blank-line bugs, vocab cross-references, and optional Quiz/Exam English keyword checklists.
  - `scripts/render_pdf.py`: Renders via headless Chrome/Edge using a **fresh temporary profile** (preventing `localStorage` from caching stale DOMs), verifies exact page count (1 or 2), and captures a full-page PNG preview for visual QA.

---

## Repository Structure / 目录结构

```text
bilingual-exam-cheatsheet-skill/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    └── bilingual-exam-cheatsheet/
        ├── SKILL.md                           # Master Agent Skill workflow & rules
        ├── references/
        │   ├── design-system.md               # Color palette, inset-ribbon CSS, A4 print typography
        │   ├── content-standards.md           # Bilingual writing, Quiz verbatim coverage, code & figure standards
        │   └── quality-checklist.md           # Pre-flight automated & visual inspection checklist
        ├── resources/
        │   └── workbench_template.html        # Self-contained offline HTML editor (A4 1-side & 2-side)
        └── scripts/
            ├── audit_cheatsheet.py            # Automated JS, code header & Quiz keyword auditor
            └── render_pdf.py                  # Cross-platform headless Chrome/Edge PDF & PNG renderer
```

---

## Installation / 安装使用

### Antigravity / Global Skills
Copy `skills/bilingual-exam-cheatsheet/` into your global or workspace skills directory:

- **Global (all workspaces)**: `~/.gemini/config/skills/bilingual-exam-cheatsheet/`
- **Project-specific**: `<your-course-repo>/.agents/skills/bilingual-exam-cheatsheet/`

### Claude Code / Cursor / Codex / Other Agents
Point your agent to `skills/bilingual-exam-cheatsheet/SKILL.md` (or copy the folder into your agent's skills directory).

---

## Quick Verification / 脚本快速用法

```bash
# Audit HTML workbench (JS syntax, code headers, vocab links, optional keyword list)
python skills/bilingual-exam-cheatsheet/scripts/audit_cheatsheet.py path/to/cheatsheet.html --keywords quiz_keywords.txt

# Render exact 2-page double-sided A4 PDF + PNG preview (use --expected-pages 1 for single-sided)
python skills/bilingual-exam-cheatsheet/scripts/render_pdf.py path/to/cheatsheet.html path/to/cheatsheet.pdf --png preview.png --expected-pages 2
```

---

## License

MIT License — see [LICENSE](./LICENSE).
