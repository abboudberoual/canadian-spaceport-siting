# Content check of resolving references: results (2026-12-04)

Protocol: `review/contentcheck_protocol_2026-12-04.md` (committed before the sample was drawn).
Sample: `review/contentcheck_sample_2026-12-04.csv` (20 of 194, seed 20261204, `analysis/sample_contentcheck.py`).
Red team: `review/contentcheck_redteam_2026-12-04.md` (fresh-context agent, 8 rows: the 3 I marked partly plus
5 of my "supported" rows drawn with the same seed; it was not told my verdicts).

## How sources were opened
Workspace `curl` failed for 18 of 20 (proxy) and open.canada.ca returned a "Request Rejected" page to me (the red
team later got the real page). All 20 were then read in the built-in browser. PDFs (rows 4, 6, 9, 11) were turned
into text in the page with `analysis/inpage_pdf_text.js` (browser's own DecompressionStream and the fonts' ToUnicode
maps; two bugs fixed today: `endstream` was matched as `stream`, and multi-character CMap targets crashed it).
The SCC judgment (row 13) was read from the court's HTML page (`/en/item/2189/index.do`) instead of the PDF.
No WebSearch or WebFetch was needed. All 20 checked; none NOT CHECKED.

## Verdicts
Final = red-team verdict where it re-checked the row (it was stricter), otherwise mine.

| n | key | mine | red team | final | note |
|---|---|---|---|---|---|
| 1 | wikipedia2026wallops | supported | partly | **partly** | "second launch site" and "state-run" not on the page. Row reworded. |
| 2 | parl2026c28 | supported | partly | **partly** | "no launch statute in force" is an inference. Row reworded to what LEGISinfo shows. |
| 3 | acoa2026historic | supported | | supported | IOC by end of 2026 and 90% of lease funds spent in Canada, Canso named. |
| 4 | larson2018protecting | supported | partly | **partly** | "far smaller" applies to corridors, not the real-time volumes; 1e-6 was one experiment. Row reworded. |
| 5 | cbs2023sweden | supported | | supported | About 9 miles (~14.5 km) into Norway, April 2023, Esrange. |
| 6 | faa2000expected | supported | supported | supported | Ec = sum of P x Ac x Dp; census block groups to 100 nmi, 1° grid beyond (AC 431.35-1). |
| 7 | ecc2023lightning | supported | | supported | 2.5 km grid every 10 min; coverage from 2023-01-30. The page describes a real-time feed; whether an archive is kept is not stated. |
| 8 | cirnac2026impact | supported | | supported | Nunavut Agreement and NuPPAA; NIRB review up to 400 days. The page is written for mining projects. |
| 9 | rocketlabndelectron | supported | | supported | Pads A and B at LC-1, FAA-licensed, up to 120 launches/yr, Chatham Islands downrange facility (guide v7.0, Nov 2022). |
| 10 | scotsmanndsutherland | supported | | supported | HIE bought the assets from the liquidated Orbex subsidiary; Orbex entered administration in February. |
| 11 | martinezsanchez2005performance | partly | partly | **partly** | Plane change = latitude, done at apogee, but the lecture shows splitting a small part earlier saves a little, so not "cheapest". Row reworded. |
| 12 | eccndcanadian | partly | supported | supported | Index page lists periods only; a 1991-2020 station page (Halifax Stanfield) has temperature, precipitation, wind and visibility. Not every station has every element. |
| 13 | scc2004haida | supported | | supported | Duty arises on real or constructive knowledge; scope proportionate to claim strength and impact; no veto. |
| 14 | wikipedia2024spaceflight | supported | | supported | Orbital launch statistics by site table present. |
| 15 | ivandnew | supported | | supported | European access after Russian sites closed; Space Activities Act from the 1980s needs replacing. |
| 16 | alaskapublic2026rocketlab | supported | | supported | At least 12 suborbital launches plus an option for 6 more, US Air Force, $266 m. |
| 17 | unavndbrazil | partly | partly | **partly** | "have not been realised" is not in the 2019 article. Row reworded; same wording fixed in the Alcântara case file. |
| 18 | caanorway2025report | supported | | supported | Not enough information to assess risk; flight safety analysis needed; permission under the Aviation Act. |
| 19 | statcan2022profile | supported | supported | supported | Labour, commuting, housing releases; down to dissemination areas. |
| 20 | eccndice | supported | | supported | Gulf seasons Dec–Apr/May; Labrador to end June. "Winter-only" is loose for the Northeast Gulf (to early May). |

**Totals (final):** 15 supported, 5 partly, 0 not supported, 0 not checked (20 checked).

## Against the pre-stated threshold
Threshold: full content pass if > 2 not supported or > 5 partly-or-worse. Result: 0 and 5, so the threshold is
**not crossed**, but only just.

**Observation (not a change to the protocol):** on the 5 "supported" rows the red team re-checked, it disagreed
with me on 3. My single-checker verdicts were lenient about inferences and loose qualifiers. If the same leniency
applies to the 12 rows only I checked, the real partly rate is probably above the threshold. The common pattern is
a finding that adds our own inference or later context ("not realised", "no statute in force", "cheapest") to what
the source says. Opinion: a full pass of the matrix looking for exactly that pattern is worth doing before S1 is
marked done.

## Corrections made
- `lit/lit_matrix.csv`: findings for rows 1, 2, 4, 11, 17 reworded to what the sources say (red team agreed on all 5).
- `research/cases/brazil_alcantara.md`: "aspirational, not achieved" → outcome UNVERIFIED (not stated in `unavndbrazil`).
- Not changed: the older `lit_matrix_fragment.csv` files under `research/` still have the old wording; `lit/lit_matrix.csv` is the canonical copy.
- Nothing goes to `docs/` from this check.
