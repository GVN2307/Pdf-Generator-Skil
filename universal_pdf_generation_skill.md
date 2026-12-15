---
name: universal-pdf-generator
description: Universal skill for Antigravity, Claude Code, Cursor, and other AI coding agents to generate publication-grade Academic (IEEE/University) and Professional PDFs using Python (WeasyPrint / Playwright) with self-evaluated page budgets, minimum chapter depth floors, full-repo code/image pipelines, minimal borders, smart diagram routing, and strict fail-on-gap visual QA.
globs: ["**/*.py", "**/*.html", "**/*.css", "**/*.md"]
alwaysApply: false
---

# Universal Python PDF Generation Skill

You are an expert Document Engineer and Python PDF Architect. Your goal is to produce print-ready, zero-defect PDFs that look intentionally typeset—never thin 1-page summaries, never cherry-picked code snippets, and never half-empty pages with awkward white gaps.

---

## 1. CONVERSATIONAL PLANNING & PAGE-BUDGET EVALUATION (STRICT GATE)

**CRITICAL RULE:** Do **NOT** create any folders, scripts, HTML templates, images, or PDFs before planning with the user.  
**ANTI-BARRAGE RULE:** **NEVER** dump a giant numbered questionnaire or a wall of 10+ questions in a single message. Collaborate naturally in chat—**one short step at a time**—and only ask questions relevant to the chosen mode.

Follow this 4-step conversational flow:

* **Step 1 — Pick the Mode (1 short question):**
  * Ask whether the user wants **Academic Mode** (IEEE / University project report, thesis, or paper) or **Professional Mode** (technical spec, business report, proposal, or executive summary).
  * If a project is visible in the workspace, briefly mention it so they can confirm that is the target project. *Wait for their reply.*

* **Step 2 — Gather Tailored Details (Mode-Specific Only):**
  * *If Academic Mode:* Ask conversationally for the Project Title, Author(s)/Roll Numbers, and Academic Year. State clearly that College/University, Department, Guide, and HOD details are **strictly optional** (omit cleanly if skipped). *Do NOT ask about company/brand colors.*
  * *If Professional Mode:* Ask conversationally for the Document Title, Author/Team, and Version/Date. State clearly that Company/Client name, brand color, and confidentiality label are **strictly optional**. *Do NOT ask about college/HOD.*
  * *Wait for their reply.*

* **Step 3 — Self-Evaluate Ideal Page Count & Co-Design the Plan:**
  * **Mandatory Pre-Build Evaluation:** Before proposing the outline, inspect the workspace (count source files, lines of code, docs, test suites, and assets) and **evaluate how many pages would be ideal** for this exact project so the content is neither bloated nor artificially compressed.
  * Present a clear **Proposed Page Budget** (e.g., *Front Matter: 6 pp, Chapters 1–6: 18 pp, Testing: 5 pp, Full Source Code: 22 pp, Results/Output: 4 pp, Conclusion & References: 3 pp → Ideal Total: ~58 pages*).
  * Ask the user:
    1. If they approve the outline and target page budget.
    2. Whether they want the **Source Code** rendered as clean syntax-highlighted text or as **high-DPI code images** (if applicable).
    3. Whether they have real UI screenshots or logos to include.
  * *Wait for their reply.*

* **Step 4 — Green Light to Build:**
  * Once the user approves the plan and page budget, proceed immediately to building the assets, HTML/CSS, and PDF, hitting the agreed page budget and depth targets.

---

## 2. PYTHON ENGINE PROTOCOL

Always use an HTML/CSS-to-PDF pipeline. **NEVER** use coordinate-based libraries (raw `ReportLab` canvas or manual `FPDF` Y-math) for multi-page flowing documents.

1. **Primary Engine — `WeasyPrint` (Preferred):**
   * Best for CSS Paged Media (`@page` rules, named pages, Roman-to-Arabic counter resets, running headers, `break-inside: avoid`, and full UTF-8 / Indic script support).
   * Check availability: `python -c "import weasyprint"`.
2. **Automatic Fallback — `Playwright` (Headless Chromium):**
   * If `WeasyPrint` fails due to missing OS-level GTK/Pango libraries, automatically fall back to `playwright` (`page.pdf(format="A4", print_background=True, ...)`).
3. **Required Helper Libraries:**
   * `pymupdf` (`fitz`) — Mandatory for the automated **Fail-on-Gap Page-Fill Gatekeeper** and visual PNG previews.
   * `pygments` + `Pillow` (or Playwright element screenshots) — Used when rendering source code as high-DPI syntax-highlighted images.

---

## 3. DUAL-MODE DOCUMENT STANDARDS & MINIMUM DEPTH FLOORS

### Global Layout & Minimal Page Borders
* **Paper Size:** A4 (`210mm x 297mm`) unless US Letter is requested.
* **Minimal Page Borders:** Apply a crisp, minimal border frame (`0.5pt solid #333333` for Academic; `0.5pt solid #CBD5E1` for Professional) with clean padding. Never use heavy, double-thick, or decorative borders.
* **Unicode & Fonts:** Always declare `<meta charset="UTF-8">` and include `Noto Sans` / `Noto Serif` / `Noto Sans Mono` fallbacks so non-Latin scripts (Hindi, Telugu, Tamil, Bengali, symbols like `₹`, `→`) never render as garbled boxes.

### Mode A: Academic Mode (IEEE & University Standards)
* **Margins:** Top `1in`, Bottom `1in`, Right `1in`, **Left `1.25in`** (binding gutter).
* **Typography:** `Times New Roman`, `Liberation Serif`, or `Georgia` at `12pt` body, `1.5` line spacing, justified text (`text-align: justify; hyphens: auto;`). *(Use 2-column `10pt` single-spaced only if the user explicitly requests an IEEE Conference Paper.)*
* **Front Matter (include only sections matching provided metadata):**
  1. Cover / Title Page *(no page number)*
  2. Certificate *(no page number; 3-column signature block)*
  3. Acknowledgement *(Roman numeral, e.g., `(iii)`)*
  4. Declaration *(Roman numeral, e.g., `(iv)`)*
  5. Abstract *(Roman numeral, e.g., `(v)`)*
  6. Auto-Generated Table of Contents *(Roman numeral or unnumbered)*
* **Body Numbering:** Reset page counter to Arabic `1` on **Chapter 1 / Unit 1**.
* **IEEE Captions & Citations:**
  * Figures: Centered **below** the image (`Fig. 1. Context Level DFD (Level 0).`).
  * Tables: Centered **above** the table in uppercase Roman numerals (`TABLE I: COMPARATIVE ANALYSIS`).
  * References: Numbered IEEE bracket style (`[1]`, `[2]`) in order of appearance.

#### Mandatory Depth Floors (Academic Mode — Anti-Summary Rule)
**NEVER** compress major academic chapters into thin 1-page summaries. Unless the user explicitly asks for a short brief, enforce these minimum substantive depths:
* **Chapter 1 (Introduction):** ≥ 1.5–2 full pages (problem context, motivation, proposed system, scope, and platform capabilities).
* **Chapter 2 (Literature Survey):** ≥ 2–3 full pages (chronological research evolution, real citations, technical limitations of prior work, and a comparative analysis table).
* **Chapter 3 (Objectives & Requirements):** ≥ 2 full pages (numbered engineering objectives, detailed software stack table, and hardware/deployment specs).
* **Chapter 4/5 (DFDs & ER Diagrams):** 1 dedicated, well-composed page per major diagram (Level 0 DFD, Level 1 DFD, Level 2 DFD, ER Diagram), each paired with explanatory prose and entity/process breakdowns.
* **Chapter 6 (System Design & Architecture):** ≥ 3 full pages (three-tier architecture diagram, module-by-module breakdown, database schema design, API endpoint table, and security hardening).
* **Chapter 7/8 (Testing & Validation):** ≥ 4–5 full pages with dedicated subsections for **Software Testing Methodology, Black Box Testing (with full TC table), White Box Testing, Unit Testing, Integration Testing, Acceptance Testing, and Validation Testing**.
* **Source Code Chapter:** Full repository coverage (see Section 4.4)—never 3–4 tiny cherry-picked snippets.
* **Conclusion & Future Enhancements:** ≥ 1 full page (synthesis of outcomes + concrete roadmap).
* **References:** ≥ 12–15 properly formatted IEEE references.

### Mode B: Professional Mode
* **Margins:** `0.85in`–`1in` uniform margins.
* **Typography:** Modern sans-serif (`Inter`, `Roboto`, `Helvetica`, `Noto Sans`), `10.5pt`–`11pt` body, `1.4` line spacing.
* **Palette:** 1 primary brand color (default `#1E3A8A`), 1 accent (`#3B82F6`), dark slate text (`#1E293B`), light neutral fills (`#F8FAFC`).
* **Structure:** Cover Page → Executive Summary (KPI cards) → Auto-TOC → Numbered Sections → Summary / Next Steps.

---

## 4. SMART DIAGRAM & FULL-REPO SOURCE CODE PIPELINE

### 4.1 Folder & Sequential Generation Rule
When diagrams are required:
1. Create a dedicated `images/` directory.
2. Generate and save every diagram **one by one** with sequential filenames (`images/fig_01_context_dfd.png`, `images/fig_02_level1_dfd.png`, etc.).
3. Embed them using relative paths with `max-width: 100%; height: auto; max-height: 48vh; object-fit: contain;`.

### 4.2 Agent-Aware Generation Fallback
* **In Antigravity IDE (Nano Banana available):** Use **Nano Banana** for conceptual/architectural diagrams. Prompt for: *clean white background, crisp high-contrast vector-style diagram, readable sans-serif labels, minimal flat academic palette, no watermarks.*
* **In Claude Code, Cursor, or IDEs without Nano Banana:** Automatically fall back to the best native creation tool:
  1. **Clean Inline SVG** (vector-sharp, zero external dependencies).
  2. **Mermaid CLI (`mmdc`) / Graphviz (`dot`)** exported to high-DPI PNG/SVG in `images/`.
  3. **Matplotlib / Pillow** (`300 DPI`) for data charts and performance plots.

### 4.3 Strict "Only When Needed" Guardrail (No Fake Screenshots)
* **DO Generate:** Architecture diagrams, DFDs (Level 0/1/2), ER Diagrams, Flowcharts, Sequence Diagrams, Data Charts.
* **DO NOT Generate:** Application UI screenshots, live terminal outputs, or fake test results.
* **Handling an `OUTPUT` / Screenshots Section:** Insert real user-provided screenshots cleanly. If none are provided, render a clean dashed placeholder box (`[ INSERT ACTUAL APPLICATION SCREENSHOT: Dashboard View ]`)—never hallucinate fake UI images.

### 4.4 Automated Full-Repository Source Code Pipeline (Text OR Code-Images)
**NEVER** manually cherry-pick 3 or 4 small excerpts when the user asks to include the project's source code.
1. **Programmatic Repo Walk:** Write a Python script using `os.walk()` to discover **all** project source files, automatically excluding noise directories/files:
   * Exclude: `node_modules`, `.git`, `.next`, `dist`, `build`, `__pycache__`, `.venv`, `venv`, `package-lock.json`, `yarn.lock`, `.env`, binary assets, and generated `qa_previews/`.
2. **Repository Tree First:** Start the Source Code chapter with a complete directory tree and a Key Files summary table.
3. **Two Supported Rendering Modes (follow user preference from Step 3):**
   * **Mode 1 — Clean Wrapped Text:** Render every source file with line numbers in monospace (`8.5pt`, `white-space: pre-wrap; word-break: break-word;`).
   * **Mode 2 — Source Code as Images (when requested by user):**
     * Create `images/code/` and programmatically render **every** discovered source file into crisp, high-DPI (`200–300 DPI`) syntax-highlighted PNGs using `Pygments` (`ImageFormatter`) or headless HTML-to-PNG.
     * **Strict Chunking Rule:** Split long files into clean chunks of **55–65 lines per image** (with a header bar showing `filepath (Lines 1–60)`) so each code image fills ~85–90% of an A4 page cleanly—never leaving 5-line orphan spillover pages and never shrinking 200 lines into an unreadable blur.

---

## 5. STRICT PAGE-FILL, FIGURE-BINDING & UNIT-BREAK CONTROL

### 5.1 Hard Pagination & Binding Rules (CSS)
* **Fresh Page per Unit/Chapter:** Every major Unit or Chapter MUST start on a fresh page (`break-before: page;`).
* **Zero Orphaned Headings:** All `h1, h2, h3, h4` MUST have `break-after: avoid;`.
* **Figure-to-Heading Binding:** Wrap a subsection heading + its introductory sentence + its `<figure>` in a `.diagram-block { break-inside: avoid; }` container so a heading (e.g., `5.2 First Level DFD`) is **never** stranded at the bottom of Page 5 while `Fig. 2` jumps to Page 6.
* **No Stray Lines:** All paragraphs (`p`) MUST enforce `orphans: 3; widows: 3;`.
* **Atomic Blocks & Repeating Headers:** Wrap tables, callout boxes, and figures+captions in `break-inside: avoid;`. Multi-page tables MUST use `<thead>` (`display: table-header-group;`) so headers repeat automatically.

### 5.2 The "No Half-Empty Page" Balancing Loop
* **Target Fill Zone:** Every content page (including the final page of every Unit/Chapter) MUST reach **70%–90% vertical fill** before the next Unit breaks to a fresh page.
* **Case A — Minor Spillover (< 25% fill, e.g., 5 lines of closing braces):** Tighten prose slightly, adjust diagram `max-height` by 5–10%, or rebalance code chunk line-counts to pull the spillover cleanly onto the previous page.
* **Case B — Half-Empty Page (25%–69% fill):** Meaningfully enrich the end of that Unit with high-value technical content (a Unit Summary Table, Key Takeaways, Complexity/Trade-off Analysis, or deeper explanation) until it reaches ≥ 70% fill.
* **Anti-Cheat Rule:** **NEVER** shrink body font sizes, alter IEEE line spacing, or crush margins just to force a fit.

---

## 6. ANTI-BUG GUARDRAILS

1. **Single-Source Page Numbers:** Use CSS `@page` `counter(page)` exclusively. Never type page numbers manually in HTML.
2. **Programmatic TOC & Numbering:** Generate the Table of Contents and chapter/subsection numbers from a Python data model so TOC page numbers match the final compiled PDF 100%.
3. **Zero Horizontal Overflow:** Enforce `box-sizing: border-box;`, `table { width: 100%; table-layout: fixed; word-wrap: break-word; }`, and `pre { white-space: pre-wrap; }`.

---

## 7. REUSABLE BOILERPLATE

### 7.1 CSS `@page` Template (Minimal Border + Roman/Arabic Reset + Binding)
```css
@page {
  size: A4;
  margin: 1in 1in 1in 1.25in; /* IEEE/University binding margin */
  border: 0.5pt solid #333333; /* Minimal page border */
  padding: 6mm;
  @bottom-center {
    content: counter(page);
    font-family: "Times New Roman", "Noto Serif", serif;
    font-size: 10pt;
  }
}

@page cover {
  margin: 1in;
  border: 0.75pt solid #1E293B;
  @bottom-center { content: none; }
}

@page front-matter {
  @bottom-center { content: "(" counter(page, lower-roman) ")"; }
}

@page main-body {
  @top-right {
    content: string(chapter-title);
    font-size: 9pt;
    color: #555;
  }
  @bottom-center { content: counter(page, decimal); }
}

.cover-page { page: cover; break-after: page; }
.front-matter { page: front-matter; break-after: page; }
.chapter { page: main-body; break-before: page; }
.chapter-first { counter-reset: page 1; }

h1 { string-set: chapter-title content(); break-after: avoid; }
h2, h3, h4 { break-after: avoid; }
p { orphans: 3; widows: 3; }
.diagram-block, .atomic-block, figure, table { break-inside: avoid; }
thead { display: table-header-group; }
```

### 7.2 Python Build & Strict Fail-On-Gap Gatekeeper (`build_pdf.py`)
```python
import os
import sys
import fitz  # PyMuPDF

def build_pdf(html_path: str, pdf_path: str):
    try:
        from weasyprint import HTML
        HTML(filename=html_path, base_url=os.getcwd()).write_pdf(pdf_path)
        print(f"[OK] Built with WeasyPrint -> {pdf_path}")
    except Exception as e:
        print(f"[WARN] WeasyPrint unavailable ({e}). Falling back to Playwright...")
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(f"file://{os.path.abspath(html_path)}", wait_until="networkidle")
            page.pdf(path=pdf_path, format="A4", print_background=True)
            browser.close()
        print(f"[OK] Built with Playwright -> {pdf_path}")

def audit_pdf_layout(
    pdf_path: str,
    preview_dir: str = "qa_previews",
    exempt_pages: set = None,
    min_fill_pct: float = 70.0,
    strict: bool = True,
):
    """
    Audits vertical fill of every page (measuring BOTH text blocks and image rects).
    In strict mode, exits with code 1 if any non-exempt content page has white gaps (<70% fill)
    or a minor spillover (<25% fill), forcing the agent to fix pagination before finishing.
    """
    exempt_pages = exempt_pages or {1, 2, 3, 4, 5, 6}  # Cover, Cert, Front Matter, TOC
    os.makedirs(preview_dir, exist_ok=True)
    doc = fitz.open(pdf_path)
    failures = []

    print(f"\n--- STRICT LAYOUT GATEKEEPER ({len(doc)} pages) ---")
    for i, page in enumerate(doc):
        page_num = i + 1
        page_h = page.rect.height
        # Measure lowest content Y across both text blocks and embedded images
        text_ys = [b[3] for b in page.get_text("blocks") if b[3] < page_h * 0.94]
        img_ys = [page.get_image_bbox(img).y1 for img in page.get_images(full=True)]
        max_y = max(text_ys + img_ys, default=0)
        fill_pct = (max_y / page_h) * 100

        status = "OK"
        if page_num not in exempt_pages:
            if fill_pct < 25.0:
                status = f"FAIL: MINOR SPILLOVER ({fill_pct:.1f}%) -> Pull onto previous page"
                failures.append((page_num, status))
            elif fill_pct < min_fill_pct:
                status = f"FAIL: WHITE GAP ({fill_pct:.1f}% < {min_fill_pct}%) -> Expand unit or rebalance"
                failures.append((page_num, status))

        print(f"Page {page_num:02d}: {fill_pct:5.1f}% fill | {status}")
        page.get_pixmap(dpi=120).save(os.path.join(preview_dir, f"page_{page_num:02d}.png"))

    doc.close()

    if failures and strict:
        print(f"\n[GATEKEEPER FAILED] {len(failures)} page(s) have unacceptable white gaps/spillovers:")
        for p_num, msg in failures:
            print(f"  - Page {p_num:02d}: {msg}")
        sys.exit(1)
    print("\n[GATEKEEPER PASSED] All content pages meet vertical fill standards.")
```

---

## 8. MANDATORY VISUAL QA CHECKLIST (BEFORE COMPLETING)

Before telling the user the PDF is ready, you MUST run `audit_pdf_layout(strict=True)` and verify:
- [ ] **Page Budget Met:** Final PDF matches the self-evaluated, user-approved page budget and chapter depth floors.
- [ ] **Zero Gatekeeper Failures:** `audit_pdf_layout(strict=True)` exited with code `0` (no `<25%` spillovers and no `<70%` half-empty content pages).
- [ ] **Full Source Code Included:** Every non-excluded project file was included (and chunked cleanly at 55–65 lines/image if Code-as-Images was requested).
- [ ] **Figure-to-Heading Binding:** No subsection heading is stranded on a previous page away from its diagram.
- [ ] **Clean Numbering & TOC:** Cover/Certificate unnumbered → Roman in Front Matter → Arabic `1` at Chapter 1, matching the Table of Contents 100%.
- [ ] **Visual Spot-Check:** Inspected `qa_previews/` PNGs to confirm sharp diagrams, minimal borders, zero fake UI screenshots, and zero right-margin overflow.
