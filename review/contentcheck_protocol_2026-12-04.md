# Content check of resolving references: protocol (pre-registered 2026-12-04, before the sample is drawn)

## Question
The 2026-12-01 link check showed that 289 of 308 references *load*. It did not show that each page still
says what our notes cite it for. This check estimates how often a reference's one-line finding in
`lit/lit_matrix.csv` is supported by the source as it reads today.

## Population and sample
- Population: references with verdict `resolves` in `review/linkcheck_2026-12-01.csv` **and** a row in
  `lit/lit_matrix.csv` (194 keys on 2026-12-04).
- Sample: 20 keys, drawn by `analysis/sample_contentcheck.py` with Python `random.Random(20261204).sample`
  over the sorted key list. The sample is saved to `review/contentcheck_sample_2026-12-04.csv` before any
  source is opened. No key is swapped out after drawing; a source that cannot be opened is reported as
  NOT CHECKED, not replaced.

## Procedure
For each key: open the DOI/URL (fetch order from `ops/prompts/daily-research.md`), find the passage
behind the `finding` sentence, and record one verdict:
- **supported**: every number and claim in the finding appears in the source;
- **partly**: the gist is right but a number, date, scope or qualifier is wrong or missing in the source;
- **not supported**: the source does not say this, or says the opposite;
- **NOT CHECKED**: the source could not be opened or the passage could not be found in the time allowed
  (paywall, PDF text unavailable, login).
Record where in the source the passage is (section/page) and a paraphrase, at most one quote under 15 words.

## Outcome and what counts as a problem
- Report counts of each verdict and the share supported among those checked, with the number checked.
- Pre-stated threshold: if more than 2 of the checked findings are **not supported**, or more than 5 are
  **partly** or worse, the whole matrix gets a full content pass before S1 is marked done. Otherwise only
  the flagged rows are corrected.
- Every partly / not-supported row is corrected in `lit/lit_matrix.csv` (and wherever the claim is used)
  only after an independent red-team agent re-opens the source and agrees.

## Deviations
(none yet)
