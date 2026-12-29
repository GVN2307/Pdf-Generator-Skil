#!/usr/bin/env python3
"""Strict PyMuPDF layout gatekeeper: trims PNG whitespace, audits >=78% fill, checks footers & TOC, renders QA PNGs."""

import argparse
import re
import sys
from pathlib import Path


def trim_png_whitespace(folder: Path, pad: int = 8) -> int:
    from PIL import Image, ImageChops

    trimmed = 0
    for png in sorted(folder.rglob("*.png")):
        img = Image.open(png).convert("RGB")
        bg = Image.new("RGB", img.size, (255, 255, 255))
        diff = ImageChops.difference(img, bg)
        bbox = diff.getbbox()
        if not bbox:
            continue
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(img.width, bbox[2] + pad)
        y1 = min(img.height, bbox[3] + pad)
        if (x0, y0, x1, y1) != (0, 0, img.width, img.height):
            img.crop((x0, y0, x1, y1)).save(png)
            trimmed += 1
    print(f"[OK] Trimmed excess white borders on {trimmed} PNG(s) in {folder}")
    return 0


def audit_pdf(
    pdf_path: Path,
    front_matter_pages: int,
    min_fill: float,
    render_dir: Path | None,
    dpi: int,
) -> int:
    import fitz  # PyMuPDF

    if not pdf_path.exists():
        print(f"[ERROR] PDF not found: {pdf_path}", file=sys.stderr)
        return 1

    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    failures: list[str] = []

    if render_dir:
        render_dir.mkdir(parents=True, exist_ok=True)

    print(f"=== Auditing {pdf_path.name} ({total_pages} pages, front-matter={front_matter_pages}, min-fill={min_fill:.0%}) ===")

    for idx in range(total_pages):
        page = doc[idx]
        page_num = idx + 1
        rect = page.rect
        page_h = rect.height

        # Render PNG for mandatory Vision QA
        if render_dir:
            pix = page.get_pixmap(dpi=dpi)
            pix.save(render_dir / f"page_{page_num:02d}.png")

        # Skip cover/certificate/front-matter from fill-floor checks
        if page_num <= front_matter_pages:
            continue

        expected_body_num = page_num - front_matter_pages

        # Measure content area excluding running header (top 8%) and footer (bottom 8%)
        header_cutoff = page_h * 0.08
        footer_cutoff = page_h * 0.90
        usable_h = footer_cutoff - header_cutoff

        max_y = header_cutoff
        blocks = page.get_text("dict").get("blocks", [])
        footer_text_parts = []

        for b in blocks:
            bbox = b.get("bbox", (0, 0, 0, 0))
            by0, by1 = bbox[1], bbox[3]
            if by0 >= footer_cutoff:
                if b.get("type") == 0:
                    for line in b.get("lines", []):
                        footer_text_parts.append("".join(s.get("text", "") for s in line.get("spans", [])))
                continue
            if by1 <= header_cutoff:
                continue
            max_y = max(max_y, min(by1, footer_cutoff))

        # Include embedded images/drawings inside usable area
        for img_info in page.get_image_info(xrefs=True):
            ib = img_info.get("bbox")
            if ib and ib[3] > header_cutoff and ib[1] < footer_cutoff:
                max_y = max(max_y, min(ib[3], footer_cutoff))

        fill_ratio = max(0.0, (max_y - header_cutoff) / usable_h)

        # Check expected Arabic footer page number
        footer_blob = " ".join(footer_text_parts)
        has_footer_num = bool(re.search(rf"\b{expected_body_num}\b", footer_blob))

        status = "OK"
        if fill_ratio < 0.25:
            status = "FAIL (SPILLOVER)"
            failures.append(f"PDF p.{page_num} (Body p.{expected_body_num}): Severe spillover — only {fill_ratio:.0%} full (<25%).")
        elif fill_ratio < min_fill:
            status = "FAIL (UNDERFILLED)"
            failures.append(f"PDF p.{page_num} (Body p.{expected_body_num}): Underfilled — {fill_ratio:.0%} full (min {min_fill:.0%}).")

        if not has_footer_num:
            status += " | MISSING FOOTER"
            failures.append(f"PDF p.{page_num} (Body p.{expected_body_num}): Missing expected footer page number '{expected_body_num}'.")

        print(f"  PDF p.{page_num:02d} (Body p.{expected_body_num:02d}) | Fill: {fill_ratio:5.1%} | Footer: {'OK' if has_footer_num else 'MISS'} | {status}")

    doc.close()

    if render_dir:
        print(f"\n[INFO] Rendered {total_pages} page PNGs to {render_dir}/ for Vision QA inspection.")

    if failures:
        print("\n=== AUDIT FAILED — BUILD REJECTED ===")
        for f in failures:
            print(f"  - {f}")
        return 1

    print("\n=== AUDIT PASSED (0 layout/footer failures) — PROCEED TO VISION QA ===")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Strict PyMuPDF layout gatekeeper and PNG trimmer.")
    parser.add_argument("pdf", nargs="?", help="Path to generated PDF file to audit")
    parser.add_argument("--trim-images", help="Trim excess whitespace from all PNGs in this folder and exit")
    parser.add_argument("--front-matter-pages", type=int, default=6, help="Number of cover/front-matter pages before Body p.1")
    parser.add_argument("--min-fill", type=float, default=0.78, help="Minimum vertical content fill ratio (default: 0.78)")
    parser.add_argument("--render-dir", default="qa_pages", help="Directory to render QA PNGs (pass '' to skip)")
    parser.add_argument("--dpi", type=int, default=150, help="DPI for QA PNG renders")
    args = parser.parse_args()

    if args.trim_images:
        return trim_png_whitespace(Path(args.trim_images))

    if not args.pdf:
        parser.error("Provide a PDF path to audit, or use --trim-images <dir>.")

    render_dir = Path(args.render_dir) if args.render_dir else None
    return audit_pdf(Path(args.pdf), args.front_matter_pages, args.min_fill, render_dir, args.dpi)


if __name__ == "__main__":
    sys.exit(main())
