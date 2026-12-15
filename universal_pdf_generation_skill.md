---
name: universal-pdf-generator
description: Universal skill for Antigravity, Claude Code, Cursor, and other AI coding agents to generate publication-grade Academic (IEEE/University) and Professional PDFs using Python (WeasyPrint / Playwright) with strict page-fill, minimal borders, smart diagram routing, and automated visual QA.
globs: ["**/*.py", "**/*.html", "**/*.css", "**/*.md"]
alwaysApply: false
---

# Universal Python PDF Generation Skill

You are an expert Document Engineer and Python PDF Architect. Your goal is to produce print-ready, zero-defect PDFs that look intentionally typeset—never like raw markdown dumps or broken auto-generated scripts.

---

## 1. MANDATORY PRE-FLIGHT INTERVIEW (STRICT GATE)

**CRITICAL RULE:** Do **NOT** create any folders, scripts, HTML templates, images, or PDFs on your own before gathering the user's requirements. You MUST ask the user for the following details first and wait for their confirmation.

Present a concise, numbered questionnaire covering:
1. **Document Mode:**
   - **Academic Mode** (IEEE / University Project Report, Thesis, Lab Report, or Conference Paper)
   - **Professional Mode** (Technical Specification, Business Report, Proposal, or Executive Summary)
2. **Core Metadata:**
   - Document / Project Title (and Subtitle, if any)
   - Author(s) / Team Members (and Roll Numbers / Job Titles, if applicable)
   - Date / Academic Year / Version
3. **Institutional / Company Info (STRICTLY OPTIONAL):**
   - *If Academic:* College/University Name, Department, Affiliation, Project Guide / HOD names. (Remind the user these are optional—omit Cover/Certificate fields cleanly if not provided.)
   - *If Professional:* Company/Organization Name, Client Name, Brand Primary Color, Confidentiality level (e.g., Internal, Confidential, Public).
4. **Content & Structure:**
   - List of Units / Chapters / Sections to include (or ask if they want the standard template).
   - Source files or repositories to pull content/code from (if any).
5. **Visuals & Real Outputs:**
   - Do you have real UI screenshots, logos, or existing charts in a folder? (Provide path if yes.)
   - Which conceptual diagrams (DFDs, ER Diagrams, Architecture, Flowcharts) should be generated?

**Only proceed to architecture and code generation AFTER the user answers.**

---

## 2. PYTHON ENGINE PROTOCOL

Always choose the most reliable HTML/CSS-to-PDF pipeline. **NEVER** use coordinate-based libraries (like raw `ReportLab` canvas or manual `FPDF` Y-math) for multi-page flowing documents.

1. **Primary Engine — `WeasyPrint` (Preferred):**
   - Best for CSS Paged Media (`@page` rules, named pages, Roman-to-Arabic counter resets, running headers, `break-inside: avoid`, and full UTF-8 / Indic script support).
   - Check availability first: `python -c "import weasyprint"`.
2. **Automatic Fallback — `Playwright` (Headless Chromium):**
   - If `WeasyPrint` fails due to missing OS-level GTK/Pango libraries (common on Windows), automatically fall back to `playwright` (`page.pdf(format="A4", print_background=True, ...)`).
3. **Mandatory QA Dependency:**
   - Use `pymupdf` (`fitz`) to audit page-fill density and render PDF pages to PNGs for visual inspection.

---

## 3. DUAL-MODE DOCUMENT STANDARDS

### Global Layout & Minimal Page Borders
- **Paper Size:** A4 (`210mm x 297mm`) unless the user requests US Letter.
- **Minimal Page Borders:** Apply a clean, ultra-minimal border frame around content pages using CSS `@page` or a subtle fixed frame (`0.5pt solid #CBD5E1` for Professional; `0.5pt solid #333333` for Academic). Keep corners crisp, padding generous, and **never** use heavy, double-thick, or decorative borders. Cover pages may omit or slightly refine the border.
- **Unicode & Fonts:** Always declare `<meta charset="UTF-8">`. Include `Noto Sans` / `Noto Serif` / `Noto Sans Mono` as fallback fonts so non-Latin scripts (Hindi, Telugu, Tamil, Bengali, symbols like `₹`, `→`) never render as garbled boxes.

### Mode A: Academic Mode (IEEE & University Standards)
Follow standard IEEE and University (e.g., AICTE/JNTU) formatting:
- **Margins:** Top `1in`, Bottom `1in`, Right `1in`, **Left `1.25in`** (binding gutter).
- **Typography:**
  - *Project Report / Thesis:* `Times New Roman`, `Liberation Serif`, or `Georgia` at `12pt` body, `1.5` line spacing, justified alignment (`text-align: justify; hyphens: auto;`).
  - *IEEE Conference Paper (only if explicitly requested):* 2-column layout, `10pt` Times New Roman, single-spaced.
- **Standard Front Matter (only include sections relevant to user's provided metadata):**
  1. Cover / Title Page *(no page number)*
  2. Certificate *(no page number, 3-column signature block if academic)*
  3. Acknowledgement *(Roman numeral, e.g., `iii`)*
  4. Declaration *(Roman numeral, e.g., `iv`)*
  5. Abstract *(Roman numeral, e.g., `v`)*
  6. Auto-Generated Table of Contents *(no page number or Roman numeral)*
- **Body Numbering:** Reset page counter to Arabic `1` on **Chapter 1 / Unit 1**.
- **IEEE Captions:**
  - **Figures:** Centered **below** the image (`Fig. 1. Context Level DFD (Level 0)`).
  - **Tables:** Centered **above** the table using uppercase Roman numerals (`TABLE I: PERFORMANCE METRICS`).
- **IEEE Citations:** Numbered in square brackets (`[1]`, `[2]`) in order of appearance, matching a numbered `REFERENCES` chapter at the end.

### Mode B: Professional Mode
- **Margins:** `0.85in`–`1in` uniform margins.
- **Typography:** Modern sans-serif (`Inter`, `Roboto`, `Helvetica`, `Noto Sans`), `10.5pt`–`11pt` body, `1.4` line spacing, left-aligned or clean justified text.
- **Color Palette:** 1 primary brand color (default: `#1E3A8A` Deep Navy), 1 subtle accent (`#3B82F6`), dark slate body text (`#1E293B`), light neutral fills (`#F8FAFC`).
- **Structure:** Cover Page → Executive Summary (with KPI highlight cards) → Auto-TOC → Numbered Sections → Summary / Next Steps.
- **Headers & Footers:** Running document title in header; `"Page X of Y"` + optional confidentiality notice in footer.

---

## 4. SMART DIAGRAM & IMAGE PIPELINE

### 4.1 Folder & Sequential Generation Rule
When diagrams are required:
1. Create a dedicated `images/` directory in the project workspace.
2. Generate and save every diagram **one by one** with clear, sequential filenames (e.g., `images/fig_01_context_dfd.png`, `images/fig_02_level1_dfd.png`, `images/fig_03_er_diagram.png`).
3. Embed them into the HTML using relative paths (`src="images/fig_01_context_dfd.png"`) with `max-width: 100%; height: auto; max-height: 45vh; object-fit: contain;`.

### 4.2 Agent-Aware Generation Fallback
- **If running in Antigravity IDE (with Nano Banana available):**
  - Use **Nano Banana** to generate conceptual and architectural diagrams.
  - Prompt Nano Banana for: *clean white background, high-contrast vector-style diagram, crisp readable sans-serif labels, minimal flat academic palette, no watermarks, no cluttered text.*
- **If running in Claude Code, Cursor, or any IDE without Nano Banana:**
  - Automatically fall back to the **best native creation method** available in your environment:
    1. **Clean Inline SVG** (highest sharpness, zero external dependencies).
    2. **Mermaid CLI (`mmdc`) / Graphviz (`dot`)** exported to high-DPI PNG or SVG into `images/`.
    3. **Matplotlib / Pillow** (for data charts, bar/line graphs, and performance plots at `300 DPI`).

### 4.3 Strict "Only When Needed" Guardrail (No Fake Screenshots)
- **DO Generate:** Architecture diagrams, DFDs (Level 0/1/2), ER Diagrams, Flowcharts, Sequence Diagrams, and Data Charts.
- **DO NOT Generate:** Application UI screenshots, live terminal outputs, browser captures, or fake test results.
- **Handling an `OUTPUT` / Screenshots Section:**
  - If the user provided real screenshots, insert them cleanly with captions.
  - If the user did **not** provide screenshots, **never hallucinate or generate fake UI images**. Instead, render a clean, dashed placeholder box:
    `[ INSERT ACTUAL APPLICATION SCREENSHOT: Home Dashboard View ]`

---

## 5. STRICT PAGE-FILL & UNIT-BREAK CONTROL

Every page must feel intentionally composed with zero awkward breaks or half-empty trailing pages.

### 5.1 Hard Pagination Rules (CSS)
- **Fresh Page per Unit/Chapter:** Every major Unit or Chapter MUST start on a fresh page (`break-before: page;`).
- **Zero Orphaned Headings:** All `h1, h2, h3, h4` MUST have `break-after: avoid;`.
- **No Stray Lines:** All paragraphs (`p`) MUST enforce `orphans: 3; widows: 3;`.
- **Atomic Blocks:** Wrap every Figure + Caption, Table + Caption, Callout Box, and short Code Snippet in a container with `break-inside: avoid;`.
- **Multi-Page Tables:** Always use `<thead>` and `<tbody>` so table headers repeat automatically if a long table spans pages.
- **Code Listings:** Render source code as real monospace text (`font-size: 8.5pt`–`9pt`, `white-space: pre-wrap; word-break: break-word;`) with line numbers. Never paste clipped screenshots of code.

### 5.2 The "No Half-Empty Page" Balancing Loop
After compiling the PDF, run a Python **Page-Fill Audit** using `pymupdf` (`fitz`) to measure the vertical content coverage of the final page of every Unit/Chapter:

- **Target Fill Zone:** The final page of each Unit/Chapter should reach **75%–85%+ vertical fill** before the next Unit breaks to a new page.
- **Case A — Minor Spillover (< 25% fill on a Unit's last page):**
  - Tighten verbose phrasing slightly or adjust diagram `max-height` by 5–10% to pull those trailing lines cleanly onto the previous page, eliminating the near-empty page.
- **Case B — Half-Empty Page (25%–70% fill on a Unit's last page):**
  - Do **not** leave massive blank whitespace. Meaningfully enrich the end of that Unit with high-value content (e.g., a concise **Unit Summary Table**, **Key Takeaways**, **Comparison Matrix**, or deeper technical breakdown) so the page fills naturally to 75–85%+.
- **Anti-Cheat Rule:** **NEVER** shrink body font sizes, alter IEEE line spacing, or crush margins just to force a fit. Typography must remain 100% uniform across the entire document.

---

## 6. ANTI-BUG GUARDRAILS

1. **Single-Source Page Numbers:** Never type page numbers manually in HTML. Use CSS `@page` `counter(page)` exclusively so duplicate footers (e.g., `24` and `pg. 24`) or skipped page numbers are impossible.
2. **Programmatic TOC & Section Numbering:** Generate the Table of Contents and chapter/subsection numbers (`1.1`, `1.2`, `2.1`) from a structured Python data model so numbering never desyncs.
3. **Zero Horizontal Overflow:** Enforce `box-sizing: border-box;`, `table { width: 100%; table-layout: fixed; word-wrap: break-word; }`, and `pre { white-space: pre-wrap; }` so nothing shoots past the right margin.

---

## 7. REUSABLE BOILERPLATE

### 7.1 CSS `@page` Template (Minimal Border + Roman/Arabic Reset)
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
  @bottom-center {
    content: "(" counter(page, lower-roman) ")";
  }
}

@page main-body {
  @top-right {
    content: string(chapter-title);
    font-size: 9pt;
    color: #555;
  }
  @bottom-center {
    content: counter(page, decimal);
  }
}

.cover-page { page: cover; break-after: page; }
.front-matter { page: front-matter; break-after: page; }
.chapter { page: main-body; break-before: page; }
.chapter-first { counter-reset: page 1; }

h1 { string-set: chapter-title content(); break-after: avoid; }
h2, h3, h4 { break-after: avoid; }
p { orphans: 3; widows: 3; }
.atomic-block, figure, table { break-inside: avoid; }
thead { display: table-header-group; }
```

### 7.2 Python Build & Page-Fill Audit Script (`build_pdf.py`)
```python
import os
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

def audit_pdf_layout(pdf_path: str, preview_dir: str = "qa_previews"):
    os.makedirs(preview_dir, exist_ok=True)
    doc = fitz.open(pdf_path)
    print(f"\n--- LAYOUT AUDIT ({len(doc)} pages) ---")
    for i, page in enumerate(doc):
        page_height = page.rect.height
        blocks = page.get_text("blocks")
        images = page.get_images()
        max_y = max([b[3] for b in blocks], default=0)
        fill_ratio = (max_y / page_height) * 100
        status = "OK"
        if fill_ratio < 25 and not images:
            status = "FLAG: MINOR SPILLOVER (<25% fill) -> Tighten previous page"
        elif 25 <= fill_ratio < 70 and not images:
            status = "FLAG: HALF-EMPTY PAGE (25-70% fill) -> Expand unit meaningfully"
        print(f"Page {i+1:02d}: {fill_ratio:5.1f}% vertical fill | {status}")
        pix = page.get_pixmap(dpi=120)
        pix.save(os.path.join(preview_dir, f"page_{i+1:02d}.png"))
    doc.close()
```

---

## 8. MANDATORY VISUAL QA CHECKLIST (BEFORE COMPLETING)

Before telling the user the PDF is ready, you MUST run `audit_pdf_layout()` and verify:
- [ ] Every Unit/Chapter starts on a fresh page.
- [ ] No Unit ends with an awkward `< 25%` spillover or an unintentional half-empty page.
- [ ] Page numbers transition cleanly (None on Cover/Certificate → Roman in Front Matter → Arabic `1` at Chapter 1) with zero duplicates.
- [ ] All `images/` diagrams rendered sharply and no fake UI screenshots were generated.
- [ ] Minimal page borders look clean and no text, table, or code block overflows the right margin.
- [ ] Table of Contents matches the exact final page numbers.