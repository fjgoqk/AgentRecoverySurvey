#!/usr/bin/env python3
"""Shared helpers for the P4 full-text screening scripts."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


SELECTED_DECISIONS = {"include", "unclear"}


def load_candidates(labels_dir: Path, identification_path: Path) -> list[dict[str, Any]]:
    """Load include/unclear labels and enrich them with identification metadata."""
    identification = json.loads(identification_path.read_text(encoding="utf-8"))
    records = identification.get("records", [])
    by_record_id = {record.get("record_id"): record for record in records}

    candidates: list[dict[str, Any]] = []
    seen: set[str] = set()
    for label_path in sorted(labels_dir.glob("*.json")):
        labels = json.loads(label_path.read_text(encoding="utf-8"))
        if not isinstance(labels, list):
            raise ValueError(f"Label file must contain a JSON list: {label_path}")
        for label in labels:
            if label.get("decision") not in SELECTED_DECISIONS:
                continue
            record_id = str(label.get("record_id", "")).strip()
            if not record_id:
                raise ValueError(f"Selected label has no record_id in {label_path}")
            if record_id in seen:
                raise ValueError(f"Duplicate selected record_id: {record_id}")
            seen.add(record_id)

            source = by_record_id.get(record_id)
            if source is None:
                raise ValueError(f"record_id {record_id} is absent from {identification_path}")
            arxiv_id = str(label.get("arxiv_id") or source.get("arxiv_id") or "").strip()
            candidates.append(
                {
                    "id": record_id,
                    "record_id": record_id,
                    "arxiv_id": arxiv_id,
                    "title": source.get("title", ""),
                    "abstract": source.get("summary", ""),
                    "screening_decision": label.get("decision"),
                    "screening_code": label.get("code", ""),
                }
            )
    return candidates


def safe_arxiv_name(arxiv_id: str) -> str:
    """Return a filesystem-safe, reversible-enough name for an arXiv identifier."""
    name = arxiv_id.strip().replace("/", "__")
    return re.sub(r"[^A-Za-z0-9._-]", "_", name)

