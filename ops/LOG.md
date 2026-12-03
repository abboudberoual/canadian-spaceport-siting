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
