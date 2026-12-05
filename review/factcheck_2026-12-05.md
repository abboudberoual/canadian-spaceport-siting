# Full content pass, stage 1, batch 1: results (2026-12-05)

Protocol: `review/fullpass_protocol_2026-12-05.md` (committed in 85e3fc8 before any source was opened).
Queue: `review/fullpass_queue_2026-12-05.csv` (59 rows flagged by `analysis/flag_inference_rows.py`).
Today: queue rows 1-18 (all trade press, wiki or company pages, quality 1). Rows 19-59 carry to the next run.

## How sources were opened
Workspace `curl` returned no connection (000) for every host tried, so all 18 were read in the built-in browser
(get_page_text, or the page's `<p>` text where a paywall overlay hid it). No WebSearch or WebFetch. None NOT CHECKED.

## Verdicts
Red team: a fresh-context agent re-opened 11 rows (my 8 partly plus every third of my 10 supported: rows 7, 12, 16),
without seeing my verdicts. It agreed on all 11. Final = red team where it re-checked, otherwise mine.

| n | key | mine | red team | final | what the source does not support |
|---|---|---|---|---|---|
| 1 | alaskapublic2022commercial | partly | partly | **partly** | Causation: the article reports complaints and the 6 Oct 2022 suspension of the land-use renewal, but never says the one caused the other. |
| 2 | australianaviation2024ela | supported | | supported | Dec 2024 announcement; the delayed lease was for an expansion, per ELA's statement. |
| 3 | boucher2026canadian | supported | | supported | TSA unsigned (5 Oct 2026) and needed before US-origin rockets fly from Spaceport Nova Scotia. |
| 4 | dammassa2026spaceport | partly | partly | **partly** | Total revenue did not fall (other customers grew; FY2027 projected higher). Only Virgin Galactic's payments fell. "Stranded-asset risk" is our inference. |
| 5 | globalnews2019canso | partly | partly | **partly** | Wildlife gets a protection plan, not monitoring. |
| 6 | highnorthnews2023norway | partly | partly | **partly** | "Existing 60-year range" not in the article (a caption gives the parent company 60+ years of aerospace experience). |
| 7 | mls2026spaceport | supported | supported | supported | 45.3°N, 45°/90°/98°, first orbital launch targeted late 2027. |
| 8 | nasaspaceflight2016kodiak | supported | | supported | Terminated at T+4 s; IPF and pads 1-2 heavily damaged; no injuries. |
| 9 | nasaspaceflight2025isar | partly | partly | **partly** | Article does not say the flight-termination system worked; pad only "appears" intact. |
| 10 | wikipedia2026alcantara | partly | partly | **partly** | Relocation was 1980 but construction began 1982; the page does not show Brazil's own orbital attempts failing (its one listed orbital failure is Korea's Innospace HANBIT-Nano). |
| 11 | wikipedia2026psca | supported | | supported | Launch table has 9 orbital attempts 2001-2023; site closed two years after the 2014 failure. |
| 12 | aac2026spaceports | supported | supported | supported | Company claims the largest azimuth range of any US spaceport, 59°-110°. |
| 13 | advancedtv2026rocket | partly | partly | **partly** | Article says the launch is "on hold" with September possible, not that the August window was cancelled (that is in `newspaceeconomy2026rfa`). |
| 14 | gpb2022voters | supported | | supported | Referendum (unofficial returns) denied the 4,000-acre purchase; decade and $10.3M; debris/safety concerns. |
| 15 | illdefinedspace2025global | supported | | supported | Florida 31 (2021) to 109 (2025). |
| 16 | mls2026regulatory | supported | supported | supported | Headline claim; no clearances named. Thin evidence. |
| 17 | newspaceeconomy2026rfa | partly | partly | **partly** | Source says nothing about "first UK vertical orbital launch" or a 2024 plan; the earlier target was 2026 (red team: close to not supported). |
| 18 | orbiterwiki2026launch | supported | | supported | Rotating-frame azimuth subtracts Earth's rotation velocity. |

**Totals:** 10 supported, 8 partly, 0 not supported, 0 not checked (18 checked).

## Corrections made (all agreed by the red team)
- `lit/lit_matrix.csv`: the 8 partly findings reworded to what the sources say.
- `research/cases/norway_andoya.md`: "60-year range operator" and "flight-termination system worked" removed (injuries claim also not in source, marked UNVERIFIED).
- `research/cases/brazil_alcantara.md`: VLS-1 1997/1999 orbital failures marked UNVERIFIED (not on the cited page); "three orbital failures" replaced by what the launch table shows.
- `research/TAXONOMY.md` (economics facts): "depends on one anchor tenant" removed; fee cut kept, growth of other revenue added.
- Not changed: `docs/` (its Spaceport America wording already matches the source); older `lit_matrix_fragment.csv` copies.

## Observations (not changes to the protocol)
- 8 of 18 partly (44%), against 5 of 20 in the random sample on 2026-12-04. The marker queue concentrates the
  problem, as intended, and starts with the weakest sources, so this rate should not be read as the matrix-wide rate.
- Same pattern as before: added causes ("caused", "made the operator"), added outcomes ("cancelled", "worked"),
  and details carried over from a different source (rows 6, 13, 17).
- Side finding: 102 of 309 references in `lit/refs.bib` have no row in `lit/lit_matrix.csv` (mostly data sources,
  venue pages and recent news added after Session 1). PLAN S1 says the matrix must be "complete".
