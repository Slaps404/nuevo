# MTFC 2026–27 Phase 1 Project Proposal (Submission-Ready)

**Proposed Project Title:** *Beyond the Driverless Discount: Compound Frequency–Severity Modeling, Sensor-Tow Tail Risk, and Layered Risk-Transfer Architecture for Commercial L4 Robotaxi Fleets*

---

## Part 1: Project Definition & Problem Statement *(142 words)*

Commercial Level-4 (L4) autonomous robotaxi fleets are rapidly scaling across major U.S. metropolitan areas, yet commercial auto insurers and fleet operators lack actuarial pricing frameworks calibrated to autonomous loss dynamics. While early industry studies highlight large reductions in at-fault bodily injury liability, our preliminary analysis of 3,253 federal NHTSA Standing General Order (SGO) ADS incidents (2021–2026) reveals three overlooked structural risks: (1) an exogenous stationary-target floor (52.6% of crashes occur at 0 mph when struck by human drivers), (2) a high-frequency sensor-recalibration tow-out tax (47.8% of 2025–2026 incidents required towing the AV, 84.7% without injury), and (3) severe tail exposure from vulnerable road user (VRU) collisions, weather disruptions, and regulatory fleet groundings. Directing our analysis to commercial fleet underwriters and L4 operators, we will evaluate Behavior Change, Modifying Outcomes, and Insurance strategies to achieve sustainable risk-adjusted returns across diverse U.S. climate regimes.

---

## Part 2: Data Sources *(188 words)*

Our model integrates four verifiable, quantitative public datasets covering frequency, severity, exposure, and climate hazards:

1. **NHTSA Standing General Order (SGO 2021-01) ADS Incident Microdata (June 2021 – October 2026):** Combines both the 2021–2025 Archive and 2025–2026 Third Amended Order CSVs (4,087 raw reports deduplicated to 3,253 unique incidents). Supplies empirical injury severity distributions (KABCO-aligned), pre-crash speed/movement, VRU involvement, airbag deployment, vehicle tow-out rates, roadway types, and weather flags.
2. **Waymo Safety Impact Hub & Swiss Re Reinsurance Claims Benchmarks (25.3M–271M+ Rider-Only Miles) + CPUC Quarterly AV Reports:** Calibrates L4 crash rates per million miles, at-fault property-damage (–88%) and bodily-injury (–92%) liability adjustments relative to human drivers, and commercial vehicle utilization (~18 trips/day).
3. **FHWA / NHTSA 2024 KABCO Direct Economic Crash Unit Costs:** Quantifies financial claim severity across PDO ($18.1k), Minor ($53.0k–$80.8k), Serious ($272.7k), and Fatal ($2.24M) outcomes, supplemented by AV sensor-pod repair and downtime costs.
4. **NOAA / NWS Climatological Normals (Phoenix, San Francisco, Austin, Chicago):** Provides annual heavy-rain, dense-fog, and convective storm distributions to stress-test severe-weather operational halts and price parametric weather triggers.

---

## Part 3: Mathematical Modeling Approach *(176 words)*

We will construct a transparent, two-layer **stochastic compound frequency–severity model** evaluated via **50,000-path Monte Carlo simulation** over a 5-year commercial fleet ramp-up (350 vehicles scaling from 15% to 100% of 15M annual passenger miles):

- **Frequency:** Negative Binomial crash counts (empirically justified by NHTSA monthly overdispersion, $\sigma^2/\mu = 8.04$), partitioned into a constant exogenous stationary-target floor ($52.6\%$) plus an active-driving component governed by an exponential software learning curve ($e^{-\kappa t}$).
- **Severity & Tail Risk:** Multinomial KABCO injury draws paired with Lognormal claim severities, a Pareto nuclear-verdict tail multiplier on moderate-to-fatal at-fault liability claims, a Gamma-distributed first-party sensor tow-out layer, Negative Binomial weather-disruption losses, and a correlated Poisson regulatory-grounding jump process.
- **Mitigation Evaluation:** We will quantify Expected Annual Loss (EAL), VaR(95%/99%), TVaR(99%), 5-year IRR distributions, and $P(\text{IRR} \ge 8\%)$ across six candidate portfolios spanning Behavior Change (ODD weather pausing, city-wide V2X), Modifying Outcomes (modular breakaway sensors + VRU speed/teleop caps), and Insurance ($150k SIR + excess catastrophe + parametric weather cover), validated via 4-city stress tests and $\pm 20\%$ sensitivity analysis.
