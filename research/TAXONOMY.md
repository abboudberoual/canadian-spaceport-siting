# Factor taxonomy: Canadian spaceport siting tool

Synthesis of the three theme notes (`research/orbital_safety/notes.md`, `research/geo_weather_infra/notes.md`, `research/env_rights_reg_econ/notes.md`), the case studies in `research/cases/`, the data catalogue (`data/CATALOG.md`) and the draft pre-registration (`HYPOTHESIS.md`). Compiled 2026-11-29 by the synthesis agent.

**No new research was done for this file.** Every number and citation key below appears in those notes (keys are those in `lit/refs.bib`). Where a note marked something `UNVERIFIED`, the flag is carried over. Labels: **Fact** = sourced in the notes (key given). **Estimate** = computed in the notes, method stated there. **Opinion** = judgement. All "Role" assignments, scoring proposals and evidence grades are **Opinion of the synthesis** unless a key is given.

## What this file is (plain language)

A spaceport has to sit somewhere a rocket can fly safely toward the orbit its customers want, where weather lets it launch often enough, where stages and fuel can be delivered, and where the law, the environment and the people who live there allow it. This file lists every factor the research turned up, says what each one is and why it matters, and decides how the tool will treat it. Some factors are **hard masks (EXCLUDE)**: a grid cell that fails is removed, full stop (for example, a cell that is a lake, or a pad that would sit inside a town). Some are **continuous scores (SCORE)**: better or worse, combined later with weights. The rest are **context (CONTEXT)**: important, but either not mapped as a layer (for example, insurance law), not different from one site to the next, or lacking data. Those are reported next to the results, not scored. The order of priority follows the literature: orbital fit and flight safety first, then weather and access, then the rest.

**Orbit classes** used below: **P** = polar / sun-synchronous (SSO); **M** = LEO mid-inclination (e.g. 51.6°); **G** = GTO/GEO; **Sub** = suborbital; **T** = test sites (static fire, engine test); **All** = all of these.

**Evidence strength** (Opinion, grading rule): **A** = physics or binding/draft regulation; **B** = official EA, operational standard, or two or more independent studies; **C** = one study, trade or encyclopedia source, or synthesis opinion only.

---

## Summary table

| ID | Factor | Group | Role | Orbit classes | Best data source (from CATALOG) | Evidence |
|---|---|---|---|---|---|---|
| O1 | Latitude and minimum direct inclination | Orbital | EXCLUDE (per class) + SCORE | M, G (P weakly) | Cell centroid (computed) | A |
| O2 | Earth-rotation velocity gain | Orbital | SCORE | M, G | Computed (WGS 84) | A |
| O3 | GEO plane-change ΔV penalty | Orbital | SCORE | G | Computed | A |
| O4 | Retrograde (SSO) rotation penalty | Orbital | SCORE | P | Computed | A |
| O5 | Launch-azimuth fan over water / empty land | Orbital/Safety | EXCLUDE (no fan) + SCORE (fan width) | P, M, G, Sub | Natural Earth admin-0, GHS-POP, Ecumene, GEBCO | A (method) / B (scoring) |
| O6 | Launch-window / node geometry | Orbital | CONTEXT | M, P | Computed | C |
| O7 | Mission-demand mix | Orbital/Econ | CONTEXT (weighting input) | All | GCAT | B |
| S1 | Downrange overflight population exposure (Ec screen) | Safety | EXCLUDE + SCORE | P, M, G, Sub | GHS-POP 100 m; StatCan DA + Census Profile; Ecumene | A |
| S2 | Pad hazard area and residential setback | Safety | EXCLUDE | All | GHS-POP; Ecumene | A |
| S3 | Stage and fairing drop zones | Safety | SCORE (inside O5) | P, M, G | GEBCO, Natural Earth admin-0 | B |
| S4 | Toxic propellant dispersion | Safety | CONTEXT (scenario multiplier on S2) | All | none (propellant scenario) | A (rule) / C (siting use) |
| S5 | Airspace conflict and air-traffic disruption | Safety | SCORE (+ optional mask) | All | OurAirports; DAH PDF; openAIP | B |
| S6 | Maritime traffic and navigation warnings | Safety | CONTEXT | P, M, G | none in CATALOG | B |
| S7 | Foreign territory / FIR overflight | Safety/Reg | SCORE | P, M, G | Natural Earth admin-0 (FIR layer missing) | B |
| S8 | Critical assets and neighbouring operations | Safety | CONTEXT | All | none | A |
| S9 | Re-entry and disposal areas | Safety | CONTEXT | P, M, G | none | A |
| S10 | Annual (cumulative) risk | Safety | CONTEXT | All | none | A |
| G1 | Land area for one launch complex | Geography | EXCLUDE (minimum) | All | Derived from masks; Crown land `UNVERIFIED` | B |
| G2 | Terrain slope | Geography | EXCLUDE + SCORE | All | MRDEM-30; NRCan/CDEM (EE) | C |
| G3 | Seismic hazard | Geography | SCORE | All | NRCan 2020 NBC hazard (not in CATALOG) | C |
| G4 | Permafrost and ground ice | Geography | SCORE | All | Atlas of Canada permafrost | B |
| G5 | Water bodies (cell is water) | Geography | EXCLUDE | All | JRC GSW (EE); CanVec hydro | A |
| G6 | Coastal flooding, storm surge, salt air | Geography | CONTEXT | All | DEM (MRDEM-30) | C |
| I1 | Port access for oversize stages (incl. sea ice season) | Infrastructure | SCORE | P, M, G | Natural Earth ports; CanVec; CIS ice normals | B |
| I2 | Road and rail access | Infrastructure | SCORE | All | NRWN; NRN | B |
| I3 | Airport with scheduled service | Infrastructure | SCORE | All | OurAirports | C |
| I4 | Electric power grid | Infrastructure | SCORE | All | CanVec power lines; OSM | B |
| I5 | Water for deluge / sound suppression | Infrastructure | CONTEXT | P, M, G, T | JRC GSW (proxy) | B |
| I6 | Propellant and industrial-gas supply | Infrastructure | CONTEXT | All | none (`UNVERIFIED`) | C |
| I7 | Workforce and housing | Infrastructure | SCORE | All | StatCan Census Profile; ISED NAICS 3364 | B |
| I8 | Existing range, instrumentation, government land | Infrastructure | CONTEXT | All | none in CATALOG | B |
| W1 | Surface wind | Weather | SCORE (availability index) | All | ERA5 hourly (EE) | A (rules) |
| W2 | Upper-level winds and shear | Weather | CONTEXT (later SCORE) | P, M, G, Sub | ERA5 pressure levels (CDS) | B |
| W3 | Lightning | Weather | SCORE | All | GLM Thunder Hour; MSC density | A |
| W4 | Cloud-rule lightning criteria (cloud layers, cold tops) | Weather | SCORE (proxy now) | All | ERA5 pressure levels (CDS); total cloud cover (EE) proxy | A (rules) / C (proxy) |
| W5 | Ceiling, visibility, fog | Weather | SCORE (availability index) | All | ERA5 total cloud cover (proxy); ECCC normals | B |
| W6 | Precipitation | Weather | SCORE (availability index) | All | ERA5 hourly (band to verify) | A (rules) |
| W7 | Temperature extremes, cold soak | Weather | SCORE (availability index) | All | ERA5 hourly (band to verify); ECCC normals | B |
| W8 | Sea state and recovery weather | Weather | CONTEXT | P, M, G | none (ERA5 waves not opened) | C |
| W9 | Climate-change trends | Weather | CONTEXT (scenario) | All | none | B |
| W10 | Solar / auroral activity | Weather | CONTEXT | All | none | C |
| E1 | Protected areas under the pad footprint | Environment | EXCLUDE | All | CPCAD; WDPA (EE) | B |
| E2 | Protected or recreation land under hazard areas and corridors | Environment | SCORE | P, M, G, Sub | CPCAD; WDPA | B |
| E3 | Species-at-risk critical habitat | Environment | CONTEXT (until data) | All | SARA critical habitat `UNVERIFIED` | B |
| E4 | Wetlands | Environment | SCORE | All | NALCMS wetland class (proxy); provincial inventories `UNVERIFIED` | B |
| E5 | Marine ecosystems and fisheries | Environment | CONTEXT | P, M, G | none in CATALOG | B |
| E6 | Noise and sonic boom exposure | Environment | SCORE | All | GHS-POP; StatCan DA | B |
| E7 | Groundwater and drinking-water contamination | Environment | CONTEXT | All | none | B |
| E8 | Cumulative effects | Environment | CONTEXT | All | none | C |
| R1 | Indigenous lands (reserves, settlement lands) | Rights | CONTEXT (flag; exclusion is a policy choice) | All | NRCan Aboriginal Lands | A (law) |
| R2 | Treaty areas and expected consultation depth | Rights | CONTEXT | All | CIRNAC modern / historic treaties, agreements | A (law) |
| R3 | Community displacement | Rights | EXCLUDE (via S2 and population mask) | All | GHS-POP; Ecumene | B |
| R4 | Social licence and community benefit | Rights | CONTEXT | All | none | B |
| L1 | Impact-assessment pathway (provincial, federal lands, land-claim regime) | Regulation | CONTEXT (label per cell) | All | Admin boundaries; treaty layers | A |
| L2 | Launch authorization regime (interim program, Bill C-28) | Regulation | CONTEXT | All | none (national) | A |
| L3 | Site approvals already held and EA envelope | Regulation | CONTEXT | All | none | B |
| L4 | Federal zoning around certified sites (C-28) | Regulation | CONTEXT | All | none | A (bill) |
| L5 | TSA, ITAR, Controlled Goods | Regulation | CONTEXT | All | none (national) | A |
| L6 | Land tenure | Regulation | CONTEXT | All | Crown land layers `UNVERIFIED` | C |
| C1 | Capex / opex benchmarks | Cost | CONTEXT | All | none | C |
| C2 | Anchor tenants and demand concentration | Cost | CONTEXT | All | none | B |
| C3 | Insurance and third-party liability | Cost | CONTEXT | All | none | A (US) |
| C4 | Regional economic benefit | Cost | CONTEXT | All | none | C |
| P1 | Cadence capacity and licence cap | Operations | CONTEXT | All | none | B |
| P2 | Room for a second pad / multi-user capacity | Operations | SCORE | P, M, G | Derived from masks | B |
| P3 | Range closures; fisheries and shipping conflicts | Operations | CONTEXT | P, M, G | none | B |
| P4 | Recovery operations (RTLS, droneship) | Operations | CONTEXT | P, M, G | none | `UNVERIFIED` |
| P5 | Tracking, telemetry and command (TT&C); autonomous flight safety | Operations | CONTEXT | P, M, G, Sub | none | B |
| P6 | Network spatial resilience (separation between sites) | Operations | CONTEXT | All | Computed | C |

---

## O. Orbital mechanics and mission fit

### O1 Latitude and minimum direct inclination
- **Definition.** The lowest orbit inclination reachable by direct ascent equals the site's geodetic latitude φ; the highest direct retrograde inclination is 180° − φ. **Fact** `martinezsanchez2005performanceb`, `orbiterwiki2026launch`.
- **Why it matters.** It decides which orbit classes a site serves without costly dog-legs or plane changes.
- **How measured.** Latitude of the cell centre (for real sites, surveyed pad coordinates).
- **Thresholds / scoring in literature.** If the target i < φ, the azimuth equation has no solution, so no direct launch exists (**Fact** `orbiterwiki2026launch`). Distance to equator gets 24.5 % local weight under Technical in `oz2022decision`; "near equatorial" 9.4 % in `perwitasari2019indonesia`. `finger2010spaceport` found no clear latitude–payload correlation over 2000–2009.
- **Role.** EXCLUDE for a class whose target inclination is below φ (e.g. Churchill cannot reach 51.6° directly). Otherwise the latitude effect is scored through O2–O4, not separately, to avoid double counting (Opinion).
- **Data.** Computed from the grid.
- **Canadian specifics.** Canso pad centre 45°18'37.40"N, 060°59'35.85"W (**Fact** `mls2018canso`). MLS advertises 45° minimum LEO, 90° polar and 98° SSO (**Fact** `mls2026spaceport`). Churchill is on the "59th parallel" (`pc2026churchill`).
- **Flags.** Churchill 58.7° is `UNVERIFIED` to the decimal (orbital notes); the case summary gives 58.73 (see Conflicts).

### O2 Earth-rotation velocity gain
- **Definition.** Eastward surface speed v_rot = a·ω·cos φ inherited by a prograde launch.
- **Why it matters.** Free ΔV for eastward launches; about zero for polar, negative for retrograde.
- **How measured.** a·ω = 465.10 m/s (**Estimate** from **Fact** WGS 84 inputs `nga2012world`; MIT rounds to ≈463 m/s `martinezsanchez2005performanceb`). Effective gain ≈ v_rot·cos β, β measured from east (**Fact** `martinezsanchez2005performanceb`).
- **Thresholds.** No published threshold found; continuous.
- **Role.** SCORE for M and G only (Opinion), weighted by the mission mix (O7).
- **Data.** Computed.
- **Canadian specifics.** Canso ≈ 327 m/s, Churchill ≈ 242 m/s (**Estimate**, orbital notes §0).

### O3 GEO plane-change ΔV penalty
- **Definition.** Extra ΔV to rotate the orbit plane from i = φ to 0° for a geostationary mission.
- **Why it matters.** It is the main reason high-latitude sites are poor for GEO.
- **How measured.** Law-of-cosines apogee burn, idealized (single impulsive burn at apogee of a 200 km × GEO transfer orbit) (**Estimate** method from `martinezsanchez2005performance`).
- **Values.** Penalty vs equator ≈ 780 m/s at Canso and ≈ 1 150 m/s at Churchill; Cape ≈ 359 m/s; Andøya ≈ 1 436 m/s (**Estimate**, orbital notes §0). MIT lecture gives different absolute values (Cape ≈ 2 102 m/s, equator ≈ 1 573 m/s) with other assumptions; ranking agrees.
- **Thresholds.** No published threshold found. The notes recommend using the continuous ΔV penalty (Opinion).
- **Role.** SCORE (G only).
- **Canadian specifics.** **Opinion** (orbital notes): Canadian sites are uncompetitive for GEO unless the customer accepts a ≈0.8–1.2 km/s penalty.
- **Flags.** Model choice must be fixed and stated (see Conflicts).

### O4 Retrograde (SSO) rotation penalty
- **Definition.** For retrograde orbits Earth's rotation must be cancelled, a small ΔV cost.
- **How measured.** ≈ v_rot·|sin Az|; ≈ 65 m/s from Canso for SSO (**Estimate**, small-angle linearization from `martinezsanchez2005performanceb`).
- **Thresholds.** None published.
- **Role.** SCORE (P). Small compared with other P factors (Opinion).
- **Canadian specifics.** SSO azimuths ≈ 348.6° (NNW) or 191.4° (SSW) from Canso; 344.5° or 195.5° from Churchill (**Estimate**, inertial). Comparison: Andøya targets 90–110.6° (`andoya2026orbital`, `andoyandefficient`); Kodiak ≈ 59–110° (`faa2024pacific`).

### O5 Launch-azimuth fan over water or empty land
- **Definition.** The set of azimuths whose flight corridor and downrange impact areas avoid populated land, for each orbit class.
- **Why it matters.** Most siting models use an over-water azimuth as a hard filter (**Fact** `wu2024spaceport`); in the MCDA studies "flight trajectory / drop zone" is the top safety sub-criterion (46.9 % of Safety in `oz2022decision`; #1 sub-criterion at 21 % in `perwitasari2019indonesia`).
- **How measured.** Inertial azimuth from cos i = cos φ·sin Az (two solutions, Az and 180° − Az) (**Fact** `martinezsanchez2005performanceb`, `orbiterwiki2026launch`); the flown azimuth differs because Earth rotation is subtracted (`orbiterwiki2026launch`). Regulatory corridor (US site-location review): runs to 5 000 nm downrange or until the instantaneous impact point (IIP) leaves Earth, containing debris of ballistic coefficient ≥ 3 psf (**Fact** `faa2026launchcorridor`). Appendix A builds it without a trajectory: debris dispersion radius Dmax 1.20–2.14 nm and overflight exclusion distance 3.30–12.86 nm by vehicle class, segments at 10 nm and 100 nm (**Fact** `faa2026method`). `wu2024spaceport` tests hazard buffers of 5°, 7.5° and 10° around each trajectory.
- **Thresholds.** An overflight exclusion zone is required wherever 1×10⁻⁴ would be exceeded with one person in the open (**Fact** `faa2026launchcorridor`). Fan width itself: no published threshold.
- **Role.** EXCLUDE a cell for a class if no feasible azimuth exists; SCORE by fan width and by the exposure of the best azimuth (S1). Method in `analysis/METHOD.md` §d.
- **Data.** Natural Earth admin-0 (coast/land), GHS-POP 100 m (EE), StatCan 2021 Ecumene ("inhabited" = ≥0.4 persons/km²), GEBCO_2026 (CATALOG §1, §6).
- **Canadian specifics.** Canso: southerly polar/SSO azimuths (≈180–191°) over open Atlantic; MLS's 2018 registration describes all trajectories heading south toward the Caribbean (**Fact** `mls2018canso`); trajectory about 181° from true north (**Fact** `mls2018canso`). A northerly SSO azimuth (≈349°) would cross Cape Breton, the Gulf of St Lawrence and Quebec/Labrador (**Opinion**, needs GIS). Churchill northward (≈344–360°) crosses Hudson Bay, Nunavut, Arctic Ocean; southward crosses Manitoba and the US (**Opinion**). Benchmarks: Andøya azimuths −60° to +5° → 90–110.6° (**Fact** `andoyandefficient`); Electron LC-1 39–120°, LC-2 38–60° inclinations (**Fact** `rocketlabndelectron`); Kodiak markets the "largest launch azimuth range" (`aac2026spaceports`).
- **Flags.** Greenland, US and Saint-Pierre-et-Miquelon overflight `UNVERIFIED` (GIS task). US overflight coordination `UNVERIFIED`.

### O6 Launch-window and node geometry
- **Definition.** Number of daily launch opportunities into a given orbital plane: one per day for i = φ, two for i > φ.
- **Source flag.** Taken from Bate, Mueller & White as reproduced in an OER chapter, **not separately cited and no key in refs.bib** (orbital notes §1.11). Treat as textbook background.
- **Role.** CONTEXT. It follows from O1 and does not separate sites beyond that (Opinion).

### O7 Mission-demand mix
- **Definition.** Expected share of launches per orbit class; used to weight per-class results.
- **Literature.** `wu2024spaceport` clusters historical launches into five mission types (k-means on semi-major axis and inclination). Canadian satellite companies and agencies spent nearly $140M on foreign launch services in 2019–2024 (**Fact** `tc2026question`). Consultancy forecasts ($40B domestic market, ≈$2T global by 2040) are secondary and low quality; **do not use as inputs** (`tc2026minister`, `dnd2026minister`).
- **Role.** CONTEXT / weighting input. Results are reported per class; a combined ranking needs a mix (open decision).
- **Data.** GCAT (CC-BY 4.0; host blocked in sandbox, manual download) (CATALOG §16).
- **Flags.** Orbit-class launch counts were not obtained (env notes gap 5).

---

## S. Safety

### S1 Downrange overflight population exposure (Ec screen)
- **Definition.** Expected casualties per mission among the public, Ec = Σ Pᵢ·A_cᵢ·D_pᵢ (failure probability × casualty area × population density) (**Fact** `faa2000expected`).
- **Why it matters.** It is the binding legal safety criterion in the US and in Transport Canada's draft.
- **How measured.** Casualty areas from breakup modelling; population near the pad from census block groups to 100 nm and 1°×1° grids beyond (**Fact** `faa2000expected`). A siting tool lacks vehicle failure probabilities, so it can only use a population-exposure proxy inside the corridor (Opinion).
- **Thresholds.** Part 450: collective Ec ≤ 1×10⁻⁴, individual ≤ 1×10⁻⁶ per launch (**Fact** `faa2026safety`). TC draft (v0.4, 2025-04-30): same numbers (**Fact** `tc2025application`). RCC 321-23: individual 1×10⁻⁶, collective 100×10⁻⁶ per mission (**Fact** `rcc2023common`). Australia: 1×10⁻⁴ / 1×10⁻⁶ (**Fact** `asa2019flight`). Legacy 30×10⁻⁶ (AC 431.35-1) is superseded (`faa2000expected`, `faa2026safety`). `santoro2018spaceport` borrows 1×10⁻⁴ for Italy. TC also requires public notice of any region holding 97 % of casualty-capable debris from normal flight (`tc2025application`). Literature weight: population density 21.9 % (`oz2022decision`).
- **Role.** EXCLUDE where the overflight exclusion zone (O5) contains inhabited land; SCORE by corridor population exposure.
- **Data.** GHS-POP R2023A 100 m in EE; StatCan 2021 DA + Census Profile for official counts; Ecumene as uninhabited mask (CATALOG §1). Orbital notes also suggested NASA SEDAC GPW and LandScan (LandScan licence unverified).
- **Canadian specifics.** **Opinion** (orbital notes): use the Part 450 / TC-draft numbers as hard constraints, flagged "draft Canadian, mirrors US" until C-28 regulations exist.
- **Flags.** Screening proxy only; not a licensing Ec.

### S2 Pad hazard area and residential setback
- **Definition.** Distance from pad and propellant storage to the public, set by explosive quantity-distance (QD) and countdown exclusion zones.
- **Thresholds.** Part 420 Appendix E TNT equivalence: LO₂/RP-1 20 % up to 500 000 lb + 10 % above; LO₂/LH₂ greater of 8·W^(2/3) or 14 %; N₂O₄/UDMH+N₂H₄ 10 %. Public-area distance (Div 1.1): 1 250 ft for 450–30 000 lb NEW; 40·NEW^(1/3) for 30 000–100 000 lb; 2.42·NEW^0.577 for 100 000–250 000 lb; 50·NEW^(1/3) above (**Fact** `faa2026tables`). TC draft metric relation −251.7 + 118.8·ln(NEQ), NEQ 204–227 477 kg (**Fact** `tc2025application`).
- **Worked example.** Canso 2018 vehicle → NEW ≈ 103 800 lb → public-area distance ≈ 580 m (**Estimate**, orbital notes §3.4). Actual Canso final-countdown exclusion radius was 2 km, accepted by TC; nearest residence ≈ 3 km, opposite the trajectory (**Fact** `mls2018canso`). Case file: residents within 3–4 km are a real constraint (`petracek2026canso`).
- **Role.** EXCLUDE cells with inhabited land within a vehicle-class radius (radius is an open decision; see METHOD).
- **Data.** GHS-POP; Ecumene.
- **Flags.** DESR 6055.09 and NASA-STD-8719.12 K-factors not extracted (`UNVERIFIED`). Geo notes said Part 420 tables were not opened; the orbital notes did open them (see Conflicts).

### S3 Stage and fairing drop zones
- **Definition.** Areas where spent stages and fairings fall on nominal flights.
- **Facts.** 2018 Canso design dropped first stage and fairing just over 2 000 km south, no recovery (`mls2018canso`). Australia defines drop zones as 3-sigma (0.997) footprints; no launch if anyone may be inside the 1×10⁻⁶ individual-risk contour (`asa2019flight`).
- **Role.** SCORE inside O5: a feasible azimuth must have open water or empty land at drop-zone range (Opinion).
- **Data.** GEBCO, Natural Earth admin-0.
- **Case lesson.** Plesetsk sustains high-inclination launches with northward drop zones over sparse land (`wikipedia2026plesetsk`); Wenchang was built coastal so debris falls at sea (`wikipedia2026wenchang`); Xichang has recurring debris falls near populated areas (gov_summary.csv).

### S4 Toxic propellant dispersion
- **Facts.** §450.139 requires a toxic release hazard analysis; thresholds must be "accepted by the Administrator", no specific AEGL/ERPG mandated; kerosene exempt by default (`faa2026toxic`). US ranges use REEDM and LATRA with statistical then measured winds (`nrc2000streamlining`). Canso 2018 upper stage used NTO/UDMH; payloads may carry hydrazine/MMH (`mls2018canso`). TC draft requires toxic hazard areas with evacuation plans or met constraints (`tc2025application`).
- **Role.** CONTEXT, applied as a propellant-class scenario multiplier on S2 (Opinion, orbital notes).
- **Case lesson.** Baikonur UDMH drop-zone contamination: prefer non-toxic propellants (gov_summary.csv; Opinion in case file).
- **Flags.** Hydrazine/N₂O₄ AEGL values `UNVERIFIED`.

### S5 Airspace conflict and air-traffic disruption
- **Facts.** Aircraft hazard areas sized for P(impact) ≤ 1×10⁻⁶ (`faa2026safety`). Pre-launch closures often run from the surface up, at least 100 miles downrange and tens of miles wide (`larson2018protecting`). Air-traffic rerouting cost ≈ $293 per affected flight from OpenSky ADS-B (`wu2024spaceport`). Canso planned restricted airspace to 60 000 ft with NAV CANADA NOTAMs (`mls2018canso`). `alkhaleefah2025proposed` treats restricted airspace as a constraint; `dft2014supporting` requires segregated airspace; `santoro2018spaceport` screens on airspace.
- **Role.** SCORE (distance from major airports and, if data allow, air-route density); optional EXCLUDE for restricted/danger areas once data reuse is cleared (Opinion).
- **Data.** OurAirports (public domain); Designated Airspace Handbook PDF (reuse terms not stated); openAIP (CC BY-NC); NAV CANADA data needs a paid licence (CATALOG §12). OpenSky historical access `UNVERIFIED`.

### S6 Maritime traffic and navigation warnings
- **Facts.** TC draft requires Coast Guard/TC agreements (NOTMAR, NAVWARN, NAVAREA) (`tc2025application`). Canada coordinates NAVAREA XVII and XVIII (`ccg2026navigational`). RCC 321-23: warning area for non-mission ships where P > 10×10⁻⁶ (`rcc2023common`).
- **Role.** CONTEXT (no shipping-density dataset in CATALOG).
- **Flags.** Which NAVAREA covers the Nova Scotia offshore is `UNVERIFIED`.

### S7 Foreign territory and FIR overflight
- **Facts.** Andøya polar launches need danger areas in the Norwegian, Icelandic and Greenland FIRs, coordinated with Avinor and Isavia (`bogan2024andoya`). Starbase failure debris crossed international and airspace boundaries (`wikipedia2026starbase`). Esrange's overland impact zone creates cross-border overflight issues (`caanorway2025report`).
- **Role.** SCORE: number of foreign land areas (and, when data exist, FIRs) crossed by the best feasible azimuth (Opinion, orbital notes §3.6).
- **Canadian specifics.** Saint-Pierre-et-Miquelon (France), Bermuda/US airspace and transatlantic routes for Atlantic sites (Opinion, Starbase case file); US territory for southward Churchill launches (Opinion).
- **Data.** Natural Earth admin-0 for land; **no FIR boundary dataset in CATALOG** (gap).

### S8 Critical assets and neighbouring operations
- **Facts.** Critical asset 1×10⁻³ / critical payload 1×10⁻⁴ loss of functionality; neighbouring operations personnel Ec ≤ 2×10⁻⁴, individual ≤ 1×10⁻⁵ (`faa2026safety`); RCC equivalents (`rcc2023common`).
- **Role.** CONTEXT (matters inside multi-user sites, not between candidate regions).

### S9 Re-entry and disposal areas
- **Facts.** Part 450 re-entry uses the same 1×10⁻⁴ / 1×10⁻⁶ / aircraft 1×10⁻⁶ criteria; disposal must meet them or target a broad ocean area (`faa2026safety`). TC draft waives atmospheric-disposal criteria if casualty area < 7 m² or target is a broad ocean area (`tc2025application`). Over 70 % of rocket bodies deorbited 1992–2022 re-entered uncontrolled (`byers2022unnecessary`). C-28 creates certified re-entry sites (`lop2026legislative`).
- **Role.** CONTEXT.

### S10 Annual (cumulative) risk
- **Facts.** RCC 321-23 annual collective 3000×10⁻⁶ for the general public (`rcc2023common`); Australia 1×10⁻⁵ individual per year (`asa2019flight`).
- **Role.** CONTEXT; becomes relevant if the tool models cadence (P1).

---

## G. Geography and terrain

### G1 Land area for one launch complex
- **Definition.** Contiguous land, free of masks, large enough for pad, integration building, propellant farm and explosive clear zones.
- **Benchmarks.** Canso: project footprint ≈ 20 ha on a 160 ha lot, and 13.5 ha developed on a 960.6 ha parcel (**both Fact** `mls2018canso`; see Conflicts). Kodiak: 3 717 acres core state land + 7 048 acres outlying (`faa2016kodiak`). US average ≈ 23 000 acres (`jones2025spaceportopia`). Finger & McCleskey measure capacity by explosive NEW (`finger2010spaceport`).
- **Thresholds.** No published minimum area. **Opinion** (geo notes): pass/fail on a minimum derived from QD tables (S2) for the target vehicle class.
- **Role.** EXCLUDE below a minimum (open decision); spare area scored under P2.
- **Data.** Derived from masks. Provincial Crown land layers `UNVERIFIED`.

### G2 Terrain slope
- **Definition.** Ground gradient at the site and along transporter routes.
- **Thresholds.** The only number found: maximum 2.9° incline on the LC-39A transporter-erector ramp (**Fact** `spacex2025falcon`). **No spaceport-specific slope threshold found.**
- **Role.** EXCLUDE above a threshold (open decision, same logic as the airport study) + SCORE (flatter is better).
- **Data.** MRDEM-30 (NRCan, 30 m, EPSG:3979, OGL) is current; NRCan/CDEM in EE is legacy; HRDEM 1–2 m partial (CATALOG §2; `nrcanndhrdem`).
- **Canadian specifics.** Canso is undulating, 1–20 m asl, with bedrock outcrops and bogs (`mls2018canso`). Northern DEMs usually lack bare-earth models, so slope is biased by vegetation (Opinion; minor in tundra).

### G3 Seismic hazard
- **Facts.** Seismic risk was in the Space Florida viability list (`finger2010spaceport`). NRCan publishes 2020 NBC hazard maps (PGA etc. at 2 % in 50 years) and a site tool (`nrcan2020seismic`).
- **Role.** SCORE (continuous PGA) (Opinion). Low weight expected.
- **Data.** NRCan 2020 hazard (licence not stated; **not in CATALOG**, gap). Not available as a global layer for the backtest.

### G4 Permafrost and ground ice
- **Facts.** Permafrost warming ≈ 0.1 °C/decade (central Mackenzie Valley) and 0.3–0.5 °C/decade (high Arctic); active layer +≈10 % since 2000 in the Mackenzie Valley; thaw projected to affect northern infrastructure (`derksen2019changes`).
- **Role.** SCORE penalty by permafrost zone (Opinion).
- **Data.** Atlas of Canada permafrost (compiled 1978–1995; old) and GSC ground ice map (CATALOG §11). Canada-only (not in backtest).

### G5 Water bodies
- **Role.** EXCLUDE cells that are water (as in the airport study). Sea launch is out of scope (Opinion).
- **Data.** JRC Global Surface Water in EE; CanVec hydro (CATALOG §6).

### G6 Coastal flooding, storm surge and salt air
- **Facts.** Space Florida's list included storm surge and salt-laden air (`finger2010spaceport`). Low coastal pads at KSC face flood risk (case `wikipedia2026ksc`). Canso EA expects more frequent and extreme Atlantic storms (`mls2018canso`).
- **Role.** CONTEXT (no published threshold; elevation reported from DEM) (Opinion).

---

## I. Infrastructure and access

### I1 Port access for oversize stages (including sea-ice season)
- **Facts.** Canso stages to be shipped to Mulgrave and barged to the Port of Canso, RP-1 also by sea (`mls2018canso`). Churchill was chosen partly because it was reachable by air, sea and rail (`taylor2002exploring`). CIS median ice seasons: early January to late May off East Newfoundland; late November/early December to end of June off Labrador (`eccndice`). Most Arctic marine regions projected seasonally ice-free by 2050 (`derksen2019changes`).
- **Role.** SCORE: distance to nearest suitable port × ice-free season (Opinion).
- **Data.** Natural Earth ports + CanVec nautical facilities, hand-checked; TC port list has no coordinates; CIS 1991–2020 ice normals (CATALOG §10, §13). NGA World Port Index could not be fetched.

### I2 Road and rail access
- **Facts.** Canso needed a new 2.4 km × 30 m access road (`mls2018canso`). NRWN gives national rail (`nrcan2021nrwn`).
- **Role.** SCORE (distance to paved road and to rail).
- **Data.** NRWN, NRN (CATALOG §13). Bridge/tunnel clearance data `UNVERIFIED`.

### I3 Airport with scheduled service
- **Facts.** Vandenberg ≈ 3 h drive from LAX, ≈ 1 h from Santa Barbara (`spacex2025falcon`); Electron payloads clear customs in Auckland (`rocketlabndelectron`).
- **Role.** SCORE (distance to nearest airport with scheduled jet service) (Opinion).
- **Data.** OurAirports (CATALOG §12–13).

### I4 Electric power grid
- **Facts.** Canso estimated 1 000–3 000 kW during launch operations, generator backup (`mls2018canso`; units ambiguous). Kodiak LP3 "4 megawatt-hours" (`faa2016kodiak`; units `UNVERIFIED`). Wallops mobile units 160–175 kW (`nasa2024wallops`).
- **Role.** SCORE (distance to transmission line).
- **Data.** CanVec power lines (frozen 2019) cross-checked with OSM (ODbL; keep separate) (CATALOG §14).

### I5 Water for deluge and sound suppression
- **Facts.** LC-39B tower holds ≈ 400 000 US gal (capacity, not per-launch use), released in < 30 s at up to 1.1 million gal/min (`nasa2021pad39b`); Canso ≥ 950 000 L tower, up to 375 000 L per launch (cancelled Cyclone-4M; not yet verified) (`mls2018canso`); Kodiak 50 000 gal extra per liquid launch (not yet verified) (`faa2016kodiak`). Very different vehicle classes; do not compare directly. Per-launch ≈ 0.2–1.5 million L small-to-heavy (**Estimate**, geo notes).
- **Role.** CONTEXT (no supply dataset; winter freezing and discharge permits are design issues, Opinion).

### I6 Propellant and industrial-gas supply
- **Facts.** Canso planned 80 000 gal LOX, 30 000 gal RP-1, 5 000 gal each NTO and UDMH (`mls2018canso`). LC-39B LH2 sphere 4 732 m³, boil-off ≈ 0.03 %/day (`nasa2022lh2`, `nasa2021pad39b`).
- **Role.** CONTEXT. **Opinion** (geo notes): LOX/RP-1 and LOX/methane are realistic in Canada; distance to air-separation plant and fuel terminal would be the metric, but no dataset was opened (`UNVERIFIED`).

### I7 Workforce and housing
- **Facts.** Workforce proximity/availability are among the most consistent drivers in the GIS-AHP thesis (`alkhaleefah2025proposed`); Wu used commute time and median house value (`wu2024spaceport`). Atlantic Canada ≈ 10 000 direct aerospace and defence jobs (`acoa2026historic`); space sector 13 888 people in 2023 (`tc2026minister`).
- **Role.** SCORE: relevant labour force within a drive-time radius (radius open decision; geo notes suggest 60–90 min, Opinion).
- **Data.** StatCan 2021 Census Profile by DA; ISED NAICS 3364 by province (CATALOG §15; `statcan2022profile`).

### I8 Existing range, instrumentation and government land
- **Facts.** Wallops: 9 fixed and 6 mobile telemetry antennas, radars, command transmitters, twice-daily radiosondes (`nasa2024wallops`). Electron uses the Chatham Islands for downrange tracking (`rocketlabndelectron`). A site on federal land (e.g. a DND base) triggers IAA ss. 81–91 (`scc2023reference`, env notes §1.7).
- **Case lessons.** Wallops/MARS: provincial-style authority on a federal range is low-cost entry (`wikipedia2026mars`); Andøya built on a 60-year sounding-rocket operator (`cryopolitics2022andoya`); Sriharikota and Jiuquan: private pads on state ranges sped private launch (`wikipedia2026sdsc`).
- **Role.** CONTEXT (no federal/DND land layer in CATALOG; gap).

---

## W. Weather and climate

The method combines W1, W3–W7 into one **hourly availability index** (% of hours when all rules pass), so these are not scored as separate layers (avoids double counting; see METHOD §e).

### W1 Surface wind
- **Thresholds.** Atlas V: no launch if peak pad wind > 33 kt (`nasa2013atlas`). SLS: ≤ 29 kt at 132.5 ft up to 39 kt at 457.5 ft; no rollout > 40 kt (`nasa2022artemis`). Shuttle: 19–34 kt at 60 ft by direction (`nasa2011shuttle`). Canso go/no-go also set to keep exhaust away from people (`mls2018canso`).
- **Canadian specifics.** Hart Island (3.5 km from Canso) mean 23 km/h, gusts to 139 km/h, mostly westerly (2011–2016) (`mls2018canso`). Kodiak mean 11 mph (`faa2016kodiak`).
- **Data.** ERA5 hourly in EE (10 m, 100 m winds, `instantaneous_10m_wind_gust`); ECCC normals (CATALOG §7–8).
- **Flags.** Threshold heights (pad, 60–457.5 ft) differ from ERA5 10/100 m levels.

### W2 Upper-level winds and shear
- **Facts.** No fixed public numeric limit (Atlas V, SLS) (`nasa2013atlas`, `nasa2022artemis`); excluded from the 45 WS probability-of-violation forecast because it is vehicle-specific (`ussfndlaunch`). Wind-pair databases for KSC (≈1.38 million pairs), Vandenberg (2 258), Wallops (408) (`decker2013development`). Andøya polar night jet up to 500 km/h (`nato2024scientists`). Esrange WRF probability of detection > 60 % (`fonseca2018wind`).
- **Role.** CONTEXT now (report 200–300 hPa wind statistics); SCORE once CDS access and a vehicle-class envelope exist.
- **Data.** ERA5 pressure levels via Copernicus CDS only (account needed; CATALOG §8). Not in EE `ECMWF/ERA5/HOURLY`.

### W3 Lightning
- **Facts.** About one-third of Cape countdowns delayed or scrubbed by lightning threats (`gardner2024field`); LLCC scrubs ≈ 5 %, delays ≈ 35 % (pre-1998 data); scrub cost $150 000 to > $1 000 000 (`roeder2006survey`). LLCC in NASA-STD-4010A, e.g. wait 30 min after lightning within 10 nmi (`nasa2023lightning`); the current standard is NASA-STD-4010B (27 Aug 2026), which superseded 4010A (`nasa2026lightning`).
- **Canadian specifics.** Flash density ≈ 2.1 flashes/km²/yr in SW Ontario (≥ 3 locally) vs ≈ 0.1 over Nova Scotia, PEI, Newfoundland and Labrador, northern/eastern Quebec, BC coasts and most of the North; New Brunswick ≈ 0.5, southern NWT ≈ 0.25 (`eccndlightning`).
- **Role.** SCORE (flash density or thunder hours).
- **Data.** GLM Thunder Hour 0.05° monthly 2019+ (to ≈ 66°N); MSC 2.5 km density (forward collection only); CLDN archive needs an application (CATALOG §9).

### W4 Cloud-rule lightning criteria
- **Thresholds.** No launch with cloud layers ≥ 1.4 km thick with any part between 0 °C and −20 °C within 5 nmi; no flight through cumulus with tops ≤ −5 °C; triboelectrification rule below −10 °C at ≤ 910 m/s (`nasa2023lightning`).
- **Why it matters for Canada.** **Opinion** (geo notes): low lightning density does not mean few LLCC violations; cloud rules will trip often in cold maritime and Arctic climates.
- **Role.** SCORE. Proper evaluation needs ERA5 pressure-level temperature/cloud (CDS); EE total cloud cover is only a crude proxy.

### W5 Ceiling, visibility and fog
- **Thresholds.** Atlas V ceiling ≥ 6 000 ft, visibility ≥ 4 nmi (`nasa2013atlas`); Shuttle 8 000 / 6 000 / 4 000 ft (`nasa2011shuttle`).
- **Canadian specifics.** C-FOG: September fog in 1.1–10.1 % of Atlantic Canada airport observations; Grand Banks summer ship-based fog ≈ 45 %; St John's ≈ 22 % at sunrise in May (`dorman2021large`).
- **Role.** SCORE (availability index). AFSS may relax tracking-driven ceiling rules (Opinion).
- **Data.** ERA5 total cloud cover is not a ceiling; ECCC fog days confirmed only in 1951–1980 normals (`eccndcanadian`).

### W6 Precipitation
- **Thresholds.** No precipitation at pad or in flight path (Shuttle `nasa2011shuttle`; SLS `nasa2022artemis`); disturbed-weather rule (`nasa2023lightning`).
- **Canadian specifics.** Deming (17.8 km from Canso) 1 440.5 mm/yr (`mls2018canso`). Canadian precipitation projected +7 % (RCP2.6) to +24 % (RCP8.5) by late century (`zhang2019changes`).
- **Data.** ERA5 hourly in EE (precipitation band name not listed in CATALOG; verify).

### W7 Temperature extremes and cold soak
- **Thresholds.** Shuttle: no tanking if 24 h average < 41 °F; minimum launch 36–48 °F (`nasa2011shuttle`). SLS: minimum 38–49 °F (`nasa2022artemis`). Illustrative heritage band ≈ 2–9 °C (**Estimate**, geo notes). Current Falcon and Electron guides publish no numeric ambient limits in the parts read.
- **Canadian specifics.** Churchill enclosed and heated pads below −40 °C (`taylor2002exploring`). Deming extreme min −25.0 °C (`mls2018canso`). Challenger context (`rogers1986report`).
- **Data.** ERA5 hourly (2 m temperature band not listed in CATALOG; verify); ECCC normals.

### W8 Sea state and recovery weather
- **Facts.** A Falcon 9 launch was postponed when currents at the drone ship ≈ 400 miles downrange were too strong (`clark2020next`). No published wave-height limits found.
- **Role.** CONTEXT.

### W9 Climate-change trends
- **Facts.** Canada warmed 1.7 °C (1948–2016), north 2.3 °C (`zhang2019changes`); summer sea ice −5 to −20 % per decade since 1968 (`derksen2019changes`).
- **Role.** CONTEXT, run as scenarios (Opinion, geo notes).

### W10 Solar and auroral activity
- **Facts.** SLS LCC include solar activity (`nasa2022artemis`); Churchill was chosen because of auroral activity (`taylor2002exploring`).
- **Role.** CONTEXT (no threshold or data layer).

---

## E. Environment

### E1 Protected areas under the pad footprint
- **Facts.** A new aerodrome or runway in a wildlife area, or a contrary work in a national marine conservation area, triggers designated-project status (`canada2019physical`). No spaceport-specific threshold found.
- **Role.** EXCLUDE (as in the airport study; Opinion, env notes).
- **Data.** CPCAD Dec 2025 (licence `UNVERIFIED`); WDPA in EE (commercial use restricted) (CATALOG §4). WDPA is the backtest layer.

### E2 Protected or recreation land under hazard areas
- **Case facts.** Overflight of Cumberland Island National Seashore was a central objection at Spaceport Camden (`gpb2022voters`); Starbase hazard areas over a public beach and refuge led to litigation (`texastribune2025texas`); the heritage-agreement variation Whalers Way needed to clear vegetation was refused because the land is a recognised conservation area; a modified proposal remains possible (`wikipedia2026whalers`, `martincid2026australia`).
- **Role.** SCORE (area of protected land inside the near-field corridor).
- **Data.** CPCAD; WDPA.

### E3 Species-at-risk critical habitat
- **Facts.** Canso considered American eel, Atlantic salmon (Eastern Cape Breton), Atlantic sturgeon, striped bass, brook floater, yellow lampmussel; most judged unlikely on site (`mls2018canso`). Whalers Way: ≈ 24 ha clearing of habitat critical to an endangered bird (`acf2024rockets`).
- **Role.** CONTEXT until the SARA critical-habitat data is confirmed; then EXCLUDE for footprint (Opinion).
- **Flags.** SARA text and spatial data `UNVERIFIED`.

### E4 Wetlands
- **Facts.** Canso became a Nova Scotia Class 1 EA partly because it could affect > 2.0 ha of wetland (`mls2018canso`). Other provinces `UNVERIFIED`; federal wetland policy not opened.
- **Role.** SCORE (wetland share of cell).
- **Data.** NALCMS wetland class as proxy (Opinion); provincial inventories `UNVERIFIED`.

### E5 Marine ecosystems and fisheries
- **Facts.** Canso registration names *Fisheries Act* s.35, Notices to Mariners, the inshore fishermen's association and lobster fishing areas 31a/31b open mid-April to June (`mls2018canso`). Kodiak: road, beach and fishery access are the main friction (`alaskapublic2022commercial`). Andøya: fisheries dialogue (gov_summary.csv).
- **Role.** CONTEXT (no fisheries layer in CATALOG).

### E6 Noise and sonic boom
- **Facts.** Canso: LAmax 102 dBA / Lmax 120 dB in Canso; below a 115 dBA guideline beyond ≈ 1.1 km; 111 dB ≈ 1 damage claim per 1 000 households, 120 dB ≈ 1 per 100; boom 6.9 psf, ≈ 60 km over the Atlantic (`mls2018canso`). Falcon 9 flyback boom ≈ 128 dB at 1 km, ≈ 87 dB at 25 km (`anderson2024flyback`). Vandenberg booms felt 60–100 miles away (`kellison2025here`).
- **Role.** SCORE: residents within distance bands standing in for the 111 dB and 120 dB contours (Opinion; real contours need a propagation model).
- **Data.** GHS-POP; StatCan DA.
- **Flags.** Canadian boom guidance (psf limit) `UNVERIFIED`.

### E7 Groundwater and drinking water
- **Facts.** Perchlorate: EPA interim advisory 15 µg/L (`epa2014technical`); Health Canada screening value 4 µg/L (`hc2020drinking`). Canso groundwater within 0.6 m of surface (`mls2018canso`).
- **Role.** CONTEXT (no national well layer).

### E8 Cumulative effects
- **Facts.** Canso sits within the Sable Wind Farm lease; EA assumed ≤ 8 launches/yr vs a site potential of up to 40/yr by 2029 stated in Isar's release (`mls2018canso`, `isar2026sovereign`).
- **Role.** CONTEXT.

---

## R. Indigenous rights and communities

### R1 Indigenous lands (reserves and settlement lands)
- **Role.** CONTEXT flag. CATALOG §5 (Opinion): drive engagement flags, not automatic exclusion; exclusion is a policy choice for Aboud and supervisors.
- **Data.** NRCan Aboriginal Lands of Canada Legislative Boundaries (OGL, monthly).

### R2 Treaty areas and expected consultation depth
- **Facts.** Duty to consult scales with claim strength and impact; rests with the Crown; no veto (`scc2004haida`). UNDRIP Act in force 2021-06-21; FPIC "builds on and goes beyond" the duty (`doj2021united`). Inuit Nunangat Policy: four regions, early engagement of Inuit Treaty Organizations (`cirnac2022inuit`). C-28 summary does not mention consultation (`lop2026legislative`).
- **Role.** CONTEXT: report overlapping rights holders and expected depth (low/medium/deep) (Opinion).
- **Data.** CIRNAC modern treaties, historic treaties, agreements (CATALOG §5). ATRIS `UNVERIFIED`.
- **Flags.** Number of modern treaties `UNVERIFIED`.

### R3 Community displacement
- **Facts.** Alcântara: Inter-American Court found Brazil internationally responsible for violating quilombola rights (judgment dated 2024-11-21, notified 2025-03-13) (`corteidh2024quilombola`, `corteidh2025press`); in 1980 Maranhão expropriated 52,000 ha holding 32 Quilombola communities, and in 1986–2001 the Air Force moved 312 families to seven agrovilas; the Court ordered collective title to 78,105 ha (`bowers2026quilombola`, re-sourced 2026-12-03). Wenchang relocated > 6 000 people (`wikipedia2026wenchang`).
- **Role.** EXCLUDE, implemented through S2 and the population mask (Opinion, env notes).

### R4 Social licence and community benefit
- **Facts.** IBA contents (`gibson2015iba`); social licence (`prno2012exploring`); Canso approval conditions include a community liaison committee (`globalnews2019canso`).
- **Case lessons.** Kourou 2017 strike halted launches (gov_summary.csv, `wikipedia2026csg`); Arnhem land-council delays drove the operator away (`australianaviation2024ela`); Andøya Sami heritage (Bukkekjerka) inside the footprint.
- **Role.** CONTEXT.

---

## L. Regulation and legal

### L1 Impact-assessment pathway
- **Facts.** *Reference re IAA*, 2023 SCC 23, struck the designated-projects scheme, upheld ss. 81–91 (`scc2023reference`); amendments in force 2024-06-20 (`iaac2024amended`). Physical Activities Regulations have no spaceport item; new aerodrome with runway ≥ 1 000 m is item 46 (`canada2019physical`). Nunavut: NPC conformity ≤ 45 days, NIRB screening ≤ 45 days (`nirb2026projects`), full review up to 400 days (`cirnac2026impact`). NL St. Lawrence EA released in 44 days (`nl2025st`).
- **Role.** CONTEXT: per-cell label (provincial EA / federal lands / land-claim regime) (Opinion).

### L2 Launch authorization regime
- **Facts.** Interim program: case-by-case Ministerial authorization, up to 15 departments, province consulted; spaceports not licensed (`tc2026commercial`). C-28 at House committee after second reading 2026-11-26 (`parl2026c28`).
- **Role.** CONTEXT: national, does not separate sites until C-28 regulations exist (Opinion, env notes §0).
- **Case lessons.** NordSpace's 2025-08-29 attempt, on the final day of its launch authorization, was halted at ignition, so a new authorization was needed ("one-day" authorization is an inference, UNVERIFIED) (`nordspace2026launch`, `wikipedia2026atlantic`); SaxaVord needed three licences, each taking months (`caa2025uks`); Sweden's old space act was a bottleneck (`ivandnew`).

### L3 Site approvals already held and EA envelope
- **Facts.** Canso approved 2019-06-04 under the NS *Environment Act* (`nse2019canso`); envelope was a maximum of 8 launches/yr of the Cyclone-4M (kerosene/LOX first stage, UDMH upper stage) (`nse2019canso`, `cbc2019canso`); NL project released from EA with conditions; the project describes an eventual peak of 20 launches/yr (`nl2025st`; the 20 is the project description, not a release condition).
- **Role.** CONTEXT (only for named proposals).

### L4 Federal zoning around certified sites
- **Facts.** C-28 adds zoning powers after a "reasonable attempt" to agree with the province (`lop2026legislative`).
- **Role.** CONTEXT.

### L5 TSA, ITAR, Controlled Goods
- **Facts.** TSA negotiated 2024-08-02, unsigned and not in force as of 2026-10-05 (`gac2024canada`, `boucher2026canadian`); without it US-origin rockets cannot fly from Spaceport Nova Scotia (`boucher2026canadian`). CGP underpins the ITAR exemption (`pspc2026about`).
- **Role.** CONTEXT (national).

### L6 Land tenure
- **Facts.** Canso Crown land tenure has a 60-day cancellation clause (`spaceq2026maritime`); Kodiak is state land (`faa2016kodiak`).
- **Role.** CONTEXT (Crown land layers `UNVERIFIED`).

---

## C. Cost and economics

### C1 Capex / opex benchmarks
- **Facts.** DND $200M / 10-year pad lease (≈ $20M/yr, **Estimate**) (`dnd2026minister`); Isar US$3.75M per quarter with a 30-month fee waiver after year 1, ≈ US$112.5M over 10 years (**Estimate**) (`globalnews2026german`, `isar2026sovereign`); Spaceport America FY24 budget $11.58M (`mclaughlin2023update`); construction cost `UNVERIFIED` (`lfc2021newsletter`). No peer-reviewed per-pad capex found.
- **Role.** CONTEXT.

### C2 Anchor tenants and demand concentration
- **Facts.** Virgin Galactic cut its monthly user fee to Spaceport America 73.5 % (first announced in 2024) while revenue from other customers grew (`dammassa2026spaceport`; "depends on one anchor tenant" was our inference, removed 2026-12-05); Canso now has DND and Isar (`dnd2026minister`, `globalnews2026german`); DND lease ≈ 99 % of Canso revenue (`spaceq2026maritime`).
- **Role.** CONTEXT (business, not location).

### C3 Insurance and third-party liability
- **Facts.** US MPL caps US$500M third party / US$100M government property (`uscongress2024liability`); indemnification to US$1.5B plus inflation since 1989 (`uscongress2024payment`); Canada: no amounts set (`lop2026legislative`).
- **Role.** CONTEXT (national).

### C4 Regional economic benefit
- **Facts.** Spaceport America 2022: 549 direct, 811 total jobs (`winingham2023economic`). "Up to 16 000 jobs" claim in Parliament: do not use (`hoc2026debates`).
- **Role.** CONTEXT, gross regional effect only.

---

## P. Operations

### P1 Cadence capacity and licence cap
- **Facts.** Canso EA 3 → 8/yr (`mls2018canso`); site potential up to 40/yr by 2029 per Isar's release (`isar2026sovereign`); Māhia licence up to 120/yr (`rocketlabndelectron`); Andøya up to 30/yr (`andoyandefficient`); Kodiak licence analysed 9/yr (`faa2016kodiak`); Starbase environmentally approved for up to 25/yr (2025 EA/FONSI; not a licence) vs ≤ 5 flown (`spacecom2025spacex`, `tpr2025faa`); SLC-40 45 h turnaround (`robinsonsmith2026spacex`).
- **Role.** CONTEXT.

### P2 Room for a second pad / multi-user capacity
- **Case facts.** Blue Origin LC-36 lost all orbital capability for 7+ months after one pad explosion (`sfn2026newglenn`); a single failure closed Kodiak for two years (`wikipedia2026psca`); Māhia's two pads allow launches within hours (`rocketlabndelectron`).
- **Role.** SCORE: spare contiguous unmasked area beyond G1 minimum (Opinion).

### P3 Range closures; fisheries and shipping conflicts
- **Facts.** Canso: restricted airspace to 60 000 ft, public closure on launch days, offshore clearing until ≈ T-3 h (`mls2018canso`). Vandenberg seasonal wildlife closures manageable when codified (`wikipedia2026vandenberg`).
- **Role.** CONTEXT (metric "fishing-days lost × launches/yr", Opinion).

### P4 Recovery operations (RTLS, droneship)
- **Role.** CONTEXT. `UNVERIFIED`: no source opened (orbital notes §1.9).

### P5 TT&C and autonomous flight safety
- **Facts.** TT&C ranked #4 at 10.9 % (`perwitasari2019indonesia`); FSS reliability 0.999 at 95 % confidence (`faa2026highly`); ESA/Isar/Andøya autonomous tracking (`esa2023tracking`). RCC 319-25 content `UNVERIFIED`.
- **Role.** CONTEXT. **Opinion**: AFSS reduces the need for downrange stations, favouring remote northern sites.

### P6 Network spatial resilience
- **Facts.** `wu2024spaceport` imposes ≥ 300 miles between selected spaceports.
- **Role.** CONTEXT (only for choosing several sites).

---

## Lessons from case studies that became factors

| Lesson (case) | Source | Became |
|---|---|---|
| Coastal site so debris falls at sea (Wenchang); recurring debris near people from inland site (Xichang) | `wikipedia2026wenchang`; gov_summary.csv | O5, S3 |
| ~63°N site works with northward drop zones over sparse land (Plesetsk) | `wikipedia2026plesetsk` | O5 allows empty land, not only water |
| Hazard areas over public beach/refuge → litigation (Starbase); overflight of national seashore (Camden) | `texastribune2025texas`; `gpb2022voters` | E2 |
| Debris crossed borders (Starbase); cross-border overflight (Esrange); foreign FIRs (Andøya) | `wikipedia2026starbase`; `caanorway2025report`; `bogan2024andoya` | S7 |
| Displacement without consultation → international judgment (Alcântara) | `corteidh2024quilombola` | R3 (exclusion), R2 |
| Land-council delays (Arnhem); Sami pasture (Esrange); local strike (Kourou) | `australianaviation2024ela`; `barentsobserver2024sami`; `wikipedia2026csg` | R1, R2, R4 |
| Residents within 3–4 km; Crown land 60-day clause (Canso) | `petracek2026canso`; `spaceq2026maritime` | S2, L6 |
| EA envelope (cadence, propellant) no longer matches plans (Canso) | `cbc2019canso`; `petracek2026canso` | L3, E8, S4 scenario |
| One pad explosion stops a single-pad site (LC-36); failure closes site (Kodiak) | `sfn2026newglenn`; `wikipedia2026psca` | P2 |
| Low coastal pads flood (KSC) | `wikipedia2026ksc` | G6 |
| Road, beach and fishery access friction (Kodiak) | `alaskapublic2022commercial` | E5, P3 |
| Approved ≠ achieved cadence (Starbase) | `spacecom2025spacex`; `tpr2025faa` | P1 |
| Single anchor tenant / single launcher strands sites (Spaceport America, SaxaVord, Esrange, Virgin Orbit, Churchill, Canso) | `wikipedia2026spaceport`; `newspaceeconomy2026rfa`; `wikipedia2026esrange`; `taylor2002exploring`; `wikipedia2026maritime` | C2 (CONTEXT; not spatial) |
| Existing range / federal land as low-cost entry (Wallops/MARS, Cape, Andøya, Sriharikota) | `wikipedia2026mars`; `faa2026spaceports`; `cryopolitics2022andoya`; `wikipedia2026sdsc` | I8 |
| Split siting: inland test site + coastal orbital site (Blue Origin) | case file (Opinion) | Orbit class T |
| Hypergolic drop-zone contamination (Baikonur) | gov_summary.csv | S4 |
| Attempt on the final day of the launch authorization was halted; a new authorization was needed (NordSpace) | `nordspace2026launch`; `wikipedia2026atlantic` | L2 |
| Heated enclosures allowed winter launches at −40 °C (Churchill) | `taylor2002exploring` | W7 (mitigation note) |

## Factors considered and dropped (with reason)

| Factor | Reason dropped from scoring |
|---|---|
| Stratospheric emissions (black carbon, alumina, NOx) | Effects depend on vehicle and propellant, not site (`ross2014radiative`, `maloney2022climate`, `ryan2022impact`; Opinion env notes). Possible polar-ozone latitude effect untested for Canada. |
| Remote Sensing Space Systems Act | Applies to payloads, not site choice (`gac2022independent`; Opinion). |
| UN treaty status, Liability Convention | National, identical for all Canadian cells (`unoosa2020status`, `clyde2025launching`). |
| Foreign ownership screening (Investment Canada Act) | Not site-specific; Sensitive Technology List not opened (`ised2025updated`). |
| Market-size forecasts ($40B, ≈$2T) | Secondary consultancy figures, low quality (env notes §4.3). |
| Regional job multipliers as a score | Input-output multipliers overstate net benefit (Opinion, env notes); kept as CONTEXT C4. |
| Pads, integration halls, payload cleanrooms | Built after siting, not properties of a location (Opinion; geo notes §3.1, §3.7). |
| Test stands as a siting factor for orbital sites | No quantified benchmark found (`UNVERIFIED`); handled as orbit class T instead. |
| Radon potential | Mentioned only for Canso (`mls2018canso`); no relevance shown for launch operations (Opinion). |
| Five Eyes responsive-launch demand | `UNVERIFIED`, no source opened. |
| Site-dependent operating cost as a separate layer | Would double-count I1–I3, S5 and weather (Opinion). |
| Defence demand (NORAD, NATO STARLIFT) as a layer | National, not spatial; NORAD annex does not mention launch (`dnd2024our`, `dnd2026minister`). |

---

## Conflicts for the red team

Listed 2026-11-29. Status updated the same day after the red-team fact-check (`review/factcheck_2026-11-29.md`) and the bibliography clean-up; items not marked **Resolved** are still open and need a decision or a source check.

1. **Duplicate bibliography entries.** `mls2018canso` (geo, env notes) and `mls2018registration` (orbital notes) point to the same URL (Canso EA Registration Document). Merge into one key or explain why both exist. **Resolved (bibliography clean-up, 2026-11-29):** same work; merged into `mls2018canso` and all `mls2018registration` citations replaced.
2. **Canso land area.** Geo notes cite `mls2018canso` twice with different figures: ≈ 20 ha footprint on a 160 ha lot, and 13.5 ha developed on a 960.6 ha parcel. Which is the project footprint and which the parcel?
3. **Canso launch azimuth.** EA trajectory ≈ 181° from true north (`mls2018canso`), but the orbital notes estimate ≈ 191.4° (inertial) for a 98° SSO. A 181° heading fits a near-polar orbit more closely than SSO. Is the EA heading inertial or flown, and for which orbit?
4. **Bill C-28 second-reading date.** Orbital notes: LOP extraction said second reading 2026-04-28 vs LEGISinfo 2026-11-26 (`parl2026c28`). Env notes: debate *opened* 2026-04-28 (`boucher2026canadian`, `hoc2026debates`) and *passed* 2026-11-26. Probably no real conflict (start vs completion), but confirm on page 1 of the LOP PDF. **Partly resolved:** the fact-check (C10) confirmed on LEGISinfo that second reading *passed* 2026-11-26 (vote 196–130); the 2026-04-28 start date was not checked, so this item stays open.
5. **Churchill latitude.** 58.7° (orbital, `UNVERIFIED` seed) vs 58.73 (private_canada_summary.csv) vs "59th parallel" (`pc2026churchill`).
6. **Explosive siting tables.** Geo notes §1.1 say Part 420 separation tables were not opened (`UNVERIFIED`); orbital notes §3.4 extracted Appendix E from `faa2026tables`. Use the orbital extraction; update the geo note.
7. **GEO ΔV absolute values.** Idealized model (Cape 1 836 m/s) vs MIT lecture (≈ 2 102 m/s) (`martinezsanchez2005performance`). Ranking agrees; the tool must state one model.
8. **Equatorial rotation speed.** 465.10 m/s (a·ω, `nga2012world`) vs ≈ 463 m/s (`martinezsanchez2005performanceb`). Orbital notes call it rounding; `analysis/orbital_geometry.py` uses the sidereal day. Fix one constant. **Resolved (fact-check C1):** use v = 2πa·cosφ / T_sid with a = 6 378 137 m and T_sid = 86 164.0905 s, giving 465.10 m/s; label it "spherical approximation" (the WGS84 ellipsoid differs by < 1 m/s at 45–60°).
9. **ERA5 licence wording.** Geo notes say ERA5 pressure levels are "CC-BY"; CATALOG says "Copernicus C3S/CAMS licence" with acceptance required on CDS. Check which applies and what attribution text to use.
10. **ERA5 in EE vs pressure levels.** Geo notes recommend ERA5 37-level winds and cloud/temperature profiles for W2 and W4; CATALOG confirms these are **not** in `ECMWF/ERA5/HOURLY` and need CDS. W4 can only be a proxy until then.
11. **Best DEM.** Geo notes recommend HRDEM; CATALOG recommends MRDEM-30 (HRDEM coverage partial; CDEM legacy). Recommend MRDEM-30 for national work.
12. **Population source.** Orbital notes suggest SEDAC GPW / LandScan; CATALOG picks GHS-POP (EE) + StatCan DA, and notes the "StatCan population grid" seed is wrong (only 2011/2016 10 km grid exists). **Resolved (fact-check C37):** the 10 km grid (2011, 2016) was created by StatCan for AAFC and is published by AAFC, so it is not an official StatCan grid; no 2021 edition was found. Use GHS-POP plus StatCan DA/dissemination-block counts as CATALOG proposes.
13. **Alkhaleefah factor list.** Orbital notes list "environment" among weighted factors and "protected areas, restricted airspace, no-build zones" as constraints; geo notes list weighted factors without environment but with "suitable flight paths". Check the thesis record.
14. **Power units.** Canso "kW/hr" and Kodiak "4 megawatt-hours" are ambiguous (geo notes). Not used in scoring, but do not quote them as capacities.
15. **Federal funding totals.** $200M DND lease vs Budget 2025 $182.6M: do not add without confirmation (`lop2026legislative`). BetaKit "nearly $225 million" `UNVERIFIED`. Still open; the fact-check (other issue 4) extends the same caveat to Launch the North ($105M), which the DND release does not place inside or outside the $182.6M.
16. **TSA wording.** `clyde2025launching` says "finalized"; `gac2024canada` and `boucher2026canadian` say only negotiations concluded, unsigned. Use the latter. **Resolved (fact-check C12):** negotiations concluded 2024-08-02; unsigned and not in force as of 2026-10-05 (no signature found in a later search; a US export-control review due about 2026-12-18 could change this).
17. **Kodiak cadence.** EA licence analysed 9/yr (`faa2016kodiak`); case file mentions a 9 → 36/yr cap negotiation. Both may be true at different dates; state the date when quoting.
18. **Lightning archive.** Geo notes: ECCC gridded density available from 2023-01-30; CATALOG: the Datamart path suggests only the current day is kept. A climatology may need forward collection or the CLDN/Vaisala application.
19. **Backtest site list source.** HYPOTHESIS.md names McDowell's launch-site list (planet4589.org); CATALOG notes that host is blocked from this sandbox (manual download). Not a factual conflict, but the pre-registered list cannot be generated here.
20. **Weather weight in the literature vs operational evidence.** `oz2022decision` gives weather 0.0625 within Safety (≈ 1.8 % overall, **Estimate** = 0.2917 × 0.0625), while operational sources show lightning alone affects about one-third of Cape countdowns (`gardner2024field`). Geo notes (Opinion) argue the MCDA literature underweights weather. This affects the weight set (METHOD §g). Still open; note the fact-check (C32) found the 35 %/5 % LLCC figures rest on pre-1998 data (`roeder2006survey`, not re-opened).
