# Link repair, 1 December 2026 (milestone S1, follow-up to `factcheck_2026-12-01.md`)

The link check earlier today found 8 dead references. Each one was re-checked in the built-in browser on
Aboud's computer (direct navigation plus same-origin `fetch` for the HTTP status). An archived copy of each
old URL was looked up with the Internet Archive availability API (`archive.org/wayback/available`). The API
reported a snapshot with status 200 for all 8. **The snapshot pages themselves were not opened.**

## What was found and done (Fact unless marked)
| Key | Cause | Fix in `lit/refs.bib` | Cited claims still OK? |
|---|---|---|---|
| `spacex2025falcon` | File moved from `/media/` to `/assets/media/`, same file name (version dated 2025-05-09) | New URL; archive link added | Same file name, so the text is presumably the same. **Not re-read** (in-page PDF text extraction was refused). |
| `aac2026annual` | Moved: the old wp-content URL returns 404. The post at akaerospace.com/updates/2025annualreport links to `akaerospace.com/s/AAC-2025-Annual-Report-Digital.pdf` | New URL; archive link added | The new link redirects to a Squarespace PDF (200, application/pdf, 4.0 MB). **Not re-read.** |
| `tc2026dah` | Superseded: NAV CANADA replaced the DAH issue of 2026-09-03 with the issue of 2026-10-29 | URL now points to the archived copy of the issue that was cited; current issue noted | Not cited anywhere in the repo. |
| `nga2012world` | Host outage: during the check, 119 of 120 links on the UNOOSA home page returned 404 | URL kept; archive link added; marked for re-check | Yes. The WGS 84 constants are standard values; no change needed. |
| `unoosa2020status` | Same UNOOSA outage | Same as above | Re-check when UNOOSA is back |
| `unoosa2026notifications` | Same UNOOSA outage | Same as above | Re-check when UNOOSA is back |
| `nirb2026projects` | Host outage: the NIRB home page shows a "temporarily unavailable" notice | URL kept; archive link added; marked for re-check | Re-check when NIRB is back. A possible legal fallback is the Nunavut Planning and Project Assessment Act at laws-lois.justice.gc.ca/eng/acts/N-28.75/ (found in search results, not opened today). |
| `socioambiental2024historic` | Article removed: 404 while the rest of socioambiental.org loads | URL kept; archive link added | **Should be re-sourced** to the Court judgment (`corteidh2024quilombola`, already in the bibliography) or to ISA's summary PDF (loads, 200). The "312 families / 32 communities" figure and the reparations details need to be found in one of those sources. |

**Summary.** 2 references repaired with new live URLs. 1 reference (uncited) now points to its archived
issue. 4 references are hit by temporary host outages (UNOOSA, NIRB). 1 reference was removed by its
publisher and needs a new source. No reference was deleted. Website (`docs/`) not affected.

## Red-team verdict (independent fresh-context agent, built-in browser + WebFetch)
| Claim | Verdict |
|---|---|
| SpaceX moved (old 404, new 200 PDF) | **Confirmed, with a caveat.** The browser got 404 at the old URL, but WebFetch returned the PDF text from the old URL. That may be a cache or a redirect. Either way the new URL works. |
| AAC landing page and new link | **Mostly confirmed.** The old URL is 404 and the landing page links to the `/s/` URL. The agent could not follow the cross-domain redirect; the main run did (200 PDF). |
| NAV CANADA DAH superseded | **Confirmed.** |
| UNOOSA outage | **Confirmed, and worse than stated.** By the agent's check the UNOOSA home page itself also returned 404. |
| NIRB outage | **Confirmed.** |
| Socioambiental article removed, summary PDF live | **Confirmed.** The agent could not test the `www.` variant cross-origin. |

Nothing here goes to `docs/`. These are link statuses, not content claims.
