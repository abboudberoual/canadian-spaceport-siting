"""Check that every citation key used in research/, analysis/, data/ and paper/ Markdown files exists in lit/refs.bib.

A token counts as a citation key if it matches the project convention (lowercase letters,
then a 4-digit year or 'nd', then a lowercase word, e.g. wertz2011space, eccndmsc) and appears
inside backticks, inside square brackets, or on a 'References (keys)' line."""
import re, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
bib = set(re.findall(r"(?m)^@\w+\s*\{\s*([^,\s]+)\s*,", (root / "lit/refs.bib").read_text(encoding="utf-8")))
KEY = r"[a-z][a-z]*?(?:\d{4}|nd)[a-z][a-z0-9]*"
# Keys retired in the 2026-11-29 bibliography clean-up (merged into the key on the right).
# They may still be named in prose that documents the merge; they are reported, not failed.
RETIRED = {"eccndclimate": "eccndcanadian", "nrcanndnrwn": "nrcan2021nrwn", "statcan2021census": "statcan2022profile",
           "faa2026psca": "faa2024pacific", "socioambientalndhistoric": "socioambiental2024historic",
           "dnd2026ministera": "dnd2026minister", "nsecc2019canso": "nse2019canso", "mls2018registration": "mls2018canso"}
used, missing = {}, {}
for d in ("research", "analysis", "data", "paper"):
    for p in sorted((root / d).rglob("*.md")):
        lines = p.read_text(encoding="utf-8").split("\n")
        refs_block = False
        for i, line in enumerate(lines, 1):
            if line.startswith("#"):
                refs_block = "references" in line.lower() and "key" in line.lower()
            spans = re.findall(r"`([^`]+)`", line) + re.findall(r"\[([^\]]+)\]", line)
            if refs_block: spans.append(line)
            for s in spans:
                for k in re.findall(r"(?<![\w/.-])(" + KEY + r")(?![\w/.-])", s):
                    used.setdefault(k, []).append(f"{p.relative_to(root)}:{i}")
retired_seen = {k: v for k, v in used.items() if k in RETIRED and k not in bib}
for k, locs in sorted(used.items()):
    if k not in bib and k not in RETIRED: missing[k] = locs
print(f"bib entries={len(bib)} distinct keys cited={len(used)} missing={len(missing)}")
for k, locs in missing.items(): print(f"  MISSING {k}: {', '.join(locs[:5])}")
for k, locs in retired_seen.items(): print(f"  retired key named (merged into {RETIRED[k]}): {k} at {', '.join(sorted(set(locs)))}")
sys.exit(1 if missing else 0)
