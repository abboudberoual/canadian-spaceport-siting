# Fact-check, 1 December 2026: bibliography link check (milestone S1)

## What was checked
Every entry in `lit/refs.bib` (308 entries): does its DOI or URL resolve? PLAN.md S1 requires "all DOIs/URLs resolving".

## Method
1. `analysis/check_links.py` from the cloud workspace. The workspace proxy refused 292 of 308 hosts (including doi.org),
   so only 15 URLs could be checked there (all OK). Raw output: `review/linkcheck_2026-12-01_cloud.csv`.
2. Re-check of everything else in the Claude desktop app's built-in browser on Aboud's computer:
   DOIs through the doi.org handle API (all 15 registered); URLs by same-origin `fetch()` per host (list in
   `review/linkcheck_2026-12-01_urls_by_host.json`), then direct page navigation for any URL that failed
   (cross-origin redirect, page security policy, timeout). Non-OK results: `review/linkcheck_2026-12-01_browser_exceptions.csv`.
3. `analysis/merge_linkcheck.py` merges both into `review/linkcheck_2026-12-01.csv` (one verdict per entry).

## Result (Fact, from the runs above)
| Verdict | Entries |
|---|---|
| Resolves (DOI registered or URL returned 2xx) | 289 |
| Dead (404 on fetch and/or direct navigation) | 8 |
| Unconfirmed (bot wall, timeout or TLS error; may well be live) | 11 |

**Dead:** `aac2026annual`, `nga2012world`, `nirb2026projects`, `socioambiental2024historic`, `spacex2025falcon`,
`tc2026dah`, `unoosa2020status`, `unoosa2026notifications`. None is cited on the website (`docs/`); they are cited in
research notes, `research/TAXONOMY.md`, two case studies and `analysis/METHOD.md` (`spacex2025falcon`).

**Unconfirmed:** `asdnews2025ssc`, `corteidh2025press`, `ilhan2022spaceport` (Cloudflare challenge); `cbc2019canso`,
`cbc2025canadian` (CBC returns 403 to the whole site, robots.txt included); `mdpi2026aerospace`, `mdpi2026apc`,
`mdpi2026apclist`, `ddesb2024defense`, `tc2026question` (page did not load within 50 s); `ourairportsndourairports`
(TLS certificate not trusted on the checking computer).

Lead for repair (seen loading in the browser, not yet in the bib): the Alaska Aerospace 2025 annual report has a
landing page at https://akaerospace.com/updates/2025annualreport.

Note: "resolves" means the link loads. It does not show that the page still says what the notes cite it for;
that content check is a separate step.

## Red-team verdict
An independent fresh-context fact-check agent was asked to re-open the 8 dead, 11 unconfirmed and a random sample of
10 resolving URLs. **It could not check any of them**: its WebFetch tool refused every request (permission prompt not
answered in this unattended run). Verdict: **not independently confirmed**. The statuses above rest on one checker
(the browser run, with direct-navigation re-checks for every failure). Nothing from this check goes to `docs/`.
