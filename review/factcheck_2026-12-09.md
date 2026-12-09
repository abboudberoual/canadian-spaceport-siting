# Fact-check 2026-12-09: matrix rows for bib entries without one, batch 1
Protocol: `review/matrixfill_protocol_2026-12-09.md` (committed 3b54537 before any source was opened).
Red-team table: `review/matrixfill_redteam_2026-12-09.md`.

## Rows
19 keys, all opened (17 by workspace curl; pco2026churchill, spaceq2026nordspace, howell2024nordspace and
spaceq2026inside in the built-in browser; the three spaceq.ca pages show only the opening paragraphs to me, so each row
states only what those paragraphs say). 19 rows added to `lit/lit_matrix.csv` (now 226 rows).

Red team (fresh context, re-opened every source): 17 supported, 2 partly, 0 not supported, 0 NOT CHECKED.
- cbc2019canso: "hydrazine spill plan" is not one of the listed conditions (spills are named as a risk). Reworded to the
  conditions as listed.
- wikipedia2026atlantic: the first 29 Aug 2025 attempt was scrubbed by a ground-equipment fault; the misfire detector
  stopped the second. Reworded.
- smith2026canadian (supported, but): the article's "May 2026" date for the C$8.3M Launch the North awards conflicts with
  March 2026 reports; date removed from the row.

## Side checks on existing claims (red team agreed on all four; fixed)
1. `research/cases/canada_other_proposals.md`: Starsailor was not tied to Launch Canada by the CBC source. Table label
   and text changed; Launch Canada link marked UNVERIFIED.
2. `research/cases/canada_churchill.md`: Pilon gives use from 1954, not 1956. Range rewritten; average re-estimated
   (≈113/yr from 1954, ≈121/yr from 1956), still UNVERIFIED.
3. `lit/lit_matrix.csv` row nasa2023lightning: "current" criteria now superseded by Revision B (27 Aug 2026). Reworded.
   Bib title of nasa2026lightning completed from the standards page.
4. `research/cases/canada_spaceport_nova_scotia.md`: the "up to 40 launches a year by 2029" sentence is attached to
   Isar's ramp-up and worded as potential; our "site potential, not an Isar target" reading is not clear from the release.
   Now described as ambiguous. Still open: `research/env_rights_reg_econ/notes.md` line 29 makes the same "site" reading
   but also cites `globalnews2026german`, not re-checked today.

## Not re-checked today
Case-file claims citing spaceq2026nordspace beyond the Phase 2 lead (Canada-US TSA unsigned, interim regime since 2023,
$10M package, Terra Nova rideshare). The red team could read more of the body than I could; not assessed.

Website (`docs/`) unchanged.
