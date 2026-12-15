#!/usr/bin/env python3
"""Compile ```typst fenced code blocks in content/**/*.md into static/typst/<sha256>.svg."""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
OUT_DIR = ROOT / "static" / "typst"

TYPST_PREAMBLE = """\
#set page(width: 540pt, height: auto, margin: 12pt, fill: none)
#set text(fill: rgb("#eceae5"), size: 11pt)
"""

CODEBLOCK_RE = re.compile(r"```typst[ \t]*\r?\n(.*?)\r?\n```", re.DOTALL)


def compile_block(source: str, out_path: Path) -> None:
    full_source = TYPST_PREAMBLE + "\n" + source + "\n"
    proc = subprocess.run(
        ["typst", "compile", "-", str(out_path), "--format", "svg"],
        input=full_source,
        text=True,
        capture_output=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"typst compile failed for {out_path.name}:\n{proc.stderr}")


def main() -> int:
    force = "--force" in sys.argv[1:]
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    active_hashes: set[str] = set()
    compiled = 0

    for md_file in sorted(CONTENT_DIR.rglob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        for match in CODEBLOCK_RE.finditer(text):
            body = match.group(1).strip()
            digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
            active_hashes.add(digest)
            out_path = OUT_DIR / f"{digest}.svg"
            if force or not out_path.exists():
                compile_block(body, out_path)
                compiled += 1
                print(f"Compiled {md_file.relative_to(ROOT)} -> {out_path.relative_to(ROOT)}")

    removed = 0
    for svg_file in OUT_DIR.glob("*.svg"):
        if svg_file.stem not in active_hashes:
            svg_file.unlink()
            removed += 1

    print(f"Typst SVG pipeline: {len(active_hashes)} block(s), {compiled} compiled, {removed} stale removed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
