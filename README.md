# Beyond the Driverless Discount: Actuarial Risk Modeling for Commercial L4 Robotaxi Fleets

**Modeling the Future Challenge (MTFC) 2026–27** — Complete Phase 1 & Phase 2 Actuarial Research Repository.

Harmonizing **5.3 years of federal NHTSA Standing General Order (SGO 2021-01) ADS crash microdata** (`4,087` raw filings deduplicated to **`3,253` unique incidents**, June 2021 – October 2026) with FHWA 2024 KABCO economic costs, Waymo/Swiss Re liability benchmarks (`25.3M–271M+` miles), CPUC commercial fleet telemetry, and NOAA multi-city climate normals, this project models L4 robotaxi fleet risk across **50,000 Monte Carlo paths** and evaluates six candidate mitigation strategies across all three Actuarial Process Guide (APG) pillars.

---

## Key Empirical Findings (NHTSA SGO 2021–2026, $n = 3{,}197$ Known Severity)

- **Exogenous Stationary-Target Floor:** **`52.58%`** (95% CI: `50.83%–54.36%`) of ADS crashes occur while the AV is **stopped or parked at 0 mph** (`23.02%` rear-impact) — proving software upgrades alone hit a hard exogenous floor driven by human motorists.
- **Sensor-Tow-Out Physical-Damage Tax:** Under the June 2025 Third Amended NHTSA SGO, **`47.84%`** of crashes required **towing the autonomous vehicle** (`37.13%` harmonized across 2021–2026), even though **`84.65%` of towed AVs involved zero human injury**.
- **VRU & Airbag Severity Cliffs:** Vulnerable Road User crashes (`3.66%` of volume) produce **`40.17%` injury vs. `8.83%`** non-VRU (**4.55×**, $\chi^2 = 119.79, p = 7.05 \times 10^{-28}$); airbag deployments drive **`23.26%` moderate-to-fatal injury vs. `2.15%`** (**10.81×**, $p = 4.97 \times 10^{-31}$).
- **Count Overdispersion:** Steady-state monthly incident counts exhibit **$\sigma^2/\mu = 8.04$** ($r_{\text{NB}} = 15.77$), empirically rejecting Poisson and mandating a **Negative Binomial** frequency model.

![Empirical Federal NHTSA ADS Profile](figures/fig1_nhtsa_empirical_profile.png)

---

## 50,000-Path Stochastic Results (350-Vehicle / 15M-Mile Commercial Rollout)

| Strategy (APG Pillar) | Exp. 5-Yr IRR | $P(\text{IRR}\ge 8\%)$ | 5-Yr NPV (8%) | 5-Yr EAL | TVaR(99%) | Decision |
|---|---:|---:|---:|---:|---:|---|
| **S0: Baseline** *(Traditional $25k Ded.)* | `8.95%` | `80.9%` | `+$0.95M` | `$10.12M` | `$24.92M` | Fragile tail |
| **S1: Weather ODD Pause** *(Behavior)* | `8.19%` | `71.4%` | `+$0.19M` | `$10.66M` | `$24.50M` | **Rejected** |
| **S2: City-Wide V2X** *(Behavior)* | `5.76%` | `2.2%` | `-$2.45M` | `$7.97M` | `$21.23M` | **Rejected** |
| **S3: Modular Pods + VRU Caps** *(Modify)* | `8.98%` | `84.5%` | `+$1.00M` | `$7.84M` | `$20.49M` | Strong core |
| **S4: $150k SIR + Parametric** *(Insurance)* | `11.28%` | `87.6%` | `+$3.24M` | `$9.18M` | `$23.93M` | Unhedged ops tail |
| **S5: Optimal Layered APG Triad** | **`11.58%`** | **`94.2%`** | **`+$3.70M`** | **`$6.09M`** | **`$18.17M`** | **Recommended** |

- **Chicago Severe-Weather Stress Test:** Status-quo underwriting **fails the 8% hurdle at `6.24%` IRR** (`P[≥8%] = 28.6%`, `TVaR99 = $28.63M`). The **S5 Optimal Layered APG Triad** rescues Chicago to **`10.01%` IRR (`+377 bps`)**, raises hurdle compliance to **`92.7%`**, and compresses `TVaR(99%)` by **`$8.38M`**.

![Actuarial Risk-Return Frontier](figures/fig3_strategy_comparison_frontier.png)
![4-City Climate Regime Stress Test](figures/fig4_city_regime_stress_test.png)

---

## Repository Map

- [`av_mtfc_paper.md`](av_mtfc_paper.md) — Complete MTFC research report covering all 7 official rubric categories.
- [`project_proposal.md`](project_proposal.md) — Submission-ready MTFC Phase 1 Project Proposal (ICS Dashboard format).
- [`av_actuarial_model.py`](av_actuarial_model.py) — Reproducible Python engine (NHTSA harmonization, bootstrap CIs, $\chi^2$ tests, 50k Monte Carlo, 4-city stress tests, Tornado sensitivity, figure generation).
- [`results/model_summary.json`](results/model_summary.json) — Exact serialized empirical & simulation outputs.
- [`figures/`](figures/) — All 5 publication-grade PNG figures (`fig1`–`fig5`).
- [`TOPIC_SCOUTING.md`](TOPIC_SCOUTING.md) — Project Phase topic shortlist, past-finalist conflicts (incl. AV), and verified datasets.
- [`PLAYBOOK.md`](PLAYBOOK.md) · [`scenario_quest_draft.md`](scenario_quest_draft.md) · [`solve_scenario_quest.py`](solve_scenario_quest.py) — Phase 1 Scenario Quest (AV Pilot: NovaGo / NovaGoxi) playbook, draft responses, and `.xlsx` auto-solver.

---

## Reproduce From Scratch

```bash
# 1. Fetch official federal NHTSA SGO 2021-01 ADS CSVs (Archive + Current)
mkdir -p data
curl -sSL "https://static.nhtsa.gov/odi/ffdd/sgo-2021-01/Archive-2021-2025/SGO-2021-01_Incident_Reports_ADS.csv" -o data/nhtsa_sgo_ads_archive_2021_2025.csv
curl -sSL "https://static.nhtsa.gov/odi/ffdd/sgo-2021-01/SGO-2021-01_Incident_Reports_ADS.csv" -o data/nhtsa_sgo_ads.csv

# 2. Run the 50,000-path stochastic actuarial model & regenerate all 5 figures
python3 av_actuarial_model.py
```
