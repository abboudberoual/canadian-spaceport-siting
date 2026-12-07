# Full content pass, stage 1, batch 2: results (2026-12-07)

Protocol: `review/fullpass_protocol_2026-12-05.md` (committed in 85e3fc8 before any source was opened).
Queue: `review/fullpass_queue_2026-12-05.csv` (59 rows). Batch 1 (rows 1-18): `review/factcheck_2026-12-05.md`.
Today: queue rows 19-38. Rows 39-59 carry to the next run.

## How sources were opened
Workspace `curl` reached most hosts today (first time in several runs). 18 of 20 sources were downloaded with
curl and their text extracted locally (BeautifulSoup for HTML, pypdf for the FAA PDF). Two failed from the shell:
- Row 36 (canada.ca): connection failure from the shell; opened in the built-in browser, including the page's
  collapsible "Detailed table" sections.
- Row 35 (corteidh.or.cr): proxy 403 from the shell and a Cloudflare bot check in the browser (not bypassed).
  A secondary summary was opened instead: SCJN *Reporte sobre la Magistratura en el Mundo*, 14 March 2025
  (https://www.scjn.gob.mx/sites/default/files/reporte_magistratura_mundo/documento/2025-03/14%20DE%20MARZO%20DE%202025.pdf,
  sha256 46c3593e…a36f). It confirms responsibility and the State's partial acknowledgement, but says the judgment
  was notified "hoy" in a report dated 14 March, and does not give the 21 November 2024 judgment date. The press
  release itself stays **NOT CHECKED**.

## Verdicts
Red team: a fresh-context agent re-opened 13 rows without seeing my verdicts: my 9 partly rows, the NOT CHECKED
row 35, and every third of my 10 supported rows (rows 22, 28, 34). Final = red team where it re-checked, otherwise mine.

| n | key | mine | red team | final | what the source does not support |
|---|---|---|---|---|---|
| 19 | riotimes2025brazil | supported | | supported | Two postponements of the first commercial orbital attempt; agency framed it as a service contract with minimal return to the state. Note: the article says it was produced by the outlet's automated AI newsroom (quality 1 is right). |
| 20 | shetnews2024safety | partly | partly | **partly** | No "explosion": the page describes a failed hot-fire test that caught fire. The MP "called on" operators to share findings (red team: "demanded" overstates). |
| 21 | spacecom2023esrange | supported | | supported | Inaugurated 13 Jan 2023; first satellite launch possibly late 2023. |
| 22 | spacecom2026isar | supported | supported | supported | 5 Sep 2026 orbit; Isar's Sep 2025 findings (vent valve, loss of attitude control). |
| 23 | ssc2023world | partly | partly | **partly** | "Launch Complex 3" is not in the SSC release, which says "Spaceport Esrange". |
| 24 | wikipedia2025spaceflight | supported | | supported | "By spaceport" table gives launches, successes and failures per site. |
| 25 | wikipedia2026jiuquan | partly | partly | **partly** | No 2025 cadence figure and no link between commercial pads and cadence on the page. |
| 26 | wikipedia2026sdsc | supported | | supported | Second pad built 2005 to allow multiple launches a year; AgniKul private pad (2022). |
| 27 | wikipedia2026spaceport | partly | partly | **partly** | $209M supported; "waited about 12 years for commercial flights" not on the page, which records UP Aerospace commercial activity from 2006. |
| 28 | wikipedia2026vostochny | supported | supported | supported | Reduce dependency on Baikonur; US$7.5bn by July 2016 with overruns; seven planned pads, two active. |
| 29 | wikipedia2026wenchang | partly | partly | **partly** | Approval 22 Sep 2007 to first launch 25 Jun 2016 is nearly nine years, not seven. |
| 30 | wikipedia2026h3 | partly | partly | **partly** | Failures (Mar 2023, Dec 2025) supported; "show how a single new vehicle's reliability drives a state site's cadence" is our interpretation. |
| 31 | wikipedia2026taiyuan | supported | | supported | 1,500 m altitude; primarily sun-synchronous launches; in Shanxi ("inland" read from location, not stated). |
| 32 | wikipedia2026tanegashima | partly | partly | **partly** | Page says "primary spaceport" now; "main ... since 1968-69" not stated. |
| 33 | caa2025uks | supported | | supported | First vertical launch licence 16 Jan 2025; spaceport licence the previous December, range control licence April 2024. |
| 34 | caanorway2025first | supported | supported | supported | Norwegian Space Act and FAA Part 450 as a standard; permit valid for the maiden flight only. |
| 35 | corteidh2025press | NOT CHECKED | NOT CHECKED | **NOT CHECKED** | Press release behind a bot check on both routes. Secondary summary (above) partly corroborates. |
| 36 | eccndlightning | partly | NOT CHECKED | **partly (not confirmed)** | Tables give 0.1 for Nova Scotia, PEI and Newfoundland and Labrador but **0.5 for New Brunswick**, so "about 0.1 in Atlantic Canada" is too broad. "Highest in SW Ontario" fits the tables (2.1, small areas 3.0+). Red team could not open canada.ca from the shell. |
| 37 | esa2026isar | partly | partly | **partly** | "(outside Russia)" is not on the ESA page; it comes from `spacecom2026isar`. |
| 38 | faa2024pacific | supported | | supported | 59°-110° inclinations; surrounded by ocean; first FAA-licensed spaceport not co-located on a federal range. |

**Totals (rows 19-38):** 10 supported, 9 partly (8 confirmed by the red team, 1 unconfirmed), 0 not supported, 1 NOT CHECKED.
**Running total (rows 1-38):** 20 supported, 17 partly, 0 not supported, 1 NOT CHECKED.

## Corrections made (only where the red team agreed)
- `lit/lit_matrix.csv`: rows 20, 23, 25, 27, 29, 30, 32, 37 reworded to what the sources say.
- `research/cases/uk_saxavord_sutherland.md`: "explosion" → hot-fire test fire; "demanded" → "called for".
- `research/cases/sweden_esrange.md`: "Launch Complex 3" now attributed to `wikipedia2026esrange` only.
- `research/cases/china_jiuquan_taiyuan_xichang_wenchang.md`: the Jiuquan "surge" causation claim split into two
  facts plus a labelled opinion; Wenchang "~7 years" corrected to nearly 9.
- `research/cases/virgin_orbit_galactic_spaceport_america.md`: the "~12 years" lesson now shows its two dates and
  sources and is labelled an estimate; notes earlier UP Aerospace flights.

New facts added during correction, checked by the red team in a second round (all **supported**): Jiuquan
34 orbital launches in 2025, 31 successful (`wikipedia2025spaceflight`); Wenchang construction complete by
October 2014; Spaceport America deemed ready for operations in August 2019, UP Aerospace launches before 2019;
Jiuquan part of a PLA base with commercial pads beside Long March pads.

## Not corrected
- Row 36 (`eccndlightning`): my partly verdict was not confirmed (red team could not open the page), so per
  protocol the matrix row is unchanged. It goes back to the red team next run. Downstream text in
  `research/TAXONOMY.md` and `research/geo_weather_infra/notes.md` already lists only NS, PEI and NL at 0.1, so
  it is consistent with the tables.
- Row 35: `research/TAXONOMY.md` (rights facts) still cites `corteidh2025press` for the 2024-11-21 / 2025-03-13
  dates; these stay unconfirmed until the press release or judgment is opened.
- `docs/`: unchanged. Its Andøya wording ("outside Russia") already rests on both ESA and space.com.

## Observations
- 9 of 20 partly (45%), close to batch 1 (8 of 18). Same pattern: added causes or lessons (rows 25, 30), details
  from another source (23, 37), arithmetic or wording drift (29, 32, 20).
- The red team agreed with every verdict it could check (12 of 12).
