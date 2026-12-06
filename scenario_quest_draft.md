# MTFC 2026–27 Scenario Quest Draft Responses (AV Pilot: NovaGo / NovaGoxi in Aetropolis)

> **Status:** All qualitative prompts (`#1`–`#4`, `#10`, `#16`–`#19`), exact PDF-given math (`#20`, `#24`), and Page-17-deduced checks (`#5`, `#9`) are drafted to 2/2 rubric standards. Drop the ICS Dashboard `.xlsx` file into this folder and run `python3 solve_scenario_quest.py <file.xlsx>` to auto-populate every `[XLSX]` value, generate `#14` & `#15` charts, and finalize `#13`, `#22`–`#23`, and `#26`–`#30`.

---

## PART 1: PROJECT DEFINITION

### #1: DEFINING THE RISKS *(3–5 sentences)*
Launching the NovaGoxi robotaxi pilot in Aetropolis exposes NovaGo to heavy upfront capital risk (fleet procurement, charging and maintenance depots, and complex geofence mapping), operational and safety liability from collisions and sensor degradation in severe weather, regulatory uncertainty across local/state agencies, and commercial adoption risk given that over 60% of U.S. drivers still express fear of self-driving vehicles. To characterize these risks quantitatively, NovaGo should track financial metrics such as Internal Rate of Return (IRR), upfront capital expenditure, net annual cash flows, revenue and operating cost per passenger mile, and Customer Acquisition Cost (CAC). On the operational and hazard side, key numerical metrics include accident frequency per million miles, average claim severity and tail-loss percentiles, deductible payouts, severe weather disruption days, and percentage of daily revenue lost during halts. Beyond the provided dataset, additional high-value quantitative metrics would include miles per safety disengagement, sensor failure rates by precipitation/visibility level, vehicle utilization (paid passenger miles vs. unpaid deadhead miles), customer repeat-ride retention rate, and regulatory permit delay duration in months.

### #2: WHO IS AT RISK? *(3–5 sentences; 2–3 groups across different levels)*
Beyond NovaGo's direct financial exposure, multiple external groups across local, state, and national levels face potential losses from the Aetropolis robotaxi rollout. At the **local level**, Aetropolis passengers, pedestrians, cyclists, and other motorists face physical injury, property damage, and traffic-disruption risks if AV sensors fail in dense streets or adverse weather, while local human rideshare and taxi drivers risk job displacement and income loss. At the **state level**, commercial insurers underwriting the fleet face severe financial exposure on claims exceeding NovaGo's per-accident deductible, and state transportation regulators face public-safety and infrastructure-strain liabilities if complex highways require costly oversight or upgrades. At the **national level**, competing U.S. autonomous vehicle manufacturers, suppliers, and investors face systemic reputational and regulatory backlash—a high-profile crash in Aetropolis could trigger tighter federal restrictions and erode nationwide consumer trust across the entire AV industry.

### #3: IDENTIFY RISK MITIGATION STRATEGIES *(3–5 sentences; 3 APG categories + feasibility)*
Under **Behavior Change** (reducing event frequency), NovaGo can invest in V2X infrastructure communication and enforce automated weather-based operational pauses or conservative geofence routing to lower collision rates. Under **Modifying Outcomes** (reducing loss severity), NovaGo can equip NovaGoxis with redundant fail-safe braking, lower speed caps in dense corridors, and real-time remote teleoperation oversight to minimize physical damage and injury when an incident occurs. Under **Insurance** (reducing financial uncertainty), NovaGo can pair its traditional commercial fleet liability policy with a parametric severe-weather insurance policy that delivers fast, objective payouts when extreme rainfall halts operations. Among these categories, **Insurance** and internal software-driven **Modifying Outcomes** are the most immediately feasible because NovaGo can contract policies or deploy vehicle safety protocols unilaterally, whereas city-wide **Behavior Change** strategies like V2X infrastructure are less feasible in the short run due to high upfront capital costs and reliance on Aetropolis municipal approvals and cooperation.

---

## PART 2: DATA IDENTIFICATION & ASSESSMENT

### #4: IDENTIFYING THE TYPE OF DATA *(2–3 sentences per category; specific Tab 1 & Tab 2 metrics + insights + limitations)*
- **Data Category #1 (Characterize/refine categories of potential outcomes):** Relevant metrics include Tab 1's *Operational Miles and adoption rate ramp-up (% of full capacity)*, *Startup Capital Expenditure*, *Base revenue per passenger mile*, and *Base vehicle operating costs per mile*, alongside Tab 2's *Nomesis L2/L2+/L3 Consumer Market Penetration (%)* and *NovaGoxi Rider Customer Acquisition Cost (CAC in USD)*. Together, these metrics frame the pilot's baseline unit economics, scaling trajectory over Years 1–5, and the historical cross-city relationship between consumer vehicle familiarity and robotaxi marketing efficiency. However, they are limited because aggregate averages do not segment outcomes by vehicle model (Buglette, sedan, SUV), neighborhood, or time of day, and historical Tab 2 pilot cities may not mirror Aetropolis's sprawl and infrastructure complexity.
- **Data Category #2 (Define severity or range of loss of potential outcomes):** Relevant metrics from Tab 1 include *Average Severity (Cost per Accident Claim)*, *Deductible per Accident*, *Annual Premium Cost*, and *Estimated losses (% of annual revenue / days lost per weather disruption day)*. These values quantify NovaGo's direct per-incident financial exposure, fixed risk-transfer cost, and expected revenue loss from weather halts, enabling multi-year cash-flow modeling. Their primary limitation is that single fixed averages conceal the full loss distribution—missing extreme right-tail events (multi-vehicle crashes, catastrophic injury lawsuits, fleet-wide regulatory groundings, or brand damage) and ignoring variation in severity across storm intensities.
- **Data Category #3 (Define frequency or likelihood of potential outcomes):** Relevant metrics from Tab 1 include *Historical Baseline Accident Rate per Million Miles* and *Annual Severe Weather Disruption Days*. These inputs allow NovaGo to project expected annual collision counts as fleet mileage scales and estimate recurring weather-related service interruptions over the 5-year horizon. A key limitation is that both are reported as single static point rates rather than multi-year or seasonal time series, so they cannot capture inter-annual weather volatility, climate trends, or how robotaxi crash frequency may differ from Aetropolis's historical human-driver baseline as AV software matures.

### #5: OPERATIONAL ANNUAL MILEAGE
*Formula:* $\text{Operational Miles}_t = 4{,}500{,}000 \times (\text{Adoption Rate \%}_t)$

| Year | Adoption % (Tab 1) | Operational Miles |
|---|---|---|
| Y1 | `[XLSX: ~15%]` | `[XLSX: ~675,000]` |
| Y2 | `[XLSX: ~35%]` | `[XLSX: ~1,575,000]` |
| Y3 | `[XLSX: ~60%]` | `[XLSX: ~2,700,000]` |
| Y4 | `[XLSX: ~85%]` | `[XLSX: ~3,825,000]` |
| Y5 | `[XLSX: ~100%]` | `[XLSX: ~4,500,000]` |

### #6: REVENUE BASED ON ANNUAL MILEAGE
*Formula:* $\text{Annual Revenue}_t = \text{Operational Miles}_t \times (\text{Base Revenue per Passenger Mile})$

| Year | Anticipated Yearly Revenue |
|---|---|
| Y1 | `[XLSX]` |
| Y2 | `[XLSX]` |
| Y3 | `[XLSX]` |
| Y4 | `[XLSX]` |
| Y5 | `[XLSX]` |

### #7: OPERATING COSTS BASED ON ANNUAL MILEAGE
*Formula:* $\text{Base Operating Costs}_t = \text{Operational Miles}_t \times (\text{Base Vehicle Operating Costs per Mile})$

| Year | Yearly Base Vehicle Operating Costs |
|---|---|
| Y1 | `[XLSX]` |
| Y2 | `[XLSX]` |
| Y3 | `[XLSX]` |
| Y4 | `[XLSX]` |
| Y5 | `[XLSX]` |

### #8: ANTICIPATED LOSS DUE TO WEATHER DISRUPTION
*Note: 365 days/year.* *Formula:* `[XLSX — verify exact Tab 1 loss-rate unit: Daily Revenue = Annual Revenue / 365]`

| Year | Losses Due to Weather Disruption |
|---|---|
| Y1 | `[XLSX]` |
| Y2 | `[XLSX]` |
| Y3 | `[XLSX]` |
| Y4 | `[XLSX]` |
| Y5 | `[XLSX]` |

### #9: ACCIDENT DEDUCTIBLE PAYOUTS
*Formula:* $\text{Deductible Payout}_t = \frac{\text{Operational Miles}_t}{1{,}000{,}000} \times (\text{Accidents per Million Miles}) \times (\text{Deductible per Accident})$
*(Cross-checked from PDF Page 17 V2X reduction table — will confirm inputs from Tab 1)*

| Year | Anticipated Accident Deductible Payouts |
|---|---|
| Y1 | `$121,500` *(verify vs. XLSX)* |
| Y2 | `$283,500` *(verify vs. XLSX)* |
| Y3 | `$486,000` *(verify vs. XLSX)* |
| Y4 | `$688,500` *(verify vs. XLSX)* |
| Y5 | `$810,000` *(verify vs. XLSX)* |

### #10: CRITICAL THINKING *(1–2 sentences, no computations)*
Using Aetropolis's historical city-wide accident rate assumes that L4 NovaGoxi robotaxis will crash at the exact same constant frequency per million miles as historical human drivers across all five years and operating conditions. In reality, a robotaxi pilot could diverge substantially—experiencing fewer human-error crashes (such as drunk or distracted driving) within its carefully mapped geofence, or experiencing higher early-stage incidents from edge-case urban interactions, human drivers rear-ending cautious AVs, or sensor limitations before software updates improve performance.

---

## PART 3: MATHEMATICAL MODELING

### #11: BASELINE NET ANTICIPATED ANNUAL PROFIT
*Formula:* $\text{Profit}_t = \text{Revenue}_t - \text{Operating Costs}_t - \text{Weather Losses}_t - \text{Deductible Payouts}_t - \text{Annual Premium} - (\text{Startup CapEx if } t = \text{Y1})$

| Year | Profit (Net Income) |
|---|---|
| Y1 | `[XLSX]` |
| Y2 | `[XLSX]` |
| Y3 | `[XLSX]` |
| Y4 | `[XLSX]` |
| Y5 | `[XLSX]` |

### #12: IRR FOR THE BASELINE CASE
*Formula:* `=IRR(Y1:Y5)` = **`[XLSX: X.XX%]`** *(rounded to hundredth's place)*

### #13: IRR CRITICAL THINKING *(1–2 sentences)*
`[XLSX — auto-fill once Baseline IRR is computed: compare Baseline IRR vs. 8.00% benchmark and state clearly whether NovaGo should pursue the baseline pilot without additional mitigation.]`

### #14: DATA VISUALIZATION *(Chart + 2–3 sentences)*
`[AUTO-GENERATED BY solve_scenario_quest.py: chart_14_baseline_financials.png — multi-variable chart of Annual Revenue, Total Operating/Risk Costs, and Net Profit across Y1–Y5]`
`[2–3 sentence explanation of trends shown in the visual and why the chart type communicates the investment ramp-up clearly to executives.]`

### #15: REGRESSION ANALYSIS *(Tab 2: Plot + Regression Equation + Correlation Coefficient $r$)*
`[AUTO-GENERATED BY solve_scenario_quest.py: chart_15_cac_regression.png]`
- **Regression Equation:** $\widehat{\text{CAC}} = [m]\cdot(\text{Market Penetration \%}) + [b]$
- **Correlation Coefficient ($r$):** `[XLSX]` ($R^2 = [XLSX]$)

### #16: REGRESSION CRITICAL THINKING *(2–3 sentences)*
A linear model assumes that every additional percentage point of Nomesis consumer market penetration reduces NovaGoxi's CAC by a fixed dollar amount indefinitely, regardless of current adoption level. In reality, marketing efficiency exhibits diminishing returns and market oversaturation—once early adopters and brand-aware riders are converted, acquiring skeptical remaining consumers becomes harder and CAC hits a positive floor driven by baseline onboarding, promotional, and operational costs (whereas a linear line extrapolated far enough would eventually predict an impossible zero or negative CAC). Additionally, the regression does not prove causation and omits city-specific confounders such as transit density, competitor discounts, and local regulatory perception.

### #17: ASSUMPTION EVALUATION *(1–2 sentences)*
*Assumption: "Ridership will reach 100% of NovaGo's full fleet capacity of 4,500,000 miles per year in Year 5 of the pilot."*
Setting a Year 5 full-capacity target is useful for anchoring a simple, deterministic revenue ramp-up schedule, yet assuming a full **100%** utilization goes beyond what is realistically achievable in a new market. Real-world robotaxi fleets face charging and maintenance downtime, off-peak demand lulls, unpaid deadhead miles, competitive pressure, and lingering public skepticism (with over 60% of U.S. drivers still fearing self-driving vehicles), making 100% capacity an optimistic upper bound rather than an expected outcome.

### #18: ASSUMPTION DEVELOPMENT *(1–2 sentence assumption + 1–2 sentence justification)*
- **Assumption:** Throughout the 5-year Aetropolis pilot, municipal and state AV operating regulations remain stable with no mandatory fleet groundings or geofence rollbacks, and NovaGo's fare pricing per passenger mile is unaffected by competitor price wars.
- **Justification:** This assumption is necessary to keep the 5-year cash-flow model tractable using the provided baseline mileage and revenue-per-mile rates without building a separate stochastic regulatory or game-theoretic pricing submodel. It is reasonable for an initial screening analysis because NovaGo already has multi-city regulatory experience and upfront permitting/mapping costs are explicitly budgeted to secure operating approval prior to launch.

### #19: FIXED VALUES CRITICAL THINKING *(2–3 sentences)*
**Selected Metric:** *Annual Severe Weather Disruption Days* (Tab 1). Treating severe weather disruption days as a fixed annual constant is useful because it simplifies multi-year cash-flow projections into deterministic expected values, letting executives compare baseline and mitigated scenarios cleanly without building a full meteorological simulation. However, fixing this metric sacrifices real-world realism by masking inter-annual weather volatility and extreme tail risk—a single unusually stormy year with clustered flooding events could trigger severe liquidity strain or multi-day fleet shutdowns far worse than an average year predicts.

---

## PART 4: RISK ANALYSIS

### #20: EXPECTED VALUE OF PARAMETRIC POLICY PAYOUT
- **Parameters (Page 15):** Payout = `$600,000` per trigger event (rainfall > 2 inches); Annual probability = `15%` (`0.15`); independent of annual mileage.
- **Calculation:**
  $$\text{EV}(\text{Payout}) = 0.15 \times \$600{,}000 = \mathbf{\$90{,}000}\text{ per year}$$

### #21: ANNUAL PROFIT ACCOUNTING FOR PARAMETRIC INSURANCE
*Formula:* $\text{Profit}_{\text{Param},t} = \text{Profit}_{\text{Baseline},t}\ (\#11) - \$35{,}000\text{ (annual premium)} + \$90{,}000\text{ (EV payout)} = \text{Profit}_{\text{Baseline},t} + \$55{,}000$

| Year | Profit (Net Income) with Parametric Insurance |
|---|---|
| Y1 | `[XLSX: Baseline_Y1 + $55,000]` |
| Y2 | `[XLSX: Baseline_Y2 + $55,000]` |
| Y3 | `[XLSX: Baseline_Y3 + $55,000]` |
| Y4 | `[XLSX: Baseline_Y4 + $55,000]` |
| Y5 | `[XLSX: Baseline_Y5 + $55,000]` |

### #22: IRR IF A PARAMETRIC INSURANCE POLICY IS IMPLEMENTED
*Formula:* `=IRR(Y1_param:Y5_param)` = **`[XLSX: X.XX%]`** *(rounded to hundredth's place)*
`[XLSX — 1–2 sentences interpreting Parametric IRR vs. 8.00% benchmark and Baseline IRR.]`

### #23: CRITICAL THINKING PARAMETRIC POLICY *(2–3 sentences, using computed evidence)*
`[XLSX — polish with exact numbers]` The parametric insurance policy mitigates NovaGo's financial cash-flow risk from extreme rainfall (>2 inches) disruptions by delivering fast, objective payouts (`$90,000/yr` expected value vs. `$35,000/yr` premium, improving annual expected net income by `$55,000` and lifting IRR from `[Baseline%]` to `[Param%]`). However, it does not reduce physical crash frequency or accident deductible payouts (`$121,500` in Y1 scaling to `$810,000` in Y5), nor does it cover non-rain weather hazards like fog, snow, glare, or heavy storms below the 2-inch trigger threshold (basis risk), or operational adoption/regulatory risks.

### #24: EXPECTED VALUE OF DEDUCTIBLE PAYOUTS WITH V2X INVESTMENT
- **Scenario Probabilities & Reductions (Page 17):** Pessimistic = 20% (25% reduction), Anticipated = 60% (35% reduction), Optimistic = 20% (50% reduction).
- **Expected Reduction Rate:** $0.20(25\%) + 0.60(35\%) + 0.20(50\%) = 5\% + 21\% + 10\% = \mathbf{36\%}$.
- **Expected Value of Remaining Deductible Payout** = $\text{Baseline Deductible (\#9)} - \text{EV(Reduction)} = 64\% \times \text{Baseline}$:
  - **Y1:** $\text{EV(Reduction)} = 0.20(\$30{,}375) + 0.60(\$42{,}525) + 0.20(\$60{,}750) = \$43{,}740 \implies \text{EV(Payout)} = \$121{,}500 - \$43{,}740 = \mathbf{\$77{,}760}$
  - **Y2:** $\text{EV(Reduction)} = 0.20(\$70{,}875) + 0.60(\$99{,}225) + 0.20(\$141{,}750) = \$102{,}060 \implies \text{EV(Payout)} = \$283{,}500 - \$102{,}060 = \mathbf{\$181{,}440}$
  - **Y3:** $\text{EV(Reduction)} = 0.20(\$121{,}500) + 0.60(\$170{,}100) + 0.20(\$243{,}000) = \$174{,}960 \implies \text{EV(Payout)} = \$486{,}000 - \$174{,}960 = \mathbf{\$311{,}040}$
  - **Y4:** $\text{EV(Reduction)} = 0.20(\$172{,}125) + 0.60(\$240{,}975) + 0.20(\$344{,}250) = \$247{,}860 \implies \text{EV(Payout)} = \$688{,}500 - \$247{,}860 = \mathbf{\$440{,}640}$
  - **Y5:** $\text{EV(Reduction)} = 0.20(\$202{,}500) + 0.60(\$283{,}500) + 0.20(\$405{,}000) = \$291{,}600 \implies \text{EV(Payout)} = \$810{,}000 - \$291{,}600 = \mathbf{\$518{,}400}$

| Year | Expected Value of Deductible Payout with V2X Investment |
|---|---|
| Y1 | **$77,760** |
| Y2 | **$181,440** |
| Y3 | **$311,040** |
| Y4 | **$440,640** |
| Y5 | **$518,400** |

### #25: ANNUAL PROFIT ACCOUNTING FOR V2X INVESTMENT
*Formula:* $\text{Profit}_{\text{V2X},t} = \text{Revenue}_t - \text{Operating Costs}_t - \text{Weather Losses}_t - \text{EV Deductible Payout}_t\ (\#24) - \text{Annual Premium} - \$5{,}000\text{ (V2X maint.)} - (\text{Startup CapEx} + \$500{,}000\text{ if } t = \text{Y1})$
*(Excludes parametric insurance premium and EV payout.)*

| Year | Annual Profit Accounting for V2X Investment |
|---|---|
| Y1 | `[XLSX]` |
| Y2 | `[XLSX]` |
| Y3 | `[XLSX]` |
| Y4 | `[XLSX]` |
| Y5 | `[XLSX]` |

### #26: IRR IF V2X INVESTMENT IS IMPLEMENTED
*Formula:* `=IRR(Y1_v2x:Y5_v2x)` = **`[XLSX: X.XX%]`** *(rounded to hundredth's place)*
`[XLSX — 1–2 sentences interpreting V2X IRR vs. 8.00% benchmark, Baseline IRR, and Parametric IRR.]`

### #27: CRITICAL THINKING V2X INVESTMENT *(2–3 sentences, using computed evidence)*
`[XLSX — polish with exact IRRs]` Investing in V2X infrastructure directly mitigates collision frequency risk—cutting expected 5-year accident deductible payouts by 36% (from `$2,389,500` total down to `$1,529,280`, saving `$860,220` over 5 years against `$525,000` in V2X capital and maintenance costs)—while also reducing physical injury and reputational risk. However, V2X does not directly address severe weather disruption losses, rider adoption/CAC risk, or municipal coordination delays required to deploy city-wide roadside units. Beyond NovaGo, this investment benefits Aetropolis riders, pedestrians, and human motorists through safer roads and smoother traffic flow, insurers through lower claim frequency, and Aetropolis city officials through upgraded smart-transit infrastructure.

---

## PART 5: RECOMMENDATIONS

### #28: SHOULD NOVAGO PILOT NOVAGOXI IN AETROPOLIS? *(3–5 sentences, executive pitch under 8% benchmark & ≤1 mitigation)*
`[XLSX — finalize once all 3 IRRs (Baseline, Parametric, V2X) are computed. Will deliver a crisp 4-sentence executive pitch stating exact Go/Conditional-Go/No-Go decision, comparing all three IRRs against the 8.00% hurdle, and weighing quantitative return + qualitative execution risk.]`

### #29: RISKS MITIGATED THROUGH YOUR RECOMMENDATION *(2–3 sentences, tied to #1 and #2)*
`[XLSX — finalize immediately after #28 to name the exact risks from #1/#2 addressed by the chosen strategy and the residual risks requiring continued focus.]`

### #30: CRITICAL THINKING–ENHANCED RECOMMENDATION *(2–3 sentences, unconstrained)*
`[XLSX — finalize with bonus combined V2X + Parametric IRR! Key thesis: removing the single-mitigation cap lets NovaGo layer BOTH V2X (cutting crash frequency/deductibles by 36% and protecting riders/public safety) AND parametric insurance (adding +$55,000/yr expected cash flow to hedge extreme rainfall), while coordinating the Nomesis L2/L2+/L3 consumer launch (Tab 2) to drive down NovaGoxi CAC and evaluating returns over a 7–10 year horizon once Year 1 capex is sunk.]`
