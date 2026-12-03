# Fact-check: Alcântara claims re-sourced (2026-12-03, scheduled run)

**Milestone:** S1 (Literature), follow-up to `review/resourcing_2026-12-02.md`.
**Source opened:** Bowers et al., case summary of *Quilombola Communities of Alcântara v. Brazil*
(Loyola of Los Angeles Int'l & Comp. L. Rev., IACHR project; draft dated 17 April 2026), key `bowers2026quilombola`.
PDF 450,513 bytes, sha256 `88c1006156fce39e3d736e4fe679d40886f1ddfb00013d60cf6432c161ec62a9`.
This is a **secondary** source (quality 2). It cites the judgment (Series C No. 548) paragraph by paragraph, but the judgment itself was still not opened.

## Routes tried
| Route | Result |
|---|---|
| Cloud shell `curl`, corteidh.or.cr (press release and judgment, PT/ES) | Proxy refused (CONNECT 403), although the prompt lists the host as allowlisted |
| Built-in browser, corteidh.or.cr | Cloudflare bot check (HTTP 403). Not bypassed |
| Built-in browser, iachr.lls.edu summary PDF | Worked. Text extracted in the page (built-in DecompressionStream + fonts' ToUnicode maps, no external scripts) |

## Verdicts (independent fresh-context agent re-opened the PDF the same way and got the same sha256)
| # | Claim | Verdict | Where |
|---|---|---|---|
| C1 | 12 Sept 1980: Maranhão expropriated 52,000 ha in Alcântara, home to 32 Quilombola communities | CONFIRMED | p.102 (cites Commission merits report ¶41) |
| C2 | Phases 1–2 (Aug 1986 to 2001): Air Force moved 312 families to seven agrovilas | CONFIRMED | p.103 (¶84) |
| C3 | 26–27 April 2023: Brazil admitted partial responsibility; the word "apology" does not appear | CONFIRMED | p.109 (¶9) |
| C4 | Judgment 21 Nov 2024, No. 548; violations and votes as listed in the case file | PARTLY CONFIRMED → case file corrected to add the Arts 4/5/7/8/11/24/25 finding the first draft left out | pp.111–123 |
| C5 | Orders: 78,105 ha within 3 years; round table incl. third-party measures; prior consultation; publication; televised ceremony within 1 year; USD 4,000,000 in 3 annual instalments; USD 40,000 costs | CONFIRMED | pp.124–127 (¶¶314–347) |
| C6 | No order to remove invaders appears in the summary | CONFIRMED (absence) | — |
| C7 | Conciliation agreement: title to 78,105 ha, communities accept the launch centre | PARTLY CONFIRMED → date fixed to 19 Sept 2024 | p.106 |
| C8 | 152 communities; about 85,537 ha claimed | CONFIRMED (not added to repo text) | p.101 |

## What changed in the story
- "312 families from 32 communities evicted" was a conflation: the 32 communities date from the 1980 expropriation, the 312 families from the 1986–2001 moves.
- "Brazil publicly apologised in 2023" is not supported; Brazil **admitted partial responsibility**. The Court then ordered a public ceremony recognising responsibility. Apology wording stays UNVERIFIED.
- The titling area is **78,105 ha**, which settles the "~78,000 ha" vs "78.1 hectares" conflict.
- "Removal of invaders" is NOT CONFIRMED.
- Most findings were split votes (one at 3–3, decided by the President), which matters for how firmly we cite the precedent.

## Source caveats noted by the red team
The summary is a draft; one vote tally reads "six votes for and five partially against" (likely a typo); it labels Art 24 "judicial protection". C1 and C8 rest on the Commission's report, not the judgment.

No website (`docs/`) text changed; Alcântara on the site is a map point only.
