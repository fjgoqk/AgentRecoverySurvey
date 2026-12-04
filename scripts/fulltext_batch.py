#!/usr/bin/env python3
"""Package P4 full-text candidates into deterministic JSON batches."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from fulltext_common import load_candidates, safe_arxiv_name


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labels-dir", type=Path, default=Path("data/screening3/labels"))
    parser.add_argument(
        "--identification",
        type=Path,
        default=Path("data/identification/identification.json"),
    )
    parser.add_argument("--text-dir", type=Path, default=Path("data/fulltext"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/fulltext_batches"))
    parser.add_argument("--batch-size", type=int, default=5)
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("--batch-size must be at least 1")
    return args


def main() -> int:
    args = parse_args()
    candidates = load_candidates(args.labels_dir, args.identification)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    total_batches = math.ceil(len(candidates) / args.batch_size)
    present = missing = 0

    for batch_index in range(total_batches):
        start = batch_index * args.batch_size
        records = []
        for item in candidates[start : start + args.batch_size]:
            arxiv_id = item["arxiv_id"]
            text_path = args.text_dir / f"{safe_arxiv_name(arxiv_id)}.txt" if arxiv_id else None
            if text_path is not None and text_path.exists():
                text_excerpt = text_path.read_text(encoding="utf-8")
                status = "available"
                present += 1
            else:
                text_excerpt = None
                status = "missing"
                missing += 1
            records.append(
                {
                    "id": item["id"],
                    "arxiv_id": arxiv_id or None,
                    "title": item["title"],
                    "abstract": item["abstract"],
                    "text_excerpt": text_excerpt,
                    "fulltext_status": status,
                    "screening_decision": item["screening_decision"],
                }
            )
        output_path = args.output_dir / f"batch_{batch_index + 1:03d}.json"
        output_path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {output_path} ({len(records)} records)")

    print(
        f"summary: candidates={len(candidates)} batches={total_batches} "
        f"fulltext_available={present} fulltext_missing={missing}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

