#!/usr/bin/env python3
"""Fetch arXiv HTML full text as fallback when PDF download stalls."""
import json, re, time, urllib.request, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ids_path = ROOT / "data" / "screening3" / "labels"
ident = json.load(open(ROOT / "data" / "identification" / "identification.json"))
recs = {r["record_id"]: r for r in ident["records"]}
cands = {}
for f in sorted(ids_path.glob("batch_*.json")):
    for row in json.load(open(f)):
        if row.get("decision") in ("include", "unclear"):
            cands[row["record_id"]] = recs.get(row["record_id"], {})
out = ROOT / "data" / "fulltext"
out.mkdir(parents=True, exist_ok=True)
done, fail = [], []
for rid, rec in cands.items():
    aid = (rec or {}).get("arxiv_id")
    if not aid:
        fail.append((rid, "no_arxiv")); continue
    dst = out / f"{aid}.txt"
    if dst.exists() and dst.stat().st_size > 2000:
        done.append(aid); continue
    ok = False
    for url in (f"https://arxiv.org/html/{aid}", f"https://arxiv.org/abs/{aid}"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            html = urllib.request.urlopen(req, timeout=45).read().decode("utf-8", "ignore")
            txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
            txt = re.sub(r"<[^>]+>", " ", txt)
            txt = re.sub(r"&[a-z]+;", " ", txt)
            txt = re.sub(r"\s+", " ", txt).strip()
            if len(txt) > 2000:
                dst.write_text(txt[:20000], encoding="utf-8")
                ok = True; break
        except Exception:
            continue
        finally:
            time.sleep(1.0)
    (done if ok else fail).append(aid)
    if len(done) % 10 == 0:
        print(f"done={len(done)} fail={len(fail)}", flush=True)
print(f"DONE ok={len(done)} fail={len(fail)}")
(ROOT / "data" / "fulltext_html_failures.txt").write_text("\n".join(str(x) for x in fail))
