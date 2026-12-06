# MTFC 2026–27 Project Topic Scouting

Research notes for choosing the **Project Phase** topic (Open Theme). Compiled 2026-12-06 from 8 parallel research passes (climate, health, tech/cyber, transportation, labor/finance, agriculture, housing/insurance markets, and past winners/judging), with every candidate checked against past MTFC finalists.

> **MTFC rule:** using AI to generate, draft, or edit any part of the Scenario Quest Response or Project Proposal is prohibited. These are topic-scouting notes only. The team picks the topic and writes the proposal.

## How this relates to the current AV proposal

The 2026–27 Scenario Quest is itself about AVs (NovaGo robotaxi pilot), so many teams will be primed toward AV projects. Past finalists also overlap:

- **2025–26:** an autonomous-vehicles finalist, and 3rd place for *traffic collision risk under climate and technology transition*.
- The rules bar reusing a past topic or one "significantly similar".

An AV project can still win, but it needs a clearly different actuarial angle from those, and it will face more competition. The alternatives below are less crowded.

## Shortlist

| # | Topic | Core math | Why it ranks | Main risk |
|---|---|---|---|---|
| 1 | **Parametric outage cover for electricity-dependent Medicare households** (oxygen concentrators, ventilators). Payout triggers when the county is out 12+ hours. | Fit outage duration by storm type (Weibull / generalized Pareto), negative binomial GLM for long-outage frequency, price the trigger, measure basis risk | No past finalist. Fits both the Climate Resilience and Save a Million Lives awards. Clean frequency × severity story. | EAGLE-I outage data comes via Globus. Confirm the download works early. |
| 2 | **Rural Emergency Hospital (REH) conversion: probability of ruin vs. closure** | AR(1) margin process per hospital, Monte Carlo 5-year insolvency probability under status quo / Medicaid shock / REH, discrete-time hazard model of closure | Gives a direct probability of ruin. Timely: Medicaid work requirements start Jan 2027. Public cost reports plus a closures list. | Hospital cost reports are messy. |
| 3 | **State unemployment insurance trust fund solvency under AI job displacement** | State AI-exposure index (AIOE × OEWS employment), Monte Carlo of fund balance, probability of ruin and 95% tail shortfall per state | Real insurer-style solvency question with a joined dataset nobody has used this way. | Partly overlaps "AI in employment" (2023–24 finalist), so the solvency framing must lead. Fund data is in PDFs. |
| 4 | **Ransomware insurance pricing for school districts and towns** | Poisson / negative binomial GLM for frequency, lognormal or Pareto severity, Monte Carlo VaR/TVaR of a state pool vs. stand-alone cover | Strong tie to a real insurance product. Technology topics are less crowded. | Severity data is thin and must be proxied. Avoid hospitals (healthcare breaches: 2022–23 4th). |
| 5 | **Parametric spring-freeze cover for tree fruit** (cherries, peaches) | Growing-degree-day bloom proxy, logistic model of post-bloom freeze, gamma severity, payouts checked against RMA freeze indemnities | Safest to finish. All data verified end to end. | Lower impact / glamour. |

**Backups:** NFIP lapse-gap costing (data verified, but flood is crowded and it hinges on a news event), PRF pasture rainfall-index basis-risk audit, railroad grade-crossing collision risk (clean data, under-explored, lower impact).

## Cut: too close to past finalists or saturated

| Topic | Conflict |
|---|---|
| Autonomous vehicle pricing | AV finalist 2025–26; traffic under tech transition 3rd 2025–26 |
| Public pensions | Chicago pensions 1st 2025–26 |
| GLP-1 drugs | Save a Million Lives Award 2025–26 |
| Hospital data breaches | 4th 2022–23; healthcare hacking finalist 2021–22 |
| California wildfire / FAIR Plan | Finalist 2023–24 |
| Overdoses | 1st 2024–25 |
| Data centers and the grid | AI data centers finalist 2025–26 |
| E-bike fires, NYC crash data | Very common student topics |

## What tends to win

- Stevenson HS has won 5 of the last 6 years.
- Winners pair a specific, data-rich US topic with forecasting plus Monte Carlo or Markov models, a dollar cost, and recommendations with quantified savings, aimed at a named decision-maker.
- Unusual but rigorous topics also win: orbital debris (2022–23 1st), desalination brine (2025–26 2nd), Hoover Dam hydropower (2023–24 3rd).
- **Crowded:** generic obesity/diabetes, California wildfire, urban heat, hurricane and flood property damage.
- **Less crowded:** technology and infrastructure risk, public finance, education.
- The official scoring rubric isn't public. Ask challenge@mtfchallenge.org or check the ICS Dashboard.

## Key datasets (verified reachable 2026-12-06)

| Topic | Datasets |
|---|---|
| Outage cover | [EAGLE-I outages](https://www.osti.gov/biblio/1975202) (county, 15-min, 2014–2022); [HHS emPOWER historical](https://catalog.data.gov/dataset/2025-hhs-empower-map-historical-dataset); [NOAA Storm Events CSVs](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/) |
| REH conversion | [CMS Hospital Cost Report](https://data.cms.gov/provider-compliance/cost-report/hospital-provider-cost-report); [UNC Sheps closures](https://www.shepscenter.unc.edu/programs-projects/rural/rural-hospital-closures/); [Census SAHIE](https://www.census.gov/programs-surveys/sahie.html) |
| UI solvency | [DOL solvency reports](https://oui.doleta.gov/unemploy/solvency.asp); [DOL weekly claims](https://oui.doleta.gov/unemploy/claims.asp); [BLS OEWS](https://www.bls.gov/oes/tables.htm) |
| Ransomware pool | [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog); [CA AG breach list](https://oag.ca.gov/privacy/databreach/list) |
| Spring freeze | [RMA Cause of Loss](https://www.rma.usda.gov/tools-reports/summary-of-business/cause-loss) (county × crop × cause × month, 1989–); NOAA NCEI daily TMIN/TMAX |
| Backups | [OpenFEMA NFIP](https://www.fema.gov/api/open/v3/NfipPolicies); [RMA PRF tool](https://public-rma.fpac.usda.gov/apps/PRF); [FRA grade-crossing incidents](https://data.transportation.gov/api/views/7wn6-i5b9) |

## Sources

- [MTFC Rules](https://www.mtfchallenge.org/rules-and-eligibility/) · [Timeline](https://www.mtfchallenge.org/timeline/) · [Awards](https://www.mtfchallenge.org/awards/)
- [2025–26 evaluation report](https://actuarialfoundation.org/wp-content/uploads/2026/08/MTFC-25-26-Eval-Report-FINAL.pdf)
- [Actuarial Process Guide 2026](https://www.mtfchallenge.org/wp-content/uploads/2026/09/Actuarial-Process-Guide-2026.pdf)
- Winners: [2024–25](https://www.mtfchallenge.org/meet-the-2024-25-modeling-the-future-challenge-winners/), [2023–24](https://www.mtfchallenge.org/modeling-the-future-the-2023-24-challenge-winners/), [2021–22](https://actuarialfoundation.org/mtfc-recap-2021-2022/)
