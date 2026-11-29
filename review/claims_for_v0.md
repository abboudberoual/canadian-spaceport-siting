# Claims proposed for website v0 (to be fact-checked)

Each claim gives the file where an agent recorded it and its source. The red team re-opens the source.

## Orbital mechanics (figures)
C1. Earth's equatorial surface rotation speed ≈ 465.1 m/s; ≈ 329 m/s at 45°N; ≈ 233 m/s at 60°N (computed: 2πa cos φ / sidereal day, WGS84 a). [analysis/orbital_geometry.py]
C2. For a direct ascent, cos i = cos φ · sin Az (Az = inertial azimuth), so minimum inclination = launch latitude. [research/orbital_safety/notes.md]
C3. Sun-synchronous orbits used by Earth-observation satellites have inclinations of roughly 96–99°. [figure label; needs a source]
C4. Canadian mainland spans roughly 42–72°N. [figure label; needs a source]
C5. Idealised GEO plane-change penalty vs equatorial launch: ~780 m/s from Canso (45.31°N), ~1,150 m/s from Churchill (58.7°N). [orbital_safety/notes.md; agent's own estimate — check the method and arithmetic]

## Safety
C6. FAA 14 CFR §450.101: collective public risk ≤ 1×10⁻⁴ expected casualties per launch; individual risk ≤ 1×10⁻⁶; aircraft risk 1×10⁻⁶. [orbital_safety/notes.md]
C7. The current Range Commanders Council Standard 321 edition is 321-23 (November 2023). [orbital_safety/notes.md]
C8. Transport Canada's draft launch application requirements (v0.4) mirror Part 450 risk numbers. [orbital_safety/notes.md]

## Canadian regulation (most important; date-sensitive)
C9. Canada has no launch-specific law in force; Transport Canada authorises launches case by case under the Aeronautics Act via an interim approach announced 2023-01-20. [env_rights_reg_econ/notes.md]
C10. Bill C-28, Canadian Space Launch Act: first reading 2026-04-21; second reading passed 2026-11-26 (vote 196–130); referred to House transport committee. [env_rights_reg_econ/notes.md; LEGISinfo]
C11. Transport Canada consulted on draft launch application requirements 2026-02-25 to 2026-04-13. [env_rights_reg_econ/notes.md]
C12. Canada–US Technology Safeguards Agreement: negotiations concluded 2024-08-02; not signed / not in force as of 2026-10-05. [env_rights_reg_econ/notes.md]
C13. Spaceports are not listed in the federal Physical Activities Regulations (Impact Assessment Act project list). [env_rights_reg_econ/notes.md]

## Defence and demand
C14. DND signed a 10-year, $200M pad lease at Spaceport Nova Scotia (Canso) on 2026-03-16. [env_rights_reg_econ, cases/canada_spaceport_nova_scotia.md]
C15. Budget 2025 gave DND $182.6M over three years for space launch. [env_rights_reg_econ/notes.md]
C16. Space launch is named a sovereign capability in Canada's Defence Industrial Strategy (2026-02-17). [env_rights_reg_econ/notes.md]
C17. Isar Aerospace signed a 10-year agreement for Canso (2026-07-07), targeting up to 40 launches/year by 2029. [cases/canada_spaceport_nova_scotia.md]

## Canadian sites
C18. Spaceport Nova Scotia (Canso, ~45.3°N): 3 suborbital launches, no orbital launch to date; orbital readiness now targeted Q1 2028 vs 2021 originally. [cases/canada_spaceport_nova_scotia.md]
C19. Canso's 2019 provincial environmental approval covered a hydrazine-fuelled vehicle at up to 8 launches per year. [cases/canada_spaceport_nova_scotia.md]
C20. NordSpace's Atlantic Spaceport Complex, St. Lawrence NL: provincial EA release in 44 days for up to 20 launches/year; DND 10-year $20M access agreement; August 2025 launch attempt scrubbed when a one-day Transport Canada authorisation expired. [cases/canada_other_proposals.md]
C21. Churchill Rocket Research Range: history and reason for closure as stated in cases/canada_churchill.md (check the key dates and the stated reason).
C22. No current launch-site proposals were found in Manitoba/Churchill, Saskatchewan, Nunavut, Goose Bay or Quebec. [cases/canada_other_proposals.md — check for missed proposals]

## Analogues
C23. Andøya: first orbital launch attempt failed 2025-03-30; first orbital launch from continental Europe 2026-09-05. [cases/norway_andoya.md]
C24. Esrange, SaxaVord and Sutherland have had no orbital launches as of late 2026; RFA One slipped to 2027. [cases/sweden_esrange.md, uk_saxavord_sutherland.md]
C25. Pacific Spaceport Complex – Alaska (Kodiak) serves inclinations ~59–110° and ~83% of its funding comes from federal (mostly defence) customers. [cases/usa_kodiak_psca.md]
C26. Norway's civil aviation authority authorises each launch using FAA Part 450 as its benchmark. [cases/norway_andoya.md]
C27. Inter-American Court of Human Rights judgment on Alcântara quilombola communities: 21 Nov 2024, Brazil found responsible. [cases/brazil_alcantara.md]
C28. Equatorial Launch Australia left Arnhem after repeated lease delays; Whalers Way received federal approval in 2024 and was blocked by a state body in Sep 2026. [cases/australia_arnhem_whalers_way.md]
C29. Vandenberg hosted 66 orbital launches in 2025. [cases/usa_vandenberg.md / gov_summary.csv]
C30. Starbase is approved for up to 25 launches per year. [cases/spacex_starbase.md]
C31. Virgin Galactic's fees to Spaceport America were cut by 73.5% in 2026. [env_rights_reg_econ/notes.md]

## Weather
C32. At Cape Canaveral, lightning launch commit criteria affect about a third of countdowns (~35% delayed, ~5% scrubbed); current rulebook NASA-STD-4010A (2023). [geo_weather_infra/notes.md]
C33. Deluge water: ~50,000 US gal per launch at Kodiak; ~375,000 L planned at Canso; ~400,000 US gal at LC-39B. [geo_weather_infra/notes.md]
C34. Canada is warming about twice the global rate, about three times in the North (Canada's Changing Climate Report 2019). [geo_weather_infra/notes.md]

## Data
C35. ERA5 hourly is available in Earth Engine as ECMWF/ERA5/HOURLY (no Copernicus key needed for surface fields). [data/CATALOG.md]
C36. McDowell's GCAT catalogue is licensed CC BY 4.0; Space-Track terms prohibit redistribution. [data/CATALOG.md]
C37. Statistics Canada's official population grid is 10 km for 2011/2016; none for 2021. [data/CATALOG.md]

## Venues
C38. IAC 2027: Poznań, 27 Sep–1 Oct 2027; abstract deadline 28 Feb 2027 23:59 CET; session D6.3 covers spaceports. [paper/VENUES.md]
C39. AIAA Region I covers Quebec/Ontario; 2027 conference Worcester MA, 20–21 Mar 2027; abstract 15 Jan 2027. [paper/VENUES.md]
