# MTFC 2026–27 Playbook: AV Pilot Scenario Quest & Winning Strategy

## 1. Exactly What MTFC Wants From You Right Now (Phase 1)

**Deadline:** **Monday, December 7, 2026 at Noon Pacific** *(mid-day cutoff — do not wait until evening).*

To qualify as **Semi-Finalists** and unlock **Phase 2 (Project Phase + Actuary Mentor + $60k scholarship pool)**, you must submit **three items** on the ICS Dashboard:

| # | Submission Item | Scope | Topic | Scoring / Gate |
|---|---|---|---|---|
| 1 | **Scenario Quest Response** *(this PDF)* | 1 compiled file for the team (`#1`–`#30` in order) | **AV Pilot** (NovaGo / NovaGoxi in Aetropolis) | **60 pts total** (30 prompts × 2 pts each, graded on thorough completeness against a qualifying pass threshold) |
| 2 | **Project Proposal** | 1 proposal for the team (~1 page via ICS Dashboard template) | **Team Choice** *(does NOT have to be AVs; living document you can refine in Phase 2)* | Completeness & mentor matching (Problem/Risks/Stakeholders, Data Sources, Math Model plan) |
| 3 | **Participation Waiver** | 1 per **every** team member **and** coach | Admin | Mandatory gate — missing one waiver blocks qualification |

### What You Still Need to Grab From the ICS Dashboard
1. **The Scenario Quest Excel Dataset (`.xlsx`)** — Page 7 confirms all numerical inputs live in a 3-tab spreadsheet on your ICS Dashboard:
   - **Tab 1:** `Baseline NovaGoxi Pilot` (Startup CapEx, ramp-up %, revenue/mile, operating cost/mile, baseline accident rate/1M miles, avg claim severity, annual insurance premium, deductible/accident, severe weather disruption days, % revenue / days lost per weather day).
   - **Tab 2:** `Nomesis Integration CAC` (Nomesis L2/L2+/L3 Consumer Market Penetration % vs. NovaGoxi Rider CAC in USD).
   - **Tab 3:** `Example Computation of IRR` (formula/convention reference for `=IRR(...)`).
2. **Optional Submission Template** (Word/Google Doc on ICS Dashboard) — not mandatory, just a formatting helper.
3. **Project Proposal Template + Participation Waivers** on the ICS Dashboard.

---

## 2. Scenario Quest Breakdown & Hidden Traps (`#1`–`#30`, 60 Points)

| Part | Actuarial Process Step | Prompts | Points | Key Deliverables |
|---|---|---|---|---|
| 1 | Project Definition | `#1`–`#3` | 6 | Company risks + quantifiable metrics, multi-level stakeholders (local/state/national/intl), 3 APG mitigation categories + feasibility |
| 2 | Data ID & Assessment | `#4`–`#10` | 14 | Categorize Tab 1/2 metrics into APG Data Categories #1–#3 + limitations; Y1–Y5 tables for mileage, revenue, operating costs, weather losses, accident deductibles; historical accident rate critique |
| 3 | Math Modeling | `#11`–`#19` | 18 | Y1–Y5 baseline profit, Baseline IRR (`0.01%`) vs. 8% benchmark, ≥2-variable visualization (`#14`), Tab 2 linear regression plot + equation + $r$ (`#15`), regression critique, assumption evaluation/development, fixed-value critique |
| 4 | Risk Analysis | `#20`–`#27` | 16 | Parametric insurance EV payout (`#20`), parametric Y1–Y5 profit & IRR (`#21`–`#22`), critique; V2X EV deductible payouts (`#24`), V2X Y1–Y5 profit & IRR (`#25`–`#26`), critique |
| 5 | Recommendations | `#28`–`#30` | 6 | Executive pitch under constraints (≥8% IRR, at most 1 mitigation), tie-back to `#1`/`#2` residual risks, unconstrained enhanced recommendation |

### Critical Traps to Avoid (Where Teams Lose Easy Points)
1. **Trap #1 — Prompt `#24` (Reductions vs. Payouts):** The Page 17 table lists **Deductible Payout Reductions** (25%, 35%, 50% savings with 20%/60%/20% probabilities → 36% expected reduction). Prompt `#24` asks for **Expected Value of Deductible Payout with V2X Investment** (which plugs into `#25` profit!). That is `Baseline Deductible (#9) − EV(Reduction)` = **64% of baseline** (`$77,760; $181,440; $311,040; $440,640; $518,400`), **NOT** the reduction itself (`$43,740 ... $291,600`)! Always show both lines explicitly.
2. **Trap #2 — Prompt `#20` vs. `#21` (Gross Payout vs. Net Cash Flow):** `#20` asks specifically for the EV of the **payout** (`0.15 × $600,000 = $90,000/yr`). Then `#21` accounts for **both** the `$35,000/yr` premium AND the `$90,000/yr` EV payout (net `+$55,000/yr` vs. baseline).
3. **Trap #3 — Prompt `#25` (Isolation Rule):** Do **NOT** mix parametric insurance into V2X profit (`#25`). They are evaluated separately under the "at most one mitigation strategy" constraint (combining both belongs in `#30`!).
4. **Trap #4 — Strict Sentence Limits & Exact Formatting:** Almost every qualitative prompt specifies `1–2`, `2–3`, or `3–5` sentences, and IRR prompts require rounding to the **hundredth's place in percentage** (e.g., `8.42%`). Stick tightly to sentence bounds, show formulas + units (`$`, `miles`, `%`), and label every chart title/axis/legend.
5. **Trap #5 — Built-in Math Check Already Found in the PDF:** From Page 17's table (`$30,375 / 0.25 = $121,500`, etc.), baseline deductible payouts (`#9`) MUST be `Y1=$121,500, Y2=$283,500, Y3=$486,000, Y4=$688,500, Y5=$810,000`, implying adoption ramp-up percentages of **15%, 35%, 60%, 85%, 100%** (`675k, 1.575M, 2.7M, 3.825M, 4.5M` miles). Verify this matches Tab 1 verbatim when you load the `.xlsx`.

---

## 3. How Past Winners Actually Won MTFC

### Phase 1 (Scenario Quest): Pass the Bar Cleanly, Don't Overcomplicate
- Phase 1 is **criterion-referenced, not head-to-head**: every team above the qualifying rubric cutoff advances to Semi-Finalists.
- Scoring is **2 points per prompt for thorough completeness**: show exact formulas, intermediate steps, units, labeled plots, and answer *every* sub-question in multi-part prompts (e.g., `#3` has 4 parts: 3 strategies + feasibility; `#19` has 3 parts: why useful + value added + realism lost).
- Keep the Scenario Quest self-contained (use provided data only; only `#1` invites dreaming up outside metrics).

### Phase 2 (Project Phase → National Finalist & $25k First Place): What Separates Champions
Look at the **3-peat national champions** (Adlai E. Stevenson High School, IL — 1st place in 2023–24, 2024–25, and 2025–26):
- **2025–26 (#1):** *Back on Track: Modeling the Recovery of Chicago's Underfunded Pension System* — municipal pension solvency + stochastic funding paths + policy lever cost-benefit.
- **2024–25 (#1):** *An Overdose of Overdoses* — county-level ARIMA time-series + Monte Carlo simulation of opioid mortality + quantified ROI of Take-Home Naloxone programs.
- **2023–24 (#1):** *Fighting Diabetes* — dynamic Markov chain + Monte Carlo simulation projecting U.S. diabetes economic/health burden through 2050 + targeted interventions.

**The 6 Patterns Every Winning MTFC Paper Shares (Judged by Professional Actuaries):**
1. **Risk Distribution & Tail Risk > Point Forecasts:** Winners never stop at a single average prediction. They fit real probability distributions (e.g., Poisson/Negative Binomial for frequency, Gamma/Lognormal for severity), propagate uncertainty via **Monte Carlo simulation ($N \ge 10{,}000$)** or **Markov chains**, and report confidence intervals, VaR/TVaR (95th/99th percentile worst-case losses), and sensitivity analyses ($\pm 10\%$ stress tests).
2. **Transparent Actuarial Math Beats Black-Box ML:** Actuary judges punish opaque neural nets you can't explain and reward clean, defensible statistical/stochastic models (GLMs, ARIMA, Markov chains, compound frequency-severity distributions, Monte Carlo) where every parameter and assumption is justified.
3. **Hyper-Specific Real Decision-Maker:** Never write "the government should do X." Address a named stakeholder (e.g., *a Tier-1 commercial auto insurer underwriting L4 robotaxi fleets*, *a city DOT*, or *a municipal pension board*) with concrete implementation levers, dollar costs, and dollar savings (NPV / IRR / loss-ratio delta).
4. **Evaluate Multiple Mitigations — Including Ones You Reject:** Explicitly model the "business as usual" baseline AND compare ≥2–3 candidate mitigation strategies across the APG triad (*Behavior Change*, *Modifying Outcomes*, *Insurance*), showing quantitatively why you rejected weaker ones.
5. **Relentlessly Use Your Actuary Mentor:** Once you advance to Phase 2, MTFC assigns a real actuary mentor. Past winners cite mentor feedback on distribution fitting, assumption sanity checks, and executive framing as their biggest edge.
6. **Executive Summary & Visual Polish:** Judges read the Executive Summary first — write it last as a crisp 1-page standalone brief with headline numbers. Every chart must carry a clear takeaway title, labeled axes with units, uncertainty bands, and an explanatory caption.

---

## 4. End-to-End Execution Plan

### Immediate (Before Dec 7 Noon PT — Phase 1)
1. **Download the Excel file** from the ICS Dashboard and drop it into the repository root folder (or `data/`).
2. **Run `solve_scenario_quest.py`** → auto-computes `#5`–`#9`, `#11`–`#12`, `#15` regression, `#20`–`#22`, `#24`–`#26`, generates high-DPI charts for `#14` and `#15`, and cross-checks `#9` against Page 17.
3. **Finalize `#1`–`#30`** in `scenario_quest_final.md` (filling exact numbers into `#13`, `#22`–`#23`, `#26`–`#30`), export to a clean PDF/DOCX, and verify every prompt against the 2-pt completeness checklist.
4. **Draft the 1-page Project Proposal** (either AV-focused — e.g., *Frequency-Severity & Weather Tail-Risk Pricing for L4 Robotaxi Fleets using NHTSA SGO ADS Crash Data + NOAA Weather* — or another high-data-quality actuarial topic with clean public datasets).
5. **Submit all 3 items** (Scenario Quest PDF + Project Proposal + all student & coach Participation Waivers) at least 24 hours before **Monday, Dec 7, 2026 at 12:00 PM PT**.

### Phase 2 (If You Choose Autonomous Vehicles as Your Open Research Project)
- **Data stack:** NHTSA Standing General Order (SGO) ADS/ADAS crash dataset (public CSVs), California DMV AV Disengagement & Collision Reports (multi-year mileage + crash rates), NOAA Storm Events / NCEI precipitation & visibility data, III / NHTSA crash severity & economic cost benchmarks.
- **Model stack:** Compound frequency–severity model (Poisson/NB crash frequency by weather/road regime × Lognormal/Gamma severity) + multi-year fleet adoption/learning curve + 10,000-run Monte Carlo cash-flow & ruin/VaR99 simulation.
- **Mitigations to compare:** (1) Weather-triggered ODD geofence pausing (*Behavior Change*), (2) V2X / teleoperation speed-cap protocols (*Modifying Outcomes*), (3) Hybrid traditional deductible + parametric severe-weather cover (*Insurance*).
