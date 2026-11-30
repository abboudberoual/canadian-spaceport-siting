# Agent conventions (read before writing anything)

Project: research-grade, reproducible spaceport siting and recommendation tool for Canada. Owner: Aboud Beroual (Concordia aerospace). Repo root: /home/claude/css

## Ground rules (non-negotiable)
1. Never invent a number, date, quote or citation. Every factual claim must come from a source you actually opened in this session (WebFetch/WebSearch result). If you cannot verify it, write `UNVERIFIED` next to it and keep it out of conclusions.
2. Every reference needs a DOI or a stable URL you saw resolve. Record whether it is open access or paywalled.
3. Plain language that an engineering undergraduate can follow; define jargon on first use.
4. Free and open data first.
5. Label every statement as one of: **Fact** (sourced), **Estimate** (method stated), **Opinion** (labelled).
6. Never create accounts, accept terms, request API keys or spend money. If a source needs a key/account/licence, record: what it is, who issues it, link, cost, approval time, what it unlocks — under a heading `## Needs Aboud`.
7. Quotes from sources: at most one per source, under 15 words. Paraphrase everything else.

## Visual style
Anything visual (website, figures, maps) follows `ops/STYLE.md` ("chart room"). Do not reintroduce eyebrow labels, ALL-CAPS labels, middle-dot meta lines, arrows on links, card grids, pill badges, stat trios or monospace labels.

## Citation keys
`firstauthorsurnameYEARfirstword`, all lowercase ASCII, e.g. `wertz2011space`, `faa2020part450`. Organisations as author: `faa`, `rcc`, `csa`, `tc` (Transport Canada), `esa`, `ecc` (ECCC), `nrcan`, `statcan`.

## Bibliography fragments
Each agent writes its BibTeX to its own folder as `refs_fragment.bib` (the referencing agent merges into `lit/refs.bib`). Every entry must include `url` or `doi`, plus a custom field `access = {open|paywalled|unknown}` and `checked = {2026-11-29}`.

## Literature matrix fragment
Each research agent writes `lit_matrix_fragment.csv` with exactly these columns:
`key,theme,method,data,region,finding,quality,relevance`
- quality: 1–3 (3 = peer-reviewed / official regulation; 2 = conference / thesis / government report; 1 = trade press / web)
- relevance: 1–3 to the Canadian siting tool
- finding: one paraphrased sentence, no quotes, wrapped in double quotes.

## Report back
End with a short report (≤ 250 words): what you produced (file paths), the 3–5 most important findings, open questions, and the `Needs Aboud` list.
