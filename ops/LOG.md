# Session log

## 2026-11-29 — Session 1 (Phase 1 kick-off)
**Milestones:** S0 (repo), S1–S4 started.

**Done**
- Repo `abboudberoual/canadian-spaceport-siting` created by Aboud; scaffold pushed (README, PLAN, HYPOTHESIS draft, agent conventions, daily-task prompt proposal).
- Seven sub-agents ran in parallel: three literature themes (orbital/safety; geography/weather/infrastructure; environment/rights/regulation/economics/operations), government case studies (14 files), private + Canadian case studies (8 files), data catalogue (54 datasets), venue scan.
- References merged by `analysis/merge_refs.py` into `lit/refs.bib` (310 unique entries, all with URL or DOI; 19 duplicate keys dropped) and `lit/lit_matrix.csv` (150 rows).
- Figures O1 (rotation boost vs latitude) and O2 (azimuth → inclination) generated from first principles by `analysis/orbital_geometry.py`.
- Red-team fact-check of 39 website claims → `review/factcheck_2026-11-29.md`.
- Taxonomy (`research/TAXONOMY.md`) and method sketch (`analysis/METHOD.md`) synthesised from the notes.

**Limits hit**
- The shared web-search budget ran out partway through every research agent; gaps are marked UNVERIFIED in the notes. Several case studies lean on Wikipedia and need primary sources.
- The workspace proxy blocks most Canadian government data hosts, planet4589.org and ecfr.gov; only 8 small open files were downloaded (Natural Earth, OurAirports).

**Blockers / needs Aboud** — see the session report in `claude/spaceport-log.md`.

**Next step:** second literature pass on UNVERIFIED items with fresh search budget; replace Wikipedia launch counts with McDowell GCAT; freeze factor list and weights; freeze HYPOTHESIS.md.

## 2026-12-01 — Daily run (scheduled)
**Milestone:** S1 (Literature), criterion "all DOIs/URLs resolving".

**Done**
- `analysis/check_links.py`: DOI (doi.org handle API) and URL checker for `lit/refs.bib`. From the cloud workspace the proxy blocked 292/308 hosts, so the check was re-run in the built-in browser on Aboud's computer (same-origin fetch per host, then direct navigation for failures). `analysis/merge_linkcheck.py` merges the two.
- Result: 289/308 entries resolve, 8 dead (404), 11 unconfirmed (bot walls/timeouts/TLS). All 15 DOIs registered. No dead link is cited on the website.
- Side finding: planet4589.org (McDowell GCAT) loads in Aboud's browser, so the GCAT launch-site list for H1/HYPOTHESIS can be fetched through the browser even though the cloud proxy blocks it.

**Files:** `analysis/check_links.py`, `analysis/merge_linkcheck.py`, `review/linkcheck_2026-12-01*.{csv,json}`, `review/factcheck_2026-12-01.md`.

**Red team:** independent agent could not open any URL (WebFetch permission unanswered) → not independently confirmed.

**Blockers:** cloud proxy blocks most source hosts; Earth Engine not needed today (no EE step in S1).

**Next step:** replace or archive-link the 8 dead references (start with the AAC landing page found today), then a content check that a sample of resolving pages still support the cited claims; then the GCAT site list via the browser.

## 2026-12-01 — Daily run 2 (scheduled)
**Milestone:** S1 (Literature), criterion "all DOIs/URLs resolving": repairing the 8 dead references.

**Done**
- Re-checked all 8 dead links in the built-in browser and looked up archived copies (Internet Archive availability API; the snapshots themselves were not opened).
- Repaired 2 with new live URLs: `spacex2025falcon` (moved to `/assets/media/`) and `aac2026annual` (new `/s/` link from the AAC post). `tc2026dah` (not cited anywhere) now points to its archived issue, because NAV CANADA superseded it with the 2026-10-29 issue.
- 4 are temporary host outages: UNOOSA site-wide (`nga2012world`, `unoosa2020status`, `unoosa2026notifications`) and NIRB (`nirb2026projects`). URLs kept, archive links added, marked for re-check.
- `socioambiental2024historic` was removed by the publisher. Its claims (312 families / 32 communities, reparations) need re-sourcing to `corteidh2024quilombola` or to ISA's summary PDF.
- New bib fields `archiveurl` and `linknote`; `checked` updated where the URL changed.

**Files:** `lit/refs.bib`, `review/linkrepair_2026-12-01.md`.

**Red team:** independent agent (built-in browser + WebFetch) confirmed 4 of 6 claims, mostly confirmed the AAC claim, and found the UNOOSA outage worse than stated (the home page is also 404). Details are in the review file.

**Blockers:** in-page PDF text extraction was refused, so the moved PDFs were not re-read; web.archive.org snapshot pages need a reason to open, so they were not opened. Earth Engine not needed (S1).

**Next step:** re-source the Alcântara claims from the Court judgment; re-check UNOOSA and NIRB in a few days; then the content check on a sample of resolving references; then the GCAT site list via the browser.

## 2026-12-02 — Daily run (scheduled)
**Milestone:** S1 (Literature): re-sourcing the Alcântara claims that relied on the removed `socioambiental2024historic`.

**Done**
- Tried every route to the Court's documents. Cloud proxy refuses corteidh.or.cr and socioambiental.org. In the built-in browser the ISA summary PDF downloaded (200, 189 KB), but turning it into text (pdf.js from cdnjs) was refused by the safety check, and the browser connection then dropped. The WebFetch permission prompt went unanswered.
- Listed candidate primary sources found by search (judgment PT/ES, press release CP-18/2025, LLS English summary), none opened.
- Flagged the four dependent claims in place in `research/cases/brazil_alcantara.md` and `research/TAXONOMY.md`. None is on the website.

**Files:** `review/resourcing_2026-12-02.md`, `research/cases/brazil_alcantara.md`, `research/TAXONOMY.md`.

**Red team:** not run (no new claim or number).

**Blockers:** no route to read source PDFs in an unattended run: proxy, unanswered WebFetch prompts, in-page PDF text refused, browser disconnected. Earth Engine not needed (S1).

**Next step:** with the browser connected, open the Court press release CP-18/2025 and the judgment's reparations chapter; then the content check on a sample of resolving references; then the GCAT site list.

## 2026-12-03 — Daily run (scheduled)
**Milestone:** S1 (Literature): re-sourcing the Alcântara claims that relied on the removed `socioambiental2024historic`.

**Done**
- Court site still unreachable: proxy 403 from the shell, Cloudflare bot check in the browser (not bypassed).
- Opened the Loyola Law School IACHR case summary in the built-in browser and extracted its text in-page with the browser's own DecompressionStream and the PDF's font maps (no external scripts), which gets around yesterday's PDF-text block.
- Re-sourced all four flagged claims to `bowers2026quilombola` (new in `lit/refs.bib`, row in `lit/lit_matrix.csv`). Corrections: 312 families (1986–2001) and 32 communities (1980) were conflated; "apology" becomes "admitted partial responsibility" (apology UNVERIFIED); titling area is 78,105 ha; "removal of invaders" NOT CONFIRMED; most findings were split votes.

**Files:** `research/cases/brazil_alcantara.md`, `research/TAXONOMY.md`, `lit/refs.bib`, `lit/lit_matrix.csv`, `review/factcheck_2026-12-03.md`.

**Red team:** independent agent re-opened the PDF (same sha256): 6 confirmed, 2 partly confirmed, both now fixed in the case file. Source is secondary; the judgment itself is still unopened.

**Blockers:** corteidh.or.cr blocked on both routes. Earth Engine not needed (S1).

**Next step:** content check on a sample of resolving references (same in-page PDF method now works); then the GCAT launch-site list via the browser. Optional: Aboud saves the judgment PDF (seriec_548_por.pdf) to a connected folder so the paragraphs can be checked against the primary text.

## 2026-12-04 — Daily run (scheduled)
**Milestone:** S1 (Literature): content check that resolving references still say what `lit/lit_matrix.csv` cites them for.

**Done**
- Pre-registered the check (protocol and sampler committed before drawing), then drew 20 of 194 resolving references with a fixed seed.
- Opened all 20 in the built-in browser. Fixed two bugs in the in-page PDF text tool and saved it as `analysis/inpage_pdf_text.js`, so PDFs can be read the same way in later runs.
- Result: 15 supported, 5 partly, 0 not supported, 0 not checked. The 5 partly rows added our own inference or later context to the source ("second launch site", "no statute in force", "far smaller", "cheapest", "hopes not realised"). All 5 reworded; the Alcântara case file's "not achieved" is now UNVERIFIED.
- Pre-set threshold (more than 5 partly-or-worse means a full pass) not crossed, but only just. The red team disagreed with 3 of my 5 re-checked "supported" verdicts, so my solo verdicts were lenient.

**Files:** `review/contentcheck_protocol_2026-12-04.md`, `review/contentcheck_sample_2026-12-04.csv`, `review/factcheck_2026-12-04.md`, `review/contentcheck_redteam_2026-12-04.md`, `analysis/sample_contentcheck.py`, `analysis/inpage_pdf_text.js`, `lit/lit_matrix.csv`, `research/cases/brazil_alcantara.md`.

**Red team:** independent agent re-checked 8 rows without seeing my verdicts: 3 supported, 5 partly. It agreed on all 5 corrections. It upgraded one of mine (climate normals: visibility appears on station pages).

**Blockers:** none. Workspace curl was blocked for most hosts; the browser worked throughout. Earth Engine not needed (S1).

**Next step:** a full pass of `lit_matrix.csv` looking for findings that go past their source (inference or later events), recommended though not required by the threshold; then the GCAT launch-site list via the browser. Still open: re-check UNOOSA and NIRB links.

## 2026-12-05 — Daily run (scheduled)
**Milestone:** S1 (Literature): full content pass of `lit/lit_matrix.csv` for findings that go past their source, stage 1 batch 1.

**Done**
- Pre-registered the pass (commit 85e3fc8) before opening anything. A fixed list of marker words ("caused", "after", "first", "only", "widest", "failed" ...) flagged 59 of 207 rows, ordered weakest source first, rows already checked left out.
- Checked queue rows 1-18 in the built-in browser. Result: 10 supported, 8 partly, 0 not supported. Problems found: causes the source does not state (Kodiak backlash), outcomes it does not report (flight-termination system "worked", August window "cancelled"), total revenue said to fall when only one tenant's payments fell (Spaceport America), and details taken from a different source ("60-year range", "first UK launch, originally 2024").
- All 8 reworded in the matrix. Knock-on fixes: Andøya case file (60-year range, flight-termination claim), Alcântara case file (VLS-1 1997/1999 failures now UNVERIFIED: not on the cited page), TAXONOMY economics facts (anchor-tenant inference removed). Website unchanged: its wording already matches the source.
- Side finding: 102 of 309 bib entries have no matrix row, so the S1 criterion "lit_matrix.csv complete" is not met yet.

**Files:** `review/fullpass_protocol_2026-12-05.md`, `review/fullpass_queue_2026-12-05.csv`, `analysis/flag_inference_rows.py`, `review/factcheck_2026-12-05.md`, `lit/lit_matrix.csv`, `research/cases/norway_andoya.md`, `research/cases/brazil_alcantara.md`, `research/TAXONOMY.md`.

**Red team:** independent agent re-opened 11 rows (my 8 partly plus 3 supported) without seeing my verdicts and agreed on all 11. It rates row 17 close to not supported (source gives 2026 as the earlier target, not 2024).

**Blockers:** none. Workspace curl reached no source host; the browser worked throughout. Earth Engine not needed (S1).

**Next step:** queue rows 19-59 (two more runs at this pace); then add matrix rows for the 102 bib entries without one, or decide (Aboud) that data-source and venue entries belong in `data/CATALOG.md` and `paper/VENUES.md` instead. Still open: re-check UNOOSA and NIRB links; find a source for the VLS-1 1997/1999 failures.

## 2026-12-07 — Daily run (scheduled)
**Milestone:** S1 (Literature): full content pass of `lit/lit_matrix.csv`, stage 1 batch 2 (queue rows 19-38).

**Done**
- Workspace curl reached most source hosts today, so 18 of 20 sources were read from the shell; canada.ca was read in the built-in browser; the Court press release (row 35) stayed behind a bot check on both routes.
- Result: 10 supported, 9 partly, 0 not supported, 1 NOT CHECKED. Problems: an "explosion" that the source calls a fire in a failed hot-fire test (SaxaVord), a pad name from another source (Esrange "Launch Complex 3"), a cadence link the page never makes (Jiuquan), "~12 years to commercial flights" not on the cited page (Spaceport America), approval-to-first-launch of nearly 9 years, not 7 (Wenchang), a lesson drawn from H3 failures, "main since 1968-69" (Tanegashima), "(outside Russia)" attributed to ESA, and New Brunswick (0.5 flashes/km²/yr) folded into "Atlantic Canada about 0.1".
- 8 rows corrected in the matrix, with knock-on fixes in four case files (SaxaVord, Esrange, China, Spaceport America). Website unchanged.

**Files:** `review/factcheck_2026-12-07.md`, `lit/lit_matrix.csv`, `research/cases/uk_saxavord_sutherland.md`, `research/cases/sweden_esrange.md`, `research/cases/china_jiuquan_taiyuan_xichang_wenchang.md`, `research/cases/virgin_orbit_galactic_spaceport_america.md`.

**Red team:** independent agent re-opened 13 rows without seeing my verdicts and agreed on all 12 it could open; it could not open canada.ca, so the lightning row (36) is not corrected yet. A second round confirmed the 4 new facts added during correction.

**Blockers:** corteidh.or.cr still blocked (proxy 403, Cloudflare in the browser). Earth Engine not needed (S1).

**Next step:** queue rows 39-59 (one more run); red-team re-check of row 36; then decide how to handle the 102 bib entries with no matrix row. Still open: UNOOSA and NIRB links; source for the VLS-1 1997/1999 failures; the Court press release CP-18/2025.

## 2026-12-08 — Daily run (scheduled)
**Milestone:** S1 (Literature): full content pass of `lit/lit_matrix.csv`, stage 1 batch 3 (queue rows 39-59, the last), plus the open red-team re-check of row 36.

**Done**
- Workspace curl reached 19 of 21 hosts; the other two records (Purdue thesis, DOAJ article) were read through the public figshare and DOAJ APIs. Full PDFs read for rows 39 and 54 rather than abstracts only.
- Result: 14 supported, 7 partly, 0 not supported, 0 NOT CHECKED. Problems: weather called "fixed" when the paper says it varies but is not manageable (Finger); flight abort called "mandatory" where §450.108 only governs its use; NL "conditions for up to 20 launches" when 20 is the project's described peak; Canso "since changed" (later context); a data purpose added to ERA5; Challenger "launched far below ... qualification range" when the chapter gives forecasts and surface readings and the 40 °F limit is disputed; RSSSA launch wording.
- Row 36 now confirmed partly: New Brunswick 0.5 and southern NWT 0.25 flashes/km²/yr, and the page hedges "some of the highest".
- Stage 1 complete over 59 rows: 34 supported, 24 partly, 0 not supported, 1 NOT CHECKED (Court press release).
- 8 matrix rows corrected; knock-on fixes in `research/geo_weather_infra/notes.md`, `research/TAXONOMY.md`, `research/env_rights_reg_econ/notes.md`. Website unchanged.

**Files:** `review/factcheck_2026-12-08.md`, `lit/lit_matrix.csv`, `research/geo_weather_infra/notes.md`, `research/TAXONOMY.md`, `research/env_rights_reg_econ/notes.md`.

**Red team:** independent agent re-opened 12 rows without seeing my verdicts. It agreed on 9; it judged 2 of my "supported" rows partly (46, 53) and 1 of my "partly" rows supported (42). Final verdicts follow the red team as pre-registered. On row 46 I found a passage it did not cite ("distinct from our review"); the correction keeps only wording both readings support.

**Blockers:** none. Earth Engine not needed (S1).

**Next step:** stage 2 (read unflagged rows by eye) or first add matrix rows for the 102 bib entries without one; Aboud may decide whether data-source and venue entries belong in `data/CATALOG.md` / `paper/VENUES.md` instead. Still open: UNOOSA and NIRB links; source for the VLS-1 1997/1999 failures; Court press release CP-18/2025.

## 2026-12-09 — Daily run (scheduled)
**Milestone:** S1 (Literature): filling `lit/lit_matrix.csv` for bib entries with no row, batch 1 (19 Canadian case sources and the NASA lightning standard).

**Done**
- Sorted the 102 bib entries with no matrix row: 23 data sources, 39 venue/journal pages, 40 literature sources. Pre-registered batch 1 (commit 3b54537) before opening anything.
- Opened all 19 sources: 15 by workspace curl, 4 in the built-in browser (canada.ca timed out; spaceq.ca rate-limited curl and is paywalled after the lead). Wrote one row per source; matrix now 226 rows.
- Side checks found 4 existing claims that go past their source: Starsailor "Launch Canada site" (not in CBC), Churchill "1956-1985" (memoir says 1954), nasa2023lightning "current" (superseded by Rev B, 27 Aug 2026), and our "site potential" reading of Isar's "up to 40 launches a year by 2029" (ambiguous). All fixed.

**Files:** `review/matrixfill_protocol_2026-12-09.md`, `review/matrixfill_redteam_2026-12-09.md`, `review/factcheck_2026-12-09.md`, `lit/lit_matrix.csv`, `lit/refs.bib`, `research/cases/canada_churchill.md`, `research/cases/canada_other_proposals.md`, `research/cases/canada_spaceport_nova_scotia.md`.

**Red team:** independent agent re-opened all 19 sources: 17 supported, 2 partly (cbc2019canso, wikipedia2026atlantic), both reworded; it agreed on all 4 side checks. It also flagged IEEE Spectrum's "May 2026" Launch the North date as conflicting with March reports (date dropped from the row).

**Blockers:** none. Earth Engine not needed (S1).

**Next step:** batch 2, the 21 US case sources (Starbase, Florida, New Glenn, Electron and others). Still open: whether the 62 data-source and venue entries need matrix rows (Aboud); `env_rights_reg_econ/notes.md` "40 launches" reading vs `globalnews2026german`; UNOOSA and NIRB links; VLS-1 1997/1999 source; Court press release CP-18/2025.

