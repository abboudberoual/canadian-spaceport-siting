# House style: "chart room" (default for the website, figures and any page this project publishes)

Adopted 30 November 2026 to remove the generic, AI-generated look. Every agent and the daily task follows this file.
The visual language comes from nautical/aeronautical charts and range-safety documents: the subject's own vernacular.

## Palette
| Name | Hex | Use |
|---|---|---|
| Chart paper | `#F5F8F8` | page background (cool, never cream) |
| Ink | `#1B2830` | text, rules |
| Deep water | `#1E4F6E` | links, text accents |
| Deep water (marks) | `#21689E` | data marks for Canadian sites (pins, ledger dots, figure lines); passes the palette validator |
| Shallow water | `#DCEAF0` | tints, table stripes, Canada latitude band |
| Sounding grey | `#6B7C86` | secondary text, scales, context factors |
| Chart magenta | `#A3246F` | **only** exclusions / hazards / restricted (as on real charts) |
| Ochre | `#A87822` | analogue (non-Canadian) sites |

## Type
- Body: **Spectral** (serif) 19/1.65, measure ≤ 68 characters.
- Headings, figure labels, tables: **Archivo** semi-condensed (wdth 87), weight 600 for headings.
- Captions and place names: Spectral italic (chart convention: water names in italic).
- Dates, coordinates, counts: Archivo with `font-variant-numeric: tabular-nums`. No monospace on the page.
- Coordinates written `58.76° N, 93.82° W`.

## Structure rules
- No eyebrow labels above headings; the heading says what the section is.
- No ALL-CAPS labels; sentence case everywhere.
- No middle-dot meta strings (`A · B · C`); use line breaks, a definition list, or a sentence.
- No `→` or arrows appended to links; link text says where it goes.
- No card grids, pill badges, soft drop shadows or one-radius-for-everything. Images get a 2 px radius at most.
- No big-number stat trios; put counts in a sentence.
- Numbers only for real sequences (method steps, next steps) and figures (Fig. 1, Fig. 2 …).
- Hairline rules only where they separate rows of a table or ledger.
- One bold element per page (on the main page: the latitude ledger). Everything else stays quiet.
- Motion: none on load; only in response to the reader (expanding a row).
- Copy: plain verbs, sentence case, no "Lesson:" boilerplate, few em dashes.

## Figures (matplotlib)
Same palette and fonts (fallback DejaVu Sans if Archivo is missing). Categorical order: deep water (marks) `#21689E`, ochre `#A87822`, sea green `#2A9A8A`; magenta only when the category means exclusion/hazard. Validate any categorical palette with the dataviz validator before publishing.

## Map
Google Maps satellite (key in `docs/map-config.js`) with Leaflet/OpenStreetMap fallback. Pins: deep water (marks) for Canada, ochre for analogues.
