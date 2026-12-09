# Themes 3–5: Geography & Accessibility, Weather & Climate, Infrastructure for Cadence

Research notes for the Canadian spaceport siting tool. Checked 2026-11-29.
Every factual statement is labelled **Fact** (with citation key from `refs_fragment.bib`), **Estimate** (method stated) or **Opinion** (labelled). Anything not verified in this session is marked `UNVERIFIED`.

Jargon used throughout:
- **LCC (Launch Commit Criteria):** the go/no-go rules that must all be satisfied at liftoff.
- **LLCC (Lightning Launch Commit Criteria):** the lightning-specific subset of LCC.
- **Scrub / delay:** a scrub cancels the attempt for that day; a delay holds the count but launches in the same window.
- **nmi:** nautical mile (1 nmi = 1.852 km).
- **Field mill:** a ground instrument that measures the atmospheric electric field (V/m).
- **dBZ:** radar reflectivity unit; larger means more/larger precipitation particles.
- **Deluge / sound suppression water:** water sprayed onto the pad and flame trench at ignition to absorb acoustic energy and heat.
- **Cadence:** launches per year a site can sustain; **turnaround:** time between two launches from the same pad.

---

## 0. What the siting literature already uses (context for scoring)

- **Fact:** A Purdue PhD thesis builds a GIS + AHP (Analytic Hierarchy Process, a pairwise-comparison weighting method) siting method whose weighted factors are low population density, proximity to workforce, workforce availability, proximity to transportation, transportation infrastructure, utility access and suitable flight paths; weather is not among them and no numeric weights are published on the record page [alkhaleefah2025proposed].
- **Fact:** A Best-Worst-Method study of launch-site selection gives weather conditions a local weight of 0.0625 inside the Safety group and infrastructure a local weight of 0.4715 inside the Commercial group; the technical group (vehicle, orbit, distance to equator, pad properties) gets 0.54 of the total weight [oz2022decision].
- **Fact:** A US facility-location model for spaceports (University of Michigan) uses coastal counties with a feasible over-water azimuth, population in hazard zones, air-traffic rerouting cost and proxies for transport/operations cost, and explicitly leaves weather out of the model [wu2024spaceport].
- **Fact:** Finger and McCleskey treat latitude and azimuth as substantially invariant and weather as varying but not manageable, so all three can be catalogued once and updated as needed, and that a Space Florida viability evaluation additionally considered storm surge, explosive safety distances, seismic risk and salt-laden air [finger2010spaceport].
- **Opinion:** The siting MCDA literature (MCDA = multi-criteria decision analysis) underweights weather and infrastructure-for-cadence relative to operational sources (45th Weather Squadron, user's guides, EAs). The Canadian tool should treat weather availability as a quantified criterion, not a qualitative one, because the operational literature gives measurable thresholds (Section 2).

---

## 1. GEOGRAPHY AND ACCESSIBILITY

### 1.1 Land availability and buffer area
- **Definition:** Contiguous land the operator can control, big enough for pads, integration buildings, propellant farms and explosive-safety clear zones.
- **Why it matters:** Explosive clear zones must stay undeveloped; land size caps vehicle size and number of pads.
- **Measured by:** Hectares under control; largest vehicle accommodated, which Finger and McCleskey measure by explosive Net Equivalent Weight (NEW) [finger2010spaceport].
- **Literature / benchmarks:**
  - **Fact:** Spaceport Nova Scotia (Canso) planned a project footprint of about 20 ha on a 160 ha lot [mls2018canso].
  - **Fact:** Kodiak (Pacific Spaceport Complex Alaska) core land is 3,717 acres of state land, with 7,048 acres of outlying areas in the same assignment [faa2016kodiak].
  - **Fact:** In the US, explosive siting is regulated under 14 CFR Part 420 (launch site licence); detailed separation-distance tables were not opened this session — `UNVERIFIED`; the regulatory agent should cover this.
- **Suggested data:** Provincial Crown land/parcel layers (`UNVERIFIED`, not opened); land cover from NRCan (not opened).
- **Canadian specifics:** **Fact:** Canso parcel description lists 13.5 ha to be developed on a 960.6 ha parcel [mls2018canso].
- **Scoring suggestion (Opinion):** pass/fail on a minimum area derived from the explosive-siting tables for the target vehicle class, then score by spare area for additional pads.

### 1.2 Terrain and slope
- **Definition:** Elevation and gradient of the site and its access routes.
- **Why it matters:** Earthworks cost; transporter-erector routes must be nearly flat.
- **Measured by:** Slope in degrees from a digital elevation model (DEM).
- **Thresholds in literature:** **Fact:** The Falcon user's guide gives a maximum incline of 2.9 degrees on the ramp of the LC-39A transporter-erector route [spacex2025falcon]. No spaceport-specific slope threshold was found in sources opened (`UNVERIFIED`).
- **Suggested data:** **Fact:** NRCan HRDEM gives 1–2 m terrain models south of the forest line and mostly 2 m surface models (satellite-derived) in the north, under the Open Government Licence – Canada; national coverage is still being completed [nrcanndhrdem].
- **Canadian specifics:** **Fact:** The Canso site is undulating and hummocky, 1–20 m above sea level, with bedrock outcrops and bogs to the south [mls2018canso]. Northern DEMs usually lack a bare-earth terrain model [nrcanndhrdem], so slope there will be biased by vegetation/buildings (Opinion; minor in tundra).

### 1.3 Geology, geotechnics and seismicity
- **Definition:** Bedrock, soils, groundwater, permafrost, and earthquake ground motion.
- **Why it matters:** Pad foundations carry large dynamic loads; seismic risk was explicitly in the Space Florida viability list [finger2010spaceport].
- **Measured by:** Seismic hazard (peak ground acceleration, PGA, at 2% in 50 years); depth to bedrock; groundwater depth; permafrost presence.
- **Suggested data:** **Fact:** NRCan publishes 2020 National Building Code seismic hazard maps (PGA, PGV and spectral accelerations at 2% in 50 years for site class X450) and a site-specific hazard tool [nrcan2020seismic].
- **Canadian specifics:**
  - **Fact:** Canso bedrock is mostly Devonian monzogranite, groundwater was measured within 0.6 m of surface, and the area has medium-to-high radon potential [mls2018canso].
  - **Fact:** Permafrost temperatures have risen over the last 3–4 decades, about 0.1 °C/decade in the central Mackenzie Valley and 0.3–0.5 °C/decade in the high Arctic; active-layer thickness rose about 10% since 2000 in the Mackenzie Valley; thaw is projected to affect northern infrastructure [derksen2019changes].
- **Scoring suggestion (Opinion):** continuous score on PGA; penalty (or exclusion) for ice-rich permafrost zones.

### 1.4 Coastline, downrange over water, and achievable inclinations
- **Definition:** Clear over-water corridor along launch azimuths that reach the target orbits.
- **Why it matters:** Most siting models use it as a hard filter [wu2024spaceport]; Canso's EA justifies the site by a clear trajectory over water toward the south and polar/SSO capability [mls2018canso].
- **Measured by:** Range of feasible azimuths → inclinations (computed by the trajectory/safety agent).
- **Benchmarks:** **Fact:** Andøya (69° N) supports azimuths of −60° to +5°, giving inclinations of 90°–110.6° [andoyandefficient]. **Fact:** Electron LC-1 (Māhia) offers 39°–120° and LC-2 (Wallops) 38°–60° [rocketlabndelectron]. **Fact:** Canso's launch trajectory is about 181° from true north [mls2018canso].
- **Canadian specifics:** **Fact:** Sea ice affects maritime approaches; CIS median ice seasons run, for example, early January to late May off East Newfoundland and late November/early December to end of June off the Labrador coast [eccndice].

### 1.5 Ports for oversize stages
- **Definition:** Deep-water port or barge landing able to receive stages too large for road/rail.
- **Why it matters:** Large stages (>~5 m diameter, Opinion) cannot travel by road; recovery ships need a home port.
- **Measured by:** Distance and route to nearest port with roll-on/roll-off or heavy-lift capacity; seasonal ice.
- **Literature:** **Fact:** For Canso, launch vehicles were to be shipped to the Port of Mulgrave and barged to the Port of Canso, with RP-1 also arriving by sea [mls2018canso]. **Fact:** Churchill was originally chosen partly because it could be reached by air, sea and rail [taylor2002exploring].
- **Suggested data:** Transport Canada / port authority lists (`UNVERIFIED`, not opened); CIS ice normals for seasonal access [eccndice].

### 1.6 Rail and highway
- **Measured by:** Network distance to the nearest Class-1 rail line and paved highway; bridge/tunnel clearance on the route (`UNVERIFIED` data availability).
- **Suggested data:** **Fact:** NRCan National Railway Network (NRWN) gives Canada-wide track segments, stations and crossings under the Open Government Licence (last record update 2021-05-19) [nrcan2021nrwn].
- **Canadian specifics:** **Fact:** Canso required a new 2.4 km × 30 m access road branching from an existing wind-farm road [mls2018canso].

### 1.7 Airport proximity
- **Why it matters:** Payloads and staff arrive by air; payload customers judge drive time.
- **Literature:** **Fact:** The Falcon guide quotes about 3 h drive from LAX and about 1 h from Santa Barbara airport to Vandenberg [spacex2025falcon]. **Fact:** Electron payloads clear customs in Auckland then travel by ground or air to Māhia [rocketlabndelectron].
- **Scoring suggestion (Opinion):** drive time to nearest airport with scheduled jet service and customs; airport data source not opened this session (`UNVERIFIED`).

### 1.8 Distance to industry and suppliers
- **Why it matters:** Propellant (LOX, RP-1, LH2, LNG), helium/nitrogen and spares are trucked or shipped; boil-off penalises distance (see 3.2).
- **Opinion:** Use road distance to the nearest industrial-gas air separation plant and fuel terminal; no Canadian dataset was opened (`UNVERIFIED`).

### 1.9 Workforce and housing
- **Why it matters:** Workforce availability and proximity are among the most consistent drivers in the AHP thesis [alkhaleefah2025proposed]; Wu et al. used commute time and median house value as cost proxies [wu2024spaceport].
- **Suggested data:** **Fact:** The 2021 Census Profile covers labour, commuting, housing and dwelling type at levels down to dissemination areas [statcan2022profile].
- **Opinion:** Score population within 60–90 min drive in relevant occupations (engineering, trades) and rental vacancy; remote northern sites score poorly here and need camps.

---

## 2. WEATHER AND CLIMATE

### 2.1 Lightning and electrified clouds (largest single weather constraint)
- **Definition:** Natural lightning and rocket-triggered lightning (a rocket and its conductive plume can trigger a strike when flying through electrified cloud).
- **Why it matters:**
  - **Fact:** About one-third of countdowns at Cape Canaveral/KSC are delayed or scrubbed due to natural or triggered lightning threats; LLCC are the leading source of scrubs and delays there [gardner2024field].
  - **Fact:** Roeder and McNamara (2006) cite LLCC scrubs in about 5% of launches and delays in about 35% (old figures, based on data from before 1998; not re-opened by the red team), and pre-1998 LLCC scrub rates of 4.7% (Cape) vs 5.4% (Vandenberg); scrub cost ranged from $150,000 to over $1,000,000 depending on vehicle [roeder2006survey].
- **Thresholds (the LLCC):** **Fact:** NASA-STD-4010B (27 Aug 2026) is the current (active) standard; it superseded NASA-STD-4010A (Rev A, 2023), from which the rules below were extracted [nasa2026lightning; nasa2023lightning]. Check the rules against 4010B before relying on them. Key rules:
  - Lightning within 10 nmi of the flight path: wait 30 min after the flash (exceptions with field-mill readings < 1000 V/m for 15 min).
  - Surface electric field ≥ 1500 V/m within 5 nmi: wait 15 min; 1000–1500 V/m: wait 15 min unless clouds are warm/absent.
  - No flight through cumulus with tops at −5 °C or colder; no launch within 5 nmi of cumulus tops ≤ −10 °C, or within 10 nmi of tops ≤ −20 °C.
  - Attached anvils within 3/5/10 nmi and detached anvils/debris clouds have time-since-lightning rules (30 min to 4 h).
  - Thick cloud layers ≥ 1.4 km (4,500 ft) thick with any part between 0 °C and −20 °C within 5 nmi: no launch (exceptions).
  - **Triboelectrification:** no flight through cloud at −10 °C or colder if vehicle speed ≤ 910 m/s unless the vehicle surfaces are bonded/conductive.
  - Precipitation detection threshold 18 dBZ; moderate precipitation 30 dBZ or 0.1 in/h.
  - **Fact:** The 45th Weather Squadron lists 10 LLCC rule groups applied to every launch and points to NASA-STD-4010 for details [ussfndlaunch].
- **Climatology method:** **Fact:** Gardner et al. built an hourly field-mill proxy climatology (1997–2015, 31 field mills) and found 88% of 159 successful launches (2005–2020) occurred in hours with ≤15% proxy violation; warm season (June–September) afternoons are worst [gardner2024field].
- **Canadian specifics:** **Fact:** ECCC's 1999–2018 lightning maps show some of the highest flash densities in southwestern Ontario (about 2.1 flashes/km²/yr broadly, ≥3 locally), and about 0.1 flashes/km²/yr over Nova Scotia, PEI, Newfoundland and Labrador, northern/eastern Quebec, BC coasts and most of the North; New Brunswick is 0.5 and the southern Northwest Territories 0.25 (small areas 0.5) [eccndlightning].
- **Important caveat (Opinion):** Low lightning density does not mean LLCC are rarely violated. The cloud rules (thick layers between 0 and −20 °C, cumulus tops colder than −10 °C, triboelectrification below −10 °C) will trip often in cold, cloudy maritime and Arctic climates. A Canadian availability study must evaluate the *cloud* rules from upper-air temperature/cloud data, not only lightning counts.
- **Suggested data:** **Fact:** ECCC gridded lightning flash density (2.5 km, every 10 min, from 2023-01-30, Open Government Licence; archive beyond that date not stated) [ecc2023lightning]; ERA5 cloud/temperature profiles [ecmwfndera5b].

### 2.2 Upper-level winds and wind shear
- **Definition:** Wind speed/direction from ~1 to ~20+ km altitude and its change with height (shear), which create aerodynamic loads near max-Q (maximum dynamic pressure).
- **Why it matters:** **Fact:** Shuttle upper-wind profiles had to fit NASA JSC wind-loading programs using Jimsphere balloon data, with a recommendation at L-30 min [nasa2011shuttle]. **Fact:** Atlas V and SLS forbid launch through upper winds that could cause control problems, without a fixed numeric limit [nasa2013atlas; nasa2022artemis]. **Fact:** The 45 WS's probability-of-violation forecast excludes upper-level wind shear, because it is assessed by vehicle-specific loads analysis [ussfndlaunch].
- **Measured by:** Vehicle-specific loads analysis against measured profiles; site-level statistics of wind change over 0.75–4 h.
  - **Fact:** Decker and Barbré built "wind pair" databases (wind change over 0.75, 1.5, 2, 3, 4 h) for KSC (≈1.38 million pairs from radar profilers), Vandenberg (2,258 pairs from balloons) and Wallops (408 pairs); small samples at Wallops gave low confidence in extremes [decker2013development].
  - **Fact:** Cordova et al. propose using larger low-resolution wind databases to improve launch availability estimates without reducing mission assurance [cordova2011use].
- **High-latitude specifics:** **Fact:** A NATO-supported project at Andøya studies the polar night jet (winds up to 500 km/h), gravity waves, turbulence and severe shear generated partly by steep coastal terrain [nato2024scientists]. **Fact:** Esrange wind forecasts with WRF reached probability of detection > 60% for VSB-30 and Improved Orion launch criteria [fonseca2018wind].
- **Canadian implication (Opinion):** Canada's high-latitude sites sit under the winter polar jet; this is likely a significant availability penalty in winter and should be quantified with ERA5 37-level winds (1940–present, 0.25°, CC-BY) [ecmwfndera5b] and ECCC radiosonde stations (not opened, `UNVERIFIED`).
- **Scoring suggestion (Estimate method):** percentage of hours per month when the 200–300 hPa wind or the max shear in 1–15 km exceeds a vehicle-class envelope; envelopes must come from vehicle owners (none published numerically in sources opened).

### 2.3 Surface (ground) winds
- **Fact thresholds:** Atlas V: no launch if peak pad wind > 33 kt [nasa2013atlas]. SLS: peak liftoff wind ≤ 29 kt at 132.5 ft up to 39 kt at 457.5 ft; no rollout if peak winds > 40 kt [nasa2022artemis]. Shuttle: 19–34 kt at 60 ft depending on direction; no tanking if > 42 kt forecast [nasa2011shuttle].
- **Fact:** Canso's EA says go/no-go wind criteria would also be set to keep exhaust clouds away from populated areas, pending plume modelling [mls2018canso].
- **Canadian specifics:** **Fact:** Hart Island (3.5 km from Canso) averaged 23 km/h with gusts to 139 km/h, predominantly westerly (2011–2016) [mls2018canso]. **Fact:** Kodiak averages 11 mph, strongest November–March [faa2016kodiak].
- **Data:** ECCC climate normals include wind speed/direction [eccndcanadian].

### 2.4 Cloud ceiling and visibility
- **Fact thresholds:** Atlas V: ceiling ≥ 6,000 ft and visibility ≥ 4 nmi [nasa2013atlas]. Shuttle range safety: visual tracking through 8,000 ft; 6,000 ft or 4,000 ft ceilings allowed under conditions [nasa2011shuttle].
- **Opinion:** Ceiling rules relate to optical tracking for range safety; autonomous flight safety systems (AFSS) may relax them (see 3.6).

### 2.5 Precipitation
- **Fact thresholds:** Shuttle: no precipitation at the pad or in the flight path [nasa2011shuttle]; SLS: no launch through precipitation [nasa2022artemis]; disturbed-weather rule prohibits clouds colder than 0 °C with moderate precipitation within 5 nmi [nasa2023lightning].
- **Canadian specifics:** **Fact:** Deming (17.8 km from Canso) mean annual precipitation 1,440.5 mm, monthly 100.9–148.0 mm (1981–2010) [mls2018canso]; Kodiak averages about 77 in/yr [faa2016kodiak]. **Fact:** Annual precipitation in Canada is projected to rise ~7% (RCP2.6) to ~24% (RCP8.5) by late century [zhang2019changes].

### 2.6 Temperature extremes, cold soak and icing
- **Why it matters:** Seals, propellant densities, cryogenic loading, and ice/frost on tanks.
- **Fact (Challenger):** The 51-L launch forecast was about 26 °F; the prior coldest launch was about 53 °F; Thiokol engineers recommended not launching below 53 °F; a 40–90 °F motor qualification range was cited, but testimony reports Mulloy saying the 40 °F figure was propellant mean bulk temperature; no joint-temperature LCC existed at the time [rogers1986report].
- **Fact (Shuttle rules, 2011):** No tanking if the 24 h average was < 41 °F or temperature fell below 33 °F in the previous 24 h; minimum launch temperature 36–48 °F depending on wind and humidity; no launch if > 99 °F for 30 min [nasa2011shuttle].
- **Fact (SLS/Artemis I):** No rollout below 40 °F or above 95 °F; no tanking if 24 h average < 41.4 °F; minimum launch constraint 38–49 °F depending on wind and humidity [nasa2022artemis].
- **Fact (pad environment):** Falcon encapsulated payloads are held at 15.6–30 °C on the pad [spacex2025falcon]; Electron cleanrooms at 63–77 °F [rocketlabndelectron].
- **Fact (historic Canadian practice):** Churchill enclosed pads in steel walls and heated buildings to keep rockets warm while waiting, with outside temperatures below −40 °C; the Universal launcher fired from inside a building with an opening roof [taylor2002exploring].
- **Fact:** Wallops notes winter cold as a concern and protects vehicles in those months [nasa2024wallops].
- **Canadian specifics:** **Fact:** Deming extreme minimum −25.0 °C, extreme maximum 31.1 °C (1981–2010) [mls2018canso].
- **Gap:** Current commercial user's guides opened (Falcon, Electron) do not publish numeric ambient launch-temperature limits in the parts read [spacex2025falcon; rocketlabndelectron]. **Needs follow-up** with operators.
- **Scoring suggestion (Estimate method):** hours/month below a vehicle-class minimum (use the 36–49 °F ≈ 2–9 °C band from Shuttle/SLS as an illustrative heritage threshold — conversion °C = (°F−32)/1.8) plus heated-hangar/enclosure cost as mitigation.

### 2.7 Fog
- **Why it matters:** Visibility for operations and tracking; marine logistics.
- **Fact:** C-FOG (2018) found September fog in 1.1–10.1% of airport observations across Atlantic Canada; cited literature gives a summer ship-based fog maximum of ~45% over the Grand Banks, among the world's highest; fog at St. John's peaks around sunrise (~22% in May) [dorman2021large].
- **Data:** Fog-day counts are confirmed in older ECCC normals (1951–1980); not confirmed for 1991–2020 [eccndcanadian].

### 2.8 Sea state and recovery weather
- **Why it matters:** Booster/fairing recovery at sea and range-clearing boats.
- **Fact:** A 2020 Falcon 9 Starlink launch was postponed because ocean currents at the drone ship site ~400 miles northeast of the Cape were too strong for the ship to hold position [clark2020next].
- **Fact:** The 45 WS probability-of-violation forecast excludes recovery conditions [ussfndlaunch].
- **Gap:** No published numeric wave-height limits were found in sources opened (`UNVERIFIED`). Suggested data: ERA5 wave fields / ECCC buoys (not opened).
- **Canadian specifics:** Sea ice in recovery zones; see CIS normals [eccndice].

### 2.9 Launch-window availability (% usable)
- **Fact:** LLCC alone delay ~35% and scrub ~5% of Cape launches (Roeder & McNamara 2006, pre-1998 data) [roeder2006survey]; about one-third of countdowns affected [gardner2024field].
- **Fact:** SpaceX asks customers for a daily window of at least four hours where possible, and to avoid windows with high probability of weather violation [spacex2025falcon].
- **Gap:** No peer-reviewed published availability percentages were found for Kodiak, Andøya or Esrange in this session. The often-quoted "up to 40% of delays due to weather" in trade press is unsourced (Vaisala 2026 article, not included in the bib).
- **Recommended method (Estimate):** Build an hourly availability index for each candidate site from ERA5 (1991–2020): an hour is "available" if surface wind, temperature, precipitation, a cloud-rule proxy (cloud layer between 0 and −20 °C thicker than 1.4 km; convective cloud tops colder than −10 °C) and an upper-wind shear proxy all pass. Validate the method against the Cape using the Gardner proxy result as a sanity check [gardner2024field].

### 2.10 Climate-change trends
- **Fact:** Canada warmed 1.7 °C (1948–2016), northern Canada 2.3 °C, about two to three times the global rate; > 6 °C late-century warming under RCP8.5 [zhang2019changes].
- **Fact:** Snow cover fraction fell 5–10% per decade since 1981; summer sea ice fell 5–20% per decade since 1968; most Canadian Arctic marine regions projected to be seasonally ice-free by 2050 [derksen2019changes].
- **Fact:** Canso EA cites more frequent and extreme storms expected in Atlantic Canada [mls2018canso].
- **Implications (Opinion):** (a) permafrost foundations become a design risk for northern pads; (b) longer open-water season improves sea access and recovery for Arctic/Hudson Bay sites; (c) more precipitation and storms may reduce availability in the Atlantic; these should be scenario sensitivities, not fixed scores.

---

## 3. INFRASTRUCTURE FOR CADENCE

### 3.1 Pads and integration buildings
- **Fact:** SLC-40 includes an integration hangar, propellant/pressurant storage, the pad and lightning towers; the LC-39A hangar has 55,000 sq ft floor and 34,000 sq ft high-bay with 90/50/30-ton cranes [spacex2025falcon].
- **Fact:** Canso planned a horizontal integration facility (78 m × 44 m × 22.25 m) and a vertical launch area with flame duct [mls2018canso].
- **Fact:** Kodiak LP3 added a pad, vehicle processing facility, rocket staging facility, air plant/liquid fuelling facility and mission control [faa2016kodiak].
- **Fact:** Finger and McCleskey report one Shuttle processing line handled ~2.7 flights/year, and that Atlas V has one assembly building and one pad per site; most spaceport capacity exceeds actual throughput [finger2010spaceport].

### 3.2 Propellant production and storage
- **Fact:** Falcon uses LOX/RP-1 loaded only after erection; LOX/liquid methane loading is a non-standard LC-39A service [spacex2025falcon]. Electron uses LOX/RP-1 [rocketlabndelectron].
- **Fact:** Canso planned 80,000 gal LOX, 30,000 gal RP-1 and 5,000 gal each of NTO and UDMH, plus ~200,000 L each of helium and nitrogen [mls2018canso]. Kodiak LP3 estimated 30,000 gal RP-1 on site [faa2016kodiak].
- **Fact:** The new LC-39B LH2 sphere holds 4,732 m³ (1.25 million gal) usable with estimated boil-off ~0.03%/day; each $1 of electricity to prevent boil-off saved roughly $7 of LH2 in one analysis [nasa2022lh2; nasa2021pad39b].
- **Fact:** NASA procured 2.75 million gallons of LOX and LH2 for Artemis I; LH2 arrived by tanker truck [herridge2023propellants].
- **Opinion:** For Canada, LOX/RP-1 and LOX/methane are the realistic propellants; score distance to an air-separation plant and an LNG or fuel terminal; LH2 supply is a strong discriminator only for heavy-lift.

### 3.3 Power and grid
- **Fact:** Canso estimated 1,000–3,000 kW during launch operations, with generators for backup and the final 48 h [mls2018canso] (EA wording "kW/hr" is ambiguous). Kodiak LP3 demand stated as "4 megawatt-hours" within design load from the local utility [faa2016kodiak] (units as written in EA; likely means peak MW — `UNVERIFIED`).
- **Fact:** Wallops mobile power units are 160–175 kW diesel generators [nasa2024wallops].
- **Suggested data:** Provincial transmission line layers (not opened, `UNVERIFIED`).

### 3.4 Water for deluge / sound suppression
- **Fact benchmarks:**
  - LC-39B: water tower holds about 400,000 US gal (tower capacity, not measured use per launch), released in under 30 s at up to 1.1 million gal/min [nasa2021pad39b]; a December test flowed ~450,000 gal [herridgendwater].
  - Canso (Cyclone-4M class): ≥ 950,000 L tower; up to 375,000 L discharged per launch, about half vaporised (for the cancelled Cyclone-4M; not yet verified) [mls2018canso].
  - Kodiak LP3: 50,000 gal extra deluge water per liquid launch (not yet verified); site uses ~110,000 gal/yr of a 335,627 gal/yr authorisation [faa2016kodiak].
- **Estimate (conversions, 1 US gal = 3.785 L):** LC-39B ≈ 1.5 million L per tower fill; Kodiak ≈ 189,000 L per launch. Per-launch water scales from ~0.2 to ~1.5 million L for small-to-heavy vehicles. The three benchmarks are for very different vehicle classes, so do not compare them directly.
- **Canadian specifics (Opinion):** freezing deluge water in winter requires heated tanks/lines; water rights and discharge permits (with propellant residue) are EA issues.

### 3.5 Test stands
- **Opinion:** Static-fire stands on site raise cadence for new vehicles but add noise/explosive zones. No quantified siting benchmark found in sources opened (`UNVERIFIED`).

### 3.6 Range instrumentation, telemetry and downrange tracking
- **Fact:** Wallops (handbook v4, 2024) lists 9 fixed telemetry antennas (incl. Bermuda and Poker Flat) and 6 mobile ones, fixed and mobile C/X-band precision radars, optical trackers, 1 kW command (flight termination) transmitters at up to three sites, and twice-daily radiosonde soundings [nasa2024wallops].
- **Fact:** Electron LC-1 uses the Chatham Islands for downrange tracking [rocketlabndelectron].
- **Fact:** ESA, Isar and Andøya are developing an autonomous flight tracking system that may trigger automated flight termination [esa2023tracking].
- **Opinion:** Autonomous flight safety lowers the need for downrange radar sites, which is important for Canadian Arctic/Atlantic corridors where islands for stations are few.

### 3.7 Payload processing
- **Fact:** Standard services: ISO Class 8 cleanrooms (Falcon PPFs; Electron Māhia dual cleanrooms, 40–60% RH); Electron payloads arrive ≥ 30 days before launch [spacex2025falcon; rocketlabndelectron].
- **Fact:** Vandenberg Building 398 does not support solid or hypergolic fuels [spacex2025falcon] — hazardous-fuel processing needs separate siting.

### 3.8 Multi-user pads and turnaround drivers
- **Fact:** Māhia has two pads allowing launches within hours and a licence for up to 120 launches/yr; Electron can be built every 18 days [rocketlabndelectron].
- **Fact:** SLC-40 set a 45 h pad turnaround in January 2026 [robinsonsmith2026spacex].
- **Fact:** Andøya plans up to 30 missions/yr and multiple pads [andoyandefficient]; Canso planned up to 8/yr [mls2018canso]; Kodiak LP3 licence analysed 9/yr [faa2016kodiak].
- **Opinion — turnaround drivers:** pad refurbishment (flame trench, deluge refill), propellant resupply (boil-off and truck logistics), range availability (shared range assets), weather availability, recovery ship transit, and licence cap on launches/yr. Weather availability multiplies all of these.

---

## 4. Corrections and additions to the seed list
- Add **cloud-rule LLCC** (thick cloud layers, cumulus top temperature, triboelectrification) as a distinct factor; it is more relevant to Canada than lightning density [nasa2023lightning; eccndlightning].
- Add **exhaust-plume dispersion winds** (toxic/plume go/no-go) — Canso's EA ties surface-wind criteria to plume away from population [mls2018canso].
- Add **solar activity** (SLS LCC) — relevant at auroral latitudes (Churchill was chosen *because* of auroral activity) [nasa2022artemis; taylor2002exploring].
- Add **sea ice / seasonal port access** [eccndice; derksen2019changes].
- Add **salt-laden air / corrosion and storm surge** [finger2010spaceport].
- Add **licensed launch cap** as a cadence factor (EA/licence limits) [faa2016kodiak; mls2018canso].
- Treat **upper-level winds** as vehicle-specific: sites can only supply statistics (wind pairs), not pass/fail [decker2013development].

## 5. Suggested data sources (summary)
| Factor | Source | Status |
|---|---|---|
| Terrain/slope | NRCan HRDEM [nrcanndhrdem] | Open (OGL-Canada) |
| Seismicity | NRCan NBC 2020 hazard maps/tool [nrcan2020seismic] | Open web tool, licence not stated |
| Rail | NRCan NRWN [nrcan2021nrwn] | Open (OGL-Canada) |
| Workforce/housing | StatCan 2021 Census Profile [statcan2022profile] | Open, licence not stated on page opened |
| Surface climate | ECCC Climate Normals [eccndcanadian] | Open bulk CSV; licence not stated on page |
| Upper air, clouds, temperature | ERA5 pressure levels [ecmwfndera5b] | CC-BY; CDS account likely needed (see Needs Aboud) |
| Lightning | ECCC lightning density [ecc2023lightning]; hotspot maps [eccndlightning] | Open (OGL-Canada), real-time from 2023 only |
| Sea ice | CIS ice normals 1991–2020 [eccndice] | Open |
| Ports, airports, grid, Crown land | Not opened this session | `UNVERIFIED` |

## Needs Aboud
- **Copernicus Climate Data Store (ERA5) account** — issued by ECMWF/Copernicus; https://cds.climate.copernicus.eu ; cost: free (`UNVERIFIED` that registration is mandatory — the page shows login/register links); approval: typically immediate (`UNVERIFIED`); unlocks hourly ERA5 winds, temperature, cloud on 37 levels 1940–present for the availability index. Alternative without account: Google Earth Engine ERA5 catalogue (also needs an account).
- **Historical CLDN lightning archive (pre-2023)** — ECCC open feed starts 2023-01-30; long archive may require a request/licence from ECCC (`UNVERIFIED`; cost and approval time unknown). Unlocks 20+ year lightning climatology per site.
- **Operator environmental limits** — numeric ground-wind, temperature and upper-wind envelopes for target vehicles are not in public user's guides opened; would need NDA from vehicle providers (cost/time unknown).
