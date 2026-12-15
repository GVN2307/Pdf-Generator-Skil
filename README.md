# 📄 Universal PDF Generation Skill for AI Coding Agents

A drop-in skill/rule file (`pdf_generation_skill.md`) for **Antigravity IDE, Claude Code, Cursor, Windsurf, and other AI coding agents** that transforms how they generate PDFs in Python.

Instead of producing thin 1-page summaries, cherry-picked code snippets, broken page numbers, or half-empty pages with awkward white gaps, this skill enforces a **conversational pre-flight plan, self-evaluated page budgets, IEEE/University & Professional typography standards, full-repository code/image rendering, and a strict fail-on-gap `PyMuPDF` gatekeeper**.

---

## ✨ Key Features

- **🤝 Conversational Planning (Anti-Barrage Workflow):** The agent never dumps a wall of 10+ questions or starts building blindly. It guides you step-by-step: picks the mode, gathers only relevant metadata (keeping College/Company details optional), inspects your repo to calculate an **ideal page budget**, and waits for your green light.
- **🎓 Dual-Mode Formatting:**
  - **Academic Mode (IEEE & University Standard):** A4 layout with `1.25in` binding gutter, `12pt` Times New Roman (`1.5` line spacing), unnumbered Cover & Certificate, Roman-numeral front matter (`iii`, `iv`, `v`), Arabic counter reset at Chapter 1, IEEE figure/table captions, and numbered `[1]` citations.
  - **Professional Mode:** Modern sans-serif typography, clean KPI cards, branded accent palette, and executive summary structure.
- **📏 Minimum Chapter Depth Floors:** Prevents lazy AI summaries by enforcing multi-page substantive depth across Introduction, Literature Survey, Requirements, System Design, Testing (all 7 methodologies), Conclusion, and References.
- **🎨 Smart Diagram & Asset Pipeline:**
  - Automatically routes conceptual diagrams (DFDs, ER Diagrams, Architecture) to **Nano Banana** in Antigravity IDE, or falls back cleanly to **Inline SVG / Mermaid / Graphviz / Matplotlib** in Cursor or Claude Code.
  - **Zero Hallucinated Screenshots:** Never generates fake UI screenshots—embeds your real screenshots or places clean placeholders.
- **💻 Full-Repository Source Code (Text *or* High-DPI Code Images):** Walks the entire codebase (auto-excluding `node_modules`, `.git`, `.next`, `__pycache__`, lockfiles, and `.env`), builds a repo tree, and renders every source file—either as wrapped monospace text or chunked into crisp **55–65 line syntax-highlighted PNGs** so every page is balanced.
- **🛡️ Strict Fail-On-Gap Visual QA Gatekeeper:** Uses `WeasyPrint` (with `Playwright` fallback) and runs an automated `PyMuPDF` layout audit that **fails the build (`exit 1`)** if any content page has `< 70%` vertical fill or a minor `< 25%` spillover.

---

## 🚀 Installation & Setup

Copy `pdf_generation_skill.md` into the rules/skills folder of your preferred AI coding IDE:

| AI IDE / Agent | Where to Place `pdf_generation_skill.md` |
| :--- | :--- |
| **Antigravity IDE** | `.antigravity/skills/pdf_generation_skill.md` (or your global skills directory) |
| **Cursor** | `.cursor/rules/pdf_generation_skill.mdc` (rename extension to `.mdc`) |
| **Claude Code** | `.claude/skills/pdf_generation_skill.md` (or reference in `CLAUDE.md`) |
| **Windsurf** | `.windsurf/rules/pdf_generation_skill.md` |
| **Other Agents** | Drop into your project root and mention `@pdf_generation_skill.md` in chat |

### Recommended Python Dependencies

Install the rendering and QA dependencies in your Python environment so your agent can build and audit PDFs immediately:

```bash
pip install weasyprint pymupdf pygments pillow playwright
playwright install chromium
```

> **Note:** On Windows/Linux, if `WeasyPrint` lacks system GTK/Pango libraries, the skill automatically instructs the agent to fall back to `Playwright` (Headless Chromium) without breaking the build.

---

## 💬 Usage Example

Once the skill is added to your IDE, simply prompt your agent in plain English:

> *"Generate complete documentation for this project as a PDF using the universal-pdf-generator skill."*

The agent will automatically:
1. Ask whether you want **Academic Mode** or **Professional Mode**.
2. Ask for your project title, authors, and optional college/company metadata.
3. Scan your codebase, propose an **ideal page count** per chapter, and ask if you want source code rendered as **text** or **code images**.
4. Generate all diagrams, compile the PDF, run the `PyMuPDF` page-fill gatekeeper, and deliver a print-ready document.

---

## 📂 Repository Structure

```text
.
├── pdf_generation_skill.md   # Core universal skill rules, CSS @page template & PyMuPDF gatekeeper
└── README.md                 # Setup and usage documentation
```

---

## 📄 License

MIT License — feel free to use, modify, and share across your projects and teams.
