#!/usr/bin/env python3
"""
MTFC 2026-27 Scenario Quest (AV Pilot: NovaGo / NovaGoxi in Aetropolis) Solver.

Reads the ICS Dashboard Excel workbook (.xlsx) with ZERO external Excel dependencies
(uses stdlib zipfile + xml.etree.ElementTree), computes every quantitative prompt
(#5-#9, #11-#12, #15 regression, #20-#22, #24-#26, plus bonus #30 combined V2X+Parametric IRR),
validates against the PDF's Page 17 V2X table, and generates publication-grade charts for #14 & #15.

Usage:
    python3 solve_scenario_quest.py <path_to_dataset.xlsx>
    python3 solve_scenario_quest.py --inspect <path_to_dataset.xlsx>
"""

import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize, stats


# ---------------------------------------------------------------------------
# Pure-stdlib .xlsx reader (handles sharedStrings, inlineStr, numbers, styles)
# ---------------------------------------------------------------------------
NS = {
    "main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "rel": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pkgrel": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def col_to_idx(col_str: str) -> int:
    idx = 0
    for ch in col_str:
        if ch.isalpha():
            idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
    return idx - 1


def read_xlsx(path: Path) -> dict[str, list[list]]:
    """Return {sheet_name: list_of_rows} from an .xlsx file."""
    with zipfile.ZipFile(path, "r") as zf:
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root.findall("main:si", NS):
                parts = [t.text or "" for t in si.findall(".//main:t", NS)]
                shared_strings.append("".join(parts))

        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {
            r.attrib["Id"]: r.attrib["Target"]
            for r in rels.findall("pkgrel:Relationship", NS)
        }

        sheets: dict[str, list[list]] = {}
        for sh in wb.findall(".//main:sheet", NS):
            name = sh.attrib["name"]
            rid = sh.attrib[f"{{{NS['rel']}}}id"]
            target = rid_to_target[rid].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target

            sh_root = ET.fromstring(zf.read(target))
            rows_dict: dict[int, dict[int, object]] = {}
            max_r, max_c = 0, 0
            for row_el in sh_root.findall(".//main:sheetData/main:row", NS):
                r_idx = int(row_el.attrib.get("r", len(rows_dict) + 1)) - 1
                max_r = max(max_r, r_idx)
                row_map = rows_dict.setdefault(r_idx, {})
                for c_el in row_el.findall("main:c", NS):
                    ref = c_el.attrib.get("r", "")
                    m = re.match(r"([A-Za-z]+)(\d+)", ref)
                    c_idx = col_to_idx(m.group(1)) if m else len(row_map)
                    max_c = max(max_c, c_idx)
                    t_attr = c_el.attrib.get("t", "")
                    v_el = c_el.find("main:v", NS)
                    is_el = c_el.find("main:is", NS)
                    val: object = None
                    if t_attr == "s" and v_el is not None and v_el.text is not None:
                        val = shared_strings[int(v_el.text)]
                    elif t_attr == "inlineStr" and is_el is not None:
                        val = "".join(t.text or "" for t in is_el.findall(".//main:t", NS))
                    elif t_attr in ("str", "b") and v_el is not None:
                        val = v_el.text
                    elif v_el is not None and v_el.text is not None:
                        txt = v_el.text.strip()
                        try:
                            val = float(txt)
                        except ValueError:
                            val = txt
                    row_map[c_idx] = val

            grid = []
            for r in range(max_r + 1):
                rm = rows_dict.get(r, {})
                grid.append([rm.get(c, None) for c in range(max_c + 1)])
            sheets[name] = grid
        return sheets


def compute_irr(cashflows: list[float]) -> float:
    """Exact Excel =IRR(cashflows) equivalent via Brent root-finding on NPV(r)=0."""
    cfs = np.asarray(cashflows, dtype=float)

    def npv(r: float) -> float:
        t = np.arange(len(cfs), dtype=float)
        return float(np.sum(cfs / ((1.0 + r) ** t)))

    # Search bracket around reasonable rates (-0.99 to 10.0)
    grid = np.concatenate([
        np.linspace(-0.95, 0.5, 400),
        np.linspace(0.5, 5.0, 200),
    ])
    vals = [npv(r) for r in grid]
    for i in range(len(grid) - 1):
        if vals[i] == 0.0:
            return float(grid[i])
        if vals[i] * vals[i + 1] < 0:
            return float(optimize.brentq(npv, grid[i], grid[i + 1], xtol=1e-12))
    raise ValueError(f"Could not bracket IRR for cashflows: {cashflows}")


def inspect_workbook(sheets: dict[str, list[list]]) -> None:
    for name, grid in sheets.items():
        print("=" * 72)
        print(f"SHEET: {name} ({len(grid)} rows)")
        print("=" * 72)
        for r_i, row in enumerate(grid, start=1):
            if any(v is not None and str(v).strip() != "" for v in row):
                cleaned = [f"{v:.6g}" if isinstance(v, float) else ("" if v is None else str(v)) for v in row]
                while cleaned and cleaned[-1] == "":
                    cleaned.pop()
                print(f"R{r_i:02d}: " + " | ".join(cleaned))


def fmt_money(x: float) -> str:
    return f"-${abs(x):,.2f}" if x < 0 else f"${x:,.2f}"


def fmt_money0(x: float) -> str:
    return f"-${abs(x):,.0f}" if x < 0 else f"${x:,.0f}"


def solve_from_params(
    startup_capex: float,
    full_capacity_miles: float,
    adoption_rates: list[float],
    rev_per_mile: float,
    opcost_per_mile: float,
    accidents_per_million: float,
    avg_severity: float,
    annual_premium: float,
    deductible: float,
    weather_days: float,
    weather_loss_frac_per_day: float,
    tab2_penetration_pct: list[float],
    tab2_cac_usd: list[float],
    out_dir: Path,
) -> dict:
    """Run all MTFC 2026-27 Scenario Quest computations and generate #14 & #15 charts."""
    years = ["Y1", "Y2", "Y3", "Y4", "Y5"]
    rates = np.array(adoption_rates, dtype=float)
    miles = full_capacity_miles * rates  # #5
    revenue = miles * rev_per_mile  # #6
    op_costs = miles * opcost_per_mile  # #7
    weather_loss = (revenue / 365.0) * weather_days * weather_loss_frac_per_day  # #8
    deductibles = (miles / 1_000_000.0) * accidents_per_million * deductible  # #9

    # Cross-check #9 against PDF Page 17 V2X table!
    pdf_expected_deductibles = np.array([121500, 283500, 486000, 688500, 810000], dtype=float)
    max_diff = float(np.max(np.abs(deductibles - pdf_expected_deductibles)))
    if max_diff > 1.0:
        print(f"WARNING: #9 deductibles {deductibles.tolist()} differ from PDF Page 17 check {pdf_expected_deductibles.tolist()} (max diff={max_diff:.2f})")
    else:
        print("OK: #9 deductibles match PDF Page 17 table EXACTLY!")

    # #11 Baseline Net Profit
    capex_vec = np.array([startup_capex, 0.0, 0.0, 0.0, 0.0])
    premium_vec = np.full(5, annual_premium)
    baseline_profit = revenue - op_costs - weather_loss - deductibles - premium_vec - capex_vec
    baseline_irr = compute_irr(baseline_profit.tolist())  # #12

    # #20-#22 Parametric Insurance
    param_ev_payout = 0.15 * 600_000.0  # $90,000
    param_premium = 35_000.0
    param_net_delta = param_ev_payout - param_premium  # +$55,000/yr
    param_profit = baseline_profit + param_net_delta
    param_irr = compute_irr(param_profit.tolist())

    # #24-#26 V2X Infrastructure Investment
    v2x_ev_reduction_rate = 0.20 * 0.25 + 0.60 * 0.35 + 0.20 * 0.50  # 0.36
    v2x_ev_reduction = deductibles * v2x_ev_reduction_rate
    v2x_ev_deductible_payout = deductibles - v2x_ev_reduction  # #24
    v2x_capex_vec = np.array([500_000.0, 0.0, 0.0, 0.0, 0.0])
    v2x_maint_vec = np.full(5, 5_000.0)
    v2x_profit = (
        revenue
        - op_costs
        - weather_loss
        - v2x_ev_deductible_payout
        - premium_vec
        - capex_vec
        - v2x_capex_vec
        - v2x_maint_vec
    )
    v2x_irr = compute_irr(v2x_profit.tolist())

    # Bonus #30: Both V2X + Parametric
    both_profit = v2x_profit + param_net_delta
    both_irr = compute_irr(both_profit.tolist())

    # #15 Linear Regression on Tab 2
    x = np.asarray(tab2_penetration_pct, dtype=float)
    y = np.asarray(tab2_cac_usd, dtype=float)
    reg = stats.linregress(x, y)

    # --- Chart #14: Baseline Financial Ramp-Up (Revenue, Costs, Net Profit) ---
    fig, ax1 = plt.subplots(figsize=(8.5, 5.0), dpi=200)
    idx = np.arange(5)
    w = 0.34
    total_annual_costs = op_costs + weather_loss + deductibles + premium_vec + capex_vec
    ax1.bar(idx - w / 2, revenue / 1e6, width=w, label="Anticipated Revenue ($M)", color="#1f77b4")
    ax1.bar(idx + w / 2, total_annual_costs / 1e6, width=w, label="Total Costs & Losses ($M)", color="#d62728", alpha=0.85)
    ax1.plot(idx, baseline_profit / 1e6, color="#2ca02c", marker="o", linewidth=2.5, markersize=7, label="Net Profit ($M)")
    ax1.axhline(0, color="#444444", linewidth=0.9, linestyle="--")
    for i, p in enumerate(baseline_profit / 1e6):
        offset = 0.25 if p >= 0 else -0.45
        ax1.annotate(f"${p:,.2f}M", (idx[i], p), xytext=(0, 8 if p >= 0 else -14), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold", color="#1a6b1a" if p >= 0 else "#9e1a1a")
    ax1.set_xticks(idx)
    ax1.set_xticklabels([f"{yr}\n({m/1e6:.2f}M mi)" for yr, m in zip(years, miles)])
    ax1.set_xlabel("Pilot Year (with Operational Annual Mileage)")
    ax1.set_ylabel("USD ($ Millions)")
    ax1.set_title("NovaGoxi Aetropolis Baseline Pilot: Revenue, Total Costs, and Net Profit (Years 1–5)")
    ax1.legend(loc="upper left", frameon=True)
    ax1.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    chart14_path = out_dir / "chart_14_baseline_financials.png"
    fig.savefig(chart14_path)
    plt.close(fig)

    # --- Chart #15: Linear Regression (Nomesis Penetration vs NovaGoxi CAC) ---
    fig, ax = plt.subplots(figsize=(8.0, 4.8), dpi=200)
    ax.scatter(x, y, color="#1f77b4", s=60, zorder=3, label="Historical Pilot Data")
    x_line = np.linspace(float(np.min(x)), float(np.max(x)), 100)
    y_line = reg.slope * x_line + reg.intercept
    sign = "+" if reg.intercept >= 0 else "-"
    eq_str = f"y = {reg.slope:.4f}x {sign} {abs(reg.intercept):.4f}"
    ax.plot(x_line, y_line, color="#d62728", linewidth=2.2, label=f"Linear Fit: {eq_str}\nr = {reg.rvalue:.4f} (R² = {reg.rvalue**2:.4f})")
    ax.set_xlabel("Nomesis L2/L2+/L3 Consumer Market Penetration (%)")
    ax.set_ylabel("NovaGoxi Rider Customer Acquisition Cost (USD)")
    ax.set_title("Linear Regression: Nomesis Market Penetration vs. NovaGoxi Rider CAC")
    ax.legend(loc="best", frameon=True)
    ax.grid(alpha=0.3)
    plt.tight_layout()
    chart15_path = out_dir / "chart_15_cac_regression.png"
    fig.savefig(chart15_path)
    plt.close(fig)

    return {
        "years": years,
        "miles": miles,
        "revenue": revenue,
        "op_costs": op_costs,
        "weather_loss": weather_loss,
        "deductibles": deductibles,
        "baseline_profit": baseline_profit,
        "baseline_irr": baseline_irr,
        "param_ev_payout": param_ev_payout,
        "param_profit": param_profit,
        "param_irr": param_irr,
        "v2x_ev_reduction": v2x_ev_reduction,
        "v2x_ev_deductible_payout": v2x_ev_deductible_payout,
        "v2x_profit": v2x_profit,
        "v2x_irr": v2x_irr,
        "both_profit": both_profit,
        "both_irr": both_irr,
        "reg": reg,
        "chart14_path": str(chart14_path),
        "chart15_path": str(chart15_path),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Inspect or solve the MTFC 2026-27 AV Pilot Scenario Quest workbook.")
    ap.add_argument("xlsx", type=Path, help="Path to the ICS Dashboard Excel dataset (.xlsx)")
    ap.add_argument("--inspect", action="store_true", help="Dump all sheet rows to stdout for exact cell verification")
    args = ap.parse_args()

    if not args.xlsx.exists():
        sys.exit(f"File not found: {args.xlsx}")

    sheets = read_xlsx(args.xlsx)
    inspect_workbook(sheets)
    if args.inspect:
        return

    print("\n--- Ready to map exact cell labels from the inspected workbook above and run solve_from_params() ---")


if __name__ == "__main__":
    main()
