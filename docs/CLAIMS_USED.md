# Claims used on the website (v0, 29 November 2026)

Every factual sentence on `docs/index.html` and `docs/map.html`, with its source. Claim IDs refer to `review/factcheck_2026-11-29.md`.
- **CONFIRMED** claims are used as written. **CORRECTED** claims are used only in the corrected wording, or a shorter subset of it.
- **PLAN** = the project's own plan or method description (README.md, PLAN.md, HYPOTHESIS.md, analysis/METHOD.md, research/TAXONOMY.md). It describes what we intend to do, not a finding.
- **COUNT** = a count of our own files, done on 2026-11-29.
- **LESSON** = our one-line reading of the facts on the same card. Each lesson adds no new number or date.

## Hero
| Sentence | Source |
|---|---|
| Phase 1: literature and data. No siting results yet. | PLAN (README status) |
| Aboud Beroual, aerospace engineering, Concordia University, Montréal | PLAN (README author line) |
| Hero caption: illustration, not a result; fans from a generic east-coast point; map data Natural Earth | figures/CREDITS.md, analysis/make_hero.py |

## The question
| Sentence | Source |
|---|---|
| Canada has satellites, customers and allies who want launches, but it has had no orbital launch site in operation. | PLAN (README "The question"); consistent with C18 (no orbital launch from Canso) |
| Different orbits need different places (polar/SSO, mid-inclination, GTO, suborbital, engine test). | PLAN (README, TAXONOMY orbit classes) |
| Every factor comes from the literature, every dataset is open, every weight can be changed. | PLAN (README) |
| 308 references, each with a checked DOI or web link. | COUNT (`grep -c '^@' lit/refs.bib` = 308); README ("DOI/URL checked") |
| 69 siting factors in 10 groups. | COUNT (summary table in research/TAXONOMY.md) |
| 22 case-study files. | COUNT (`ls research/cases/*.md` = 22) |

## Why latitude matters
| Sentence | Source |
|---|---|
| A due-east launch gains free speed from Earth's rotation; it shrinks away from the equator. | C1 (physics, explained in plain words) |
| Latitude sets the lowest inclination reachable by direct ascent. | C2 |
| About 465 m/s at the equator, 329 m/s at 45°, 233 m/s at 60° (spherical approximation). | C1 CONFIRMED |
| The Canadian mainland spans about 42–72°N. | C4 CONFIRMED |
| cos i = cos φ · sin Az; due east gives the lowest inclination, equal to the latitude (direct ascent). | C2 CONFIRMED |
| Sun-synchronous orbits sit at about 96–99°, computed from the J2 formula. | C3 CONFIRMED (computed) |

## Where Canada stands today (as of 29 November 2026)
| Sentence | Source |
|---|---|
| 20 Jan 2023: TC interim approach, case-by-case authorisation under existing law, expected to last about three years. | C9 CONFIRMED (with the added "about three years") |
| Its draft application requirements name the Aeronautics Act as the basis. | C9 note (foreword of the TC draft) |
| 2 Aug 2024: TSA negotiations concluded; unsigned and not in force as of 5 Oct 2026. | C12 CONFIRMED |
| 30 Apr 2025: TC draft application requirements v0.4 use the same risk limits as 14 CFR §450.101; public, per launch: collective 1×10⁻⁴ expected casualties, individual 1×10⁻⁶. | C8 CONFIRMED; C6 CONFIRMED |
| Budget 2025: National Defence $182.6M over three years for space launch. | C15 CONFIRMED |
| 17 Feb 2026: Defence Industrial Strategy lists space launch under "Space", one of its key sovereign capabilities. | C16 CONFIRMED (worded with the nuance in the note) |
| 25 Feb – 13 Apr 2026: TC public consultation. | C11 CONFIRMED |
| 16 Mar 2026: federal government announces 10-year, $200M agreement for DND to lease a dedicated pad at Spaceport Nova Scotia near Canso; IOC by end-2026; 90% Canadian spend. | C14 CORRECTED (corrected wording) |
| 21 Apr 2026: Bill C-28 first reading. | C10 CONFIRMED |
| 7 Jul 2026: Isar Aerospace signs a 10-year facilities-usage agreement at Spaceport Nova Scotia. | C17 CORRECTED (subset of corrected wording) |
| 21 Oct 2026: DND announces 10-year, $20M agreement with NordSpace. | C20 note (confirmed part) |
| 26 Nov 2026: C-28 second reading 196–130, referred to the transport committee. | C10 CONFIRMED |
| No launch law in force as of 29 Nov 2026. | C9 CONFIRMED |
| Spaceports are not on the Physical Activities Regulations list. | C13 CONFIRMED |

## Factor taxonomy
| Sentence | Source |
|---|---|
| Group names, factor names, number of factors per group, and mask / scored / context counts. | COUNT and PLAN (research/TAXONOMY.md summary table; a factor whose role contains EXCLUDE counts as mask, one containing SCORE and not starting with CONTEXT as scored, one starting with CONTEXT as context) |
| Roles are proposals and may change before the method is frozen. | PLAN (TAXONOMY "Opinion of the synthesis"; HYPOTHESIS freeze rule) |

## Case studies
| Card sentence | Source |
|---|---|
| Spaceport Nova Scotia: three suborbital launches, no orbital; orbital readiness reported for Q1 2028 (operator page says late 2027); 2019 plan was a first launch in 2021. | C18 CONFIRMED |
| 2019 provincial approval covered a Ukrainian medium-class vehicle, the Cyclone-4M, at most 8 launches/yr. | C19 CORRECTED (subset of corrected wording) |
| Operator Maritime Launch Services. | C17 source title / C14 (MLS) |
| NordSpace: EA released in 44 days for an estimated peak of 20 launches/yr. | C20 CORRECTED (confirmed parts) |
| 29 Aug 2025 attempt, final day of the authorization, halted at ignition by misfire detection; new authorization needed. | C20 CORRECTED (corrected wording) |
| Churchill: first launch Oct 1956; IGY 1957–58; regular operations ended 1985 after 1984 NRC budget cut; NASA launched 1988; Akjuit failed for lack of funds. | C21 CONFIRMED (">3,500 launches" deliberately not used) |
| No current proposals found in MB/Churchill, SK, NU, Goose Bay or QC in searches to 29 Nov 2026. | C22 CONFIRMED (with the required wording) |
| Andøya: Isar's first attempt failed 30 Mar 2025; 5 Sep 2026 first orbital launch from continental Europe outside Russia. | C23 CONFIRMED (safer wording) |
| CAA Norway assessed the first permit under the Norwegian Space Act using FAA Part 450 as a standard; later launches need their own permits. | C26 CORRECTED (corrected wording) |
| Esrange, SaxaVord, Sutherland: no orbital launches by late 2026; RFA One first launch slipped to 2027. | C24 CONFIRMED |
| Kodiak: operator claims 59–110°; FY2025 83% of Alaska Aerospace's US$20.1M revenue from federal customers, no state operating funds. | C25 CORRECTED (corrected wording; "mostly defence" dropped) |
| Alcântara: judgment dated 21 Nov 2024, notified 13 Mar 2025; Brazil internationally responsible, partly acknowledged; rights include collective property and FPIC. | C27 CORRECTED (corrected wording and note) |
| Whalers Way: Sep 2026 Native Vegetation Council refused to vary the 1987 heritage agreement; room left for a modified proposal. | C28 CORRECTED (corrected wording only) |
| Starbase: May 2025 FAA final EA cleared 5 → up to 25 Starship launches/yr; licence changes are separate. | C30 CORRECTED (corrected wording) |
| Spaceport America: monthly user fee cut $188,888 → $50,000 (−73.5%), 2018 clause; first announced 2024; reported Aug 2026 as hurting FY2026 revenue. | C31 CORRECTED (corrected wording) |
| One lesson per card. | LESSON |

## Map
| Item | Source |
|---|---|
| Marker positions (approximate). | `docs/data/sites.json` (`coord_source` per site): case-study files; NS pad from TAXONOMY (mls2018registration); Esrange derived from Natural Earth Kiruna + 40 km east |
| Popup lessons. | LESSON, built on the same claim IDs as the cards (listed per site in sites.json) |
| Andøya and Sutherland not mapped: no checked coordinates. | case files (Andøya: "about 69°N" only; Sutherland latitude UNVERIFIED) |

## Method, next steps, rules
| Sentence | Source |
|---|---|
| The six method steps (taxonomy, masks, per-orbit scores, azimuth/corridor test, backtest, Canadian ranking with weight sensitivity). | PLAN (README, analysis/METHOD.md) |
| H1: median percentile ≥ 90 among non-excluded land; failures reported with missed sites and reasons. | PLAN (HYPOTHESIS.md H1, negative results) |
| Top-10 stability under weight perturbation. | PLAN (HYPOTHESIS.md sensitivity) |
| Next steps (groundwork, data, freeze and backtest, Canadian results). | PLAN (PLAN.md S1–S7) |
| IAC 2027, Poznań, 27 Sep – 1 Oct 2027. | C38 (city and dates only; deadline and D6.3 not used) |
| AIAA Region I covers eastern Canada (ON, QC, NS, PE, NB, NL) and the US north-east; WPI, Worcester MA, 20–21 Mar 2027; abstracts 15 Jan 2027; final manuscripts 17 Feb 2027. | C39 CORRECTED (corrected wording) |
| Rules: no invented numbers; pre-registered; negative results reported. Licence MIT / CC BY 4.0. | PLAN (README rules and licence) |

## Not used (and why)
- C29 (Vandenberg 2025 total): UNSUPPORTED.
- C33 Kodiak and Canso deluge volumes: NOT CHECKED. LC-39B figure not needed.
- C35 (ERA5 in Earth Engine), C36 Space-Track part: partly unchecked. Not needed on the page.
- C38 abstract deadline and D6.3 session: NOT CHECKED.
- C5, C7, C32, C34, C37: confirmed or corrected, but not needed for v0 sections.
- Arnhem (C28 first part): only ELA's account and a search-result-only EPBC date. Left off the card and the map.
- C17 "up to 40 launches per year by 2029" and C21 ">3,500 launches": left out to keep cards short (40/yr is site potential) or because the figure is unconfirmed.

## Added in the photographic restyle (29 Nov 2026)
| Sentence on page | Source / check |
|---|---|
| "1968: a rocket launch at the Churchill Research Range, Manitoba." | CSA image 5927 caption ("1968 - Rocket launch, Churchill Research Range"). |
| "Canada has launched rockets before." | C21 (confirmed): Churchill range launches from 1956. |
| "1968: a rocket leaves the Aerobee launcher at Churchill." | CSA image 5923 caption. |
| "1968: the mission control console in the blockhouse." | CSA image 5921 caption. |
| "Northern ranges still launch research rockets, sometimes into the aurora." / "A NASA sounding rocket leaves Poker Flat Research Range, Alaska, 8 November 2023" | NASA image WFF-2023-080-157 caption (launched into aurora, Nov. 8, 2023). |
| "Today, Canada's launch proposals sit on the Atlantic coast." | C18, C20, C22 (confirmed): Canso NS and St. Lawrence NL; none found elsewhere. |
| Bio: aerospace engineering student at Concordia; earlier open solar-siting project | Author's own statement; sister project page. |
| "Seen from orbit, the Gulf of St. Lawrence under the northern lights." / "International Space Station, 4 January 2025 (iss072e451060)" | NASA image caption: aurora photographed from the ISS above Canada's Gulf of St. Lawrence, Jan. 4, 2025. |
| "A second proposal, on Newfoundland's south coast." | C20 (confirmed): NordSpace, St. Lawrence NL. |
| Satellite captions (place, season, Sentinel-2 composite) | analysis/ee_scenes.py and data/scenes_meta.json (date windows and image counts). |

## Chart-room redesign (30 Nov 2026)
Layout and style only (see ops/STYLE.md); no new factual claims. Ledger latitudes are rounded from docs/data/sites.json (approximate positions from the case files). Andøya text in the ledger note repeats C23 and C26 (confirmed). Hero cartouche "Planned grid: 1 km cells, EPSG:3979" is the project's own plan (analysis/METHOD.md).
Timeline entries now link to the source the red team used for each claim (review/factcheck_2026-11-29.md, C8–C17, C20). The taxonomy list shows each factor's role from research/TAXONOMY.md.
