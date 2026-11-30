"""Merge agent BibTeX and literature-matrix fragments into lit/. Duplicate keys: keep first, log the rest."""
import re, csv, glob, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
frags = sorted(glob.glob(str(root / "**/*refs_fragment.bib"), recursive=True))
entries, dupes = {}, []
for f in frags:
    txt = pathlib.Path(f).read_text(encoding="utf-8")
    for chunk in re.split(r"(?m)^(?=@)", txt):
        m = re.match(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", chunk)
        if not m or m.group(1).lower() in ("comment", "string", "preamble"): continue
        key = m.group(2).strip()
        if key in entries: dupes.append((key, f)); continue
        entries[key] = (chunk.strip(), f)
(root / "lit/refs.bib").write_text("\n\n".join(e for e, _ in entries.values()) + "\n", encoding="utf-8")
no_link = [k for k, (e, _) in entries.items() if not re.search(r"\b(url|doi)\s*=", e, re.I)]
rows, cols = [], ["key","theme","method","data","region","finding","quality","relevance"]
for f in sorted(glob.glob(str(root / "**/*lit_matrix_fragment.csv"), recursive=True)):
    with open(f, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rows.append({c: r.get(c, "") for c in cols})
seen, out = set(), []
for r in rows:
    if r["key"] in seen: continue
    seen.add(r["key"]); out.append(r)
with open(root / "lit/lit_matrix.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(out)
missing = [r["key"] for r in out if r["key"] not in entries]
print(f"fragments={len(frags)} entries={len(entries)} duplicate_keys={len(dupes)} no_url_or_doi={len(no_link)} matrix_rows={len(out)} matrix_keys_not_in_bib={len(missing)}")
print("no link:", no_link[:20]); print("matrix keys missing from bib:", missing[:20])
