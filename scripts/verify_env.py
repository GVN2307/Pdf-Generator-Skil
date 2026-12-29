#!/usr/bin/env python3
"""Preflight environment check for the Antigravity PDF Generator skill."""

import importlib
import shutil
import subprocess
import sys


def check_python_pkg(import_name: str, label: str) -> bool:
    try:
        mod = importlib.import_module(import_name)
        ver = getattr(mod, "__version__", "installed")
        print(f"[OK]   Python: {label} ({ver})")
        return True
    except Exception as exc:
        print(f"[MISS] Python: {label} -> {exc}")
        return False


def check_cli(cmd: str, label: str) -> bool:
    path = shutil.which(cmd)
    if path:
        print(f"[OK]   CLI: {label} ({path})")
        return True
    print(f"[MISS] CLI: {label} (not found in PATH)")
    return False


def main() -> int:
    print("=== PDF Generator Toolchain Preflight ===")
    weasy_ok = check_python_pkg("weasyprint", "WeasyPrint (Track A Primary)")
    pw_ok = check_python_pkg("playwright", "Playwright (Track A Fallback)")
    fitz_ok = check_python_pkg("fitz", "PyMuPDF / fitz (Audit Gatekeeper)")
    pil_ok = check_python_pkg("PIL", "Pillow (PNG Trimming & Code Images)")
    pyg_ok = check_python_pkg("pygments", "Pygments (Syntax Highlighting)")

    pandoc_ok = check_cli("pandoc", "Pandoc (Track B Markdown->PDF)")
    xelatex_ok = check_cli("xelatex", "XeLaTeX (Track B PDF Engine)")

    if weasy_ok:
        try:
            subprocess.run(
                [sys.executable, "-m", "weasyprint", "--info"],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            print("[OK]   WeasyPrint native Pango/Cairo runtime verified.")
        except Exception as exc:
            weasy_ok = False
            print(f"[FAIL] WeasyPrint imported but native libraries failed: {exc}")

    print("\n--- Summary ---")
    track_a = weasy_ok or pw_ok
    qa_ready = fitz_ok and pil_ok
    track_b = pandoc_ok and xelatex_ok

    print(f"Track A (HTML/CSS -> PDF): {'READY' if track_a else 'BLOCKED'}")
    print(f"QA & Code-Image Pipeline : {'READY' if (qa_ready and pyg_ok) else 'PARTIAL/BLOCKED'}")
    print(f"Track B (Pandoc/XeLaTeX) : {'READY' if track_b else 'OPTIONAL / NOT INSTALLED'}")

    if not track_a or not qa_ready:
        print("\n[ERROR] Missing required Track A or QA dependencies. Install them before building.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
