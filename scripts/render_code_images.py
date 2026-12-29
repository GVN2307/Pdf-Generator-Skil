#!/usr/bin/env python3
"""Walk a repository, write a clean repo tree, and render continuous 58-62 line code-page PNGs."""

import argparse
import json
import os
import sys
from pathlib import Path

EXCLUDE_DIRS = {
    ".git", ".next", ".venv", "venv", "env", "node_modules", "__pycache__",
    ".mypy_cache", ".pytest_cache", "dist", "build", "out", ".vercel",
    ".idea", ".vscode", "coverage", "qa_pages", "code_pages",
}

EXCLUDE_FILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock",
    "Cargo.lock", ".env", ".env.local", ".DS_Store",
}

CODE_EXTENSIONS = {
    ".py", ".ts", ".tsx", ".js", ".jsx", ".rs", ".go", ".java", ".c", ".cpp",
    ".h", ".cs", ".sql", ".html", ".css", ".scss", ".sh", ".toml", ".yaml",
    ".yml", ".json", ".md",
}


def collect_files(repo: Path, include_files: list[str] | None = None) -> list[Path]:
    if include_files:
        resolved = []
        for rel in include_files:
            p = (repo / rel).resolve()
            if p.is_file():
                resolved.append(p)
        return resolved

    collected = []
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith("."))
        for fname in sorted(files):
            if fname in EXCLUDE_FILES or fname.startswith(".env"):
                continue
            fpath = Path(root) / fname
            if fpath.suffix.lower() in CODE_EXTENSIONS:
                collected.append(fpath)
    return collected


def build_repo_tree(repo: Path, files: list[Path]) -> str:
    rel_paths = [f.relative_to(repo).as_posix() for f in files]
    tree: dict = {}
    for rp in rel_paths:
        node = tree
        for part in rp.split("/"):
            node = node.setdefault(part, {})

    lines = [f"{repo.resolve().name}/ ({len(rel_paths)} tracked source files)"]

    def walk(node: dict, prefix: str = "") -> None:
        keys = sorted(node.keys(), key=lambda k: (len(node[k]) == 0, k.lower()))
        for idx, key in enumerate(keys):
            is_last = idx == len(keys) - 1
            connector = "└── " if is_last else "├── "
            suffix = "/" if node[key] else ""
            lines.append(f"{prefix}{connector}{key}{suffix}")
            if node[key]:
                walk(node[key], prefix + ("    " if is_last else "│   "))

    walk(tree)
    return "\n".join(lines) + "\n"


def render_file_chunks(repo: Path, fpath: Path, out_dir: Path, lines_per_page: int) -> list[dict]:
    from PIL import Image, ImageDraw, ImageFont
    from pygments import highlight
    from pygments.formatters import ImageFormatter
    from pygments.lexers import TextLexer, get_lexer_for_filename

    rel = fpath.relative_to(repo).as_posix()
    raw_lines = fpath.read_text(encoding="utf-8", errors="replace").splitlines()
    total = len(raw_lines)
    if total == 0:
        return []

    try:
        lexer = get_lexer_for_filename(fpath.name)
    except Exception:
        lexer = TextLexer()

    manifest = []
    safe_stem = rel.replace("/", "__").replace(".", "_")
    chunk_idx = 0

    for start in range(0, total, lines_per_page):
        chunk_idx += 1
        end = min(start + lines_per_page, total)
        chunk_text = "\n".join(raw_lines[start:end])

        formatter = ImageFormatter(
            style="default",
            line_numbers=True,
            line_number_start=start + 1,
            font_size=18,
            line_pad=4,
            image_pad=18,
            line_number_bg="#F1F5F9",
            line_number_fg="#475569",
            line_number_separator=True,
        )
        png_bytes = highlight(chunk_text, lexer, formatter)

        out_name = f"{safe_stem}_p{chunk_idx:02d}.png"
        out_path = out_dir / out_name

        # Add crisp header bar with file path and line range
        from io import BytesIO
        code_img = Image.open(BytesIO(png_bytes)).convert("RGB")
        header_h = 46
        canvas = Image.new("RGB", (max(code_img.width, 1100), code_img.height + header_h), "white")
        draw = ImageDraw.Draw(canvas)
        draw.rectangle([0, 0, canvas.width, header_h], fill="#1E293B")
        header_text = f"{rel}    |    Lines {start + 1}-{end} of {total}"
        try:
            font = ImageFont.truetype("DejaVuSansMono-Bold.ttf", 18)
        except Exception:
            font = ImageFont.load_default()
        draw.text((16, 13), header_text, fill="#F8FAFC", font=font)
        canvas.paste(code_img, (0, header_h))
        canvas.save(out_path, dpi=(200, 200))

        manifest.append({
            "file": rel,
            "start_line": start + 1,
            "end_line": end,
            "total_lines": total,
            "image": out_path.as_posix(),
        })
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Render full-repo source code into continuous page-sized PNGs.")
    parser.add_argument("--repo", default=".", help="Repository root directory")
    parser.add_argument("--out", default="code_pages", help="Output directory for PNG images")
    parser.add_argument("--lines-per-page", type=int, default=60, help="Lines per code page image (recommended: 58-62)")
    parser.add_argument("--tree-out", default="repo_tree.txt", help="Path to write full directory tree")
    parser.add_argument("--manifest-out", default="code_manifest.json", help="JSON manifest of generated images")
    parser.add_argument("--include", nargs="*", help="Optional explicit relative file list if repo is huge")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = collect_files(repo, args.include)
    tree_text = build_repo_tree(repo, files)
    Path(args.tree_out).write_text(tree_text, encoding="utf-8")
    print(f"[OK] Repo tree ({len(files)} files) written to {args.tree_out}")

    all_entries = []
    for fpath in files:
        all_entries.extend(render_file_chunks(repo, fpath, out_dir, args.lines_per_page))

    Path(args.manifest_out).write_text(json.dumps(all_entries, indent=2), encoding="utf-8")
    print(f"[OK] Rendered {len(all_entries)} code pages into {out_dir}/ (manifest: {args.manifest_out})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
