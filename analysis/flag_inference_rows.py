"""Flag lit_matrix rows whose finding may go past its source (see review/fullpass_protocol_2026-12-05.md).

Rule fixed before any source is opened: a row is flagged if its finding matches MARKERS (words that often
carry our own inference, causation, superlatives or later events), unless it was already content-checked on
2026-12-03 or 2026-12-04, or its link verdict is 'dead'. Flagged rows are ordered quality ascending
(trade press first), then relevance descending, then key. Output: review/fullpass_queue_2026-12-05.csv."""
import csv, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
MARKERS = (r"\b(shows?|showing|illustrat\w*|coincid\w*|anchor\w*|because|led to|caus\w*|made the|after|since|"
           r"still|remain\w*|never|not yet|until|first|only|main|mainly|largest|widest|highest|lowest|most|far|"
           r"much|cheap\w*|dominat\w*|consistent|usually|typically|fail\w*|slipp\w*|kept|despite|without|"
           r"no longer|now)\b")
rows = list(csv.DictReader(open(root / "lit/lit_matrix.csv", encoding="utf-8")))
link = {r["key"]: r for r in csv.DictReader(open(root / "review/linkcheck_2026-12-01.csv", encoding="utf-8"))}
done = {r["key"] for r in csv.DictReader(open(root / "review/contentcheck_sample_2026-12-04.csv", encoding="utf-8"))}
done.add("bowers2026quilombola")  # checked 2026-12-03
q = []
for r in rows:
    m = re.findall(MARKERS, r["finding"], re.I)
    if not m or r["key"] in done or link.get(r["key"], {}).get("verdict") == "dead":
        continue
    q.append((int(r["quality"]), -int(r["relevance"]), r["key"], sorted({x.lower() for x in m}), r))
q.sort(key=lambda t: t[:3])
out = root / "review/fullpass_queue_2026-12-05.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["n", "key", "quality", "relevance", "markers", "url", "finding"])
    for i, (ql, rl, k, m, r) in enumerate(q, 1):
        w.writerow([i, k, ql, -rl, " ".join(m), link.get(k, {}).get("url", ""), r["finding"]])
print(f"rows {len(rows)}, flagged {len(q)} -> {out.relative_to(root)}")
