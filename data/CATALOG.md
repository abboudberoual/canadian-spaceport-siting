# Data catalogue: Canadian spaceport siting tool

Checked on 2026-11-29 by the data agent. I opened every URL below in this session, either with WebFetch or with a direct download. Where I could not confirm something, it is marked `UNVERIFIED`.

**Labels.** **Fact** means the statement comes from the page linked beside it. **Opinion** means it is my judgement, for example a "best source" pick. **Estimate** means a calculation, with the method stated.

**Ranking rule (from the task).** Official government data ranks first, then academic or international data, then commercial data. Within a rank, I prefer sources that are open, need no key and can be reached from Earth Engine.

**Jargon used below.**
- **OGL-Canada:** Open Government Licence – Canada v2.0. It allows any use, including commercial use, if you credit the source ([licence page](https://open.canada.ca/en/open-government-licence-canada)).
- **EE:** Google Earth Engine. An "asset ID" is the name you pass to `ee.Image(...)` or `ee.ImageCollection(...)`.
- **COG/VRT:** cloud-friendly raster formats. Colab can read a window of these files over HTTP without downloading the whole file.
- **DA:** dissemination area, the smallest standard Census unit that has full population counts.

**Network note (Fact).** This sandbox's proxy refused every Canadian government host I tried: statcan, ftp.maps.canada.ca, geo.statcan, data.sac-isc, dd.weather.gc.ca, climate.weather.gc.ca and maps-cartes.ec.gc.ca. It also refused GEBCO, planet4589.org, Geofabrik, NSIDC and the AWS S3 buckets. Only `raw.githubusercontent.com` worked. Those sources are marked "manual download needed" in `manifest.csv`. From Colab they should be reachable normally, but that is UNVERIFIED.

**Earth Engine access (Fact, scope note).** Every EE asset below still requires the project's existing non-commercial EE registration. They need no extra key.

---

## 1. Population

| Dataset | Publisher | URL | Licence | Resolution | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| 2021 Census boundary files (DA, CSD, population centres, etc.) | Statistics Canada | [open.canada.ca record](https://open.canada.ca/data/dataset/ef70dc3b-1069-4037-9bce-61f47e628a1d); [StatCan download page](https://www12.statcan.gc.ca/census-recensement/2021/geo/sip-pis/boundary-limites/index2021-eng.cfm?year=21) | OGL-Canada | DA polygons | Canada | "As needed" (record modified 2024-02-15) | SHP, GDB, GML, ESRI REST, WMS | Direct download | No |
| Census Profile 2021 (population by DA; GEONO=006) | Statistics Canada | [open.canada.ca record](https://open.canada.ca/data/dataset/750e6035-adf8-4426-966f-4c25b12a999e) | OGL-Canada (the portal record says so; StatCan's own site uses the *Statistics Canada Open Licence*, [terms](https://www.statcan.gc.ca/en/terms-conditions/open-licence)) | DA | Canada | Census cycle (5 yr) | CSV/TAB | Direct download (`getFile.cfm?LANG=E&GEONO=006&FILETYPE=CSV`) | No |
| 2021 Population Ecumene | Statistics Canada | [reference guide](https://www150.statcan.gc.ca/n1/pub/92-159-g/92-159-g2021001-eng.htm) | Guide names no licence (UNVERIFIED; the StatCan Open Licence is likely) | Polygons. "Inhabited" means dissemination blocks at ≥0.4 persons/km² | Canada | Census cycle | SHP, GML, GDB, REST/WMS | Direct download | No |
| Population of Canada, 10 km gridded | AAFC (built by StatCan) | [open.canada.ca](https://open.canada.ca/data/en/dataset/c6c48391-fd2f-4d8a-93c8-eb74f58a859b) | OGL-Canada | 10 km grid | Canada | **2011 and 2016 only** | GDB, GPKG, SHP, REST | Direct download | No |
| GHS-POP R2023A | EC Joint Research Centre | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/JRC_GHSL_P2023A_GHS_POP) | Free reuse with acknowledgement (EC notice; no CC licence named) | 100 m | Global | 5-yearly epochs 1975–2020, plus projections for 2025/2030 | Raster | **EE `JRC/GHSL/P2023A/GHS_POP`** | No |
| Natural Earth populated places (downloaded) | Natural Earth | [terms](https://www.naturalearthdata.com/about/terms-of-use/) | Public domain | Points | Global | Irregular | GeoJSON | Direct (GitHub) | No |

**Seed check (Fact).** The "StatCan population grid" seed is partly wrong. A 10 km population grid for 2011 and 2016, created by Statistics Canada for Agriculture and Agri-Food Canada (published by AAFC under the Open Government Licence; maintenance "Not Planned"), is on open.canada.ca (`aafcndpopulation`). It is not a StatCan "official" grid. No 2021 edition was found on this listing. For siting, dissemination-block counts (finer than 10 km) are probably better. The 2021 DA boundaries plus the Census Profile are correct and current.

**Best source (Opinion).** Use 2021 DA boundaries joined to the Census Profile for the official count. In EE, use GHS-POP 100 m as the raster proxy for distance-to-population buffers. Use the Ecumene file as a quick "uninhabited" mask.

## 2. Terrain and elevation

| Dataset | Publisher | URL | Licence | Resolution | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| MRDEM-30 (CanElevation), DTM and DSM | NRCan | [open.canada.ca](https://open.canada.ca/data/en/dataset/18752265-bda3-498c-a4ba-9dfe68cb98da); [AWS registry](https://registry.opendata.aws/canelevation-dem/) | OGL-Canada | 30 m. Vertical datum CGVD2013; projection EPSG:3979 | All of Canada, plus cross-border watersheds | Ongoing (record modified 2026-07-16) | VRT over COG tiles, STAC, WMS | Stream `https://canelevation-dem.s3.ca-central-1.amazonaws.com/mrdem-30/mrdem-30-dtm.vrt` with anonymous S3 (`--no-sign-request`) | No |
| HRDEM 1–2 m mosaics | NRCan | [AWS registry](https://registry.opendata.aws/canelevation-dem/) | OGL | 1–2 m | Partial (lidar and Arctic stereo) | Ongoing | COG | Anonymous S3 | No |
| CDEM | NRCan | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/NRCan_CDEM) | OGL-Canada | ~23 m (0.75 arc-sec base) | Canada | **Frozen**: dates 1945–2011; superseded by MRDEM ([NRCan note](https://natural-resources.canada.ca/science-data/science-research/geomatics/ending-canadian-digital-elevation-model-era-new-medium-resolution-digital-elevation-model)) | Raster | **EE `NRCan/CDEM`** (ImageCollection) | No |
| GEBCO_2026 (land and sea) | GEBCO/IHO-IOC | see §6 | Public domain | 15 arc-sec | Global | Annual | | | No |

**Seed check (Fact).** CDEM is now legacy. MRDEM-30 is NRCan's current national DEM.

**Best source (Opinion).** For slope and terrain, use MRDEM-30 streamed into Colab, or uploaded to EE as an asset. Use `NRCan/CDEM` when you need to stay inside EE.

## 3. Land cover

| Dataset | Publisher | URL | Licence | Res. | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| 2020 Land Cover of Canada | NRCan / CCRS | [open.canada.ca](https://open.canada.ca/data/en/dataset/ee1580ab-a23d-4f86-a09b-79763677eb47) | OGL-Canada | 30 m, 15 classes | Canada | Releases in 2010, 2015 and 2020 ("as needed") | GeoTIFF, WMS | Direct: `datacube-prod-data-public.s3.ca-central-1.amazonaws.com/store/land/landcover/landcover-2020-classification.tif` | No |
| NALCMS 2020 (same Canadian product, continental) | CEC, with NRCan, USGS and Mexican agencies | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/USGS_NLCD_RELEASES_2020_REL_NALCMS) | Public domain | 30 m | North America | | Raster | **EE `USGS/NLCD_RELEASES/2020_REL/NALCMS`** | No |
| ESA WorldCover v200 (2021) | ESA WorldCover consortium | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200) | CC-BY-4.0 | 10 m | Global | Single year (2021) | Raster | **EE `ESA/WorldCover/v200`** | No |
| CanVec land features | NRCan | see §11 | OGL | 1:50k | Canada | Frozen 2019 | | | No |

**Best source (Opinion).** Use NRCan 2020 through NALCMS in EE, since it is official and identical data. Use WorldCover when you need 10 m detail.

## 4. Protected areas

| Dataset | Publisher | URL | Licence | Res. | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| CPCAD (December 2025 edition) | ECCC | [CPCAD page](https://www.canada.ca/en/environment-climate-change/services/national-wildlife-areas/protected-conserved-areas-database.html) | Download page says clicking means agreeing to terms, but the terms are not shown. Licence UNVERIFIED (open.canada.ca usually lists OGL) | Polygons | Canada (terrestrial and marine) | Periodic. New providers added in 2023, 2024 and 2025 (no schedule stated) | File GDB, ESRI REST (`maps-cartes.ec.gc.ca/arcgis/rest/services/CWS_SCF/CPCAD/MapServer`) | Direct download | No |
| WDPA | UNEP-WCMC | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/WCMC_WDPA_current_polygons) | Protected Planet terms. Commercial use is restricted and citation is required (exact wording garbled in my fetch, so check the full terms) | Polygons | Global | Monthly | Vector | **EE `WCMC/WDPA/current/polygons`** | No |

**Best source (Opinion).** CPCAD is the official national product and the primary choice. WDPA is the EE fallback. CPCAD file size is unknown, and the host was refused here, so it was not downloaded.

## 5. Indigenous lands and treaties

| Dataset | Publisher | URL | Licence | Coverage / content | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|
| Aboriginal Lands of Canada Legislative Boundaries | NRCan (Surveyor General Branch) | [open.canada.ca](https://open.canada.ca/data/en/dataset/522b07b9-78e2-4819-b736-ad9208eb1067) | OGL-Canada | Indian Reserves, plus land-claim settlement lands (Cree-Naskapi IA, Yukon FN, Inuit Owned Lands, Gwich'in, Inuvialuit, Sahtu, Tłı̨chǫ) | Monthly | SHP/GML/KML from `ftp.maps.canada.ca/pub/nrcan_rncan/vector/geobase_al_ta`, plus WMS/REST | Direct download | No |
| Modern treaties | CIRNAC (distributed by ISC Geomatics) | [record](https://donnees.iriu.ca/dataset/be54680b-ea62-46f3-aaa9-7644ed970aef) | OGL-Canada | Treaty areas (usually unsurveyed). Settlement lands are excluded; those are in the NRCan dataset above | As needed | SHP/GDB/CSV zip; WMS/WFS | Direct download | No |
| Historic treaties | CIRNAC | [open.canada.ca](https://open.canada.ca/data/dataset/f281b150-0645-48e4-9c30-01f55f93f78e) | OGL-Canada | Treaties c.1725–1929. Boundaries are estimates drawn from treaty text, for information only | As needed | SHP/GDB/CSV zip; WMS/WFS | Direct download | No |
| Indigenous agreements (self-government, consultation) | CIRNAC | [open.canada.ca](https://open.canada.ca/data/dataset/82cad281-ff7d-47b3-b2ce-9f794257e86d) | OGL-Canada | Agreements that have mapped boundaries | As needed | SHP/GDB/CSV/KML | Direct download | No |

**Seed check (Fact).** Correct. Note that "modern treaties" are split across two datasets: treaty areas from CIRNAC and settlement lands from NRCan.

**Best source (Opinion).** Use all four layers together. This factor should drive engagement and consultation flags, not automatic exclusion. Exclusion is a policy choice for Aboud and the supervisors.

## 6. Water, coastline and bathymetry

| Dataset | Publisher | URL | Licence | Res. | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| CHS NONNA-10 / NONNA-100 bathymetry | DFO / Canadian Hydrographic Service | [open.canada.ca](https://open.canada.ca/data/dataset/d3881c4c-650d-4070-bf9b-1e00aabf0a1d) | Record lists OGL-Canada, **but** a separate "CHS NONNA Licence" applies and the data is for non-navigational use only | ~10 m / ~100 m | Canadian waters, with survey gaps | Irregular (last updated 2026-04-01) | GeoTIFF, XYZ, CSAR, BAG; WMS/WCS | Portal `https://data.chs-shc.ca/login`. The URL suggests a login, so account needed is UNVERIFIED | UNVERIFIED |
| GEBCO_2026 grid | GEBCO (IHO-IOC) | [GEBCO grid page](https://www.gebco.net/data-products/gridded-bathymetry-data) | Public domain (cite with DOI) | 15 arc-sec | Global | Annual | netCDF, GeoTIFF, ASCII | Global zip or subset tool (download.gebco.net); no registration mentioned | No |
| JRC Global Surface Water | EC JRC / Google | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/JRC_GSW1_4_GlobalSurfaceWater) | Free use, attribution "Source: EC JRC/Google" | 30 m | Global, 1984–2021 | | Raster | **EE `JRC/GSW1_4/GlobalSurfaceWater`** | No |
| CanVec hydro features | NRCan | [open.canada.ca](https://open.canada.ca/data/en/dataset/9d96e8c9-22fe-4ad2-b5e8-94a6991b744b) | OGL | 1:50k | Canada | Frozen 2019 | SHP/GDB | Direct | No |
| Natural Earth admin-0 (coast proxy, downloaded) | Natural Earth | [terms](https://www.naturalearthdata.com/about/terms-of-use/) | Public domain | 1:10M | Global | | GeoJSON | GitHub | No |

**Seed check (Fact).** "CHS charts" is the wrong product for analysis. Official charts are navigational products. NONNA is the open, analysis-ready CHS bathymetry.

**Best source (Opinion).** Use GEBCO_2026 for national offshore depth, since it is keyless and public domain. Use NONNA for near-shore detail at shortlisted sites. Use JRC GSW in EE for inland water.

## 7. Climate normals

| Dataset | Publisher | URL | Licence | Res. | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| Canadian Climate Normals 1991–2020 | ECCC | [normals page](https://climate.weather.gc.ca/climate_normals/index_e.html) | Page shows none. ECCC's [Data Server End-use Licence](https://eccc-msc.github.io/open-data/licence/readme_en/) allows commercial use with attribution; whether it applies to this portal is UNVERIFIED | Station points (stations with ≥15 yr in the period) | Canada | 30-yr normals | Bulk zipped CSV (Canada-wide or by province) | Direct download | No |
| Climate Normals 1981–2010 (OGC API) | ECCC / MSC GeoMet | [api.weather.gc.ca collection](https://api.weather.gc.ca/collections/climate-normals/) | ECCC licence (UNVERIFIED for this collection) | Station points | Canada | Static | GeoJSON/JSON API | API, no key | No |

**Seed check (Fact).** Correct. Note that the keyless API serves 1981–2010, while 1991–2020 is available only as bulk CSV.

**Best source (Opinion).** Use 1991–2020 bulk CSV for station truth. For gridded fields, use ERA5 or ERA5-Land climatologies in EE (§8).

## 8. Reanalysis winds and cloud (ERA5)

| Dataset | Publisher | URL | Licence | Res. | Coverage | Cadence | Bands of interest | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| ERA5 hourly | ECMWF / C3S | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_HOURLY) | Copernicus C3S/CAMS licence (acknowledge ERA5) | ~31 km (27.83 km pixel) | Global, 1940 to near-real-time (listed through 2026-11-23) | Hourly | `u/v_component_of_wind_10m`, `u/v_component_of_wind_100m`, `instantaneous_10m_wind_gust`, **`total_cloud_cover`** | **EE `ECMWF/ERA5/HOURLY`** | No |
| ERA5-Land hourly | ECMWF / C3S | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_HOURLY) | Copernicus licence | ~11 km | Land, 1950 to ~3 months behind real time | Hourly | 10 m u/v wind; **no cloud band** | **EE `ECMWF/ERA5_LAND/HOURLY`** (daily and monthly aggregates also exist: `ECMWF/ERA5_LAND/DAILY_AGGR`, `.../MONTHLY_AGGR`) | No |
| ERA5 monthly | ECMWF | [EE catalog](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_MONTHLY) | Copernicus licence | 27.83 km | **Stops at 2020-06** | Monthly | 10 m wind; no cloud | EE `ECMWF/ERA5/MONTHLY` | No |
| ERA5 via Copernicus CDS | ECMWF | [How to download ERA5](https://confluence.ecmwf.int/spaces/CKB/pages/129135000/How+to+download+ERA5) | Copernicus licence; you must accept it after logging in | Full ERA5 incl. pressure levels (upper-air winds) | | | | `cdsapi` | **Yes (ECMWF account + licence acceptance)** |

**Seed check (Fact).** ERA5 *is* in EE as `ECMWF/ERA5/HOURLY` (the catalogue lists "ERA5 Hourly"; the dataset page with its ID and end date is not yet verified). That covers 10 m and 100 m winds, gusts and total cloud cover with no CDS key. Earth Engine itself requires a registered (noncommercial) Google Cloud project (see the Earth Engine access note at the top).

**Best source (Opinion).** Use `ECMWF/ERA5/HOURLY` in EE. You need CDS only for upper-level (jet-stream / pressure-level) winds, which matter for launch-commit criteria. That is a later-phase item.

## 9. Lightning

| Dataset | Publisher | URL | Licence | Res. | Coverage | Cadence | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| MSC lightning density (derived from CLDN) | ECCC / MSC | [readme](https://eccc-msc.github.io/open-data/msc-data/lightning/readme_lightning_en); [Datamart](https://eccc-msc.github.io/open-data/msc-data/lightning/readme_lightning-datamart_en) | ECCC Data Server End-use Licence | 2.5 km | Canada + 250 km | 10 min | GeoTIFF at `https://dd.weather.gc.ca/today/lightning/` | Direct. Archive length is not stated, and the path suggests only the current day ("today") is kept, so building a climatology means collecting going forward | No |
| CLDN raw flash archive | Vaisala (operates CLDN/NALDN); ECCC uses the data | [CLDN page](https://www.canada.ca/en/environment-climate-change/services/lightning/canadian-detection-network.html); [Vaisala research request](https://www.vaisala.com/en/lp/request-vaisala-lightning-data-research-use) | Vaisala research policy: no sharing or sale; Vaisala approves comparisons | Strokes | | | | Application | **Yes (application)** |
| GOES-R GLM L2 flashes (GOES-16/18/19) | NOAA NCEI | [data.gov record](https://catalog.data.gov/dataset/noaa-goes-r-series-geostationary-lightning-mapper-glm-level-2-lightning-detection-events-g) | CC0 1.0 (record also says "non-public", which contradicts the public buckets) | ~8–14 km pixels (UNVERIFIED, not on page); 20 s files | Americas up to ~66°N | 2017– | netCDF | Anonymous S3 `noaa-goes16/GLM-L2-LCFA/`, plus GCP `gcp-public-data-goes-16` | No |
| GLM Thunder Hour (monthly gridded) | NASA GHRC | [data.gov record](https://catalog.data.gov/dataset/geostationary-lightning-mapper-glm-thunder-hour-data-product) (DOI 10.5067/GLM/DATA301) | No licence stated (US Gov work) | 0.05° | Americas | Monthly, 2019– | netCDF-4 | GHRC. NASA Earthdata login may be required (UNVERIFIED) | UNVERIFIED |

**Seed check (Fact).** GLM is **not** in the EE catalogue as far as my searches show (no EE page found). GLM coverage stops at about 66°N, so the high Arctic is not covered.

**Best source (Opinion).** For southern Canada, use the GLM Thunder Hour monthly grid for a 2019+ climatology, or aggregate GLM L2 from AWS in Colab. For an official Canadian product going forward, start collecting the MSC 2.5 km density now. CLDN archive access requires an application (see Needs Aboud).

## 10. Sea ice

| Dataset | Publisher | URL | Licence | Res. | Coverage | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|---|
| CIS ice climate normals 1991–2020 | ECCC / CIS | [East Coast normals](https://www.canada.ca/en/environment-climate-change/services/ice-forecasts-observations/latest-conditions/climatology/ice-climate-normals/canadian-east-coast-waters.html); [Northern waters](https://www.canada.ca/en/environment-climate-change/services/ice-forecasts-observations/latest-conditions/climatology/ice-climate-normals/northern-canadian-waters.html) | Canada.ca (licence UNVERIFIED) | Weekly maps | East Coast, Northern | 30-yr | Download format not stated on page | Web / CIS archive | No |
| CIS archived ice and iceberg charts | ECCC / CIS | [open.canada.ca](https://open.canada.ca/data/en/dataset/2dbe89e4-2b1a-4253-a552-86a26296900e) | OGL-Canada | Charts | Canadian waters, 1968– | Daily | GIF; E00 for regional charts | Archive search `iceweb1.cis.ec.gc.ca` | No |
| CIS regional charts in SIGRID-3 (NSIDC G02171) | CIS via NSIDC | [NSIDC](https://nsidc.org/data/G02171/versions/1) | Citation policy; no licence stated | Polygons | Arctic, Hudson Bay, Great Lakes, East Coast; 2006– | Weekly | Shapefile (.tar) | HTTPS `noaadata.apps.nsidc.org/NOAA/G02171/`. **v1 retires 2026-10-30, so use v2** | No (not stated) |

**Best source (Opinion).** Use CIS 1991–2020 freeze-up and break-up dates for sea-launch and port-season scoring. Use SIGRID-3 weekly charts if you need your own statistics.

## 11. Permafrost

| Dataset | Publisher | URL | Licence | Res./scale | Period | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|
| Permafrost, Atlas of Canada 5th ed. | NRCan | [open.canada.ca](https://open.canada.ca/data/en/dataset/d1e2048b-ccff-5852-aaa5-b861bd55c367) | OGL-Canada | National, small scale (scale not stated) | Compiled 1978–1995 | SHP, GDB, WMS/REST | Direct (`ftp.cartes.canada.ca/.../permafrost_atlas_of_canada_en.shp.zip`) | No |
| Ground ice map of Canada (GSC OF 8713) | NRCan / GSC | [open.canada.ca](https://ouvert.canada.ca/data/dataset/68d87b4f-6e7d-9432-2a78-a5d8f0a86a11) | OGL (not opened in detail; UNVERIFIED) | | | | | No |

**Best source (Opinion).** Use the Atlas permafrost zones (continuous, discontinuous, sporadic) as a construction-cost factor. It is old (1995), so flag it as a limitation.

## 12. Airspace

| Dataset | Publisher | URL | Licence | Content | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|
| Designated Airspace Handbook (TP 1820E) | Transport Canada / DND, published by NAV CANADA | [DAH 2026-09-03](https://www.navcanada.ca/en/dah20260903.pdf) | © His Majesty / Transport Canada. Free to read; **reuse terms not stated** | Class A–F airspace incl. restricted and danger areas, by FIR, with coordinates | Every 56 days | PDF (textual coordinates) | Free download | UNVERIFIED (reuse permission) |
| NAV CANADA aeronautical data packs | NAV CANADA | [data sales](https://www.navcanada.ca/en/aeronautical-information/data-sales.aspx) | Commercial licence, fee by quote; one-time research subscription offered | Aerodromes, obstacles, airways (no digital airspace listed) | Annual subscription | Portal | Request form + signed agreement + payment | **Yes** |
| openAIP | openAIP | [openaip.net](https://www.openaip.net/) | CC BY-NC 4.0 | Airspaces, airports, obstacles | Crowd-sourced | Exports/API | Whether an account is needed is UNVERIFIED | UNVERIFIED |
| OurAirports (downloaded) | OurAirports | [data page](https://ourairports.com/data/) | Public domain | Airports + runways | Nightly | CSV | GitHub | No |

**Seed check (Fact).** Correct to flag it. NAV CANADA's digital data needs a paid licence. The DAH PDF is free but has no stated reuse licence.

**Best source (Opinion).** For the MVP, digitise Class F restricted and danger areas from the DAH by hand for internal analysis only. Ask NAV CANADA or TC for reuse permission before publishing derived layers. openAIP's NC licence is fine for academic work.

## 13. Ports, rail, roads, airports

| Dataset | Publisher | URL | Licence | Content | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|
| National Railway Network (NRWN) | NRCan | [open.canada.ca](https://open.canada.ca/data/dataset/ac26807e-a1e8-49fa-87bf-451175a859b8) | OGL-Canada | Track, stations, crossings, operators | Irregular (record modified 2021-05-19) | SHP/KML/GML by province, WMS | Direct | No |
| National Road Network (NRN) | Statistics Canada | [open.canada.ca](https://open.canada.ca/data/en/dataset/3d282116-e556-400c-9306-ca1a3cada77f) | OGL-Canada | Roads | Annual | GPKG/SHP per province (`geo.statcan.gc.ca/nrn_rrn/{pt}/...`), REST/WMS | Direct | No |
| CanVec Transport | NRCan | [open.canada.ca](https://open.canada.ca/data/en/dataset/2dac78ba-8543-48a6-8f07-faeef56f9895) | OGL | Roads, rail, runways, nautical facilities | Frozen 2019 | SHP/GDB | Direct | No |
| TC-owned ports list | Transport Canada | [TC page](https://tc.canada.ca/en/marine-transportation/ports-harbours-anchorages/list-ports-owned-transport-canada) | Canada.ca terms | 64 entries, **no coordinates** | Modified 2026-09-23 | HTML | Manual geocoding needed | No |
| Natural Earth ports, airports, NA railroads (downloaded) | Natural Earth | [terms](https://www.naturalearthdata.com/about/terms-of-use/) | Public domain | Major features only | | GeoJSON | GitHub | No |
| OurAirports (downloaded) | OurAirports | [data page](https://ourairports.com/data/) | Public domain | 3,369 rows with `iso_country=CA` (my count) | Nightly | CSV | GitHub | No |
| NGA World Port Index | US NGA | msi.nga.mil (page **could not be fetched**: robots error) | UNVERIFIED | | | | | UNVERIFIED |

**Seed check (Fact).** There is no Transport Canada or StatCan national port *geodataset* that I could verify. The Atlas "Ports and Harbours" open-data item is a 1968 map. Rail (NRWN) and roads (NRN) are correct.

**Best source (Opinion).** Use NRWN, NRN and OurAirports. For ports, start from Natural Earth ports and CanVec nautical facilities, then hand-check the deep-water ports.

## 14. Power transmission

| Dataset | Publisher | URL | Licence | Content | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|
| CanVec Resource Management (power lines, transformer stations, pipelines) | NRCan | [open.canada.ca](https://open.canada.ca/data/en/dataset/92dbea79-f644-4a62-b25e-8eb993ca0264) | OGL-Canada | Power lines (voltage attribute UNVERIFIED) | Frozen 2019 ("Not Planned") | SHP/GDB `ftp.maps.canada.ca/.../canvec/shp/Res_MGT/` | Direct | No |
| OpenStreetMap `power=line` / substations | OSM contributors | [OSM copyright](https://www.openstreetmap.org/copyright); [Power networks/Canada wiki](https://wiki.openstreetmap.org/wiki/Power_networks%2FCanada) | ODbL 1.0 (share-alike) | Lines, often with voltage tags | Continuous | PBF via Geofabrik/Overpass | Direct | No |
| NACEI energy infrastructure | NRCan / US DOE / SENER | [geo.ca record](https://app.geo.ca/en-ca/map-browser/record/aae6619f-f9f3-435d-bc32-42decd58b674) | No licence named | Power plants ≥100 MW, renewables ≥1 MW, cross-border lines (**no general transmission layer**) | 2017 | | | No |
| Hydro-Québec / provincial lines (e.g. QC 2020) | Provinces | [example](https://open.canada.ca/data/en/dataset/ac3515d6-2753-47a5-8575-35be7d127f43) | CC-BY 4.0 (QC) | Provincial only | Varies | | | No |

**Seed check (Fact).** The Canada Energy Regulator publishes pipelines, not a national transmission-line layer. I found no national CER transmission dataset (not exhaustively checked). NRCan CanVec and OSM are the national options.

**Best source (Opinion).** Use CanVec power lines as the official baseline, cross-checked with OSM for post-2019 lines. Keep any ODbL-derived layers separate so the share-alike obligation does not spread into other layers.

## 15. Industry and workforce

| Dataset | Publisher | URL | Licence | Content | Access | Key? |
|---|---|---|---|---|---|---|
| Canadian Industry Statistics, NAICS 3364 (aerospace products and parts) | ISED (StatCan special tabulation) | [ISED CIS](https://ised-isde.canada.ca/app/ixb/cis/businesses-entreprises/3364) | Canada.ca terms (UNVERIFIED) | 2025 establishment counts by province and size | Web tables | No |
| Census Profile 2021 (labour by industry, education) | StatCan | see §1 | OGL / StatCan Open Licence | DA-level labour force | CSV | No |
| State of Canada's Aerospace Industry 2026 | AIAC / ISED | [PDF](https://aiac.ca/wp-content/uploads/2026/07/State-of-Canadas-Aerospace-Industry-2026-EN-Final.pdf) (seen in search only; not opened) | UNVERIFIED | Industry report | PDF | No |

**Best source (Opinion).** ISED CIS by province, plus the Census Profile at CMA level, gives a coarse "workforce within X km" proxy.

## 16. Launch history

| Dataset | Publisher | URL | Licence | Content | Update | Format | Access | Key? |
|---|---|---|---|---|---|---|---|---|
| GCAT (General Catalog of Artificial Space Objects) | Jonathan C. McDowell (academic, CfA) | [GCAT](https://planet4589.org/space/gcat/) | **CC-BY 4.0**. Cite "data from GCAT (J. McDowell, planet4589.org/space/gcat)" | Launch list `tsv/launch/launch.tsv`, orbital launch log `tsv/derived/launchlog.tsv`, satcat, launch-site tables | Release 1.8.9 (2026-11-06), data updated 2026-11-29 | TSV, tar.gz | Direct (host refused here, so manual) | No |
| Space-Track.org | US Space Force | [create account](https://www.space-track.org/auth/createAccount) | User agreement: no transfer of data or derived analysis without approval (not yet verified) | Official SATCAT, TLE/GP | Continuous | API | Account | **Yes** |
| CelesTrak SATCAT | CelesTrak (T.S. Kelso) | [CelesTrak SATCAT](https://celestrak.org/satcat/) | "Usage policy" (not read) | SATCAT CSV, launch boxscore by site | Continuous | CSV | Direct | No (not stated) |

**Seed check (Fact).** The GCAT licence permits reuse with citation. Space-Track needs an account, and its terms forbid redistribution (not yet verified), so it is unsuitable for a public GitHub Pages tool.

**Best source (Opinion).** Use GCAT. It is open, citable and includes launch-site tables. Its field contents were not inspected because the download was blocked.

## 17. Earth Engine datasets (summary of verified IDs)

| Asset ID | What | Res. | Licence | Verified page |
|---|---|---|---|---|
| `ESA/WorldCover/v200` | Land cover 2021 | 10 m | CC-BY-4.0 | [link](https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200) |
| `COPERNICUS/S2_SR_HARMONIZED` | Sentinel-2 L2A surface reflectance, 2017-03-28 → present, 5-day revisit | 10/20/60 m | Copernicus Sentinel terms | [link](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED) |
| `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL` | AlphaEarth Foundations embeddings, 64 bands (A00–A63), annual 2017–2024 | 10 m | CC-BY-4.0. Attribution: produced by Google and Google DeepMind | [link](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL) |
| `ECMWF/ERA5/HOURLY` | Winds, gusts, total cloud cover | ~31 km | Copernicus | [link](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_HOURLY) |
| `ECMWF/ERA5_LAND/HOURLY` | Land winds | ~11 km | Copernicus | [link](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_HOURLY) |
| `ECMWF/ERA5/MONTHLY` | Monthly (ends 2020-06) | 27.8 km | Copernicus | [link](https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_MONTHLY) |
| `NRCan/CDEM` | Canadian DEM (legacy) | ~23 m | OGL-Canada | [link](https://developers.google.com/earth-engine/datasets/catalog/NRCan_CDEM) |
| `USGS/NLCD_RELEASES/2020_REL/NALCMS` | NA land cover (= NRCan 2020) | 30 m | Public domain | [link](https://developers.google.com/earth-engine/datasets/catalog/USGS_NLCD_RELEASES_2020_REL_NALCMS) |
| `JRC/GHSL/P2023A/GHS_POP` | Population | 100 m | EC reuse notice | [link](https://developers.google.com/earth-engine/datasets/catalog/JRC_GHSL_P2023A_GHS_POP) |
| `JRC/GSW1_4/GlobalSurfaceWater` | Surface water | 30 m | Copernicus / JRC | [link](https://developers.google.com/earth-engine/datasets/catalog/JRC_GSW1_4_GlobalSurfaceWater) |
| `WCMC/WDPA/current/polygons` | Protected areas | vector | Protected Planet terms | [link](https://developers.google.com/earth-engine/datasets/catalog/WCMC_WDPA_current_polygons) |

**Not in EE (Fact, as far as my searches show):** CPCAD, CIRNAC treaties, GLM, CIS ice and NONNA. Upload these as EE table assets from Colab; this is allowed under the non-commercial tier.

## 18. Open Government Portal (cross-cutting)

The portal is at [open.canada.ca](https://open.canada.ca/en/open-government-licence-canada). It is the Government of Canada's catalogue; most federal records above are listed there under OGL-Canada v2.0. It is a catalogue, not a data host, so downloads go to departmental servers. **Fact.**

## 19. Downloaded now (see manifest.csv for SHA-256)

- `data/raw/naturalearth/`: Natural Earth admin-0 countries, admin-1 provinces, ports, airports, NA railroads and populated places (1:10m, public domain). This gives the Canada boundary.
- `data/raw/ourairports/`: airports.csv, runways.csv (public domain).
- Total is about 76 MB. **Estimate**, from `du -sh`.

---

## Needs Aboud

| Item | What it is | Issuer | Link | Cost | Approval time | What it unlocks |
|---|---|---|---|---|---|---|
| ECMWF / Copernicus CDS account + ERA5 licence acceptance + API token | Login to CDS; accept the ERA5 terms; `cdsapi` credentials | ECMWF (Copernicus C3S) | https://confluence.ecmwf.int/spaces/CKB/pages/129135000/How+to+download+ERA5 | Not stated on page (UNVERIFIED; generally free) | Not stated (UNVERIFIED) | ERA5 pressure-level (upper-air) winds and full variable set. **Not needed for surface winds and cloud, which come from EE `ECMWF/ERA5/HOURLY`** |
| Vaisala lightning research data request (CLDN/NLDN/GLD360 archive) | One-time archive, ≤5 yr, ≤1,000,000 km², 250-word abstract | Vaisala | https://www.vaisala.com/en/lp/request-vaisala-lightning-data-research-use | No price listed. The research policy targets university researchers who cannot fund a licence (UNVERIFIED whether it is free of charge) | Abstract reviewed within 2 weeks; delivery time varies | Stroke-level lightning for shortlisted sites. Note: no redistribution, and Vaisala reviews the work before publication. The page names NLDN and GLD360, not CLDN, so ask whether Canada is covered |
| NAV CANADA aeronautical data licence | Data packs (aerodromes, obstacles, airways); one-time research subscription | NAV CANADA | https://www.navcanada.ca/en/aeronautical-information/data-sales.aspx | Quote after approval | Not stated | Authoritative digital aerodrome and obstacle data. Digital airspace is not listed, so ask |
| Permission to reuse DAH airspace geometry | Written OK to publish layers digitised from TP 1820E | Transport Canada / NAV CANADA | https://www.navcanada.ca/en/dah20260903.pdf | Unknown | Unknown | Publishing restricted and danger areas on GitHub Pages |
| Space-Track.org account | Free account; user agreement forbids passing data or analysis on without approval (not yet verified) | US Space Force | https://www.space-track.org/auth/createAccount | Free (current US policy) | Not stated; access must be renewed periodically | Official SATCAT and TLEs. **Optional: GCAT (CC-BY) covers launch history without it** |
| CHS NONNA data portal (UNVERIFIED if login needed) | Portal at data.chs-shc.ca, plus CHS NONNA Licence | DFO / CHS | https://data.chs-shc.ca/login | Not stated | Not stated | ~10 m near-shore bathymetry for coastal or sea-launch sites |
| NASA Earthdata login (UNVERIFIED if needed for GHRC GLM Thunder Hour) | Free NASA account | NASA | https://doi.org/10.5067/GLM/DATA301 | UNVERIFIED | UNVERIFIED | Monthly 0.05° GLM lightning climatology, 2019+ |
| Manual downloads (no key; host blocked in this sandbox only) | StatCan boundaries and Census Profile, CanVec, NRWN, NRN, CPCAD, CIRNAC treaties, permafrost, ECCC normals, GCAT TSVs, GEBCO subset | n/a | see manifest.csv | Free | n/a | Run from Colab, or ask for the domains to be allow-listed |
