#!/usr/bin/env python3
"""Download arXiv PDFs for P4 full-text screening candidates."""

from __future__ import annotations

import argparse
import time
import urllib.error
import urllib.parse
import urllib.request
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
    parser.add_argument("--output-dir", type=Path, default=Path("data/fulltext/pdfs"))
    parser.add_argument("--limit", type=int, help="Process only the first N selected records")
    parser.add_argument("--delay", type=float, default=3.0, help="Seconds between HTTP attempts (minimum 3)")
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--timeout", type=float, default=60.0)
    args = parser.parse_args()
    if args.delay < 3.0:
        parser.error("--delay must be at least 3 seconds")
    if args.retries < 1:
        parser.error("--retries must be at least 1")
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be at least 1")
    return args


class RateLimiter:
    def __init__(self, delay: float) -> None:
        self.delay = delay
        self.last_attempt: float | None = None

    def wait(self) -> None:
        if self.last_attempt is not None:
            remaining = self.delay - (time.monotonic() - self.last_attempt)
            if remaining > 0:
                time.sleep(remaining)
        self.last_attempt = time.monotonic()


def download_pdf(
    arxiv_id: str,
    destination: Path,
    retries: int,
    timeout: float,
    limiter: RateLimiter,
) -> tuple[bool, str]:
    encoded_id = urllib.parse.quote(arxiv_id, safe="/")
    url = f"https://arxiv.org/pdf/{encoded_id}"
    request = urllib.request.Request(url, headers={"User-Agent": "AgentRecoverySurvey/1.0 (full-text review)"})
    part_path = destination.with_suffix(destination.suffix + ".part")

    for attempt in range(1, retries + 1):
        limiter.wait()
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = response.read()
            if not payload.startswith(b"%PDF-"):
                raise ValueError("response is not a PDF")
            part_path.write_bytes(payload)
            part_path.replace(destination)
            return True, f"downloaded {len(payload)} bytes"
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, OSError) as exc:
            part_path.unlink(missing_ok=True)
            if attempt == retries:
                return False, f"{type(exc).__name__}: {exc}"
            print(f"  retry {attempt}/{retries - 1}: {exc}", flush=True)
    return False, "unexpected download failure"


def main() -> int:
    args = parse_args()
    candidates = load_candidates(args.labels_dir, args.identification)
    if args.limit is not None:
        candidates = candidates[: args.limit]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    status_dir = args.output_dir.parent
    unresolved: list[str] = []
    failures: list[str] = []
    downloaded = skipped = 0
    limiter = RateLimiter(args.delay)

    for index, item in enumerate(candidates, start=1):
        arxiv_id = item["arxiv_id"]
        label = f"[{index}/{len(candidates)}] {item['record_id']}"
        if not arxiv_id:
            unresolved.append(f"{item['record_id']}\t{item['title']}\tmissing arXiv ID")
            print(f"{label}: unresolved (no arXiv ID)", flush=True)
            continue
        destination = args.output_dir / f"{safe_arxiv_name(arxiv_id)}.pdf"
        if destination.exists() and destination.stat().st_size > 0:
            skipped += 1
            print(f"{label}: skipped existing {destination}", flush=True)
            continue
        print(f"{label}: fetching arXiv:{arxiv_id}", flush=True)
        ok, detail = download_pdf(arxiv_id, destination, args.retries, args.timeout, limiter)
        if ok:
            downloaded += 1
            print(f"  ok: {detail}", flush=True)
        else:
            failures.append(f"{item['record_id']}\t{arxiv_id}\t{detail}")
            print(f"  failed: {detail}", flush=True)

    (status_dir / "unresolved.txt").write_text(
        ("\n".join(unresolved) + "\n") if unresolved else "", encoding="utf-8"
    )
    (status_dir / "fetch_failures.txt").write_text(
        ("\n".join(failures) + "\n") if failures else "", encoding="utf-8"
    )
    print(
        f"summary: selected={len(candidates)} downloaded={downloaded} "
        f"skipped={skipped} unresolved={len(unresolved)} failed={len(failures)}"
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

