# Orbital mechanics, mission fit and safety: research notes

Theme owner: research agent (orbital_safety). Compiled 2026-11-29. Citation keys point to `refs_fragment.bib`.

Labels used: **Fact** means sourced in this session. **Estimate** means I computed it and the method is stated. **Opinion** is labelled as such. `UNVERIFIED` means I could not confirm it in this session, so it is kept out of the conclusions.

How this was done: WebSearch and WebFetch only. www.ecfr.gov was blocked by the session proxy and robots rules, so every CFR section was read on the Cornell LII mirror, which reproduces the current eCFR text. The session's web-search budget ran out before the end. The gaps this left are listed in "Open questions".

---

## 0. Key numbers at a glance (for the tool's parameter file)

| Quantity | Value | Label / source |
|---|---|---|
| WGS 84 equatorial radius a | 6 378 137 m | Fact `nga2012world` |
| WGS 84 Earth angular velocity ω | 7.292115×10⁻⁵ rad/s | Fact `nga2012world` |
| WGS 84 GM | 3.986004418×10¹⁴ m³/s² | Fact `nga2012world` |
| Equatorial surface speed a·ω | **465.10 m/s** | Estimate (a×ω). This agrees with 465.101 m/s in `orbiterwiki2026launch` (from the sidereal day). MIT notes round it to about 463 m/s `martinezsanchez2005performanceb` |
| Part 450 public collective risk (launch, reentry) | Ec ≤ 1×10⁻⁴ | Fact `faa2026safety` |
| Part 450 public individual risk | ≤ 1×10⁻⁶ per launch | Fact `faa2026safety` |
| Neighbouring operations personnel (NOP) | Ec ≤ 2×10⁻⁴, individual ≤ 1×10⁻⁵ | Fact `faa2026safety` |
| Aircraft | P(impact by casualty-capable debris) ≤ 1×10⁻⁶ | Fact `faa2026safety` |
| Critical asset / critical payload | 1×10⁻³ / 1×10⁻⁴ loss of functionality | Fact `faa2026safety` |
| High-consequence event protection | Conditional Ec ≤ 1×10⁻³ (or demonstrated reliability) | Fact `faa2026safety` |
| Flight abort tiers | Conditional Ec >1×10⁻² → §450.145 FSS. Between 1×10⁻³ and 1×10⁻² → §450.143 | Fact `faa2026flight` |
| Highly reliable FSS | 0.999 reliability at 95 % confidence | Fact `faa2026highly` |
| RCC 321-23 (Nov 2023), general public, per mission | individual 1×10⁻⁶. collective 100×10⁻⁶. annual collective 3000×10⁻⁶ | Fact `rcc2023common` |
| RCC 321-23 ships | non-mission ships: warning area where P > 10×10⁻⁶ | Fact `rcc2023common` |
| Transport Canada draft criteria | same numbers as Part 450 (1×10⁻⁴, 1×10⁻⁶, 2×10⁻⁴, 1×10⁻⁵, aircraft 1×10⁻⁶) | Fact `tc2025application` |
| Australia | 1×10⁻⁴ collective, 1×10⁻⁶ individual per launch. 1×10⁻⁵ individual per year | Fact `asa2019flight` |
| Legacy FAA Ec threshold (AC 431.35-1, 2000) | 30×10⁻⁶ | Fact `faa2000expected` (superseded, see §3.1) |

### Estimated latitude effects for candidate and comparison sites

Method (**Estimate**): The rotation gain is v_rot = a·ω·cos φ. The minimum direct-ascent inclination is i_min = φ.

The GEO apogee burn assumes a 200 km × GEO transfer orbit launched due east, so Δi = φ. The burn is ΔV = √(v_GEO² + v_a² − 2·v_GEO·v_a·cos Δi), the law-of-cosines form in `martinezsanchez2005performance`.

The inputs are r_GEO = 42 164 km (from GM and ω), v_GEO = 3 074.7 m/s and transfer-orbit apogee speed v_a = 1 597.4 m/s. The model is idealized: a single impulsive burn with the whole plane change done at apogee. It ignores supersynchronous transfers, split plane changes and gravity and steering losses.

| Site (latitude) | v_rot due east (m/s) | i_min | GEO apogee ΔV incl. plane change (m/s) | Penalty vs equator (m/s) |
|---|---|---|---|---|
| Equator (0°) | 465 | 0° | 1 477 | 0 |
| Kourou (5.23°, latitude as listed in satsig example, not separately verified) | 463 | 5.2° | 1 491 | 14 |
| Cape Canaveral (28.5°, `martinezsanchez2005performance`) | 409 | 28.5° | 1 836 | 359 |
| Canso NS (45.31°, from 45°18'37"N in `mls2018registration`) | 327 | 45.3° | 2 258 | 780 |
| Churchill MB (58.7°, seed value. Parks Canada says only "59th parallel" `pc2026churchill`) | 242 | 58.7° | 2 627 | 1 150 |
| Andøya NO (69°, `andoya2026orbital`) | 167 | 69° | 2 913 | 1 436 |

Cross-check: MIT lecture 34 gives about 2 102 m/s for the Cape GEO burn and about 1 573 m/s at the equator, with different transfer-orbit assumptions `martinezsanchez2005performance`. My idealized figures are lower in absolute terms. The *ranking* and the scale of the penalty agree. The tool should use one consistent model for all sites and state which one.

**Opinion**: For GTO/GEO from Canada, assume about 0.8 km/s (Nova Scotia) to about 1.2 km/s (Churchill) of extra spacecraft or upper-stage ΔV compared with an equatorial site. This makes Canadian sites uncompetitive for GEO unless the customer accepts the penalty.

### Estimated launch azimuths (inertial, from cos i = cos φ sin Az)

| Site | i = 51.6° | i = 70° | i = 90° (polar) | i = 98° (SSO, as quoted by `mls2026spaceport`) |
|---|---|---|---|---|
| Canso 45.31°N | 62.0° or 118.0° | 29.1° or 150.9° | 0° or 180° | 348.6° (NNW) or 191.4° (SSW) |
| Churchill 58.7°N | not reachable directly | 41.2° or 138.8° | 0° or 180° | 344.5° (NNW) or 195.5° (SSW) |

These are inertial azimuths. The heading actually flown relative to the ground differs because Earth rotation is subtracted (`orbiterwiki2026launch`). For retrograde (SSO) orbits, Earth rotation is a *penalty*. **Estimate**: roughly v_rot·|sin Az| ≈ 327 × sin(11.4°) ≈ 65 m/s from Canso. This uses the small-angle linearization in `martinezsanchez2005performanceb`.

---

## 1. Orbital mechanics and mission fit: factor-by-factor

### 1.1 Latitude vs reachable inclination
- **Definition**: For direct ascent (no in-flight plane change), the lowest inclination a site can reach equals its geodetic latitude. The highest direct retrograde inclination is 180° − φ.
- **Fact**: A due-east launch gives i = L, and any other azimuth gives a higher inclination `martinezsanchez2005performanceb`. If i < φ, the azimuth equation has no solution, so no direct launch exists `orbiterwiki2026launch`.
- **Why it matters**: It fixes which mission classes are "free" and which need dog-legs or plane changes that cost performance.
- **How measured**: Site latitude, taken from surveyed pad coordinates.
- **Thresholds and scoring in the literature**: Oz scores "distance to equator" as a sub-criterion with 24.5 % local weight under Technical `oz2022decision`. Perwitasari scores "near equatorial" at 9.4 % `perwitasari2019indonesia`. Finger & McCleskey list latitude as a traditional characteristic. They found no clear correlation between latitude and payload delivered over 2000–2009 `finger2010spaceport`.
- **Canadian specifics (Fact)**: Canso pad centre is 45°18'37.40"N, 060°59'35.85"W `mls2018registration`. MLS advertises 45° minimum-inclination LEO, 90° polar and 98° SSO `mls2026spaceport`. Churchill is on the 59th parallel `pc2026churchill`. The seed value of 58.7° is `UNVERIFIED` to the decimal.
- **Data source**: Surveyed coordinates from proponents, or NRCan geographic names (not opened, suggested).

### 1.2 Due-east velocity gain from Earth rotation
- **Definition**: The eastward surface speed v_rot = a·ω·cos φ that a prograde launch inherits.
- **Constant verified**: a·ω = 6 378 137 m × 7.292115×10⁻⁵ s⁻¹ = **465.10 m/s** (Estimate from Fact inputs `nga2012world`). The seed's 465.1 m/s is correct. MIT notes use ≈463 m/s `martinezsanchez2005performanceb`, which is a rounding.
- **Correction to seed**: The ΔV saving is only v_rot for a due-east launch. In general it is about v_rot·cos β, where β is measured from east `martinezsanchez2005performanceb`. It is about zero for polar orbits and *negative* for retrograde orbits (SSO), see §0.
- **Scoring**: Score per mission class, not per site. Weight it by the expected mission mix (Opinion).

### 1.3 Plane-change penalty to GEO
- **Definition**: The extra ΔV needed to rotate the orbit plane from i = φ to 0°.
- **Fact**: For direct injection from a due-east launch, Δi equals the launch latitude. The burn is cheapest when combined with GEO circularization at apogee. Splitting the plane change saves little at 28.5° `martinezsanchez2005performance`.
- **Estimate**: The penalty is about 780 m/s at Canso and about 1 150 m/s at Churchill compared with the equator (table in §0).
- **Scoring suggestion (Opinion)**: Use the continuous ΔV penalty as the criterion value rather than a yes/no flag.

### 1.4 Mission classes
| Class | Typical inclination need | Canadian fit (Opinion, based on §0) |
|---|---|---|
| GTO/GEO | as low as possible | Poor from all Canadian latitudes. Penalty about 0.8–1.2 km/s |
| MEO (navigation etc.) | mid inclinations (values `UNVERIFIED` this session) | Possible from Nova Scotia if i ≥ 45° |
| LEO mid-inclination (e.g. 51.6°) | 45–60° | Nova Scotia yes (Az ≈ 62°/118°). Churchill cannot reach i < 58.7° directly |
| SSO / polar | 90–110° | Natural fit. This is MLS's stated market `mls2026spaceport`. Andøya (69°N) targets 90–110.6° `andoya2026orbital`. Kodiak targets about 59–110° `faa2024pacific` |
| Suborbital / sounding | any | Churchill heritage, 1956–1985 `pc2026churchill`. MLS says the site is operational for suborbital/hypersonic flights `mls2026spaceport` |
- **Literature**: Oz weights "orbit type" at 24.5 % local under Technical `oz2022decision`. Wu et al. cluster historical launches into five mission types by semi-major axis and inclination (k-means) and assign them to sites `wu2024spaceport`. This method can be reused for a Canadian demand model.

### 1.5 Azimuth–inclination relation
- **Fact**: cos i = cos φ · sin Az, with Az measured from north `martinezsanchez2005performanceb`, `orbiterwiki2026launch`. The seed formula is **correct**, but it gives the *inertial* azimuth. The rotating-Earth (flown) azimuth needs a velocity-vector correction `orbiterwiki2026launch`.
- There are usually two solutions, Az and 180° − Az: a northerly (ascending-node) and a southerly (descending-node) launch.

### 1.6 Launch azimuth fans over water or empty land
- **Definition**: The set of azimuths for which the flight corridor and downrange impact areas avoid populated land.
- **Regulatory measurement (Fact)**: For US site location review, the orbital flight corridor runs to 5 000 nm downrange, or until the instantaneous impact point (IIP) leaves Earth. It must contain debris of ballistic coefficient ≥ 3 psf from non-nominal flight `faa2026launchcorridor`. Appendix A builds it without a trajectory, using debris dispersion radius Dmax of 1.20–2.14 nm and overflight exclusion distance of 3.30–12.86 nm by vehicle class, with segments at 10 nm and 100 nm `faa2026method`.
- **Literature**: Kodiak markets "largest launch azimuth range" `aac2026spaceports`. Finger & McCleskey treat azimuth range as a near-invariant site trait `finger2010spaceport`. Wu et al. compute feasible azimuths with a ΔV model and test hazard buffers of 5°, 7.5° and 10° around each trajectory `wu2024spaceport`.
- **Canadian specifics (Estimate/Opinion)**: From Canso, a southerly polar or SSO azimuth (about 180–191°) runs over the open Atlantic. MLS's 2018 registration describes all trajectories heading south over the Atlantic toward the Caribbean (Fact `mls2018registration`). A northerly SSO azimuth (about 349°) would cross Cape Breton, the Gulf of St Lawrence and Quebec/Labrador. That is Opinion from map geometry and needs GIS confirmation. From Churchill, a northerly azimuth (about 344–360°) crosses Hudson Bay, Nunavut and then the Arctic Ocean. A southerly one (about 180–196°) crosses Manitoba and US territory. US overflight would also need FAA/US coordination, which I could not verify this session.
- **Greenland overflight**: `UNVERIFIED`. Searches ran out before this could be checked. It is a GIS task for the tool.

### 1.7 First-stage and fairing drop zones
- **Fact**: The 2018 Canso design dropped first stage and fairing just over 2 000 km south of the site, without recovery `mls2018registration`.
- **Fact**: Australia defines drop zones as 3-sigma dispersion footprints (0.997 probability). No launch proceeds if anyone may be inside the 1×10⁻⁶ individual-risk contour `asa2019flight`.
- **Literature weight**: Perwitasari ranks "dropzone/flight trajectory" as the #1 sub-criterion, at 21 % `perwitasari2019indonesia`. Oz weights flight trajectory at 46.9 % of Safety `oz2022decision`.

### 1.8 Downrange overflight
- Handled through flight corridor and Ec analysis (§1.6, §3.1). The Transport Canada draft requires public notice of any region containing 97 % of casualty-capable debris from normal flight (Fact `tc2025application`).

### 1.9 RTLS and droneship recovery geometry
- `UNVERIFIED`. No source was opened this session. The web-search budget was exhausted. Treat as an open factor: RTLS (return to launch site) needs a landing zone and a booster return corridor near the pad. Droneship recovery needs sea room and port access downrange. This is Opinion, with no thresholds sourced.

### 1.10 Reentry corridors and disposal
- **Fact**: Part 450 reentry uses the same 1×10⁻⁴ / 1×10⁻⁶ / aircraft 1×10⁻⁶ criteria. Disposal must meet those or target a broad ocean area `faa2026safety`. The TC draft adds atmospheric-disposal criteria, waived if casualty area is < 7 m² or the target is a broad ocean area `tc2025application`.
- **Fact**: Over 70 % of rocket bodies deorbited in 1992–2022 re-entered uncontrolled. Risk is skewed to low latitudes `byers2022unnecessary`.
- **Canadian**: Bill C-28 defines re-entry vehicles and creates certified and designated re-entry sites `lop2026legislative`.

### 1.11 Factors to add (used in the literature, missing from the seed list)
- **Launch window and node geometry**. For i = φ there is one window per day. For i > φ there are two (Bate, Mueller & White, as reproduced in an OER chapter, not separately cited).
- **Tracking, telemetry and command (TT&C) coverage**. Ranked #4, at 10.9 %, by `perwitasari2019indonesia`. Tracking accuracy was studied for Italian sites `santoro2018spaceport`.
- **Air-traffic disruption / rerouting cost**. About $293 per affected flight `wu2024spaceport`.
- **Spatial resilience**. A minimum separation of 300 miles between selected spaceports `wu2024spaceport`.
- **Weather** (crosswind, fog, lightning, upper-level winds): `santoro2018spaceport`, `dft2014supporting`. Weather is the other theme agent's topic.

---

## 2. Canadian regulatory status (as of 2026-11-29)

- **Fact**: Today, launches need permission from the Minister of Transport under an *Interim Commercial Space Launch Program*. Up to 15 federal departments review an application, and the province or territory is consulted. Factors include proximity to population, environment, security, and air and marine traffic. Spaceports are not licensed separately, but the site must meet TC requirements `tc2026commercial`.
- **Fact**: The legal basis is the Aeronautics Act, whose "aircraft" definition includes rockets `tc2025application`, `lop2026legislative`.
- **Fact**: TC's draft "Application Requirements…" (v0.4, 2025-04-30, marked draft) copies Part 450's numerical criteria. It requires a 6-DOF trajectory analysis, debris analysis, a toxic release analysis, flight-abort tiers by conditional Ec, and agreements with NAV CANADA (airspace) and the Coast Guard/TC (NOTMAR, NAVWARN, NAVAREA). It cites FAA Parts 415/417/420/450 and RCC 319-19 and 324-11 `tc2025application`.
- **Fact**: Bill C-28, the *Canadian Space Launch Act*, was introduced on 2026-04-21 `tc2026minister`. It would create permits, certified launch and re-entry sites, federal zoning around sites (after attempting agreement with provinces), ministerial stop powers, and indemnification and financial-responsibility rules `lop2026legislative`.
- **Status**: LEGISinfo shows second reading completed 2026-11-26 (vote 196–130). The bill is now at House committee (TRAN). It has had no Senate stages and no Royal Assent `parl2026c28`. **Discrepancy**: my extraction of the LOP summary said second reading was 2026-04-28. Treat LEGISinfo as authoritative. Aboud should check page 1 of the LOP PDF.
- **Implication (Opinion)**: The tool should use the Part 450 / TC-draft numbers (1×10⁻⁴ collective, 1×10⁻⁶ individual) as hard constraints. It should flag them as "draft Canadian, mirrors US" until regulations under C-28 exist.

---

## 3. Safety: factor-by-factor

### 3.1 Expected casualties (Ec) and individual risk
- **Definition**: Ec is the statistical expected number of casualties per mission among the public. Ec = Σ Pᵢ·A_cᵢ·D_pᵢ, the sum over failure events of (probability × casualty area × population density) `faa2000expected`.
- **How measured**: Failure probabilities come from system safety analysis. Casualty areas come from breakup and debris modelling: inert area × 7 plus blast area πD² with D = 18·W^(1/3) ft at 3.5 psi. Population near the pad uses census block groups out to 100 nm, and 1°×1° grids beyond `faa2000expected`.
- **Thresholds**: See §0. **Correction to watch**: older literature and AC 431.35-1 use **30×10⁻⁶**. Part 450 and the Part 420 site-location review now use **1×10⁻⁴** `faa2026safety`, `faa2026launch`. Santoro et al. borrow 1×10⁻⁴ for Italy `santoro2018spaceport`.
- **RCC 321 current edition**: The TRMC public page lists **RCC 321-23 (Nov 2023)** and no later edition `rcc2023common`. Values: general public 1×10⁻⁶ individual and 100×10⁻⁶ collective per mission. Mission-essential personnel 10×10⁻⁶ / 300×10⁻⁶. Neighbouring operations personnel 10×10⁻⁶ / 200×10⁻⁶.
- **Siting use (Opinion)**: Compute a screening Ec per site and azimuth with Appendix A corridors plus gridded population. Reject a site and azimuth combination if no vehicle class can meet 1×10⁻⁴. This is the logic of §420.19.
- **Data**: Statistics Canada census population (suggested, not opened). NASA SEDAC gridded population, used by `wu2024spaceport`. LandScan (licence status unverified).

### 3.2 Population exclusion and hazard areas
- **Fact**: An overflight exclusion zone is required wherever 1×10⁻⁴ would be exceeded with one person in the open `faa2026launchcorridor`. Hazard areas must be publicized, surveyed, controlled or evacuated `faa2026control`.
- **Canadian example (Fact)**: The Canso design used clearance of 380 m from the HIF during upper-stage propellant movement, 823 m during first-stage fuelling, and a 2 km final-countdown exclusion radius accepted by TC. The nearest residence is about 3 km away, opposite the trajectory `mls2018registration`.
- **Bill C-28** adds federal zoning powers around certified sites `lop2026legislative`. This is a new siting lever in Canada.

### 3.3 Toxic propellant dispersion
- **Fact**: §450.139 requires a toxic release hazard analysis using worst-case or maximum-credible releases. Risk is managed either by containment (evacuation or meteorological constraints) or by toxic risk assessment against §450.101. Thresholds must be ones "accepted by the Administrator", so no specific AEGL/ERPG is mandated. Kerosene is exempt by default `faa2026toxic`.
- **Fact**: US ranges use REEDM to map concentrations and LATRA to estimate Pc/Ec. They run pre-launch with statistical winds and again on the day with measured winds `nrc2000streamlining`. The NRC reviewed exposure-response functions for HCl, NO₂ and HNO₃ `nrc1998assessment`.
- **Canadian (Fact)**: The 2018 Canso vehicle used NTO/UDMH in the upper stage, and payloads may carry hydrazine/MMH `mls2018registration`. The TC draft requires toxic hazard areas with evacuation plans or met constraints `tc2025application`.
- **Hydrazine/N₂O₄ AEGL values**: `UNVERIFIED`. The EPA page could not be fetched.
- **Siting use (Opinion)**: Use propellant class as a multiplier on the required buffer. A kerosene/methane/LOX-only site needs a much smaller toxic buffer than a hypergolic one.

### 3.4 Explosive siting and TNT equivalence (quantity-distance)
- **Fact**: Part 420 requires an explosive site plan with maps of facilities, distances to public areas, traffic routes and the boundary, and maximum quantities `faa2026explosive`.
- **Fact (Appendix E)** `faa2026tables`:
  - TNT equivalence on a launch pad: LO₂/RP-1 is 20 % up to 500 000 lb, plus 10 % above that. LO₂/LH₂ is the greater of 8·W^(2/3) or 14 %. N₂O₄/UDMH+N₂H₄ is 10 %.
  - Public-area distance (Div 1.1): 1 250 ft for 450–30 000 lb NEW. 40·NEW^(1/3) for 30 000–100 000 lb. 2.42·NEW^0.577 for 100 000–250 000 lb. 50·NEW^(1/3) above 250 000 lb. Public traffic route distance is 60 % of public-area distance. Intraline distance is 18·NEW^(1/3) ft.
- **Fact**: The TC draft uses a metric public-area relation, −251.7 + 118.8·ln(NEQ), for NEQ between 204 and 227 477 kg `tc2025application`.
- **Other standards (Fact)**: DESR 6055.09 Ed. 1 Ch. 1 (Feb 2024) is the current DoD regulation `ddesb2024defense`. NASA-STD-8719.12 Rev B is active (effective 2018-05-23) `nasa2018safety`. I did not extract their K-factors (`UNVERIFIED`).
- **Estimate (worked example)**: The 2018 Canso vehicle carried 538 288 lbm of propellant in total, of which 508 335 lbm was LOX/RP-1 first stage `mls2018registration`. TNT equivalence for LOX/RP-1 = 0.20×500 000 + 0.10×8 335 ≈ 100 834 lb. Adding upper-stage NTO/UDMH at 10 % (≈2 995 lb) gives NEW ≈ 103 800 lb. Public-area distance = 2.42 × 103 800^0.577 ≈ 1 900 ft ≈ 580 m (checked with Python). It is a screening figure only. Real plans also consider debris and fragment ranges, which explains why the operational exclusion radius was 2 km.

### 3.5 Debris footprints
- See §1.6–1.7. Appendix A Dmax and DOEZ by vehicle class `faa2026method`. Australia uses 3-sigma footprints `asa2019flight`.

### 3.6 Airspace (NOTAM) and maritime (NAVAREA) closures
- **Fact (US)**: Aircraft hazard areas are sized for P(strike) ≤ 1×10⁻⁶. Debris response areas are activated after failures. DRA procedures generally do not apply outside US airspace `faa2025debris`. Pre-launch closures often run from the surface upward, at least 100 miles downrange and tens of miles wide. Real-time debris hazard volumes could be much smaller `larson2018protecting`.
- **Fact (Canada)**: The Canso design planned restricted airspace to 60 000 ft with NAV CANADA NOTAMs, Coast Guard NOTMARs, notices at least 2 weeks ahead, and Coast Guard patrols `mls2018registration`. The TC draft requires NAV CANADA and Coast Guard agreements `tc2025application`. Canada coordinates NAVAREA XVII and XVIII (Arctic) `ccg2026navigational`. Which NAVAREA covers the Nova Scotia offshore is `UNVERIFIED` here.
- **Fact (analogue)**: Andøya's polar launches need danger areas in the Norwegian, Icelandic and Greenland flight information regions (FIRs). These are coordinated with Avinor and Isavia `bogan2024andoya`. **Implication (Opinion)**: Canadian northward launches will need Nav Canada, Isavia/Greenland and possibly US coordination. Count the number of foreign FIRs crossed as a siting criterion.
- **Literature**: Wu et al. put a cost on air-traffic disruption (about $293 per rerouted flight, using OpenSky ADS-B data) `wu2024spaceport`.

### 3.7 Flight termination and autonomous flight safety systems
- **Fact**: Part 450 sets flight abort tiers by conditional Ec, and high-tier FSS reliability at 0.999 at 95 % confidence `faa2026flight`, `faa2026highly`. The TC draft follows the same 1×10⁻²/1×10⁻³ tiers and cites RCC 319-19 `tc2025application`.
- **RCC 319**: A file named 319-25 is posted on the RCC public site, which suggests a 2025 edition `rcc2025flight`. Its content (including autonomous FSS provisions) is `UNVERIFIED`.
- **Siting relevance (Opinion)**: AFSS reduces the need for downrange tracking and command-destruct stations, which favours remote northern sites with sparse infrastructure.

### 3.8 Safety factors to add
- **Critical assets** nearby (other pads, infrastructure), at 1×10⁻³ `faa2026safety`.
- **Neighbouring operations personnel** (multi-user spaceports), with their own limits `faa2026safety`.
- **Annual (cumulative) risk**: RCC 321-23 has 3000×10⁻⁶ per year for the general public `rcc2023common`. Australia has 1×10⁻⁵ per year individual `asa2019flight`. This matters if the tool models launch cadence.
- **Seveso-III-type industrial hazard regimes**: Andøya is subject to Seveso III `andoya2026orbital`. A Canadian analogue (e.g. Environmental Emergency Regulations) was not checked.

---

## 4. Prior siting studies

### 4.1 Summary table

| Study | Region / scope | Method | Criteria (top level) | Weights / how combined | Notes |
|---|---|---|---|---|---|
| `oz2022decision` | Türkiye + Somalia, 4 sites | Best-Worst Method, robust Ben-Tal check, weighted sum | Technical 54.17 %, Safety 29.17 %, Commercial 16.67 % | Sub-weights: launch vehicle 43.4 %, orbit type 24.5 %, distance to equator 24.5 %, flight trajectory 46.9 % (of Safety), population density 21.9 %, potential disaster 25.0 %, weather 6.3 % | Somalia ranked first under all three methods |
| `perwitasari2019indonesia` | Indonesia (Biak vs Morotai) | AHP | Technical 0.43, Location 0.22, Safety & defence 0.17, Local economy 0.09, Spatial 0.05, Socio-cultural 0.04 | Top sub-criteria: drop zone/trajectory 21 %, military sensitivity 14.1 %, wide area 12.4 %, TT&C 10.9 %, mission 10.7 %, near-equatorial 9.4 % | Consistency ratio 0.04 |
| `dachyar2018spaceport` | Indonesia, 4 sites | AHP | orbit type, transportation, trajectory, population, disaster risk (as summarized by `wu2024spaceport`) | Not extracted | Biak > Morotai > Pameungpeuk > Enggano |
| `ilhan2022spaceport` | Türkiye, 5 alternatives | Spherical fuzzy AHP + VIKOR | 20 criteria from the literature | Top 3: technical requirements, cost/economy, infrastructure | Somalia best |
| `alkhaleefah2025proposed` | USA (Spaceport America, Starbase, LSO), Saudi Arabia | Factor Selection System → AHP → GIS overlay. Sensitivity by stepped weights | Factors: low population density, workforce, environment, transport, utilities. Constraints: protected areas, restricted airspace, no-build zones | Numeric weights not extracted | Workforce, transport and utilities dominate feasibility. Closest template for a GIS tool |
| `wu2024spaceport` | USA counties | Capacitated facility-location optimization (MILP-type) | Launch ΔV cost incl. inclination correction, population in hazard zones (filter), transport and operations cost, air-traffic rerouting cost, 300-mile dispersion | Scenario weights: equal, or 10× on one cost | Results sensitive to hazard buffer (5–10°) and weights |
| `santoro2018spaceport` | Italy (suborbital, horizontal) | Staged requirements screening | Airspace, territory and safety (Ec<1×10⁻⁴), meteorology, environment, access/runway | No weights. Sequential filters | Safety treated as first criterion |
| `dft2014supporting` | UK (spaceplanes) | Staged screening | Runway ≥3 000 m, segregated airspace, distance from dense population/coastal, weather, environment, economy | Filters: 46 → 26 → 8 aerodromes | Horizontal launch only |
| `jones2025spaceportopia` | USA policy review | Qualitative | Orbital mechanics and latitude, launcher class and pad size, land (avg about 23 000 acres), safety buffers, coastal, environment | Qualitative | Only Canadian mention is overflight risk from a Michigan site |
| `finger2010spaceport` | Global metrics | Performance measures | Latitude, azimuth range, weather. Flyover, population, explosive distances, hurricanes | Not weighted | No clear latitude–payload correlation, 2000–2009 |

Also referenced in `wu2024spaceport`, but not opened by me: Wild et al. (Australia: population density, distance to cities, airspace, thunderstorms, cloud cover). `UNVERIFIED`.

### 4.2 Synthesis
- **Fact (pattern across studies)**: Every quantitative MCDA study gives the largest single block of weight to technical and orbital criteria: 54 % in `oz2022decision` and 43 % in `perwitasari2019indonesia`. Within safety, **flight trajectory and drop zones** is the dominant sub-criterion in both.
- **Fact**: Weights come from small expert panels via AHP/BWM pairwise comparisons, applied to 2–5 pre-selected alternatives. Only `alkhaleefah2025proposed` (GIS raster) and `wu2024spaceport` (optimization over all counties) search a whole territory.
- **Gap (Opinion)**: I found no published MCDA or GIS siting study for Canada. None of these studies scores the *mission-mix-weighted ΔV* explicitly, except Wu et al. (cost model). None encodes the regulatory Ec limit as a hard constraint, except as a screening filter in Wu and Santoro.
- **Recommendation (Opinion)**:
  1. Treat regulatory risk limits (Ec ≤ 1×10⁻⁴ via an Appendix-A-style corridor) and protected areas as **hard constraints**, following Alkhaleefah's constraints vs factors split.
  2. Score orbital fit as a continuous ΔV penalty per mission class, weighted by a demand mix (Wu-style clustering).
  3. Use AHP/BWM only for the remaining soft factors, with sensitivity analysis: stepped weights as in Alkhaleefah, or 10× scenarios as in Wu.

---

## 5. Suggested data sources (free and open first)
| Need | Source | Status |
|---|---|---|
| Earth constants | WGS 84 (NGA) `nga2012world` | Opened |
| Risk criteria | 14 CFR 450/420 (LII mirror), RCC 321-23, TC draft | Opened |
| Population grid | NASA SEDAC GPW (used by `wu2024spaceport`). Statistics Canada census dissemination blocks | Suggested, not opened |
| Air traffic | OpenSky Network ADS-B (used by `wu2024spaceport`) | Suggested. Access terms `UNVERIFIED` |
| Maritime warnings | CCG NAVAREA XVII/XVIII `ccg2026navigational` | Opened |
| Orbital demand | CelesTrak (used by `wu2024spaceport`) | Suggested |

---

## 6. Open questions (not resolved because the search budget ran out)
1. RTLS and droneship recovery geometry criteria (§1.9).
2. Greenland, US and Saint-Pierre-et-Miquelon overflight for Canadian azimuth fans. The tool must compute this in GIS.
3. Which NAVAREA covers Atlantic Canada offshore. The NAV CANADA NOTAM process for space launches.
4. AEGL values for hydrazine, UDMH and NO₂, needed for toxic buffer sizing.
5. RCC 319-25 content on autonomous FSS.
6. Paywalled siting papers (see Needs Aboud).
7. The LOP vs LEGISinfo discrepancy on the C-28 second-reading date.

## Needs Aboud
- **eCFR (www.ecfr.gov)** is blocked by the agent proxy allowlist. I used the Cornell LII mirror instead. To enable it: claude.ai Settings → Capabilities (allowed domains). Free. This would let me cite the official eCFR URL directly.
- **AIAA paper 10.2514/6.2024-4931**, "Multiobjective Spaceport Site Selection Using GIS" (AIAA, 2024). The fetch failed and it is probably paywalled. Concordia library access probably unlocks it. It is likely the closest prior work to this tool.
- **Acta Astronautica S0094576524006763**, "Sustainable site planning for new launch facilities at spaceports" (Elsevier, 2024). Paywalled. Concordia library.
- **LandScan population data** (Oak Ridge National Laboratory). Licence terms and cost were not checked. It gives finer population data than SEDAC.
- **OpenSky historical ADS-B** (OpenSky Network). Historical data access may need an account or approval (`UNVERIFIED`). It would allow air-traffic disruption scoring for Canadian FIRs.
