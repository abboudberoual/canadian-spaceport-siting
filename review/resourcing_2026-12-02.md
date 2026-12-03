# Re-sourcing the Alcântara claims (2026-12-02, scheduled run)

**Milestone:** S1 (Literature), follow-up to `review/linkrepair_2026-12-01.md`.
**Goal:** move the claims that rest on `socioambiental2024historic` (article removed by the publisher) onto the
Court's own documents.
**Outcome:** blocked. No source could be opened today, so no claim was confirmed, changed or added to `lit/refs.bib`.

## What was tried
| Route | Result |
|---|---|
| Cloud shell `curl` (corteidh.or.cr, socioambiental.org) | Proxy refuses (CONNECT 403) |
| Built-in browser on Aboud's computer | ISA summary PDF downloaded in the page (HTTP 200, 189,256 bytes); turning it into text with pdf.js loaded from cdnjs was refused by the safety check. The browser connection then dropped mid-run |
| WebFetch (sub-agent) on the ISA summary PDF | Fetch permission prompt went unanswered (unattended run) |
| WebSearch | Returns titles and links only, no text, so nothing can be confirmed from it |

## Candidate primary sources (links seen in search results on 2026-12-02; **none opened**)
- Judgment, Portuguese: https://www.corteidh.or.cr/docs/casos/articulos/seriec_548_por.pdf
- Judgment, Spanish: https://www.corteidh.or.cr/docs/casos/articulos/seriec_548_esp.pdf
- Court press release CP-18/2025 (Portuguese): https://corteidh.or.cr/docs/comunicados/cp_18_2025_port.pdf (Spanish: `cp_18_2025.pdf`)
- English case summary (Loyola Law School IACHR project): https://iachr.lls.edu/sites/default/files/uploads/Quilombola%20Communities%20of%20Alca%CC%82ntara%20v.%20Brazil%20.pdf
- ISA summary of the judgment (Portuguese): https://socioambiental.org/sites/default/files/noticias-e-posts/2025-03/resumen-corte-idh-caso-comunidades-quilombolas-de-alcntara-v_pt.pdf
- 2023 apology coverage: Agência Brasil (April 2023), Correio Braziliense (April 2023)

## Claims waiting for a source (flagged in place, not removed)
1. 312 families from 32 communities evicted (`research/cases/brazil_alcantara.md`, `research/TAXONOMY.md`). Also cited to `brasildefato2025corte`.
2. Brazil apologised publicly at the 2023 hearing. Also cited to `wikipedia2026alcantara`.
3. Rights found violated, including free, prior and informed consultation.
4. Reparations: titling of about 78,000 ha (an English translation says "78.1 hectares"), removal of invaders, US$4 M to associations, public apology act, permanent dialogue table.

None of these appears on the website (`docs/`), so nothing public has to change.

## Red team
Not run. There is no new claim or number to check.

## Next attempt
With the browser connected: open the press release (short, plain text) first, then the judgment's
reparations chapter. If in-page PDF text stays unavailable, Aboud could save the press release PDF into a
connected folder so it can be read here.
