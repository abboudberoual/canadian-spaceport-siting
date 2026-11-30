# Method sketch: Canadian spaceport suitability tool

Draft 2026-11-29. Factor IDs refer to `research/TAXONOMY.md`; must agree with `HYPOTHESIS.md`. Numbers with keys come from the theme notes; design choices are **Opinion** (proposals for Aboud); my own calculations are **Estimate**.

## (a) Study grid

**Proposal (Opinion).** Use a 1 km square grid in the Canada Atlas Lambert projection (EPSG:3979) for Canada. For the backtest regions (contiguous US + Alaska, Europe) use the same 1 km cell in a regional equal-area projection (exact projection: open decision).

Reasons:
- A 1 km cell is 100 ha (**Estimate**): it holds the Canso developed footprint (13.5 or 20 ha, `mls2018canso`; TAXONOMY Conflict 2) and is smaller than Canso's 2 km countdown exclusion radius (`mls2018canso`).
- EPSG:3979 is MRDEM-30's native projection (CATALOG §2). It is conformal, not equal-area, so areas (G1, P2) are computed from the fine inputs.
- Fine inputs (30 m slope, 100 m population) are summarised per cell as "fraction excluded" and "largest unmasked patch". ERA5 (about 31 km) is interpolated and read as a regional value.
- The corridor test (§d) runs on a coarser seed grid (size: open decision); 1 km cells inherit their seed's result.

## (b) Hard exclusion masks

The pattern follows the AlphaEarth airport study (population, protected areas, water, slope), plus masks specific to spaceports. A cell is removed if any mask applies.

| Mask | Rule (proposal) | Basis | Data |
|---|---|---|---|
| Water (G5) | Cell is mostly surface water | Airport study pattern | JRC GSW (EE) |
| Population near pad (S2, R3) | Any inhabited land within the pad hazard radius | QD tables `faa2026tables`, `tc2025application`; Canso 2 km radius accepted by TC `mls2018canso` | GHS-POP; StatCan Ecumene (≥ 0.4 persons/km² = inhabited) |
| Protected area under pad (E1) | Pad cell overlaps a protected area | `canada2019physical`; Opinion | CPCAD (Canada), WDPA (backtest) |
| Slope (G2) | Slope above threshold over most of the cell | No spaceport threshold found; only the 2.9° transporter ramp `spacex2025falcon` | MRDEM-30 / NRCan CDEM |
| Land area (G1) | Largest unmasked patch below a minimum area | QD-derived minimum (Opinion, geo notes) | Derived |
| Orbit reach (O1), per class | Target inclination below cell latitude | `orbiterwiki2026launch` | Computed |
| No safe azimuth (O5/S1), per class | No feasible azimuth (§d) | `faa2026launchcorridor`, `faa2026method` | Computed |

**Pad hazard radius.** The Canso example gives about 580 m from the explosive tables (**Estimate**) but 2 km was the accepted operational radius (**Fact**, orbital notes §3.4). **Proposal:** 2 km default; 580 m and a larger radius in sensitivity runs.

Indigenous lands (R1) are a flag layer, not a mask, by default (CATALOG §5: a policy choice). The last two masks are per orbit class.

## (c) Suitability layers for each orbit class

Each class gets its own score map. Layers are scaled to 0–1 (1 = best) with one fixed transform defined over the union of all study regions, so Canadian and backtest scores share a scale (Opinion): ΔV terms (O2–O4) linear between best and worst; distances (I1–I4) decreasing linear to a cap (open decision); fractions (availability, fan width) as they are; population exposures (S1, E6) log-transformed then linear.

| Layer group | Polar / SSO (P) | LEO mid-inclination (M) | GTO/GEO (G) | Suborbital (Sub) | Test site (T) |
|---|---|---|---|---|---|
| Orbital fit | O4 retrograde penalty; O5 fan width for i ≈ 90–98° | O2 rotation gain; O5 fan for the target i (e.g. 51.6°) | O3 plane-change penalty (dominant); O2; O5 eastward fan | O5 with a short corridor (no orbit) | none |
| Safety | S1 exposure; S3 drop-zone clear; S5 airspace; S7 foreign overflight | same | same | S1; S5 | S2 only (mask) |
| Weather | Availability index (§e); W3 lightning | same | same | same | Availability index (lighter weight, Opinion) |
| Access | I1 port; I2 road/rail; I3 airport; I4 power; I7 workforce | same | same | I2, I3, I4, I7 (no oversize stages, Opinion) | I2, I4, I7; I5 water reported |
| Land and environment | G2 slope; G3 seismic; G4 permafrost; E2 protected land under corridor; E4 wetlands; E6 noise; P2 second-pad room | same | same | same minus P2 | G2, E4, E6 (noise is the main issue, Opinion) |

Reference inclinations: MLS 45°, 90°, 98° (`mls2026spaceport`); Andøya 90–110.6° (`andoyandefficient`); Kodiak about 59–110° (`faa2024pacific`). Class T follows the Blue Origin split-siting lesson.

## (d) Launch-azimuth and downrange corridor test

Goal: for each seed cell and orbit class, decide whether at least one safe launch direction exists. If so, measure how wide the safe fan is and how many people lie under the best direction.

1. **Azimuths.** For each target inclination, compute both inertial azimuths from cos i = cos φ · sin Az (`martinezsanchez2005performanceb`), then correct to flown azimuth by removing Earth's rotation from the velocity vector (`orbiterwiki2026launch`). Suborbital: sample 0–360°.
2. **Corridor.** Along a geodesic centreline, build an Appendix-A-style corridor (`faa2026method`): near-field exclusion zone from the vehicle-class exclusion distance (3.30–12.86 nm) and dispersion radius (1.20–2.14 nm), segments at 10 and 100 nm, then a far field to a cap. The regulatory corridor runs to 5 000 nm or until the impact point leaves Earth (`faa2026launchcorridor`); without a trajectory the cap is a vehicle-class parameter. Sensitivity: Wu's ±5°, 7.5°, 10° buffers (`wu2024spaceport`).
3. **Drop zone** on the centreline at the precedent range (just over 2 000 km, Canso 2018, `mls2018canso`), required to be on water or uninhabited land (cf. `asa2019flight`).
4. **Feasible** if the near-field zone has no inhabited land (exclusion needed wherever 1×10⁻⁴ is exceeded with one person in the open, `faa2026launchcorridor`) and the drop zone is clear. Empty land counts (Plesetsk, `wikipedia2026plesetsk`).
5. **Scores**: fan width = feasible share of the class's azimuth range (O5); GHS-POP people in the best azimuth's far field (S1); foreign land areas crossed, a proxy for FIRs (S7); protected area under the near field (E2).
6. **Not a licensing Ec**: that needs failure probabilities and casualty areas (`faa2000expected`); S1 is a screening proxy.
7. **Validate first**: Canso must show a southward Atlantic fan (`mls2018canso`), Andøya about −60° to +5° (`andoyandefficient`), Kodiak about 59–110° (`faa2024pacific`).

## (e) Weather availability from ERA5 in Earth Engine

Use `ECMWF/ERA5/HOURLY` in EE (about 31 km, 1940 to near real time; dataset ID and end date not yet verified; CATALOG §8). The geo notes recommend 1991–2020 as the reference period. An hour counts as available only if every rule below passes. The monthly share of available hours, the annual mean and the worst month are the outputs.

| Rule | ERA5 band (EE) | Illustrative threshold (heritage, not Canadian law) |
|---|---|---|
| Surface wind (W1) | `instantaneous_10m_wind_gust`; 10 m and 100 m u/v | Atlas V: peak wind ≤ 33 kt (`nasa2013atlas`); SLS 29–39 kt by height (`nasa2022artemis`) |
| Temperature (W7) | 2 m temperature (band name to verify; not listed in CATALOG) | Above about 2–9 °C (**Estimate** from Shuttle/SLS 36–49 °F; `nasa2011shuttle`, `nasa2022artemis`) |
| Precipitation (W6) | Precipitation band (name to verify) | No precipitation at the pad (`nasa2011shuttle`) |
| Cloud (W4/W5 proxy) | `total_cloud_cover` | Proxy only; ceiling and cloud-layer temperature rules (`nasa2023lightning`, `nasa2013atlas`) cannot be evaluated from total cover |
| Lightning (W3) | Not in ERA5; separate layer | GLM Thunder Hour (to about 66°N, Americas only); MSC 2.5 km density going forward |

Notes:
- **Upper-air winds (W2) and the cloud-layer lightning rules (W4) need ERA5 pressure levels, which are on the Copernicus CDS, not in EE.** That needs an account (CATALOG Needs Aboud). Until then, W2 is reported as context and W4 is only a crude proxy. This matters most for Canada: the geo notes argue that the cloud rules will trip often in cold maritime and Arctic climates (Opinion).
- Thresholds are vehicle-specific and commercial guides publish none (geo notes §2.6): run a strict and a loose rule set.
- **Sanity check**: at the Cape, lightning rules alone delay about 35 % and scrub about 5 % of launches (`roeder2006survey`); 88 % of successful launches fell in hours with ≤ 15 % proxy violation (`gardner2024field`). A Cape availability near 100 % would mean the index is too lax.
- Sampling hours (fixed windows or every nth hour) to cut compute is acceptable if stated.

## (f) Choosing the MCDA method

MCDA = multi-criteria decision analysis.

| Method | How it works | Used in prior spaceport studies (notes) | Fit for this tool |
|---|---|---|---|
| AHP (Analytic Hierarchy Process) | Experts compare criteria in pairs; weights come from the comparison matrix; consistency ratio checks coherence | `perwitasari2019indonesia` (CR 0.04), `dachyar2018spaceport`, `alkhaleefah2025proposed` (with GIS overlay), `ilhan2022spaceport` (spherical fuzzy AHP + VIKOR) | Elicits weights, does not map; needs an expert panel the project lacks before the freeze |
| BWM (Best-Worst Method) | Experts name the best and worst criteria and compare the others with those two; fewer comparisons than AHP | `oz2022decision` (with a robust Ben-Tal check, then a weighted sum) | Same limit as AHP |
| WLC (weighted linear combination) | Score = Σ weight × normalised layer, inside the masked area | The aggregation step in `oz2022decision`; the GIS overlay step in `alkhaleefah2025proposed` is in effect the same idea (Opinion; exact form not extracted) | Transparent, raster-native, Monte-Carlo friendly |
| TOPSIS | Ranks each cell by its distance to an ideal and an anti-ideal point | **None of the studies in the notes uses it** | Same inputs, different aggregation: cheap robustness check |
| Optimisation (for reference) | Facility location with costs and constraints | `wu2024spaceport` | Different question (a set of sites); out of scope |

**Recommendation (Opinion).**
- **Primary: WLC.** Matches what the GIS studies effectively do, scales to every cell, keeps each score traceable, and lets weights be frozen from the literature without a post-data expert panel.
- **Robustness: TOPSIS** on the same layers and weights; report rank correlation and top-10 agreement. Large disagreement means the ranking depends on the aggregation rule, and must be presented that way.
- **AHP/BWM later**, only as optional weight elicitation if supervisors act as a panel, reported as a post-freeze variant.

## (g) Weights

Following the HYPOTHESIS rule (literature where available, equal otherwise). All numbers below are **Estimates** derived from the cited group weights.

- **Anchors.** `oz2022decision`: Technical 0.5417, Safety 0.2917 (weather 0.0625 inside it), Commercial 0.1667. `perwitasari2019indonesia`: Technical 0.43, Location 0.22, Safety and defence 0.17, Local economy 0.09, Spatial 0.05, Socio-cultural 0.04.
- **Set L (proposed primary).** Orbital fit = mean Technical = (0.5417 + 0.43)/2 ≈ 0.486. Safety = mean of oz Safety minus weather (0.2917 × 0.9375 ≈ 0.273) and 0.17 ≈ 0.222. Remainder ≈ 0.292 split equally over weather, access, land/environment (≈ 0.097 each), since the other groups do not map cleanly (literature treated as silent). Equal weights within groups.
- **Weight set L-w (variant).** Like L, but weather takes its only literature value (≈ 0.018 overall = 0.2917 × 0.0625). This tests the conflict between the MCDA literature and the operational weather evidence (TAXONOMY Conflict 20).
- **Weight set E.** Equal weights across the five groups.
- **Monte Carlo.** Draw weight vectors from (i) a Dirichlet distribution centred on L and (ii) a flat Dirichlet (any weights equally likely). Concentration and number of draws are open decisions. Report how often each top region stays in the top 10, as HYPOTHESIS.md requires. Vary masks one at a time as well: pad radius (580 m, 2 km, larger), slope threshold and corridor cap.

## (h) Optional AlphaEarth similarity layer (H3)

- **Layer.** `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL` (64 bands, 10 m, 2017–2024, CC-BY-4.0; CATALOG §17). Reference = mean embedding of land around existing launch sites; each cell scored by cosine similarity, averaged to 1 km.
- **Leakage guard (Opinion).** Pads make launch sites look like launch sites. Use leave-one-site-out references, and mask the built pad footprint (use the surrounding land ring). Embeddings start in 2017, so older sites have no pre-construction image: a stated limit.
- **Test.** Add the layer to WLC at the weight of one sub-factor; compare AUC with and without, with a bootstrap interval. H3 holds if AUC rises ≤ 0.02; then the layer is left out of Canadian results, as in the airport study.

## (i) Backtest design (consistent with HYPOTHESIS.md)

- **Sites.** Script-generated from McDowell's list (orbital attempt 2015–2025, in region), saved to `data/` before scoring; host blocked here, so download from Colab. Each site scored for its main class (`research/cases/*_summary.csv`).
- **Core layer set.** Only layers with coverage outside Canada: GHS-POP, WDPA, JRC GSW, ERA5, Natural Earth, OurAirports, a global DEM (**CATALOG has none verified in EE except GEBCO 15 arc-sec: gap**). Canada-only layers (CPCAD, treaties, ice, permafrost, NRN, NRWN) and GLM lightning (Americas to about 66°N, so not Europe or Andøya) are excluded. Canadian results are reported core-only (the backtested version) and full.
- **H1.** For each site, compute the percentile of its cell among all non-excluded land cells in its region, for its class. Pass if the median is ≥ 90. **Proposal:** a real site that falls inside a mask gets percentile 0 and counts as a miss, with the mask named.
- **H2.** Compare AUC of the tool against the naive rule (distance to coast + population within 50 km, equal weights, pre-registered) on real sites versus random non-excluded land cells. Sample size is an open decision.
- **H3.** See §h.
- **Small sample.** Europe may contribute very few sites (Andøya first attempt 2025-03-30; SaxaVord and Esrange none; gov_summary.csv). Report per-site results.
- **Freeze.** Weights, masks, normalisation and the naive rule are fixed here before `prereg: freeze backtest`.

## (j) Known limits

- Safety is screened, not licensed: no true Ec; flown-azimuth and far-field caps approximate.
- Weather is coarse (31 km; no coastal fog or terrain winds); upper-air and cloud-layer rules await CDS; limits are heritage NASA values.
- Missing layers: FIR, shipping, fisheries, Crown and DND land, propellant supply, SARA habitat. Airspace reuse rights unclear. Permafrost atlas from 1995; CanVec frozen 2019.
- Canso is the only Canadian EA precedent; no Canadian MCDA/GIS siting study was found (orbital notes §4.2).
- The backtest is circular and small (HYPOTHESIS.md).
- Regulation is changing: C-28 in committee; safety constants are a draft mirroring Part 450 (`tc2025application`).
- Unscored context factors (rights, social licence, economics, approvals) can decide real outcomes; results must say so.

## Open decisions for Aboud

1. Grid: accept 1 km / EPSG:3979, and pick the backtest projections. Choose the seed-grid size for the corridor test.
2. Pad hazard radius default (2 km proposed), and the sensitivity values to test.
3. Slope threshold and minimum land area (no published values exist).
4. Whether Indigenous reserves and settlement lands are a mask or a flag (default: flag).
5. Orbit-class target inclinations and the mission-mix weights used for any combined ranking (O7).
6. Corridor far-field cap and drop-zone range for each vehicle class; whether to include the Wu ±5–10° buffers in the main run.
7. Weather: the strict and loose rule sets; the sampling of hours; whether to open a CDS account now for W2 and W4.
8. Primary weight set (L proposed; L-w and E as variants); Dirichlet concentration and number of draws.
9. Global DEM for the backtest (gap in CATALOG).
10. Rule for real sites that fall inside a mask (percentile 0 proposed); number of random cells for AUC.
11. Whether supervisors will act as an AHP/BWM panel after the freeze.
12. Resolve TAXONOMY "Conflicts for the red team" items 1–3 and 9–11 before the freeze.
