# Full content pass of `lit/lit_matrix.csv`, stage 1: findings that may go past their source
Pre-registered 2026-12-05, before any source in the queue is opened. Follows the observation in
`review/factcheck_2026-12-04.md` (the 20-row sample stayed just under its threshold, and the red team found
my solo verdicts lenient about added inference and later context).

## Question
Which matrix findings add our own inference, causation, superlatives or later events to what the source says?

## Queue (fixed by rule, not by judgement)
`analysis/flag_inference_rows.py` flags every row whose finding contains one of a fixed list of marker words
(e.g. shows, illustrating, after, still, first, only, widest, caused, failed, without). Rows already checked on
2026-12-03/04 and rows with a dead link are left out. Order: quality ascending (trade press and wikis first),
then relevance descending, then key. Output saved to `review/fullpass_queue_2026-12-05.csv` (59 rows) before
any source is opened. No row is reordered or dropped after this commit.

Limitation stated in advance: the marker list will miss inferences phrased without those words. Stage 2 (a
later run) reads the unflagged rows by eye.

## Procedure per row
Work down the queue in order, as far as time allows; the rest carries to the next run. Open the URL (fetch
order from `ops/prompts/daily-research.md`), find the passage, and record the same verdicts as the 2026-12-04
protocol: **supported**, **partly**, **not supported**, **NOT CHECKED**. Be strict: any word that the source
does not support (an added cause, "first", "only", a later outcome) makes the row **partly**.

## Red team
A fresh-context agent re-checks, without seeing my verdicts: every row I mark partly or worse, plus every
third row I mark supported (rows 3, 6, 9, ... of my supported list). Final verdict = red team's where it
re-checked. Corrections go into `lit/lit_matrix.csv` only where the red team agrees the row is partly or worse.

## Outcome
Report counts per verdict over rows checked so far. No pass/fail threshold: every confirmed partly or
not-supported row is corrected. Nothing goes to `docs/` from this pass.

## Deviations
(none yet)
