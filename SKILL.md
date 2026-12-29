---
name: pdf-generator
description: Generate publication-grade Academic (IEEE/University) or Professional PDF reports via Python (WeasyPrint/Playwright) or Pandoc/XeLaTeX, with automated full-repo code rendering, CSS target-counter TOCs, unbreakable tables, and a strict PyMuPDF page-fill + Vision QA gate. Use for PDF reports, theses, white papers, specs, or Markdown-to-PDF conversion. Do NOT use for DOCX, XLSX, PPTX, or raw web apps.
---

# Universal PDF Generator (Hardened Black-Box Workflow)

Follow every phase in order. Never skip script execution or rewrite audit scripts to bypass errors.

## Phase 0: Toolchain Preflight
Before planning or writing HTML/Markdown, run:
```bash
python scripts/verify_env.py
```
- **Track A (Structured Academic / Professional Reports):** Use `weasyprint` (primary) or `playwright` (fallback). Never fall back to ReportLab/FPDF2 for flowing prose reports.
- **Track B (Fast Standalone Markdown -> PDF / Mobile 6x9 / Russian):** Use `pandoc` + `xelatex` (Eisvogel template). Always preprocess Markdown first with `python scripts/fix_markdown.py input.md clean.md`.
- If a required engine is missing, stop and inform the user with the missing dependency before continuing.

## Phase 1: Conversational Planning (Anti-Barrage Rule)
Do **not** dump a long questionnaire or start generating files before gathering metadata. Proceed in short, natural turns:
1. **Mode & Format:** Ask whether this is **Academic Mode** (IEEE/University report, thesis, paper) or **Professional Mode** (spec, white paper, proposal), and whether they want **Desktop A4** (default) or **Mobile 6x9** (default for Telegram/phone reading).
2. **Metadata (Mode-Specific Only):** Ask only relevant fields. Treat College/Company details as **strictly optional**—omit Cover/Certificate fields cleanly if left blank.
   - *Academic:* Title, authors/roll numbers, academic year, optional college/department/guide/HOD.
   - *Professional:* Title, author/org, date/version, theme (`white-paper` `#1E3A8A`, `marketing` `#059669`, `research` `#7C3AED`, `technical` `#374151`), optional confidentiality footer.
3. **Workspace Audit & Page Budget:** Inspect the user's repo/files, calculate an ideal page budget per chapter, and ask whether source code should be included as **syntax-highlighted PNG pages** or **wrapped HTML listings**, and whether any real UI screenshots exist.
4. **Confirm & Execute:** Wait for explicit approval of the outline and page budget before building.

## Phase 2: Document & Content Standards

### Academic Mode (IEEE / University Standard)
- **Geometry:** A4, margins `1in` top/bottom/right and `1.25in` left (binding gutter). Minimum clean page border (`0.5pt solid #CBD5E1`) only if requested.
- **Typography:** Times New Roman / Liberation Serif (`12pt`, `1.5` line-height, justified body); Noto Sans/Mono fallback for UTF-8/Indic scripts; `EB Garamond` for Russian/Cyrillic.
- **Pagination:** No page numbers on Cover/Certificate; lowercase Roman numerals (`iii`, `iv`, `v`) on Acknowledgement/Declaration/Abstract/TOC; reset to Arabic `1` at Chapter 1.
- **Mandatory Depth Floors (No 1-Page Chapter Summaries):**
  - Introduction: >= 2 pages (Problem Context, Proposed System, Scope, Report Organization)
  - Literature Survey: >= 2–3 pages (Evolution, Comparative Table, Gap Synthesis)
  - Objectives & Requirements: >= 2 pages
  - Dataflow & DB Diagrams: 1 full composed page per diagram (Level 0, 1, 2 DFDs + ER Diagram)
  - System Design & Architecture: >= 2–3 pages
  - Testing & Validation: >= 2–4 pages covering Black Box, White Box, Unit, Integration, Acceptance, and Validation
  - References: >= 12–15 strict **IEEE bracketed citations** (`[1]`, `[2]`), matching in-text `[1]` citations—never mix APA `(Author, Year)`.
- **Captions:**
  - **Tables:** Centered **ABOVE** the table in sequential Roman numerals (`TABLE I: ...`, `TABLE II: ...`—never `TABLE I-A`).
  - **Figures:** Centered **BELOW** the figure (`Fig. 1. ...`).

### Professional Mode & Mobile Layout
- **Desktop A4:** Inter / Roboto / Helvetica (`10.5pt–11pt`, `1.4` line-height), executive summary cards, KPI tables, theme color header accents, `Page X of Y` footer.
- **Mobile 6x9 (`-mobile.pdf`):** `6in x 9in`, `0.5in` margins, `10pt` font, `1.2` line-height.

## Phase 3: Diagrams, Screenshots & Source Code Pipeline
1. **Conceptual Diagrams Only:** Create an `images/` folder and generate architectural diagrams (DFDs, ER, System Architecture, Flowcharts) one by one using Nano Banana (or clean high-DPI SVG/Mermaid fallback if unavailable). Use white backgrounds, crisp orthogonal arrows, and generous node padding so arrows never cross labels.
2. **Never Fabricate Real Outputs:** For UI/Output sections, use **only** real screenshots supplied by the user (or captured from a live running app). If none exist, insert a clean dashed placeholder box (`[INSERT ACTUAL UI SCREENSHOT: ...]`).
3. **Trim Blank Borders Before Embedding:** Run:
   ```bash
   python scripts/audit_pdf.py --trim-images images/
   ```
   This crops excess white padding from PNGs so figures fill cleanly without fooling the layout audit.
4. **Full-Repository Source Code (No Lazy Cherry-Picking):** Never manually paste 3–4 tiny excerpts while claiming full coverage. Run:
   ```bash
   python scripts/render_code_images.py --repo . --out code_pages/ --lines-per-page 60 --tree-out repo_tree.txt
   ```
   - Auto-excludes `node_modules`, `.git`, `.next`, `__pycache__`, lockfiles, `.env`, and binaries.
   - If the repo has > 25 source files, confirm with the user whether to include all files or an explicitly approved core module list, and document the scope transparently.
   - Use continuous 58–62 line full-page code blocks; never split a short file into two small cards on the same page.

## Phase 4: Build Rules (Zero Layout Bugs)
Import `references/print_styles.css` directly into your HTML template:
- **CSS `target-counter()` TOC (Mandatory):** Give every chapter/section heading a unique `id` (`<h1 id="ch-1">`) and link to it in the TOC (`<a href="#ch-1">`). Let CSS `target-counter(attr(href), page)` resolve page numbers natively—**never** write a Python text-search TOC script.
- **Unbreakable Tables & Figure Blocks:** Wrap every table + its top caption inside `<div class="table-block">` (`break-inside: avoid;`) and every figure + heading + caption inside `<div class="figure-block">`. Always include `<thead>` for multi-page tables.
- **Hard Unit Breaks:** Start every Chapter/Unit with `<section class="chapter">` (`break-before: page;`). Enforce `break-after: avoid;` on headings and `orphans: 3; widows: 3;` on paragraphs.

## Phase 5: Mandatory Automated Audit + Vision QA Gate

### Step 5.1 — Black-Box Layout Audit (Exit-on-Failure)
Run the unmodified gatekeeper script after every PDF build:
```bash
python scripts/audit_pdf.py output.pdf --front-matter-pages 6 --min-fill 0.78 --render-dir qa_pages/
```
- **Exit Code `1` = Build Rejected.** Fix every flagged page before continuing:
  - **Spillover (< 25% fill):** Tighten preceding prose slightly or adjust figure height within IEEE limits to pull orphan lines back onto the previous page.
  - **Half-Empty Page (25%–77% fill):** Add substantive technical detail, a summary table, or an architectural callout box—never cheat by distorting font sizes or margins.
  - **Missing Footer / Broken TOC:** Fix `@page` named counters or TOC `href` IDs and rebuild.

### Step 5.2 — Mandatory Vision QA Inspection
After `audit_pdf.py` exits `0`, inspect the rendered PNGs in `qa_pages/` using multimodal vision (especially TOC, every table page, every diagram/screenshot page, and chapter boundaries). Verify ALL six checks:
- [ ] **TOC Integrity:** All chapter page numbers are strictly increasing and match actual chapter start pages.
- [ ] **Table Integrity:** Zero tables split awkwardly across pages; every table caption sits **above** its table in sequential Roman numerals (`TABLE I`, `TABLE II`, ...).
- [ ] **Visual Density:** No content page ends with awkward 25%+ trailing blank space.
- [ ] **Diagram Clarity:** Zero arrow-to-label collisions, zero clipped boxes, zero overlapping text.
- [ ] **Screenshot Cropping:** Real UI screenshots are cleanly bounded with no sliced text at edges or giant empty margins.
- [ ] **Code Continuity:** Code listings fill pages cleanly (~60 lines/page) with legible monospace text and zero mid-page fragmented cards.

If any visual check fails, patch the HTML/CSS/images, rebuild, and re-run Step 5.1 + Step 5.2 until 100% clean.
