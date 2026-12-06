# Beyond the Driverless Discount: Compound Frequency–Severity Modeling, Sensor-Tow Tail Risk, and Layered Risk-Transfer Architecture for Commercial L4 Robotaxi Fleets

**Modeling the Future Challenge (MTFC) 2026–27 Research Report**  
**Target Stakeholder:** Commercial Auto Chief Underwriting Officer & Chief Risk Officer of a Scaling Level-4 (L4) Autonomous Robotaxi Operator  
**Empirical Foundation:** Federal NHTSA SGO 2021-01 ADS Microdata (Jun 2021 – Oct 2026; $n = 3{,}253$ unique incidents), Waymo/Swiss Re Benchmarks ($25.3\text{M}$–$271\text{M}+$ miles), FHWA/NHTSA 2024 KABCO Economic Costs, and NOAA/NWS Multi-City Climate Normals.

---

## 1. Executive Summary

Commercial Level-4 (L4) autonomous robotaxi fleets are transitioning from isolated Sunbelt pilots into multi-city metropolitan transit networks. Conventional industry narratives assume that because autonomous driving systems (ADS) eliminate human drunk, distracted, and fatigued driving—reducing at-fault bodily-injury liability claims by **88%–92%** (Swiss Re / Waymo 25.3M-mile study)—fleet risk collapses linearly as software matures.

By harmonizing and analyzing **5.3 years of federal NHTSA Standing General Order (SGO 2021-01) ADS crash microdata** (`4,087` raw filings deduplicated to **`3,253` unique incidents** across June 2021 – October 2026), we prove that this conventional assumption misprices autonomous fleet risk in **three critical ways**:

1. **The Exogenous Stationary-Target Floor:** **`52.58%`** (95% CI: `50.83%–54.36%`) of all federal ADS crashes occur while the autonomous vehicle is **stopped or parked at 0 mph** (with `23.02%` rear-end contact). Software upgrades cannot eliminate human drivers striking stationary robotaxis, creating an irreducible frequency floor.
2. **The Sensor-Tow-Out Physical-Damage Tax:** Under the June 2025 Third Amended NHTSA SGO, **`47.84%`** (95% CI: `45.45%–50.17%`; `37.13%` across all 2021–2026 harmonized incidents) of ADS crashes required **towing the autonomous vehicle**, even though **`84.65%` of towed incidents involved zero human injury**. Fragile roof/bumper LiDAR and camera pods convert minor fender-benders into high-frequency `$28,500+` depot tow-out, hardware replacement, recalibration, and downtime losses.
3. **Extreme Tail Cliffs (VRU, Airbags, Weather, & Regulatory Grounding):** Vulnerable Road User (VRU: pedestrian/cyclist/motorcycle) collisions represent only `3.66%` (`n = 117`) of incidents yet trigger a **`40.17%` injury rate** vs. `8.83%` for non-VRU crashes (**4.55× higher**, $\chi^2 = 119.79, p = 7.05 \times 10^{-28}$). Airbag deployments (`n = 129`) drive **`23.26%` moderate-to-fatal injury** vs. `2.15%` without airbags (**10.81× higher**, $p = 4.97 \times 10^{-31}$). Combined with severe-weather operational halts and rare regulatory fleet groundings (Cruise Oct 2023 analog), unmitigated tail exposure severely threatens capital viability.

Using a transparent **two-layer compound frequency–severity model** executed across **50,000 Monte Carlo paths** for a bottom-up CPUC-calibrated 350-vehicle deployment (`15M` paid miles/yr at full Year 5 capacity; `$38.5M` Year 1 CapEx; `8.0%` executive IRR hurdle), we evaluate six risk-mitigation strategies spanning all three Actuarial Process Guide (APG) pillars:

- **Status Quo (`S0 Baseline`, Austin Convective Metro):** Yields a fragile **`8.95%` expected IRR**, a **19.1% probability of failing the 8.0% hurdle**, `$10.12M` in 5-year Expected Annual Risk Losses (EAL), and **`$24.92M` in 99th-percentile Tail Value-at-Risk (`TVaR99`)**. In severe-weather expansion cities like **Chicago**, the baseline **fails outright at `6.24%` IRR** (`P[IRR ≥ 8%] = 28.6%`, `TVaR99 = $28.63M`).
- **Rejected Standalone Strategies:** Proactive **Weather ODD Pausing (`S1`)** destroys value (`8.19%` IRR) by forfeiting guaranteed fare revenue faster than it avoids crashes. Full **City-Wide V2X Infrastructure (`S2`)** cuts EAL by `$2.15M` but collapses 5-year IRR to **`5.76%`** (`P[IRR ≥ 8%] = 2.2%`, `NPV = -$2.45M`) due to `$4.5M` front-loaded Year 1 municipal capex.
- **Recommended Strategy — Optimal Layered APG Triad Portfolio (`S5`):** Combines **(1) Modifying Outcomes** (modular breakaway sensor pods + VRU-zone 20 mph speed/teleop caps), **(2) Targeted Behavior Change** (rear-approach alert strobes + top-10 high-crash intersection V2X only), and **(3) Restructured Insurance** (`$150k` Self-Insured Retention [SIR] capturing the Swiss Re driverless discount + `$25M` excess catastrophe tower + parametric severe-weather revenue cover).
  - **Austin Baseline:** Lifts IRR to **`11.58%` (+263 bps)**, boosts $P(\text{IRR} \ge 8\%)$ from **`80.9%` → `94.2%`**, cuts 5-year EAL by **39.8%** (`$10.12M → $6.09M`), compresses **`TVaR(99%)` by `$6.75M` (–27.1%)**, and nearly quadruples `NPV(8%)` (`$0.95M → $3.70M`).
  - **Chicago Severe-Weather Stress Test:** Rescues an uninvestable **`6.24%` IRR** market into a robust **`10.01%` IRR** (`+377 bps`, $P[\text{IRR} \ge 8\%]: 28.6\% \to 92.7\%$), cutting `TVaR(99%)` by **`$8.38M`** (`$28.63M → $20.25M`) and slashing cumulative loss probability by **95%** (`6.48% → 0.33%`).

---

## 2. Background & Stakeholder Risk Context

### 2.1 The Strategic Reset of Autonomous Vehicles
After tens of billions in R&D, the U.S. AV industry has pivoted from universal SAE Level-5 ("anywhere in all conditions") to **geofenced Level-4 commercial robotaxi fleets** operating within strictly defined Operational Design Domains (ODDs). Commercial scale has arrived rapidly: California Public Utilities Commission (CPUC) filings show Waymo scaling from `1.82M` driverless trips in Q1 2025 to `4.22M` trips in Q2 2026 (`315,000+` weekly trips), crossing `271 million` cumulative rider-only miles nationally.

### 2.2 Who Is at Risk Across Societal Levels
- **Local Level:** Urban riders, pedestrians, cyclists, and motorists exposed to sensor-edge-case or VRU collisions; municipal transit and emergency responders managing stopped-vehicle blockages; local taxi/rideshare drivers facing displacement.
- **Corporate & State Insurance Level:** Fleet operators absorbing high-frequency first-party sensor/hardware repair, depot tow-outs, weather downtime, and regulatory suspension shocks; commercial auto insurers underwriting severe third-party bodily-injury and nuclear-verdict excess layers.
- **National Industry Level:** Competing AV operators and hardware suppliers exposed to correlated regulatory freezes—demonstrated when a single high-profile October 2023 pedestrian dragging incident triggered an indefinite statewide permit suspension for Cruise LLC.

### 2.3 Named Decision-Maker & Objective
This report advises the **Chief Underwriting Officer (Commercial Fleet Specialty Lines)** and the **Chief Risk Officer of a commercial L4 robotaxi operator** evaluating a **350-vehicle metropolitan expansion** (`$38.5M` upfront CapEx, ramping `15% → 35% → 60% → 85% → 100%` of `15M` annual paid passenger miles over 5 years). Capital deployment requires clearing an **8.0% IRR hurdle** while bounding 99th-percentile catastrophic tail loss (`TVaR99`) across Sunbelt, Coastal, Convective, and Severe-Weather expansion cities.

---

## 3. Data Methodology & Exploratory Data Analysis

### 3.1 Multi-Source Data Architecture & Hygiene
A defining actuarial pitfall in public AV research is treating raw NHTSA SGO filings as homogeneous. On **June 16, 2025**, NHTSA enacted its **Third Amended Standing General Order (SGO 2021-01)**, which renamed injury severity categories, merged subject-vehicle and crash-partner tow/airbag fields, and altered reporting thresholds for minor non-tow property-damage incidents.

We downloaded and programmatically harmonized **both** official federal files directly from `static.nhtsa.gov`:
1. **Archive File (Jun 2021 – Jun 15, 2025):** `2,295` raw rows (`137` columns).
2. **Third Amended File (Jun 16, 2025 – Oct 2026):** `1,792` raw rows (`116` columns).
3. **Deduplication & Schema Harmonization:** Keeping the highest `Report Version` per `Report ID` and deduplicating multi-entity `Same Incident ID` records reduced **`4,087` raw reports → `3,253` unique ADS incidents** (`3,197` with known injury severity; `56` unknown excluded from severity probabilities and noted as missingness). All injury strings were mapped to a canonical 6-tier FHWA KABCO-aligned scale (`O_PDO`, `C_Minor`, `B_Minor_Hosp`, `B_Moderate`, `A_Serious`, `K_Fatal`).

### 3.2 Empirical Findings From 5.3 Years of Federal ADS Microdata

![Empirical Profile of 3,253 Federal NHTSA ADS Incidents](figures/fig1_nhtsa_empirical_profile.png)
*Figure 1: Harmonized NHTSA SGO 2021-01 ADS crash profile (June 2021 – October 2026, n = 3,253 unique incidents). Panel A shows 17× incident volume growth alongside commercial fleet expansion (69 in 2021 → 1,172 through Oct 2026). Panel B contrasts the stationary 0-mph floor (52.6%), 2025–26 AV tow-out tax (47.8%), and VRU/airbag severity cliffs. Panel C displays the heavy-tailed KABCO severity distribution on a log scale.*

| Empirical Metric (NHTSA SGO 2021–2026, $n = 3{,}197$ Known Sev.) | Value | 95% Bootstrap CI / Test Statistic | Actuarial Implication |
|---|---:|---|---|
| **Property Damage Only (`O_PDO`)** | `90.02%` (`2,878`) | — | High-frequency physical-damage & subrogation layer |
| **Any Injury (`C` through `K`)** | `9.98%` (`319`) | `[9.01%, 11.01%]` | Stable across Archive (`9.52%`) & Current (`10.37%`) |
| **Moderate / Serious / Fatal (`B_Mod`, `A`, `K`)** | `1.69%` (`54`) | `A=13 (0.41%)`, `K=3 (0.09%)` | Extreme right-tail liability & grounding catalyst |
| **Stopped / Parked at 0 mph (`SV Pre-Crash`)** | `52.58%` | `[50.83%, 54.36%]` | Hard exogenous frequency floor driven by humans |
| **AV Towed — All 2021–26 / Post-Jun 2025 SGO** | `37.13%` / `47.84%` | `[45.45%, 50.17%]` (post-2025) | `84.65%` of towed AVs had **zero injury** (sensor tax) |
| **VRU Crash Injury Rate vs. Non-VRU** | `40.17%` vs. `8.83%` | **4.55× RR**, $\chi^2=119.79$, $p=7.05\times 10^{-28}$ | Primary severity concentration (`14.53%` mod+ injury) |
| **Airbag Deployed Mod+ Injury Rate vs. None** | `23.26%` vs. `2.15%` | **10.81× RR**, $\chi^2=134.19$, $p=4.97\times 10^{-31}$ | Instant telematics severity trigger for rapid claims triage |
| **Monthly Count Dispersion (Jul 2025–Sep 2026)** | $\mu = 111.1$, $\sigma^2 = 893.4$ | **$\sigma^2/\mu = 8.04$** ($r_{\text{NB}} = 15.77$) | Rejects Poisson; mandates **Negative Binomial** frequency |

### 3.3 Exposure, Severity, & Climate Calibration
- **Commercial Fleet Economics (CPUC 2025–2026 Calibrated):** `350` vehicles × `42,857` paid miles/veh/yr (~18 trips/day × 6.5 mi/trip) = `15,000,000` paid miles/yr at Year 5 capacity; ramp schedule `[15%, 35%, 60%, 85%, 100%]`. Upfront CapEx = `$38.5M` (`350 × $85k` vehicle/sensor hardware + `$8.75M` depot/charging/mapping). Fare = `$3.25/mi`; base operating cost (energy, maintenance, depot, depreciation excl. crash/insurance) = `$1.75/mi`.
- **At-Fault Liability Rate (Swiss Re 25.3M-Mile Study):** Swiss Re benchmarked `9` PD and `2` BI claims across 25.3M Waymo miles vs. `78` PD and `26` BI expected human claims (**88% PD / 92% BI reduction**). Accordingly, while all-involvement SGO reporting averages `12.0` incidents/M miles in Year 1, only **`14%`** generate at-fault third-party liability, whereas **100%** of crashes expose the operator to first-party sensor/body repair (net of `45%` subrogation recovery on not-at-fault human strikes).
- **Direct Economic Claim Severities (FHWA/NHTSA 2024 Economic Costs):** `O_PDO = $18,100`, `C_Minor = $53,000`, `B_Minor_Hosp = $80,800`, `B_Moderate = $115,000`, `A_Serious = $272,700`, `K_Fatal = $2,238,500` (economic basis without QALY inflation, appropriate for commercial auto underwriting). First-party sensor tow-out repairs average `$28,500` (hardware + recalibration + 4 days downtime) vs. `$3,800` non-tow.
- **NOAA City Weather Regimes:** Severe operational-halt days/year (heavy rain, flooding, dense fog/blizzards losing `65%` of daily revenue) modeled as Negative Binomial ($k=4$) with means: **Phoenix** (`4` days), **San Francisco** (`11` days), **Austin Baseline** (`16` days), and **Chicago** (`24` days).

---

## 4. Mathematical Modeling & Validation

### 4.1 Model Architecture (Two-Layer Compound Frequency–Severity)
For each simulation path $s \in \{1,\dots,50{,}000\}$ and pilot year $t \in \{0,1,2,3,4\}$ (Years 1–5):

1. **Overdispersed Crash Frequency with Stationary Floor & Software Learning:**
   $$\lambda_t = M_t \cdot \Big[\underbrace{r_0 \cdot f_{\text{stat}} \cdot \gamma_{\text{stat}}}_{\text{Exogenous 0-mph Floor}} + \underbrace{r_0 \cdot (1 - f_{\text{stat}}) \cdot e^{-\kappa t} \cdot \gamma_{\text{act}}}_{\text{Active-Driving Software Decay}}\Big], \qquad N_t \sim \text{NegBin}(r_{\text{NB}} = 12, \mu = \lambda_t)$$
   where $M_t$ is annual mileage (millions), $f_{\text{stat}} = 0.5258$ (NHTSA empirical), $\kappa = 0.12\text{/yr}$ (Wright's Law software improvement), and $\gamma_{\text{stat}}, \gamma_{\text{act}}$ are mitigation multipliers. Using Negative Binomial ($r_{\text{NB}}=12$, closely matching the empirical NHTSA dispersion $r_{\text{MOM}} = 15.77$) explicitly captures fleet-wide latent risk correlation that Poisson understates.

2. **Layer A — First-Party Sensor Tow-Out & Physical Damage:**
   $$N_t^{\text{tow}} \sim \text{Binomial}(N_t, p_{\text{tow}}), \qquad L_t^{(1P)} = \sum_{i=1}^{N_t^{\text{tow}}} X_i^{\text{tow}} + \sum_{j=1}^{N_t - N_t^{\text{tow}}} X_j^{\text{non-tow}}$$
   with $X \sim \text{Gamma}(\alpha = 3.5, \theta)$ scaled by effective retention $[p_{\text{AF}} + (1 - p_{\text{AF}})(1 - \rho_{\text{sub}})] = 0.613$.

3. **Layer B — Third-Party At-Fault Liability + Nuclear Verdict Tail:**
   $$N_t^{\text{AF}} \sim \text{Binomial}(N_t, p_{\text{AF}}), \qquad (C_{t,1},\dots,C_{t,6}) \sim \text{Multinomial}(N_t^{\text{AF}}, \mathbf{p}_{\text{KABCO}})$$
   Each claim $Y_k$ follows a Lognormal distribution centered at FHWA 2024 economic cost $\mu_j$; moderate-to-fatal claims carry a $2.5\%$ **nuclear-verdict shock** multiplied by a capped Pareto($\alpha=2.2$) factor ($2.5\times$–$12\times$). Operator retained liability per claim is $\min(Y_k, D)$ where $D$ is the deductible or Self-Insured Retention (SIR); excess loss $\max(Y_k - D, 0)$ transfers to the commercial insurer.

4. **Layer C — Stochastic Severe Weather & Parametric Trigger:**
   $$W_t \sim \text{NegBin}(k=4, \mu_W), \qquad L_t^{\text{wx}} = \frac{\text{Rev}_t}{365} \cdot (W_t + \Delta_{\text{pause}}) \cdot 0.65 - \mathbb{I}_{\text{param}} \cdot \$95{,}000 \cdot \max(0, W_t - W_{\text{trig}})$$

5. **Layer D — Correlated Regulatory Fleet-Grounding Shock:**
   Annual grounding probability $p_{g,t} = 3.0\%$ rises to $9.0\%$ in years experiencing a Serious/Fatal (`A`/`K`) crash (modeling the Cruise Oct 2023 regulatory cascade), triggering a 45–90 day fleet suspension (`85%` revenue halt + `$2.5M` compliance remediation).

6. **Annual Net Profit, NPV, IRR, and Coherent Tail Risk Measures:**
   $$\Pi_t = \text{Rev}_t - \text{OpCost}_t - L_t^{(1P)} - L_t^{(3P,\text{ret})} - L_t^{\text{wx}} - L_t^{\text{ground}} - P_{\text{ins}} - \text{CapEx}_t$$
   We evaluate Expected Annual/5-Year Loss ($\text{EAL}$), **95% and 99% Value-at-Risk ($\text{VaR}_\alpha$)**, **Tail Value-at-Risk ($\text{TVaR}_{99\%} = \mathbb{E}[L \mid L \ge \text{VaR}_{99\%}]$)**, **5-Year IRR** ($\sum_{t=0}^4 \Pi_t / (1+\text{IRR})^t = 0$), and **$P(\text{IRR} \ge 8.0\%)$**.

---

## 5. Risk Characterization & Mitigation Comparison (50,000 Monte Carlo Paths)

### 5.1 Baseline Vulnerability & Comparative APG Portfolio Evaluation (Austin Metro)

![Monte Carlo Loss Tail and Stochastic IRR Distribution](figures/fig2_loss_distribution_tail_risk.png)
*Figure 2: 50,000-path stochastic comparison of Status Quo (S0) vs. Optimal Layered APG Triad Portfolio (S5) in Austin. Panel A shows 5-year retained risk loss compression (VaR99 falling from $22.0M to $16.3M). Panel B shows the entire 5-year IRR distribution shifting right of the 8.0% hurdle (pass probability climbing from 80.9% to 94.2%).*

| Strategy (APG Pillar) | Exp. 5-Yr IRR | $P(\text{IRR} \ge 8\%)$ | 5-Yr NPV (8%) | 5-Yr EAL (Risk Loss) | VaR(99%) | TVaR(99%) | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| **S0: Baseline** *(Traditional $25k Ded.)* | `8.95%` | `80.9%` | `+$0.95M` | `$10.12M` | `$21.97M` | `$24.92M` | Fragile Tail |
| **S1: Weather ODD Pause** *(Behavior Change)* | `8.19%` | `71.4%` | `+$0.19M` | `$10.66M` | `$22.17M` | `$24.50M` | **REJECTED** |
| **S2: City-Wide V2X** *(Behavior Change)* | `5.76%` | `2.2%` | `-$2.45M` | `$7.97M` | `$19.06M` | `$21.23M` | **REJECTED** |
| **S3: Modular Pods + VRU Caps** *(Modifying Outcomes)* | `8.98%` | `84.5%` | `+$1.00M` | `$7.84M` | `$18.44M` | `$20.49M` | Strong Core |
| **S4: $150k SIR + Parametric** *(Insurance)* | `11.28%` | `87.6%` | `+$3.24M` | `$9.18M` | `$20.85M` | `$23.93M` | High IRR / Raw Tail |
| **S5: Optimal Layered Triad** *(All 3 APG Pillars)* | **`11.58%`** | **`94.2%`** | **`+$3.70M`** | **`$6.09M`** | **`$16.33M`** | **`$18.17M`** | **RECOMMENDED** |

![Actuarial Risk-Return Frontier Across APG Strategies](figures/fig3_strategy_comparison_frontier.png)
*Figure 3: Risk-return efficiency frontier plotting Expected 5-Year IRR against 99th-percentile Tail Value-at-Risk (x-axis inverted so rightward = safer). S5 strictly Pareto-dominates all five single-pillar alternatives.*

#### Why S1 and S2 Are Explicitly Rejected
- **Why S1 (Blanket Weather ODD Pausing) Fails:** Adding `3.5` proactive weather-pause days/year reduces active crashes by only `14.4` incidents over 5 years (`-$150k` crash savings) while sacrificing `$896k` in guaranteed daily passenger revenue—net destroying `$759k` in NPV and dropping hurdle compliance to `71.4%`.
- **Why S2 (Full City-Wide V2X) Fails Over a 5-Year Horizon:** Although V2X achieves the largest standalone frequency reduction (`462 → 296` 5-year crashes, cutting EAL by `$2.15M`), absorbing `$4.5M` of upfront municipal infrastructure capex in Year 1 destroys time-value-of-money returns (`5.76%` IRR, `2.2%` hurdle pass rate, `-$2.45M` NPV). City-wide V2X is only investable under a **7–10 year horizon or heavy municipal cost-sharing**, whereas targeted V2X at the top-10 crash intersections + vehicle rear-alert strobes (`$800k`) captures most of the safety benefit inside `S5`.

### 5.2 Multi-City Climate Regime Stress Test & Sensitivity Analysis

![4-City Climate Regime Stress Test](figures/fig4_city_regime_stress_test.png)
*Figure 4: Cross-city stress test (25,000 paths/city) comparing S0 Baseline vs. S5 Optimal Layered across Phoenix, San Francisco, Austin, and Chicago.*

| U.S. Expansion Regime (NOAA Severe Wx Days) | S0 Baseline IRR | S5 Optimal IRR | IRR Lift | S0 $P(\ge 8\%)$ → S5 | S0 TVaR(99%) → S5 | Tail Risk Saved |
|---|---:|---:|---:|---:|---:|---:|
| **Phoenix** *(Sunbelt, 4 wx days)* | `11.87%` | **`13.27%`** | `+140 bps` | `89.0%` → **`96.1%`** | `$20.75M` → `$15.68M` | **`-$5.07M`** |
| **San Francisco** *(Dense VRU/Fog, 11 wx days)* | `9.35%` | **`11.78%`** | `+243 bps` | `83.5%` → **`94.1%`** | `$24.59M` → `$17.47M` | **`-$7.12M`** |
| **Austin** *(Convective Baseline, 16 wx days)* | `9.00%` | **`11.57%`** | `+257 bps` | `81.2%` → **`94.4%`** | `$24.87M` → `$17.83M` | **`-$7.04M`** |
| **Chicago** *(Severe Weather, 24 wx days)* | **`6.24%` (FAIL)** | **`10.01%` (PASS)** | **`+377 bps`** | `28.6%` → **`92.7%`** | `$28.63M` → `$20.25M` | **`-$8.38M`** |

![Tornado Sensitivity Analysis on S5 Optimal Layered](figures/fig5_tornado_sensitivity.png)
*Figure 5: ±20% single-factor Tornado sensitivity sweep on S5 Optimal Layered IRR (±50% on regulatory grounding probability). Unit economics (fare/mile, opex/mile, CapEx) drive the largest IRR swings, while S5 remains robustly above 11.1% across ±20% shocks to every hazard parameter.*

---

## 6. Actionable Recommendations for Stakeholders

We recommend that both the **L4 Robotaxi Operator CRO** and the **Commercial Auto Specialty Insurer CUO** adopt the **S5 Optimal Layered APG Triad Architecture** immediately for all metropolitan expansions—and make it a **mandatory underwriting condition** for severe-weather expansion cities like Chicago:

1. **Deploy Modular Breakaway Sensor Pods & VRU Speed-Cap Protocols (Modifying Outcomes — `$1.12M` Y1 CapEx):** Replace rigid integrated bumper/corner sensor housings with quick-swap modular pods to neutralize the NHTSA-proven `47.8%` tow-out tax (cutting repair/downtime cost by 38%), and enforce 20 mph geofenced speed ceilings + instant teleop override in high-VRU corridors to suppress the `4.55×` VRU injury cliff and cut regulatory grounding exposure in half.
2. **Restructure Fleet Insurance into a `$150k` SIR + `$25M` Excess Catastrophe + Parametric Weather Tower (Insurance — `$760k` + `$180k`/yr):** Stop overpaying traditional low-deductible commercial premiums priced on human-driver frequency. Because L4 vehicles exhibit `88%–92%` fewer at-fault liability claims (Swiss Re), retaining the first `$150k` per at-fault claim via SIR unlocks `$690k/yr` in premium savings while transferring catastrophic nuclear verdicts (`$25M` excess) and severe-weather revenue tail risk (parametric `$95k/day` payout above city weather threshold) to reinsurers.
3. **Target Behavior-Change Capital Strictly to High-Frequency Stationary/Intersection Hotspots (`$800k` Y1 CapEx):** Reject `$4.5M` city-wide V2X co-investment over 5-year capital cycles (`5.76%` IRR); instead, deploy low-cost rear-approach visual alert strobes (directly targeting the `52.58%` stopped/parked human-strike floor) plus V2X hardware strictly at the top 10 historical crash intersections.
4. **Gate Geographic Expansion by Climate-Adjusted Hurdle Compliance:** Sequence expansion from Sunbelt/Coastal metros (Phoenix `13.27%`, SF `11.78%`) into Severe-Weather Northern metros (Chicago `10.01%`) **only** once parametric weather cover and modular sensor pods are contractually live—converting a negative-NPV (`-$1.73M`) market into a `+$2.05M` NPV profitable franchise.

---

## 7. Limitations & Future Research

1. **Mileage Denominator Granularity:** NHTSA SGO reports federal incident numerators without vehicle-miles-traveled (VMT) denominators; exposure rates rely on Waymo/Swiss Re and CPUC disclosures, which disproportionately represent Waymo (`77.4%` of SGO incidents) and may understate crash rates for smaller emerging operators.
2. **Third Amended SGO Censoring:** The June 2025 NHTSA reporting change elevated towed-incident share (`24.7% → 47.8%`) by filtering minor non-tow PDOs; longitudinal crash-rate calibration must separate pre- and post-June 2025 regimes.
3. **Correlated Macro & Litigation Shifts:** Our Tornado analysis demonstrates that fare pricing (`-13.1%` to `+31.6%` IRR under `±20%` shifts) and upfront CapEx (`4.6%` to `21.0%`) dominate overall returns; future work should couple a game-theoretic rideshare pricing model with stochastic inflation and multi-city correlated regulatory groundings.

---

## 8. References & Reproducible Code Appendix

1. National Highway Traffic Safety Administration (NHTSA), *Standing General Order 2021-01 Incident Report Data — Automated Driving Systems (Archive 2021–2025 & Current 2025–2026)*, `static.nhtsa.gov/odi/ffdd/sgo-2021-01/` (accessed Dec 2026).
2. Federal Highway Administration (FHWA) / NHTSA, *Crash Costs for Highway Safety Analysis — 2024 KABCO Economic & Comprehensive Unit Costs*, U.S. Department of Transportation.
3. Waymo LLC & Swiss Re, *Comparative Auto Liability Claims Study (25.3 Million Rider-Only Miles)* & *Waymo Safety Impact Hub (271M+ Rider-Only Miles)*, 2024–2026.
4. California Public Utilities Commission (CPUC), *Autonomous Vehicle Passenger Service Quarterly Reporting Data (2025–2026)*.
5. National Oceanic and Atmospheric Administration (NOAA) / National Weather Service (NWS), *U.S. Climatological Normals & Severe Weather Event Summaries*.
6. **Reproducible Python Engine:** Full harmonization, bootstrap CI, $\chi^2$ hypothesis testing, 50,000-path Monte Carlo simulation, and figure generation code is provided in `av_actuarial_model.py`, with exact outputs archived in `results/model_summary.json`.
