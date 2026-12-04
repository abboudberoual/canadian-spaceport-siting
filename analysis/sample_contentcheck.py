"""Draw the pre-registered content-check sample (see review/contentcheck_protocol_2026-12-04.md).

Population: keys with verdict 'resolves' in the 2026-12-01 link check that also have a row in
lit/lit_matrix.csv. Sample: 20 keys, random.Random(20261204).sample over the sorted key list."""
import csv, pathlib, random, re
root = pathlib.Path(__file__).resolve().parents[1]
link = {r["key"]: r for r in csv.DictReader(open(root / "review/linkcheck_2026-12-01.csv", encoding="utf-8"))}
matrix = {r["key"]: r for r in csv.DictReader(open(root / "lit/lit_matrix.csv", encoding="utf-8"))}
bib = (root / "lit/refs.bib").read_text(encoding="utf-8")
pop = sorted(k for k, r in link.items() if r["verdict"] == "resolves" and k in matrix)
sample = random.Random(20261204).sample(pop, 20)

ENTRIES = {}
for chunk in re.split(r"\n(?=@)", bib):
    m = re.match(r"@\w+\s*\{\s*([^,\s]+)\s*,", chunk)
    if m: ENTRIES[m.group(1)] = chunk

def field(key, name):
    f = re.search(r"(?im)^\s*" + name + r"\s*=\s*[{\"](.*?)[}\"]\s*,?\s*$", ENTRIES.get(key, ""))
    return f.group(1) if f else ""

out = root / "review/contentcheck_sample_2026-12-04.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["n", "key", "doi", "url", "title", "finding"])
    for i, k in enumerate(sample, 1):
        w.writerow([i, k, link[k]["doi"], link[k]["url"], field(k, "title"), matrix[k]["finding"]])
print(f"population {len(pop)}, sample {len(sample)} -> {out.relative_to(root)}")
