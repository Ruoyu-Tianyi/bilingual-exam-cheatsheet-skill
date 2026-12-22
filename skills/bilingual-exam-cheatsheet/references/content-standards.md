# Bilingual Content, Code & Figure Standards

## 1. Bilingual Writing Principles (Chinese Brain + English Exam)

1. **Understand in Chinese, Match in English**:
   - Write explanations, logic chains, and decision rules in concise, natural Chinese.
   - Annotate every testable concept, statistical term, UI/output label, and quiz descriptor with its **exact English phrasing** in `.en` (e.g., `<span class="en">holding all else constant</span>`, `<span class="en">proportion of variance in Y explained by X</span>`).
2. **Preserve Verbatim Quiz / Past-Exam Phrasing**:
   - Do **NOT** clutter the sheet with `Q1`, `Q2`, `Quiz 3 Q14` tags.
   - Instead, map each past quiz question back to its chronological chapter, embed its **exact English wording** (especially phrasing that differs from textbook synonyms, e.g., `understand data rather than communicate with it`, `borders surrounding bars`, `least deviation from original data distribution`), and highlight it with `.qz`.
3. **Zero Vague Compression**:
   - Never write cryptic shorthand that is unusable under exam pressure (e.g., write `# 关闭科学计数` instead of `# 关科记`; write `# 按组汇总` instead of `# 按组表`; write `# 先小提琴` instead of `# 先底`).
   - Always include **units**, **boundary conditions** (e.g., `2:3` is inclusive of both `2` and `3`; `=0.50` maps to `0`), and **what happens when an assumption is violated**.
4. **Unfamiliar Exam Vocabulary Box (`.vocab-box`)**:
   - Collect non-technical or easily misread English words that appear in exam stems/options (e.g., `projection`, `sequential`, `densely`, `contiguous`, `parsimonious`, `epidemiologist`).
   - Highlight the ones that appear in the main sheet body with `.vocab-hl` (purple) for instant cross-reference to the bottom purple box.

---

## 2. Code Block Standards (For Coding / Output-Reading Exams)

1. **Every Code Block Gets a Single-Line Bilingual Header**:
   - Format: `<span class="rc-hd"># English Phrase · 中文说明</span>`
   - Keep visual width strictly within 1 line (~58–62 monospace chars in a 3-column layout; ~88–92 chars in a 50%-width bottom card).
2. **Highlight First-Appearing & Exam-Tested Syntax (`.code-hl`)**:
   - Highlight non-obvious functions, required arguments, and classic traps (e.g., `coord_flip()`, `position_dodge(preserve="single")`, `family="binomial"`, `type="response"`, `positive="1"`, `data.frame(...)`).
   - Do not highlight trivial boilerplate (`library()`, basic `<-`).
3. **Inline `#` Comments Must Be High-Signal**:
   - Use right-side inline `#` comments to warn about exam traps right where the code is written (e.g., `# 必左Y右X`, `# 须传df,不可传纯数!`, `# 非logistic!`, `# 先预测,后真实!`).
   - Never let an inline comment wrap by 1–2 characters onto a second line.
4. **End-to-End Coding Pipelines**:
   - When the exam includes a full coding question, dedicate a final section (e.g., `Ch.10`) to complete, copy-ready end-to-end pipelines with numbered step comments (`# ① ...`, `# ② ...`).
   - **Empirically test** non-trivial code snippets in the actual runtime (R / Python / SQL) to catch subtle bugs (e.g., missing column names, wrong argument names, wrong object scope).

---

## 3. Embedded Figures & Diagrams Standards

1. **Native Tool Plots Over Fake Drawings**:
   - When an exam tests reading R, Python, SPSS, or Excel plots, generate the figure directly from the actual tool (e.g., `Rscript` + `ggplot2` / `matplotlib`) at **300 DPI** so it looks authentic to what appears on the exam paper.
2. **Print-Scale Legibility**:
   - Enlarge plot titles (`14–16pt`), axis titles (`13–14pt`), and tick labels (`12–13pt`) before downscaling into an A4 column.
   - Add concise Chinese/English callout labels directly inside empty plot quadrants explaining **what normal (✓) vs abnormal (✗) looks like**.
3. **Smart Placement**:
   - If a multi-panel figure becomes too small inside a 1/3 column, either give it `max-width: 100%` in that column (adjusting aspect ratio to fill vertical whitespace) or place it in a dedicated `.sheet-bottom` strip (full width or 50/50 split) with a 1-line pointer in the main text (`📌 三联图见下方附图`).
4. **Embed as Base64 Data URIs**:
   - Always embed PNGs via base64 (`data:image/png;base64,...`) so the HTML workbench remains a **single portable offline file**.
