#!/usr/bin/env python3
"""Extract bounded text excerpts from downloaded P4 PDFs using pdftotext."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path

from fulltext_common import load_candidates, safe_arxiv_name


REFERENCE_HEADING = re.compile(
    r"(?im)^\s*(?:\d+[.]?\s+)?(?:references|bibliography|参考文献)\s*$"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labels-dir", type=Path, default=Path("data/screening3/labels"))
    parser.add_argument(
        "--identification",
        type=Path,
        default=Path("data/identification/identification.json"),
    )
    parser.add_argument("--pdf-dir", type=Path, default=Path("data/fulltext/pdfs"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/fulltext"))
    parser.add_argument("--limit", type=int, help="Consider only the first N selected records")
    parser.add_argument("--max-chars", type=int, default=12000)
    parser.add_argument("--force", action="store_true", help="Overwrite existing text files")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be at least 1")
    if args.max_chars < 1:
        parser.error("--max-chars must be at least 1")
    return args


def normalize_text(text: str) -> str:
    text = text.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n")
    return re.sub(r"[ \t]+\n", "\n", text).strip()


def excerpt_with_reference_marker(text: str, max_chars: int) -> str:
    match = REFERENCE_HEADING.search(text)
    excerpt = text[:max_chars]
    if match:
        marker = f"[REFERENCES_SECTION_DETECTED at character {match.start()}]"
    else:
        marker = "[REFERENCES_SECTION_NOT_DETECTED]"
    return f"{excerpt}\n\n{marker}\n"


def main() -> int:
    args = parse_args()
    if shutil.which("pdftotext") is None:
        print("error: pdftotext is not installed or not on PATH")
        return 2
    candidates = load_candidates(args.labels_dir, args.identification)
    if args.limit is not None:
        candidates = candidates[: args.limit]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    extracted = skipped = missing = failed = 0

    for index, item in enumerate(candidates, start=1):
        arxiv_id = item["arxiv_id"]
        if not arxiv_id:
            missing += 1
            continue
        stem = safe_arxiv_name(arxiv_id)
        pdf_path = args.pdf_dir / f"{stem}.pdf"
        text_path = args.output_dir / f"{stem}.txt"
        label = f"[{index}/{len(candidates)}] {item['record_id']}"
        if text_path.exists() and text_path.stat().st_size > 0 and not args.force:
            skipped += 1
            print(f"{label}: skipped existing {text_path}")
            continue
        if not pdf_path.exists():
            missing += 1
            print(f"{label}: missing {pdf_path}")
            continue
        result = subprocess.run(
            ["pdftotext", "-layout", "-enc", "UTF-8", str(pdf_path), "-"],
            check=False,
            capture_output=True,
        )
        if result.returncode != 0:
            failed += 1
            detail = result.stderr.decode("utf-8", errors="replace").strip()
            print(f"{label}: failed: {detail}")
            continue
        text = normalize_text(result.stdout.decode("utf-8", errors="replace"))
        if not text:
            failed += 1
            print(f"{label}: failed: pdftotext returned empty text")
            continue
        text_path.write_text(excerpt_with_reference_marker(text, args.max_chars), encoding="utf-8")
        extracted += 1
        print(f"{label}: wrote {text_path} ({min(len(text), args.max_chars)} excerpt chars)")

    print(
        f"summary: selected={len(candidates)} extracted={extracted} skipped={skipped} "
        f"missing_pdf={missing} failed={failed}"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

