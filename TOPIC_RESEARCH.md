# MTFC project topic research: problems where we build our own data

Second-round topic scouting (Dec 6, 2026). This builds on `TOPIC_SCOUTING.md`. These are research notes for choosing a topic, not proposal text. The proposal has to be written by the team (MTFC rule).

**The angle:** past MTFC winners modeled downloaded spreadsheets. No winner from 2019 to 2026 built its main dataset from satellite imagery. The closest precedent is the 2020–21 4th-place team, which used Google and Twitter search data. The 2026 APG lists "gathering your own data" as a valid data source (p.20). What stands out is a dataset we build from satellite imagery or web scraping (Bright Data), **checked against real loss or claims data**.

**Verification status:** rows marked *(unverified)* came from research agents that worked from memory without browsing. Re-check every stat at its source before we cite it.

## Shortlist

| # | Problem | Dataset we'd build | Ground truth | Why it's unique |
|---|---|---|---|---|
| 1 | **Rain-triggered oyster/shellfish harvest closures.** States close harvest areas on written rain rules (SC: 4 in. in 24 h). Closures cut more than 25% of revenue in a Maine study. | Scraped closure-notice history, plus Sentinel-2 turbidity | State closure records ([VDH](https://www.vdh.virginia.gov/environmental-health/shellfish-safety/conditional-shellfish-harvesting-status/), [SCDHEC](https://scdhec.gov/procedures-area-closure-and-openings)), NOAA rainfall | Novelty check: **open**. The [USDA RMA shellfish pilot](https://www.rma.usda.gov/en/Topics/Shellfish) excludes closures. The written trigger maps directly onto a parametric policy. |
| 2 | **Legionnaires' disease from cooling towers.** The 2025 Harlem outbreak had 118 cases and 7 deaths; CDC says 90% of outbreaks are preventable. | Cooling towers detected in aerial imagery, compared against the city registry to find unregistered towers | NYC cooling-tower registry, CDC NNDSS | No imagery-based tower inventory exists. Targets the Save a Million Lives Award. ([NYC DOH](https://www.nyc.gov/site/doh/about/press/pr2025/nyc-health-provides-third-legionnaires-cluster-update.page)) |
| 3 | **Arizona domestic wells going dry** *(unverified)* | Scraped ADWR well registry (depths, permits), plus satellite NDVI of irrigated acreage | Records of dry and deepened wells | Cause (pumping) and effect (dry wells) both come from our own data. ([ADWR GIS](https://www.azwater.gov/gis)) |
| 4 | **Florida condo special assessments after Surfside.** 7 of the 10 metros with the biggest condo price drops in 2025 were in Florida. | Scraped listing text: "special assessment", dollar amount, building age | County property appraisers, FL DBPR | Novelty check: no statewide assessment dataset exists. ([Redfin](https://www.redfin.com/news/?p=80247), [UF](https://warrington.ufl.edu/news/floridas-condo-laws-recognize-price-living-on-beach/)) |
| 5 | **Landslides after Hurricane Helene** *(unverified)* | Slide scars from Sentinel-2 change between before and after images, overlaid on buildings | NC Geological Survey and USGS landslide inventories | Fresh event. Landslides are excluded from homeowners policies, which leaves a coverage gap. |
| 6 | **Ship/barge strikes on bridges.** NTSB flagged 68 bridges; the Key Bridge was about 30 times over acceptable risk. | AIS vessel traffic and drift toward bridge piers ([MarineCadastre](https://marinecadastre.gov/ais/)) | USCG MISLE incident records | Novelty check: academic papers exist; adding the actuarial and dollar layer is new. ([NTSB](https://www.ntsb.gov/news/press-releases/Pages/NR20250320.aspx)) |
| 7 | **Tornadoes hitting mobile-home parks** *(unverified)* | Homes per park and distance to a shelter, from aerial imagery | SPC tornado database, NOAA Storm Events | No park-level exposure dataset exists. |
| 8 | **Valley fever (soil fungus in dust).** California had about 12.5k cases in 2024, a record. | Construction sites and bare soil from imagery, plus SMAP soil moisture | County case counts from CDPH and AZDHS | The construction-dust layer is new. Save a Million Lives fit. ([CDPH](https://www.cdph.ca.gov/Programs/CID/DCDC/Pages/Coccidioidomycosis.aspx)) |
| 9 | **Geomagnetic storms disrupting GPS-guided planting** (the ~$500M May 2024 figure is unverified) | Storm frequency from NOAA's Kp index archive, plus scraped farmer reports | USDA planting progress | Almost nobody models space weather for agriculture. Kp makes a clean parametric trigger. |
| 10 | **Rail heat kinks and derailments** *(unverified)* | Landsat surface temperature along track | FRA accident database (track-buckle causes) | Almost no team picks rail, and the frequency data is clean. |
| 11 | **Great Salt Lake drying into dust** *(unverified)* | Exposed playa area per year from Landsat | EPA AirNow PM10 exceedance days | Clean chain: exposed area → dust days → health cost. |
| 12 | **Tree-fall deaths in windstorms.** The national dataset stopped in 2007; falling trees caused 61 of Helene's 65 wind deaths. | Scraped news deaths, plus canopy over roads from imagery | NOAA Storm Events | Updates a dataset that ends in 2007. ([Schmidlin 2009](https://link.springer.com/article/10.1007/s11069-008-9314-7)) |

## Also strong

- **Dam exposure:** count buildings downstream of high-hazard dams in the National Inventory of Dams.
- **NYC claims against the city:** claim-level open data, about $2B a year in settlements.
- **Lithium battery fires at waste facilities:** build an incident database from scraped news.
- **Pet insurance:** compare scraped quotes against the expected vet-cost curve, by breed and age.
- **Rental-listing scams:** scam probability from duplicated photos and below-market rent.
- **Derecho damage:** grain bins destroyed in the 2020 Iowa derecho, counted from imagery.
- **Rangeland wildfire:** burn scars × cattle density (Smokehouse Creek, TX 2024).
- **New World screwworm:** expected loss if it reaches Texas cattle.
- **HPAI (bird flu):** the income loss that USDA indemnity doesn't cover.
- **Mississippi River low water:** a parametric river-level trigger.
- **Alpha-gal syndrome:** red-meat allergy caused by tick bites.
- **Vibrio after hurricanes:** infections from warm floodwater.
- **Alaska permafrost thaw:** InSAR ground motion vs. building damage.

## Dropped after the novelty check

- **Solar-farm hail:** commercial models already exist (Renew Risk, VDE, Verisk).
- **Generator CO deaths after storms:** heavily covered in CDC MMWR, plus past MTFC power-grid finalists.
- **Grain-bin entrapment:** Purdue publishes yearly summaries.

## Top 3 picks

1. **Oyster closures (#1):** the best actuarial fit and the only one confirmed open by the novelty check.
2. **Legionnaires' cooling towers (#2):** the strongest computer-vision story, with built-in ground truth from the registry.
3. **Florida condos (#4):** the cleanest "first dataset ever" claim, built with Bright Data.

## Data and tools

**Imagery**
- Free sources: Sentinel-1 SAR, Sentinel-2, Landsat, HLS, NAIP (0.3–0.6 m), and VIIRS Black Marble.
- Access: Google Earth Engine (free noncommercial tier, 150 compute-hours a month since Apr 2026) or the Microsoft Planetary Computer STAC API (run it from Colab).
- Planet NICFI is no longer free.

**Models**
- Clay v1.5 offers precomputed NAIP embeddings, so you can train a scikit-learn classifier with no GPU.
- Prithvi-EO-2.0 for flood and burn mapping.
- samgeo (Segment Anything) for quick labels, and torchgeo for loaders.

**Scraping (Bright Data)**
- Collect only public pages and report only aggregate counts.
- Follow each platform's terms and document the method.
- Never commit API keys.

**Validation**
- Use spatial cross-validation (hold out whole regions).
- Report IoU or F1 against an external source.
- Show that each feature actually predicts losses.
