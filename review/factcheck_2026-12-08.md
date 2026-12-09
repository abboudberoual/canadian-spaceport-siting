# Full content pass, stage 1, batch 3: results (2026-12-08)

Protocol: `review/fullpass_protocol_2026-12-05.md` (committed in 85e3fc8 before any source was opened).
Queue: `review/fullpass_queue_2026-12-05.csv` (59 rows). Batches 1-2: `review/factcheck_2026-12-05.md`,
`review/factcheck_2026-12-07.md`. Today: queue rows 39-59 (the last batch), plus the red-team re-check of
row 36 left open on 2026-12-07. Stage 1 is now complete.

## How sources were opened
Workspace `curl` reached 19 of 21 hosts; text extracted locally (BeautifulSoup for HTML, pypdf for PDF).
For two abstract pages that only give the abstract, the full PDFs were also read from the shell: row 39
(atlantis-press.com/article/125922564.pdf, sha256 164ba20f…) and row 54 (arxiv.org/pdf/2210.02188, sha256 e0ffe5e5…).
Two hosts refused the shell, so the same records were read through their public APIs:
- Row 41 (hammer.purdue.edu, JavaScript challenge): figshare API `api.figshare.com/v2/articles/28557533` (same record, full abstract).
- Row 56 (doaj.org, bot check): DOAJ API `doaj.org/api/articles/969d108383004e9ea802d32c4a47c964` (same record, abstract).
Row 36 (canada.ca) was re-checked by the red team in the built-in browser on Aboud's computer.

## Verdicts
Red team: a fresh-context agent re-opened 12 rows without seeing my verdicts: my 6 partly rows, every third of my
15 supported rows (41, 46, 53, 56, 59), and row 36. Final = red team where it re-checked, otherwise mine.

| n | key | mine | red team | final | what the source does not support |
|---|---|---|---|---|---|
| 39 | perwitasari2019indonesia | supported | | supported | PDF: technical requirement 0.43; Dropzone / Flight Trajectory ranked 1 (21%). |
| 40 | roeder2006survey | supported | | supported | LLCC caused nearly 5% of launches to scrub and delayed 35%; scrub cost $150,000 to over $1,000,000. |
| 41 | alkhaleefah2025proposed | supported | supported | supported | Workforce, transportation and utility access "consistently emerge as major drivers". |
| 42 | cordova2011use | partly | supported | supported | Source says the approach "has the potential to" do this; red team judged "can" a fair rendering. No change. |
| 43 | faa2025debris | supported | | supported | AHAs sized so aircraft impact probability does not exceed one in a million; DRA activated after a confirmed malfunction. |
| 44 | finger2010spaceport | partly | partly | **partly** | Weather is not "fixed": the paper says meteorological conditions vary but are not manageable. Capacity clause: the paper says capacity of most spaceports is "many times" actual throughput (red team thought "far exceeds" overstated; I read that sentence in the Throughput section, so the clause is kept in source wording). |
| 45 | taylor2002exploring | supported | | supported | 1956 start; closed 1985 after the 1984 NRC budget cuts; Akjuit Aerospace (1992) shut down for lack of funds. |
| 46 | gac2022independent | supported | partly | **partly** | Cost half supported. Red team: the review lists TC as regulating launch inside a governance patchwork, not as a separate matter. Note: I found the review calling launch regulation "distinct from our review" (section 4.3), so the disagreement is about wording; the correction keeps only what both readings support. |
| 47 | ecmwfndera5b | partly | partly | **partly** | "enable upper-air availability climatologies" is our purpose, not the page's. |
| 48 | faa2026flight | partly | partly | **partly** | §450.108 does not say flight abort is "mandatory"; it applies where flight abort is used as a hazard control. "stricter" not stated. Thresholds correct. |
| 49 | faa2026launch | supported | | supported | At least one vehicle type flown safely from each launch point, collective Ec ≤ 1e-4. |
| 50 | faa2026launchcorridor | supported | | supported | 5000 nm or where the IIP leaves Earth (whichever is shorter); debris ballistic coefficient ≥ 3 psf from non-nominal flight. |
| 51 | nl2025st | partly | partly | **partly** | 44 days confirmed (5 Nov to 19 Dec 2025). The 20 launches/yr is the project description's estimated peak, not a release condition. |
| 52 | nse2019canso | partly | partly | **partly** | "since changed" is later context, not on the page (which gives the Yuzhnoye vehicle and at most 8 launches/yr). |
| 53 | rogers1986report | supported | partly | **partly** | The chapter gives a forecast (about 26 °F) and booster surface readings (25 °F and 8 °F), not a recorded launch temperature; the 40 °F qualification is disputed in testimony (40 °F said to be propellant bulk temperature). |
| 54 | byers2022unnecessary | supported | | supported | Over 1,500 rocket bodies deorbited 1992-2022, "we estimate that over 70%" uncontrolled; risk weighted toward the equator. |
| 55 | dachyar2018spaceport | supported | | supported | Biak first, Morotai second. |
| 56 | ilhan2022spaceport | supported | supported | supported | Spherical fuzzy AHP-VIKOR; 20 criteria; technical requirements, cost & economy, infrastructure. |
| 57 | oz2022decision | supported | | supported | Technical 0.5417 highest primary; weather condition 0.0625, lowest in the safety group. |
| 58 | ross2014radiative | supported | | supported | 16 ± 8 mW m⁻²; BC 70%, alumina 28% with net positive forcing. |
| 59 | uscongress2024payment | supported | supported | supported | Up to $1.5 billion plus inflation after 1 Jan 1989 above insurance, to the extent provided in an appropriation law. |

Row 36 (`eccndlightning`), re-check carried from 2026-12-07: red team (browser) **partly**, now confirmed. Values seen
(flashes/km²/yr, 1999-2018): New Brunswick 0.5; PEI, Nova Scotia, Newfoundland and Labrador 0.1; Yukon 0.1;
NWT south 0.25 (small areas 0.5); NWT northeast 0.1; Nunavut 0.1; SW Ontario 2.1 (small areas 3.0+). The page says
"some of the highest", a hedge the finding dropped.

**Totals (rows 39-59):** 14 supported, 7 partly (all confirmed by the red team), 0 not supported, 0 NOT CHECKED.
**Stage 1 final (rows 1-59):** 34 supported, 24 partly, 0 not supported, 1 NOT CHECKED (row 35, Court press release).
My solo verdicts disagreed with the red team on 3 of 12 re-checked rows (2 too lenient, 1 too strict).

## Corrections made (only where the red team agreed the row is partly)
- `lit/lit_matrix.csv`: rows 36, 44, 46, 47, 48, 51, 52, 53 reworded to what the sources say.
- `research/geo_weather_infra/notes.md`: Finger weather wording; lightning hedge plus New Brunswick 0.5 and southern
  NWT 0.25; Challenger qualification range marked as disputed.
- `research/TAXONOMY.md`: lightning values for New Brunswick and southern NWT; NL "conditions for up to 20 launches"
  now says the 20 is the project's described peak, not a condition.
- `research/env_rights_reg_econ/notes.md`: RSSSA launch wording narrowed to what the review says.
- Website (`docs/`): unchanged; none of these rows is cited there.

## Not done / next
- Stage 2 of the protocol: read the unflagged rows by eye (the marker list misses inference without marker words).
- 102 bib entries still have no matrix row (S1 "lit_matrix complete" criterion).
