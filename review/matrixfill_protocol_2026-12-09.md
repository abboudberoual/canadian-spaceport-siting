# Filling `lit/lit_matrix.csv` for bib entries with no row, batch 1 (Canadian case sources)
Pre-registered 2026-12-09, before any source in this batch is opened today.

## Why
S1 is done only when `lit_matrix.csv` is complete. On 2026-12-05 the pass found 102 of 309 bib entries with no
matrix row. Of these, 23 are data-source entries and 39 are venue or journal pages (whether those belong in the
matrix or only in `data/CATALOG.md` / `paper/VENUES.md` is left to Aboud). The other 40 are literature used by the
case studies and notes; they clearly need rows.

## Batch 1 (fixed list, bib order)
The 17 Canadian case sources plus the NASA lightning standard:
mls2026news, wikipedia2026maritime, cbc2019canso, isar2026sovereign, isar2026starts, pilon2026canadas,
wikipedia2026churchill, pco2026churchill, spaceq2026nordspace, nordspace2026launch, wikipedia2026atlantic,
howell2024nordspace, thewatch2026canadian, payload2026reaction, spaceq2026inside, smith2026canadian,
cbc2025canadian, spacecom2006orbital, nasa2026lightning.
(19 keys.) Batch 2 (later run): the 21 US case sources (Starbase, Florida, New Glenn, Electron, etc.).

## Procedure per key
Open the URL (fetch order from `ops/prompts/daily-research.md`). Write one row with the standard columns
(`key,theme,method,data,region,finding,quality,relevance`). The finding is one paraphrased sentence stating only
what the source says, in the strict sense used in the 2026-12-05 pass (no added cause, superlative, "first",
"only" or later outcome). Quality follows `ops/AGENT_CONVENTIONS.md` (wikis and press 1, government pages 2-3).
If the source cannot be opened: no row is written; the key is listed NOT CHECKED.
Side check: if a claim in a case file that cites the key plainly contradicts the source, note it (fix only if the
red team agrees).

## Red team
A fresh-context agent re-opens every source and judges each new row **supported / partly / not supported** without
seeing my reasoning. Rows the red team judges partly or worse are reworded to wording both readings support, or
dropped. Final verdict = red team's.

## Outcome
Rows added, NOT CHECKED keys, and red-team counts. No threshold.

## Deviations
(none yet)
