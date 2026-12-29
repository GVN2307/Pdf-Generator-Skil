# 📄 Universal PDF Generator Skill (`pdf-generator`)

A hardened, drop-in skill package for **Google Antigravity**, **Claude Code**, **Cursor**, **Windsurf**, and other AI coding agents to generate publication-grade **Academic (IEEE/University)** and **Professional** PDF reports.

Instead of thin summaries, cherry-picked code snippets, broken page numbers, or half-empty pages, this skill enforces a **conversational pre-flight plan, page budgets, CSS Paged Media typography, automated full-repo code rendering, a strict `PyMuPDF` layout gatekeeper (`exit 1` on failures), and a 6-point Vision QA pass**.

---

## ✨ Key Features

- **🤝 Conversational Planning (Anti-Barrage Workflow):** Guides you in short turns—selects Academic or Professional mode (Desktop A4 or Mobile 6×9), gathers only relevant metadata (keeping College/Company details optional), audits your repo to propose a chapter page budget, and waits for approval before building.
- **🎓 Dual-Mode Formatting:**
  - **Academic Mode (IEEE / University Standard):** A4 with `1.25in` left binding gutter, `12pt` Times New Roman / Liberation Serif (`1.5` line spacing), unnumbered Cover & Certificate, lowercase Roman-numeral front matter (`iii`, `iv`, `v`), Arabic counter reset at Chapter 1, centered top Roman table captions (`TABLE I`, `TABLE II`), bottom figure captions (`Fig. 1.`), and IEEE bracketed `[1]` citations.
  - **Professional Mode & Mobile 6×9:** Modern sans-serif typography (`Inter` / `Roboto` / `Helvetica`), themed header accents (`white-paper`, `marketing`, `research`, `technical`), KPI tables, plus a `6in × 9in` mobile layout option.
- **📏 Depth Floors:** Prevents 1-page chapter summaries across Introduction, Literature Survey, Objectives & Requirements, DFDs/ER Diagrams, System Design, Testing & Validation, and References (`12–15` IEEE citations).
- **🎯 Native CSS Paged Media (`references/print_styles.css`):**
  - Automatic TOC page numbers via CSS `target-counter(attr(href), page)`
  - Named `@page` rules (`cover`, `frontmatter`, `mainbody`, `mobile`) and running headers via `string-set`
  - Unbreakable `.table-block` / `.figure-block` wrappers with repeating `<thead>` headers
- **🎨 Smart Diagrams & Zero Hallucinated Screenshots:** Generates conceptual diagrams (DFDs, ER, Architecture) with clean orthogonal arrows, trims excess white borders via `--trim-images`, and never fabricates UI screenshots (uses real screenshots or dashed placeholders).
- **💻 Full-Repository Source Code (`scripts/render_code_images.py`):** Walks the entire codebase (auto-excluding `node_modules`, `.git`, `.next`, `__pycache__`, lockfiles, `.env`, and binaries), writes `repo_tree.txt`, and renders continuous `58–62` line syntax-highlighted PNG pages with line numbers and a manifest (`code_manifest.json`).
- **🛡️ Strict Black-Box Layout Audit + Vision QA (`scripts/audit_pdf.py`):** Exits with code `1` if any body page falls below `78%` vertical fill, spills over under `25%`, or misses its expected Arabic footer page number—and exports 150 DPI page PNGs (`qa_pages/`) for mandatory multimodal visual inspection.

---

## 📂 Repository Structure

```text
.
├── SKILL.md                           # Core skill instructions, workflow phases & Vision QA checklist
├── references/
│   └── print_styles.css               # @page Roman/Arabic resets, target-counter() TOC, .table-block, 6x9 mobile
├── scripts/
│   ├── verify_env.py                  # Preflight check for WeasyPrint/Pango, Playwright, PyMuPDF, Pillow, Pygments, Pandoc
│   ├── fix_markdown.py                # Fixes collapsed Markdown lists before Pandoc/HTML builds
│   ├── render_code_images.py          # Full-repo os.walk(), repo tree generator & ~60-line code-page PNG renderer
│   └── audit_pdf.py                   # PNG whitespace trimmer, >=78% fill & footer gatekeeper (exit 1), QA PNG exporter
├── universal_pdf_generation_skill.md  # Legacy single-file version (kept for reference)
└── README.md                          # Setup and usage documentation
```

---

## 🚀 Installation & Setup

### 1. Add the Skill to Your Agent

Clone this repository directly into your agent's skills directory (or copy `SKILL.md`, `references/`, and `scripts/`):

| AI Agent / IDE | Recommended Location |
| :--- | :--- |
| **Google Antigravity (Global)** | `~/.gemini/config/skills/pdf-generator/` |
| **Google Antigravity (Workspace)** | `<project-root>/.agents/skills/pdf-generator/` |
| **Claude Code** | `~/.claude/skills/pdf-generator/` |
| **Cursor / Windsurf** | Reference `SKILL.md` in project rules or `.cursor/rules/` / `.windsurf/rules/` |

```bash
# Example: Install globally for Google Antigravity
git clone https://github.com/GVN2307/Pdf-Generator-Skil.git ~/.gemini/config/skills/pdf-generator
```

*(Optional)* In Antigravity, if you also have an older `pdf` skill installed, add a short routing block to `~/.gemini/config/GEMINI.md` so `pdf-generator` always takes priority for PDF creation tasks:

```markdown
---
description: Highest-priority routing invariant enforcing the pdf-generator skill for all PDF creation tasks.
---

# Highest-Priority Skill Routing

- **Mandatory PDF Skill:** Whenever a request involves creating, formatting, auditing, or converting any PDF document, ALWAYS activate and follow the `pdf-generator` skill (`~/.gemini/config/skills/pdf-generator/SKILL.md`).
- **Override Legacy Skill:** Do NOT use the older `pdf` skill for PDF generation when `pdf-generator` applies.
- **Non-Negotiable Execution:** Never bypass `scripts/verify_env.py`, `scripts/render_code_images.py`, or `scripts/audit_pdf.py`, and always complete the Vision QA inspection on `qa_pages/` before delivering the PDF.
```

### 2. Install Toolchain Dependencies

**Track A (Structured Academic / Professional Reports — Recommended):**

WeasyPrint natively executes CSS `target-counter()`, `string-set`, and named `@page` counters used by `references/print_styles.css`. *(Raw Chromium/Playwright does not natively run `target-counter()` or `string-set` without a polyfill such as Paged.js.)*

- **Linux (Debian / Ubuntu / Kali):**
  ```bash
  sudo apt update && sudo apt install -y libpango-1.0-0 libharfbuzz0b libpangoft2-1.0-0 libffi-dev libjpeg-dev libopenjp2-7-dev fonts-noto fonts-liberation
  pip install weasyprint pymupdf pillow pygments
  ```

- **Linux (Arch):**
  ```bash
  sudo pacman -S pango python-pip noto-fonts ttf-liberation
  pip install weasyprint pymupdf pillow pygments
  ```

- **Windows (Native MSYS2 + Pango):**
  1. Install [MSYS2](https://www.msys2.org/) (or via `winget install --id MSYS2.MSYS2 -e`).
  2. Install Pango from the MSYS2 UCRT64 shell:
     ```bash
     pacman -Sy --noconfirm mingw-w64-ucrt-x86_64-pango
     ```
  3. Point Python to the MSYS2 DLLs and install the Python stack:
     ```powershell
     setx WEASYPRINT_DLL_DIRECTORIES "C:\msys64\ucrt64\bin"
     pip install weasyprint pymupdf pillow pygments
     ```
  4. Restart your terminal / IDE so new shells pick up `WEASYPRINT_DLL_DIRECTORIES`.

**Track B (Optional — Fast Standalone Markdown → PDF / Mobile 6×9):**

Install `pandoc` and `xelatex` (TeX Live / MiKTeX). Always preprocess Markdown first with `scripts/fix_markdown.py`.

### 3. Verify Your Environment

```bash
python scripts/verify_env.py
```

Confirm both of these show `READY`:
- `Track A (HTML/CSS -> PDF): READY` (with `[OK] WeasyPrint native Pango/Cairo runtime verified.`)
- `QA & Code-Image Pipeline : READY`

---

## 🛠️ Direct Script Commands

```bash
# 1. Trim excess white borders from diagram/screenshot PNGs
python scripts/audit_pdf.py --trim-images images/

# 2. Render full-repo source code into ~60-line syntax-highlighted PNG pages
python scripts/render_code_images.py --repo . --out code_pages/ --lines-per-page 60 --tree-out repo_tree.txt

# 3. Clean collapsed Markdown lists (Track B / Pandoc)
python scripts/fix_markdown.py input.md clean.md

# 4. Run strict layout & footer audit + render 150 DPI QA pages
python scripts/audit_pdf.py output.pdf --front-matter-pages 6 --min-fill 0.78 --render-dir qa_pages/
```

---

## 💬 Usage Example

In Antigravity, invoke `/pdf-generator` or just ask naturally:

> *"Draft an Academic IEEE PDF report documenting this repository."*

The agent will run `verify_env.py`, confirm your mode/metadata/page budget, generate diagrams and code-page PNGs, compile with `references/print_styles.css`, pass `audit_pdf.py`, and visually inspect `qa_pages/` before delivering the final PDF.

---

## 📄 License

MIT License — feel free to use, modify, and share across your projects and teams.
