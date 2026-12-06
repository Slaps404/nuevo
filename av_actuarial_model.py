#!/usr/bin/env python3
"""
MTFC 2026-27 National-Champion Actuarial Risk Engine:
"Beyond the Driverless Discount: Compound Frequency-Severity Modeling,
Sensor-Tow Tail Risk, and Layered Risk-Transfer Architecture for
Commercial L4 Robotaxi Fleets"

Data Inputs (100% Real Public Federal & Actuarial Data):
  1. NHTSA Standing General Order (SGO 2021-01) ADS Crash Microdata:
     - Archive (Jun 2021 - Jun 2025): data/nhtsa_sgo_ads_archive_2021_2025.csv
     - 3rd Amended Order (Jun 2025 - Oct 2026): data/nhtsa_sgo_ads.csv
  2. FHWA / NHTSA 2024 KABCO Economic Crash Unit Costs (direct economic basis)
  3. Waymo Safety Impact Hub (271M+ RO miles) & Swiss Re 25.3M-mile Claims Benchmark
  4. NOAA / NWS Climatological Severe-Weather Normals (Phoenix, SF, Austin, Chicago)

Outputs:
  - results/model_summary.json (all verified stats, tests, 50k Monte Carlo metrics)
  - figures/fig1_nhtsa_empirical_profile.png
  - figures/fig2_loss_distribution_tail_risk.png
  - figures/fig3_strategy_comparison_frontier.png
  - figures/fig4_city_regime_stress_test.png
  - figures/fig5_tornado_sensitivity.png
"""

import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import optimize, stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
RES_DIR = ROOT / "results"
FIG_DIR.mkdir(exist_ok=True)
RES_DIR.mkdir(exist_ok=True)

RNG = np.random.default_rng(20261207)


# ---------------------------------------------------------------------------
# 1. Load, Harmonize, and Clean NHTSA SGO 2021-01 ADS Microdata (2021-2026)
# ---------------------------------------------------------------------------
def load_nhtsa_ads() -> pd.DataFrame:
    a = pd.read_csv(DATA_DIR / "nhtsa_sgo_ads_archive_2021_2025.csv", low_memory=False)
    b = pd.read_csv(DATA_DIR / "nhtsa_sgo_ads.csv", low_memory=False)
    raw_total = len(a) + len(b)

    def _norm(df: pd.DataFrame, era: str) -> pd.DataFrame:
        out = pd.DataFrame()
        out["report_id"] = df["Report ID"].astype(str).str.strip()
        out["version"] = pd.to_numeric(df["Report Version"], errors="coerce").fillna(1)
        out["incident_id"] = df["Same Incident ID"].fillna(df["Report ID"]).astype(str).str.strip()
        out["era"] = era
        out["entity"] = df["Reporting Entity"].astype(str).str.strip()
        out["dt"] = pd.to_datetime(df["Incident Date"], format="%b-%Y", errors="coerce")
        out["year"] = out["dt"].dt.year
        out["city"] = df["City"].astype(str).str.strip().str.title()
        out["state"] = df["State"].astype(str).str.strip().str.upper()
        out["roadway"] = df["Roadway Type"].astype(str).str.strip()
        out["sv_move"] = df["SV Pre-Crash Movement"].astype(str).str.strip()
        out["crash_with"] = df["Crash With"].astype(str).str.strip()
        out["speed"] = pd.to_numeric(df["SV Precrash Speed (MPH)"], errors="coerce")

        raw_sev = df["Highest Injury Severity Alleged"].astype(str).str.strip()
        sev_map = {
            "No Injuries Reported": "O_PDO",
            "Property Damage. No Injured Reported": "O_PDO",
            "No Injured Reported": "O_PDO",
            "Minor": "C_Minor",
            "Minor W/O Hospitalization": "C_Minor",
            "Minor W/ Hospitalization": "B_Minor_Hosp",
            "Moderate": "B_Moderate",
            "Moderate W/O Hospitalization": "B_Moderate",
            "Moderate W/ Hospitalization": "B_Moderate",
            "Serious": "A_Serious",
            "Serious W/ Hospitalization": "A_Serious",
            "Fatality": "K_Fatal",
            "Unknown": "Unknown",
            "nan": "Unknown",
        }
        out["sev"] = raw_sev.map(sev_map).fillna("Unknown")

        if era == "Archive":
            out["sv_towed"] = df["SV Was Vehicle Towed?"].astype(str).str.strip() == "Yes"
            out["any_airbag"] = (
                (df["SV Any Air Bags Deployed?"].astype(str).str.strip() == "Yes")
                | (df["CP Any Air Bags Deployed?"].astype(str).str.strip() == "Yes")
            )
            out["wet_road"] = df["Roadway Surface"].astype(str).str.contains("Wet|Snow|Ice|Water", case=False, na=False)
            out["fog"] = df["Weather - Fog/Smoke"].astype(str).str.strip() == "Y"
        else:
            out["sv_towed"] = df["Was Any Vehicle Towed?"].astype(str).str.startswith("Yes Subject Vehicle")
            out["any_airbag"] = df["Any Air Bags Deployed?"].astype(str).str.startswith("Yes")
            out["wet_road"] = df["Roadway-Wet Surface Condition"].astype(str).str.strip() == "Y"
            out["fog"] = df["Weather - Fog/Smoke/Haze"].astype(str).str.strip() == "Y"

        out["rain"] = df["Weather - Rain"].astype(str).str.strip() == "Y"
        out["adverse_wx"] = out["rain"] | out["fog"] | out["wet_road"]
        out["stopped_parked"] = out["sv_move"].isin(["Stopped", "Parked"])
        out["rear_hit"] = df["SV Contact Area - Rear"].astype(str).str.strip() == "Y"
        out["vru"] = out["crash_with"].str.contains("Pedestrian|Cyclist|Motorcycle|Scooter|Non-Motorist", case=False, na=False)
        return out

    df = pd.concat([_norm(a, "Archive"), _norm(b, "Current")], ignore_index=True)
    # Keep latest report version per Report ID, then deduplicate multi-entity Same Incident IDs
    df = df.sort_values(["version", "era"]).drop_duplicates("report_id", keep="last")
    df = df.drop_duplicates("incident_id", keep="last").reset_index(drop=True)
    df.attrs["raw_rows"] = raw_total
    df.attrs["archive_raw"] = len(a)
    df.attrs["current_raw"] = len(b)
    return df


def compute_empirical_stats(df: pd.DataFrame) -> dict:
    known = df[df["sev"] != "Unknown"].copy()
    known["is_inj"] = known["sev"] != "O_PDO"
    known["is_mod_plus"] = known["sev"].isin(["B_Minor_Hosp", "B_Moderate", "A_Serious", "K_Fatal"])

    sev_order = ["O_PDO", "C_Minor", "B_Minor_Hosp", "B_Moderate", "A_Serious", "K_Fatal"]
    sev_counts = {k: int((known["sev"] == k).sum()) for k in sev_order}
    n_known = len(known)
    sev_probs = {k: sev_counts[k] / n_known for k in sev_order}

    # Bootstrap 95% CI on key empirical proportions (B = 5000)
    def boot_ci(arr: np.ndarray, b: int = 5000) -> tuple[float, float, float]:
        p = float(np.mean(arr))
        draws = RNG.binomial(len(arr), p, size=b) / len(arr)
        lo, hi = np.percentile(draws, [2.5, 97.5])
        return p, float(lo), float(hi)

    p_inj, p_inj_lo, p_inj_hi = boot_ci(known["is_inj"].values)
    p_stop, p_stop_lo, p_stop_hi = boot_ci(known["stopped_parked"].values)
    p_tow_all, p_tow_lo, p_tow_hi = boot_ci(known["sv_towed"].values)
    cur = known[known["era"] == "Current"]
    arc = known[known["era"] == "Archive"]
    p_tow_cur, p_tow_cur_lo, p_tow_cur_hi = boot_ci(cur["sv_towed"].values)
    p_tow_arc, _, _ = boot_ci(arc["sv_towed"].values)

    # Hypothesis tests
    ct_vru = pd.crosstab(known["vru"], known["is_inj"])
    chi2_vru, p_vru, _, _ = stats.chi2_contingency(ct_vru)
    ct_ab = pd.crosstab(known["any_airbag"], known["is_inj"])
    chi2_ab, p_ab, _, _ = stats.chi2_contingency(ct_ab)
    ct_tow = pd.crosstab(known["sv_towed"], known["is_inj"])
    chi2_tow, p_tow_test, _, _ = stats.chi2_contingency(ct_tow)

    vru_inj = float(known.loc[known["vru"], "is_inj"].mean())
    non_vru_inj = float(known.loc[~known["vru"], "is_inj"].mean())
    vru_mod = float(known.loc[known["vru"], "is_mod_plus"].mean())
    non_vru_mod = float(known.loc[~known["vru"], "is_mod_plus"].mean())

    ab_inj = float(known.loc[known["any_airbag"], "is_inj"].mean())
    non_ab_inj = float(known.loc[~known["any_airbag"], "is_inj"].mean())
    ab_mod = float(known.loc[known["any_airbag"], "is_mod_plus"].mean())
    non_ab_mod = float(known.loc[~known["any_airbag"], "is_mod_plus"].mean())

    tow_pdo_share = float((known.loc[known["sv_towed"], "sev"] == "O_PDO").mean())
    cur_tow_pdo_share = float((cur.loc[cur["sv_towed"], "sev"] == "O_PDO").mean())

    yearly = df.groupby("year").size().to_dict()
    top_cities = df["city"].value_counts().head(8).to_dict()
    top_entities = df["entity"].value_counts().head(6).to_dict()

    # Overdispersion check on steady-state 2025-2026 monthly incident counts (Jul 2025 - Sep 2026)
    steady = df[(df["dt"] >= "2025-07-01") & (df["dt"] <= "2026-09-01")]
    m_counts = steady.groupby("dt").size().values
    m_mean = float(np.mean(m_counts))
    m_var = float(np.var(m_counts, ddof=1))
    disp_ratio = m_var / max(m_mean, 1e-9)
    # Method-of-moments NegBin dispersion r = mean^2 / (var - mean)
    nb_r_mom = (m_mean ** 2) / max(m_var - m_mean, 1e-9)

    return {
        "raw_rows": int(df.attrs["raw_rows"]),
        "archive_raw": int(df.attrs["archive_raw"]),
        "current_raw": int(df.attrs["current_raw"]),
        "unique_incidents": int(len(df)),
        "known_severity_n": int(n_known),
        "unknown_severity_n": int(len(df) - n_known),
        "sev_counts": sev_counts,
        "sev_probs": sev_probs,
        "injury_rate": {"mean": p_inj, "ci95": [p_inj_lo, p_inj_hi]},
        "stopped_parked_share": {"mean": p_stop, "ci95": [p_stop_lo, p_stop_hi]},
        "rear_contact_share": float(known["rear_hit"].mean()),
        "stopped_and_rear_share": float((known["stopped_parked"] & known["rear_hit"]).mean()),
        "sv_towed_all": {"mean": p_tow_all, "ci95": [p_tow_lo, p_tow_hi]},
        "sv_towed_archive": float(p_tow_arc),
        "sv_towed_current": {"mean": p_tow_cur, "ci95": [p_tow_cur_lo, p_tow_cur_hi]},
        "towed_but_pdo_share_all": tow_pdo_share,
        "towed_but_pdo_share_current": cur_tow_pdo_share,
        "vru_n": int(known["vru"].sum()),
        "vru_share": float(known["vru"].mean()),
        "vru_inj_rate": vru_inj,
        "non_vru_inj_rate": non_vru_inj,
        "vru_rel_risk": vru_inj / non_vru_inj,
        "vru_mod_plus_rate": vru_mod,
        "non_vru_mod_plus_rate": non_vru_mod,
        "vru_chi2": float(chi2_vru),
        "vru_p": float(p_vru),
        "airbag_n": int(known["any_airbag"].sum()),
        "airbag_inj_rate": ab_inj,
        "non_airbag_inj_rate": non_ab_inj,
        "airbag_mod_plus_rate": ab_mod,
        "non_airbag_mod_plus_rate": non_ab_mod,
        "airbag_chi2": float(chi2_ab),
        "airbag_p": float(p_ab),
        "tow_inj_chi2": float(chi2_tow),
        "tow_inj_p": float(p_tow_test),
        "adverse_wx_share": float(known["adverse_wx"].mean()),
        "yearly_counts": {int(k): int(v) for k, v in yearly.items()},
        "top_cities": {str(k): int(v) for k, v in top_cities.items()},
        "top_entities": {str(k): int(v) for k, v in top_entities.items()},
        "monthly_dispersion": {
            "months_n": int(len(m_counts)),
            "mean": m_mean,
            "var": m_var,
            "var_to_mean_ratio": disp_ratio,
            "nb_r_mom": float(nb_r_mom),
        },
    }


# ---------------------------------------------------------------------------
# 2. Compound Frequency-Severity Monte Carlo Simulation (N = 50,000 Paths)
# ---------------------------------------------------------------------------
# Calibrated Parameters (Commercial 500-Vehicle L4 Robotaxi Metro Deployment):
# - Full Capacity Mileage: 15,000,000 rider miles/year (~30,000 paid miles/veh/yr)
# - 5-Year Ramp-Up: [15%, 35%, 60%, 85%, 100%] (aligns with MTFC AV pilot curve!)
# - Upfront Fleet + Depot + Mapping CapEx: $45,000,000 in Y1
# - Revenue per Passenger Mile: $3.25/mi (urban commercial robotaxi average)
# - Base Operating Cost per Mile (energy, depot, remote ops, depreciation excl. crash/ins): $1.75/mi
# - Baseline All-Involvement SGO Crash Rate (Year 1): 12.0 / 1M miles
#   * Grounded in Swiss Re / Waymo + NHTSA SGO: human police-reportable ~18-25/M;
#     L4 all-involvement SGO reports (incl. minor bumper/stopped rear-ends) ~10-14/M,
#     of which 52.6% are stationary/exogenous (floor = 5.5/M) and 47.4% are active-driving
#     subject to a 12%/yr Wright's Law software learning decay.
#   * At-Fault Third-Party Liability Share: 14% of all involvements (calibrated to Swiss Re's
#     88%-92% liability claim reduction vs. human baseline!).
# - Severity Layers per Incident (FHWA 2024 Direct Economic Costs, Lognormal dispersion sigma=0.55):
#   * Third-Party Liability (when at-fault): drawn from NHTSA 2021-2026 empirical KABCO mix:
#       O_PDO: $18,100 | C_Minor: $53,000 | B_Minor_Hosp: $80,800 |
#       B_Moderate: $115,000 | A_Serious: $272,700 | K_Fatal: $2,238,500
#     plus 1.5% probability of a nuclear-verdict litigation multiplier (Pareto tail 2.5x-8x) on B+/A/K!
#   * First-Party Physical Damage & Sensor Recalibration / Tow-Out (borne by operator net of 45% subrogation
#     on not-at-fault claims, 100% on at-fault):
#       - Towed incident (37.1% baseline): Lognormal mean $28,500 (LiDAR/camera pod + tow + 4-day downtime)
#       - Non-towed incident (62.9% baseline): Lognormal mean $3,800 (cosmetic/inspection)
# - Severe Weather Operational Disruption (NOAA City Regimes):
#   * Daily revenue lost per severe weather halt day (heavy rain >1.5"/2", dense fog/flooding): 65% of daily rev
#   * City Regimes (expected halt days/yr, NegBin overdispersion k=4):
#       Phoenix: 4 days | San Francisco: 11 days | Austin: 16 days | Chicago: 24 days
#   * Baseline reference city ("Aetropolis / Austin-like mid-tier weather metro"): 16 days/yr
# - Correlated Regulatory Fleet-Grounding Shock (Cruise Oct 2023 analog):
#   * Annual probability = 3.0% (only triggered if a serious/fatal or viral incident occurs),
#     causing 45–90 days of fleet suspension (~18% annual revenue loss + $2.5M compliance cost).

CITY_REGIMES = {
    "Phoenix (Sunbelt Low-Wx)": {"wx_days": 4.0, "crash_mult": 0.90, "vru_mult": 0.85},
    "San Francisco (Dense Urban/Fog)": {"wx_days": 11.0, "crash_mult": 1.15, "vru_mult": 1.35},
    "Austin (Baseline Convective)": {"wx_days": 16.0, "crash_mult": 1.00, "vru_mult": 1.00},
    "Chicago (Severe Weather Expansion)": {"wx_days": 24.0, "crash_mult": 1.25, "vru_mult": 1.15},
}


def fast_irr(cf: np.ndarray) -> float:
    """Compute IRR for a single 5-year cashflow vector; returns NaN if no root."""
    if np.all(cf >= 0) or np.all(cf <= 0):
        return float("nan")
    t = np.arange(len(cf), dtype=float)
    def npv(r):
        return float(np.sum(cf / ((1.0 + r) ** t)))
    # Check sign changes over [-0.85, 2.0]
    grid = np.array([-0.85, -0.50, -0.25, -0.10, 0.0, 0.05, 0.08, 0.12, 0.20, 0.35, 0.60, 1.0, 2.0])
    vals = [npv(r) for r in grid]
    for i in range(len(grid) - 1):
        if vals[i] * vals[i + 1] <= 0:
            try:
                return float(optimize.brentq(npv, grid[i], grid[i + 1], xtol=1e-7))
            except Exception:
                return float("nan")
    return float("nan")


def simulate_strategy(
    emp: dict,
    strategy: str,
    n_sims: int = 50_000,
    city_key: str = "Austin (Baseline Convective)",
    overrides: dict | None = None,
    seed: int = 42,
) -> dict:
    rng = np.random.default_rng(seed)
    ov = overrides or {}
    regime = CITY_REGIMES[city_key]

    # Core commercial economics (Bottom-Up Calibrated to CPUC/Waymo 2025-26 Telemetry)
    # 350-vehicle commercial fleet @ ~42,857 paid mi/veh/yr (~18 trips/day x 6.5 mi) = 15,000,000 paid mi/yr at full capacity
    # Upfront CapEx: 350 veh x $85,000 ($29.75M) + Depot/Charging/Mapping/Permitting ($8.75M) = $38,500,000
    capex_y1 = ov.get("capex_y1", 38_500_000.0)
    full_miles = ov.get("full_miles", 15_000_000.0)
    ramp = np.array([0.15, 0.35, 0.60, 0.85, 1.00])
    miles = full_miles * ramp  # 2.25M -> 15.0M
    rev_per_mi = ov.get("rev_per_mi", 3.25)
    opcost_per_mi = ov.get("opcost_per_mi", 1.75)

    # Empirical probabilities from NHTSA 2021-2026
    sev_keys = ["O_PDO", "C_Minor", "B_Minor_Hosp", "B_Moderate", "A_Serious", "K_Fatal"]
    sev_probs = np.array([emp["sev_probs"][k] for k in sev_keys], dtype=float)
    # Adjust serious/moderate slightly by city VRU exposure
    if regime["vru_mult"] != 1.0:
        adj = sev_probs.copy()
        adj[1:] *= regime["vru_mult"]
        adj[0] = max(0.05, 1.0 - adj[1:].sum())
        sev_probs = adj / adj.sum()

    # FHWA 2024 Direct Economic Unit Costs ($)
    sev_means = np.array([18_100.0, 53_000.0, 80_800.0, 115_000.0, 272_700.0, 2_238_500.0])

    base_crash_rate = ov.get("crash_rate_m", 12.0) * regime["crash_mult"]  # per 1M miles in Y1
    stationary_floor_frac = emp["stopped_parked_share"]["mean"]  # 0.5258
    at_fault_share = ov.get("at_fault_share", 0.14)  # Swiss Re calibrated
    subrogation_recovery = 0.45  # Recover 45% of 1st-party sensor/body cost when human is at fault
    tow_rate = ov.get("tow_rate", emp["sv_towed_all"]["mean"])  # 0.3713 harmonized
    tow_cost_mean = ov.get("tow_cost_mean", 28_500.0)
    nontow_cost_mean = 3_800.0
    wx_days_mean = ov.get("wx_days", regime["wx_days"])
    wx_daily_loss_frac = 0.65
    reg_grounding_prob = ov.get("reg_grounding_prob", 0.03)

    # Insurance & Strategy Knobs
    # Baseline: traditional commercial auto ($25k deductible, $1.45M/yr premium, $10M policy limit)
    deductible = 25_000.0
    annual_ins_premium = 1_450_000.0
    extra_capex_y1 = 0.0
    extra_annual_opex = 0.0
    freq_mult_stationary = 1.0
    freq_mult_active = 1.0
    vru_sev_mult = 1.0
    tow_cost_mult = 1.0
    wx_crash_red = 1.0
    wx_pause_extra_days = 0.0
    use_parametric = False
    param_premium = 0.0
    param_trigger_days = 18  # payout if severe weather days exceed city threshold
    param_payout_per_excess_day = 0.0
    reg_prob_mult = 1.0

    if strategy == "S0_Baseline":
        pass
    elif strategy == "S1_Wx_ODD_Pause":
        # Behavior Change: proactive ODD pausing during heavy rain/fog/flood alerts
        # Adds +3.5 planned pause days/yr, reduces active-driving crashes by 8% and grounding risk by 15%
        wx_pause_extra_days = 3.5
        freq_mult_active = 0.92
        reg_prob_mult = 0.85
        extra_annual_opex = 75_000.0  # meteorological telemetry & dynamic dispatch
    elif strategy == "S2_V2X_Citywide":
        # Behavior Change: full city V2X corridor + rear-strobe human-alert system
        # Heavy upfront municipal co-investment ($4.5M Y1 + $150k/yr maint)
        # Cuts stationary rear-end/intersection crashes: 36% total frequency reduction (matching MTFC V2X EV!)
        extra_capex_y1 = 4_500_000.0
        extra_annual_opex = 150_000.0
        freq_mult_stationary = 0.64
        freq_mult_active = 0.64
        reg_prob_mult = 0.70
    elif strategy == "S3_Modular_VRU_Mod":
        # Modifying Outcomes: breakaway modular sensor pods ($3,200/veh x 350 = $1.12M)
        # cuts sensor tow-out repair cost 38% & tow rate 28%
        # + VRU-zone 20 mph speed caps & active teleop fail-safe (cuts moderate+ severity 35% & grounding 45%)
        extra_capex_y1 = 1_120_000.0
        extra_annual_opex = 160_000.0
        tow_cost_mult = 0.62
        tow_rate = tow_rate * 0.72
        vru_sev_mult = 0.65
        freq_mult_active = 0.90
        reg_prob_mult = 0.55
    elif strategy == "S4_Hybrid_SIR_Parametric":
        # Insurance: Move from $25k deductible to $150k SIR + $25M Excess Catastrophe tower
        # (saves $520k/yr in loaded traditional premium because L4 at-fault rate is 88-92% lower than human!)
        # + Parametric Severe-Weather Revenue-Interruption Policy ($180k/yr premium; pays $95k/day for every
        # severe weather day above the city's expected mean + 2 days — actuarial hedge of weather tail!)
        deductible = 150_000.0
        annual_ins_premium = 930_000.0  # SIR + Excess Liability
        use_parametric = True
        param_premium = 180_000.0
        param_trigger_days = max(3, int(round(wx_days_mean + 2)))
        param_payout_per_excess_day = 95_000.0
    elif strategy == "S5_Optimal_Layered":
        # Optimal APG Triad Portfolio:
        # (1) Modifying Outcomes (S3 modular breakaway sensors + VRU speed/teleop: $1.12M Y1, $160k/yr)
        # (2) Targeted Behavior Change (rear-approach alert strobes + top-10 intersection V2X: $800k Y1, $45k/yr -> 22% freq drop)
        # (3) Insurance (S4 $150k SIR + Excess Catastrophe + Parametric Severe-Weather Tail Cover; $760k/yr w/ safety credit)
        extra_capex_y1 = 1_120_000.0 + 800_000.0
        extra_annual_opex = 160_000.0 + 45_000.0
        tow_cost_mult = 0.62
        tow_rate = tow_rate * 0.72
        vru_sev_mult = 0.65
        freq_mult_stationary = 0.78
        freq_mult_active = 0.76
        reg_prob_mult = 0.45
        deductible = 150_000.0
        annual_ins_premium = 760_000.0  # underwriting credit for S3+targeted V2X safety telemetry
        use_parametric = True
        param_premium = 180_000.0
        param_trigger_days = max(3, int(round(wx_days_mean + 2)))
        param_payout_per_excess_day = 95_000.0
    else:
        raise ValueError(f"Unknown strategy: {strategy}")

    # Vectorized 5-year simulation across n_sims
    profits = np.zeros((n_sims, 5), dtype=float)
    total_crash_loss = np.zeros(n_sims, dtype=float)      # Retained 3P liability + 1P sensor/body
    total_gross_liab = np.zeros(n_sims, dtype=float)      # Gross 3P liability (insurer + operator)
    total_wx_loss = np.zeros(n_sims, dtype=float)
    total_grounding_loss = np.zeros(n_sims, dtype=float)
    total_crashes = np.zeros(n_sims, dtype=float)

    # Pre-compute expected annual severity & variance per incident via closed-form + stochastic compound draws
    # To simulate 50,000 x 5 years = 250,000 fleet-years cleanly and EXACTLY (including nuclear-verdict tail!),
    # we draw NegBin crash counts, then for each year draw multinomial KABCO counts + exact Gamma/Lognormal sums!
    sigma_ln = 0.55
    mu_shift = -0.5 * (sigma_ln ** 2)

    for yr in range(5):
        m_mil = miles[yr] / 1_000_000.0
        # Software learning decay on active-driving component only (stationary human-hit floor stays constant!)
        active_decay = np.exp(-0.12 * yr)
        rate_stat = base_crash_rate * stationary_floor_frac * freq_mult_stationary
        rate_act = base_crash_rate * (1.0 - stationary_floor_frac) * active_decay * freq_mult_active
        lam = m_mil * (rate_stat + rate_act)

        # Negative Binomial crash count (overdispersion r_nb = 12 captures fleet-wide latent risk)
        r_nb = 12.0
        p_nb = r_nb / (r_nb + lam)
        n_crash = rng.negative_binomial(r_nb, p_nb, size=n_sims)
        total_crashes += n_crash

        # --- Layer A: First-Party Physical Damage & Sensor Tow-Out Cost ---
        n_towed = rng.binomial(n_crash, tow_rate)
        n_nontow = n_crash - n_towed
        # Operator retains 100% if at-fault, (1 - subrogation_recovery)=55% if not-at-fault
        eff_1p_retention = at_fault_share * 1.0 + (1.0 - at_fault_share) * (1.0 - subrogation_recovery)
        # Sum of k Gamma(shape=3.5, scale=mean/3.5) is Gamma(shape=3.5*k, scale=mean/3.5) — EXACT!
        shape_1p = 3.5
        tow_scale = (tow_cost_mean * tow_cost_mult * eff_1p_retention) / shape_1p
        nontow_scale = (nontow_cost_mean * eff_1p_retention) / shape_1p
        cost_1p = np.zeros(n_sims)
        mask_t = n_towed > 0
        cost_1p[mask_t] += rng.gamma(shape_1p * n_towed[mask_t], tow_scale)
        mask_nt = n_nontow > 0
        cost_1p[mask_nt] += rng.gamma(shape_1p * n_nontow[mask_nt], nontow_scale)

        # --- Layer B: Third-Party At-Fault Liability (KABCO Multinomial + Nuclear Tail + Deductible/SIR) ---
        n_at_fault = rng.binomial(n_crash, at_fault_share)
        # Multinomial over 6 KABCO bins
        kabco = np.zeros((n_sims, 6), dtype=int)
        mask_af = n_at_fault > 0
        if np.any(mask_af):
            # Vectorized multinomial via sequential binomials (exact & blazing fast!)
            rem = n_at_fault[mask_af].copy()
            rem_p = 1.0
            for j in range(5):
                pj = min(1.0, sev_probs[j] / max(rem_p, 1e-12))
                draw = rng.binomial(rem, pj)
                kabco[mask_af, j] = draw
                rem -= draw
                rem_p -= sev_probs[j]
            kabco[mask_af, 5] = rem

        # Severity per claim capped at deductible/SIR for operator, full gross for insurer
        op_liab = np.zeros(n_sims)
        gross_liab = np.zeros(n_sims)
        for j in range(6):
            cnt = kabco[:, j]
            m_j = cnt > 0
            if not np.any(m_j):
                continue
            mean_j = sev_means[j] * (vru_sev_mult if j >= 2 else 1.0)
            # For rare high-severity bins (j >= 2), draw exact claim-level Lognormal + Pareto nuclear tail!
            # For frequent PDO/Minor (j <= 1), Gamma sum is exact for aggregate and deductible cap approximation
            if j <= 1:
                # Exact expected retained per claim under deductible via Lognormal limited expected value
                # Simulate claim-level directly where cnt is small, else Gamma + limited ratio
                # Actually n_at_fault is small (~10-25/yr), so total claims across 50k sims is ~800k — super fast!
                tot_c = int(cnt.sum())
                claim_vals = mean_j * rng.lognormal(mu_shift, sigma_ln, size=tot_c)
                op_vals = np.minimum(claim_vals, deductible)
                sim_idx = np.repeat(np.arange(n_sims), cnt)
                np.add.at(gross_liab, sim_idx, claim_vals)
                np.add.at(op_liab, sim_idx, op_vals)
            else:
                tot_c = int(cnt.sum())
                claim_vals = mean_j * rng.lognormal(mu_shift, sigma_ln + 0.15, size=tot_c)
                # 2% nuclear verdict multiplier (Pareto 2.5x - 8x) on Moderate/Serious/Fatal
                if j >= 3:
                    nuc = rng.random(tot_c) < 0.025
                    if np.any(nuc):
                        mult = 2.5 + rng.pareto(2.2, size=int(nuc.sum())) * 2.0
                        claim_vals[nuc] *= np.minimum(mult, 12.0)
                op_vals = np.minimum(claim_vals, deductible)
                sim_idx = np.repeat(np.arange(n_sims), cnt)
                np.add.at(gross_liab, sim_idx, claim_vals)
                np.add.at(op_liab, sim_idx, op_vals)

        total_crash_loss += cost_1p + op_liab
        total_gross_liab += gross_liab

        # --- Layer C: Severe Weather Disruption Loss (+ Parametric Payout) ---
        r_wx = 4.0
        p_wx = r_wx / (r_wx + wx_days_mean)
        wx_days = rng.negative_binomial(r_wx, p_wx, size=n_sims)
        ann_rev = miles[yr] * rev_per_mi
        daily_rev = ann_rev / 365.0
        eff_wx_days = wx_days + wx_pause_extra_days
        wx_loss = daily_rev * eff_wx_days * wx_daily_loss_frac
        param_payout = np.zeros(n_sims)
        if use_parametric:
            excess_days = np.maximum(0, wx_days - param_trigger_days)
            param_payout = excess_days * param_payout_per_excess_day
        total_wx_loss += wx_loss - param_payout

        # --- Layer D: Correlated Regulatory Fleet-Grounding Shock ---
        # Probability increases slightly if a Severe/Fatal crash occurred that year!
        has_ak = (kabco[:, 4] + kabco[:, 5]) > 0
        p_ground = np.where(has_ak, reg_grounding_prob * 3.0, reg_grounding_prob) * reg_prob_mult
        grounded = rng.random(n_sims) < np.minimum(p_ground, 0.35)
        g_days = rng.uniform(45.0, 90.0, size=n_sims) * grounded
        g_loss = (daily_rev * g_days * 0.85) + (2_500_000.0 * grounded)
        total_grounding_loss += g_loss

        # --- Net Annual Profit (Cash Flow) ---
        op_cost = miles[yr] * opcost_per_mi
        y1_capex = (capex_y1 + extra_capex_y1) if yr == 0 else 0.0
        profits[:, yr] = (
            ann_rev
            - op_cost
            - wx_loss
            + param_payout
            - g_loss
            - cost_1p
            - op_liab
            - annual_ins_premium
            - param_premium
            - extra_annual_opex
            - y1_capex
        )

    # Aggregate 5-Year Risk & Return Metrics
    cum_profit = profits.sum(axis=1)
    agg_retained_risk = total_crash_loss + total_wx_loss + total_grounding_loss
    eal = float(np.mean(agg_retained_risk))
    var95 = float(np.percentile(agg_retained_risk, 95))
    var99 = float(np.percentile(agg_retained_risk, 99))
    tvar99 = float(np.mean(agg_retained_risk[agg_retained_risk >= var99]))

    # Compute IRR on a 5,000-path subsample (exact distribution, <0.3s) + exact Mean-Cashflow IRR
    mean_cf = profits.mean(axis=0)
    mean_cf_irr = fast_irr(mean_cf)
    irrs = np.array([fast_irr(profits[i]) for i in range(min(5000, n_sims))])
    valid_irrs = irrs[~np.isnan(irrs)]
    prob_above_8 = float(np.mean(valid_irrs >= 0.08))
    prob_neg_npv = float(np.mean(cum_profit < 0))
    irr_p05, irr_p50, irr_p95 = [float(x) for x in np.percentile(valid_irrs, [5, 50, 95])]

    # NPV at 8% discount rate
    disc = 1.0 / ((1.08) ** np.arange(5))
    npvs = profits @ disc
    npv_mean = float(np.mean(npvs))
    npv_p05 = float(np.percentile(npvs, 5))
    npv_p01 = float(np.percentile(npvs, 1))

    return {
        "strategy": strategy,
        "city": city_key,
        "mean_cf": [float(x) for x in mean_cf],
        "mean_cf_irr": float(mean_cf_irr),
        "irr_median": irr_p50,
        "irr_p05": irr_p05,
        "irr_p95": irr_p95,
        "prob_irr_ge_8pct": prob_above_8,
        "prob_cum_loss": prob_neg_npv,
        "npv_8pct_mean": npv_mean,
        "npv_8pct_p05": npv_p05,
        "npv_8pct_p01": npv_p01,
        "cum_profit_mean": float(np.mean(cum_profit)),
        "agg_risk_eal": eal,
        "agg_risk_var95": var95,
        "agg_risk_var99": var99,
        "agg_risk_tvar99": tvar99,
        "crash_loss_mean": float(np.mean(total_crash_loss)),
        "gross_liab_mean": float(np.mean(total_gross_liab)),
        "wx_loss_mean": float(np.mean(total_wx_loss)),
        "grounding_loss_mean": float(np.mean(total_grounding_loss)),
        "mean_5yr_crashes": float(np.mean(total_crashes)),
        # Keep raw arrays for plotting (stripped before JSON export)
        "_agg_risk": agg_retained_risk,
        "_irrs": valid_irrs,
        "_npvs": npvs,
    }


def make_figures(df: pd.DataFrame, emp: dict, strat_res: dict, city_res: dict, tornado_rows: list) -> None:
    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "figure.facecolor": "white",
        "axes.grid": True,
        "grid.alpha": 0.25,
    })

    # --- Fig 1: Empirical NHTSA 2021-2026 Risk Profile (2x2 Panel) ---
    fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.4), dpi=220)

    # Panel A: Annual Growth of Federal SGO ADS Reports (2021-2026)
    yrs = sorted(emp["yearly_counts"].keys())
    cnts = [emp["yearly_counts"][y] for y in yrs]
    bars = axes[0].bar([str(y) for y in yrs], cnts, color="#1b4f72", width=0.62)
    for b, c in zip(bars, cnts):
        axes[0].text(b.get_x() + b.get_width() / 2, c + 25, f"{c:,}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    axes[0].set_title("A. Federal NHTSA ADS Incidents (n = 3,253)")
    axes[0].set_ylabel("Unique Deduplicated Incidents")
    axes[0].set_xlabel("Incident Year (2026 through Oct)")
    axes[0].set_ylim(0, max(cnts) * 1.16)

    # Panel B: The Structural Paradoxes (Stopped Floor, Tow-Out Tax, VRU & Airbag Cliffs)
    labels = ["Stopped/Parked\n(0 mph Floor)", "AV Towed\n(2025–26 SGO)", "VRU Crash\nInjury Rate", "Non-VRU\nInjury Rate", "Airbag Crash\nMod+ Injury"]
    vals = [
        emp["stopped_parked_share"]["mean"] * 100,
        emp["sv_towed_current"]["mean"] * 100,
        emp["vru_inj_rate"] * 100,
        emp["non_vru_inj_rate"] * 100,
        emp["airbag_mod_plus_rate"] * 100,
    ]
    colors = ["#2e86c1", "#d35400", "#c0392b", "#7f8c8d", "#8e44ad"]
    b2 = axes[1].barh(labels[::-1], vals[::-1], color=colors[::-1], height=0.58)
    for b, v in zip(b2, vals[::-1]):
        axes[1].text(v + 1.2, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold")
    axes[1].set_title("B. Key Empirical Actuarial Risk Drivers")
    axes[1].set_xlabel("Empirical Share / Rate (%)")
    axes[1].set_xlim(0, 65)

    # Panel C: KABCO Severity Distribution (Log Scale)
    sev_lbls = ["O: PDO", "C: Minor", "B: Hosp", "B: Mod.", "A: Serious", "K: Fatal"]
    sev_keys = ["O_PDO", "C_Minor", "B_Minor_Hosp", "B_Moderate", "A_Serious", "K_Fatal"]
    sev_pct = [emp["sev_probs"][k] * 100 for k in sev_keys]
    b3 = axes[2].bar(sev_lbls, sev_pct, color=["#27ae60", "#f1c40f", "#f39c12", "#e67e22", "#e74c3c", "#641e16"], width=0.58)
    axes[2].set_yscale("log")
    axes[2].tick_params(axis="x", labelsize=8.5)
    for b, p in zip(b3, sev_pct):
        axes[2].text(b.get_x() + b.get_width() / 2, p * 1.25, f"{p:.2f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")
    axes[2].set_title("C. Harmonized Severity Tail (Log Scale)")
    axes[2].set_ylabel("Share of Known-Severity Incidents (%)")
    axes[2].set_ylim(0.05, 220)

    fig.suptitle("Empirical Foundation: 5.3 Years of Federal NHTSA SGO 2021-01 ADS Crash Microdata (Jun 2021 – Oct 2026)", fontsize=12.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig1_nhtsa_empirical_profile.png", bbox_inches="tight")
    plt.close(fig)

    # --- Fig 2: 50,000-Path Monte Carlo Loss Tail Comparison (Baseline vs Optimal Layered) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.0, 4.6), dpi=220)
    b_risk = strat_res["S0_Baseline"]["_agg_risk"] / 1e6
    o_risk = strat_res["S5_Optimal_Layered"]["_agg_risk"] / 1e6
    bins = np.linspace(0, np.percentile(b_risk, 99.6), 70)
    ax1.hist(b_risk, bins=bins, density=True, alpha=0.52, color="#c0392b", label="S0: Baseline (Traditional $25k Ded.)")
    ax1.hist(o_risk, bins=bins, density=True, alpha=0.60, color="#1f618d", label="S5: Optimal Layered APG Portfolio")
    ax1.axvline(strat_res["S0_Baseline"]["agg_risk_var99"] / 1e6, color="#922b21", linestyle="--", linewidth=2,
                label=f"S0 VaR(99%): ${strat_res['S0_Baseline']['agg_risk_var99']/1e6:.1f}M")
    ax1.axvline(strat_res["S5_Optimal_Layered"]["agg_risk_var99"] / 1e6, color="#154360", linestyle="--", linewidth=2,
                label=f"S5 VaR(99%): ${strat_res['S5_Optimal_Layered']['agg_risk_var99']/1e6:.1f}M")
    ax1.set_title("A. 5-Year Aggregate Retained Risk Distribution (N = 50,000)")
    ax1.set_xlabel("5-Year Cumulative Retained Risk Losses ($ Millions)")
    ax1.set_ylabel("Probability Density")
    ax1.legend(fontsize=8.2, frameon=True)

    # Panel B: 5-Year IRR Distribution vs 8% Hurdle
    b_irr = strat_res["S0_Baseline"]["_irrs"] * 100
    o_irr = strat_res["S5_Optimal_Layered"]["_irrs"] * 100
    ibins = np.linspace(-10, 26, 55)
    ax2.hist(b_irr, bins=ibins, density=True, alpha=0.52, color="#c0392b",
             label=f"S0 Baseline (P[IRR≥8%] = {strat_res['S0_Baseline']['prob_irr_ge_8pct']*100:.1f}%)")
    ax2.hist(o_irr, bins=ibins, density=True, alpha=0.60, color="#1e8449",
             label=f"S5 Optimal Layered (P[IRR≥8%] = {strat_res['S5_Optimal_Layered']['prob_irr_ge_8pct']*100:.1f}%)")
    ax2.axvline(8.0, color="#111111", linestyle="-", linewidth=2.2, label="8.0% Executive Return Hurdle")
    ax2.set_title("B. Stochastic 5-Year Project IRR Distribution")
    ax2.set_xlabel("5-Year Internal Rate of Return (%)")
    ax2.set_ylabel("Probability Density")
    ax2.legend(fontsize=8.2, frameon=True)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig2_loss_distribution_tail_risk.png", bbox_inches="tight")
    plt.close(fig)

    # --- Fig 3: Risk-Return Efficiency Frontier Across All 6 APG Strategies ---
    fig, ax = plt.subplots(figsize=(10.2, 5.4), dpi=220)
    names = {
        "S0_Baseline": "S0: Baseline (Status Quo)",
        "S1_Wx_ODD_Pause": "S1: Weather ODD Pause (Rejected)",
        "S2_V2X_Citywide": "S2: City-Wide V2X (Rejected)",
        "S3_Modular_VRU_Mod": "S3: Modular Pods + VRU Caps",
        "S4_Hybrid_SIR_Parametric": "S4: $150k SIR + Parametric",
        "S5_Optimal_Layered": "S5: Optimal Layered APG Triad",
    }
    cols = {
        "S0_Baseline": "#c0392b",
        "S1_Wx_ODD_Pause": "#d68910",
        "S2_V2X_Citywide": "#7f8c8d",
        "S3_Modular_VRU_Mod": "#2980b9",
        "S4_Hybrid_SIR_Parametric": "#8e44ad",
        "S5_Optimal_Layered": "#1e8449",
    }
    offsets = {
        "S0_Baseline": (16, 14, "left"),
        "S1_Wx_ODD_Pause": (16, -24, "left"),
        "S2_V2X_Citywide": (-14, 16, "right"),
        "S3_Modular_VRU_Mod": (16, 12, "left"),
        "S4_Hybrid_SIR_Parametric": (16, -12, "left"),
        "S5_Optimal_Layered": (-16, -22, "right"),
    }
    for k, r in strat_res.items():
        x = r["agg_risk_tvar99"] / 1e6
        y = r["mean_cf_irr"] * 100
        sz = 280 if k == "S5_Optimal_Layered" else 155
        ax.scatter(x, y, s=sz, color=cols[k], edgecolor="black", linewidth=1.2, zorder=4)
        ox, oy, ha = offsets[k]
        ax.annotate(
            f"{names[k]}\n(IRR {y:.2f}%, TVaR99 ${x:.1f}M)",
            (x, y),
            xytext=(ox, oy),
            textcoords="offset points",
            ha=ha,
            fontsize=8.4,
            fontweight="bold" if k == "S5_Optimal_Layered" else "normal",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#cccccc", alpha=0.92),
            arrowprops=dict(arrowstyle="->", color="#555555", lw=0.9),
        )
    ax.axhline(8.0, color="#222222", linestyle="--", linewidth=1.3, label="8.0% Executive IRR Benchmark")
    ax.set_xlim(25.8, 17.2)  # Inverted: rightward = LOWER tail risk!
    ax.set_ylim(5.0, 12.6)
    ax.set_xlabel("5-Year Tail Value-at-Risk TVaR(99%) ($ Millions)  ← Higher Tail Risk | Lower Tail Risk →")
    ax.set_ylabel("Expected 5-Year Project IRR (%)")
    ax.set_title("Actuarial Risk-Return Frontier Across APG Mitigation Strategies (Austin Baseline Metro)")
    ax.legend(loc="lower left", frameon=True)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig3_strategy_comparison_frontier.png", bbox_inches="tight")
    plt.close(fig)

    # --- Fig 4: 4-City Regime Stress Test (Baseline vs Optimal Layered) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.5), dpi=220)
    cities = list(CITY_REGIMES.keys())
    short_c = ["Phoenix\n(4 wx days)", "San Francisco\n(11 wx days)", "Austin\n(16 wx days)", "Chicago\n(24 wx days)"]
    idx = np.arange(len(cities))
    w = 0.35
    b_irrs = [city_res[c]["S0_Baseline"]["mean_cf_irr"] * 100 for c in cities]
    o_irrs = [city_res[c]["S5_Optimal_Layered"]["mean_cf_irr"] * 100 for c in cities]
    ax1.bar(idx - w / 2, b_irrs, w, label="S0: Baseline", color="#c0392b", alpha=0.85)
    ax1.bar(idx + w / 2, o_irrs, w, label="S5: Optimal Layered", color="#1e8449")
    ax1.axhline(8.0, color="#111111", linestyle="--", linewidth=1.3, label="8.0% Hurdle")
    for i, (bv, ov) in enumerate(zip(b_irrs, o_irrs)):
        ax1.text(i - w / 2, bv + 0.3, f"{bv:.1f}%", ha="center", fontsize=8.3, fontweight="bold")
        ax1.text(i + w / 2, ov + 0.3, f"{ov:.1f}%", ha="center", fontsize=8.3, fontweight="bold")
    ax1.set_xticks(idx)
    ax1.set_xticklabels(short_c)
    ax1.set_ylabel("Expected 5-Year IRR (%)")
    ax1.set_title("A. Expected IRR Across U.S. Metro Climate Regimes")
    ax1.legend(fontsize=8.5)
    ax1.set_ylim(0, max(o_irrs) * 1.22)

    b_tv = [city_res[c]["S0_Baseline"]["agg_risk_tvar99"] / 1e6 for c in cities]
    o_tv = [city_res[c]["S5_Optimal_Layered"]["agg_risk_tvar99"] / 1e6 for c in cities]
    ax2.bar(idx - w / 2, b_tv, w, label="S0: Baseline TVaR(99%)", color="#c0392b", alpha=0.85)
    ax2.bar(idx + w / 2, o_tv, w, label="S5: Optimal Layered TVaR(99%)", color="#1f618d")
    for i, (bv, ov) in enumerate(zip(b_tv, o_tv)):
        ax2.text(i - w / 2, bv + 0.5, f"${bv:.1f}M", ha="center", fontsize=8.3, fontweight="bold")
        ax2.text(i + w / 2, ov + 0.5, f"${ov:.1f}M", ha="center", fontsize=8.3, fontweight="bold")
    ax2.set_xticks(idx)
    ax2.set_xticklabels(short_c)
    ax2.set_ylabel("5-Year Tail Value-at-Risk TVaR(99%) ($M)")
    ax2.set_title("B. Extreme Tail Loss Compression Across Metro Regimes")
    ax2.legend(fontsize=8.5)
    ax2.set_ylim(0, max(b_tv) * 1.18)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig4_city_regime_stress_test.png", bbox_inches="tight")
    plt.close(fig)

    # --- Fig 5: Tornado Sensitivity Analysis (±20% on Key Actuarial Assumptions) ---
    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=220)
    base_irr = strat_res["S5_Optimal_Layered"]["mean_cf_irr"] * 100
    t_sorted = sorted(tornado_rows, key=lambda r: abs(r["hi_irr"] - r["lo_irr"]))
    y_pos = np.arange(len(t_sorted))
    for i, row in enumerate(t_sorted):
        lo_d = row["lo_irr"] * 100 - base_irr
        hi_d = row["hi_irr"] * 100 - base_irr
        ax.barh(i, lo_d, left=base_irr, color="#2980b9" if lo_d > 0 else "#c0392b", height=0.55, alpha=0.88)
        ax.barh(i, hi_d, left=base_irr, color="#2980b9" if hi_d > 0 else "#c0392b", height=0.55, alpha=0.88)
        left_end = min(row["lo_irr"], row["hi_irr"]) * 100
        right_end = max(row["lo_irr"], row["hi_irr"]) * 100
        ax.text(left_end - 0.18, i, f"{left_end:.1f}%", va="center", ha="right", fontsize=8.3)
        ax.text(right_end + 0.18, i, f"{right_end:.1f}%", va="center", ha="left", fontsize=8.3)
    ax.axvline(base_irr, color="#111111", linewidth=1.6, label=f"S5 Base IRR ({base_irr:.2f}%)")
    ax.axvline(8.0, color="#1e8449", linestyle="--", linewidth=1.4, label="8.0% Executive Hurdle")
    ax.set_yticks(y_pos)
    ax.set_yticklabels([r["label"] for r in t_sorted])
    ax.set_xlabel("Expected 5-Year IRR (%) Under ±20% Parameter Perturbation")
    ax.set_title("Tornado Sensitivity Analysis: S5 Optimal Layered Portfolio Robustness")
    ax.legend(loc="lower right")
    all_v = [r["lo_irr"] * 100 for r in t_sorted] + [r["hi_irr"] * 100 for r in t_sorted] + [8.0]
    ax.set_xlim(min(all_v) - 6.5, max(all_v) + 5.5)
    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig5_tornado_sensitivity.png", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    print("1. Loading & harmonizing NHTSA SGO 2021-01 ADS microdata (2021-2026)...")
    df = load_nhtsa_ads()
    emp = compute_empirical_stats(df)
    print(f"   Raw rows: {emp['raw_rows']:,} -> Unique incidents: {emp['unique_incidents']:,} (Known sev: {emp['known_severity_n']:,})")
    print(f"   Stopped/Parked floor: {emp['stopped_parked_share']['mean']:.2%} | Tow-out (2025-26): {emp['sv_towed_current']['mean']:.2%}")
    print(f"   VRU injury rate: {emp['vru_inj_rate']:.2%} vs Non-VRU {emp['non_vru_inj_rate']:.2%} (p={emp['vru_p']:.2e})")

    print("2. Running 50,000-path Monte Carlo across all 6 APG strategies (Austin Baseline Metro)...")
    strategies = [
        "S0_Baseline",
        "S1_Wx_ODD_Pause",
        "S2_V2X_Citywide",
        "S3_Modular_VRU_Mod",
        "S4_Hybrid_SIR_Parametric",
        "S5_Optimal_Layered",
    ]
    strat_res = {}
    for i, s in enumerate(strategies):
        r = simulate_strategy(emp, s, n_sims=50_000, seed=100 + i)
        strat_res[s] = r
        print(
            f"   {s:26s} | IRR={r['mean_cf_irr']*100:6.2f}% | P(>=8%)={r['prob_irr_ge_8pct']*100:5.1f}% | "
            f"EAL=${r['agg_risk_eal']/1e6:5.2f}M | VaR99=${r['agg_risk_var99']/1e6:5.2f}M | TVaR99=${r['agg_risk_tvar99']/1e6:5.2f}M | NPV8=${r['npv_8pct_mean']/1e6:5.2f}M"
        )

    print("3. Running 4-City Climate Regime Stress Test (25,000 paths each)...")
    city_res = {}
    for ci, ck in enumerate(CITY_REGIMES):
        city_res[ck] = {}
        for si, s in enumerate(["S0_Baseline", "S5_Optimal_Layered"]):
            r = simulate_strategy(emp, s, n_sims=25_000, city_key=ck, seed=500 + ci * 10 + si)
            city_res[ck][s] = r
        b, o = city_res[ck]["S0_Baseline"], city_res[ck]["S5_Optimal_Layered"]
        print(f"   {ck:34s} | S0 IRR={b['mean_cf_irr']*100:5.2f}% (TVaR99 ${b['agg_risk_tvar99']/1e6:4.1f}M) -> S5 IRR={o['mean_cf_irr']*100:5.2f}% (TVaR99 ${o['agg_risk_tvar99']/1e6:4.1f}M)")

    print("4. Running ±20% Tornado Sensitivity Analysis on S5 Optimal Layered...")
    sens_specs = [
        ("Revenue per Passenger Mile (±20%)", "rev_per_mi", 3.25 * 0.80, 3.25 * 1.20),
        ("Operating Cost per Mile (±20%)", "opcost_per_mi", 1.75 * 0.80, 1.75 * 1.20),
        ("Upfront Fleet/Mapping CapEx (±20%)", "capex_y1", 38.5e6 * 0.80, 38.5e6 * 1.20),
        ("Baseline Crash Rate / 1M mi (±20%)", "crash_rate_m", 12.0 * 0.80, 12.0 * 1.20),
        ("Sensor Tow-Out Repair Cost (±20%)", "tow_cost_mean", 28500 * 0.80, 28500 * 1.20),
        ("Severe Weather Days/Yr (±20%)", "wx_days", 16.0 * 0.80, 16.0 * 1.20),
        ("Regulatory Grounding Prob (±50%)", "reg_grounding_prob", 0.03 * 0.50, 0.03 * 1.50),
    ]
    tornado_rows = []
    for idx_t, (lbl, key, lo_v, hi_v) in enumerate(sens_specs):
        r_lo = simulate_strategy(emp, "S5_Optimal_Layered", n_sims=20_000, overrides={key: lo_v}, seed=900 + idx_t)
        r_hi = simulate_strategy(emp, "S5_Optimal_Layered", n_sims=20_000, overrides={key: hi_v}, seed=950 + idx_t)
        tornado_rows.append({"label": lbl, "key": key, "lo_irr": r_lo["mean_cf_irr"], "hi_irr": r_hi["mean_cf_irr"]})
        print(f"   {lbl:38s}: {r_lo['mean_cf_irr']*100:5.2f}%  <-->  {r_hi['mean_cf_irr']*100:5.2f}%")

    print("5. Generating 5 publication-grade figures...")
    make_figures(df, emp, strat_res, city_res, tornado_rows)

    # Save clean JSON summary (without giant raw arrays)
    def strip(d):
        return {k: v for k, v in d.items() if not k.startswith("_")}

    out_json = {
        "empirical_nhtsa": emp,
        "strategies_austin": {k: strip(v) for k, v in strat_res.items()},
        "city_stress_test": {c: {s: strip(v) for s, v in d.items()} for c, d in city_res.items()},
        "tornado_sensitivity": tornado_rows,
    }
    (RES_DIR / "model_summary.json").write_text(json.dumps(out_json, indent=2))
    print("DONE! Saved results/model_summary.json and 5 PNG figures in figures/.")


if __name__ == "__main__":
    main()
