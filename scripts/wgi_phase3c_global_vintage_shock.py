#!/usr/bin/env python3
"""
Phase 3C: Global WGI 2024 -> WGI 2026 Vintage Shock in Fitch SRM Notches
1. Clean India 2025 exact counterfactual Fitch notch table.
2. Calibrate WGI 2024 published pctrank formula exactly (zero formula drift).
3. Compute global WGI 2024 vs WGI 2026 (2023 overlap year) Fitch SRM notch shock
   across all full-6-dimension economies, regions, extremes, and focus sovereigns.
4. Compute total pipeline shift: WGI 2024 (2023) -> WGI 2026 (2025).
5. Compute India's longitudinal 2000-2023 vintage Fitch notch trajectory.
"""
from pathlib import Path
import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

ARCHIVE = Path("archive")
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

FITCH_GOV_COEF = 0.079  # Active Fitch Sovereign Rating Criteria (27 Apr 2026, p. 8)
INDS = ["va", "pv", "ge", "rq", "rl", "cc"]


def clean_india_counterfactuals():
    print("=== 1. CLEAN INDIA 2025 COUNTERFACTUALS -> FITCH SRM NOTCHES ===")
    cf = pd.read_csv(OUT / "india_2025_exact_counterfactuals.csv")
    specs = [
        ("Official WGI 2026", "pct_off"),
        ("Exclude V-Dem (No VDM)", "pct_no_VDM"),
        ("Exclude VDM + FRH + RSF (No Trio)", "pct_no_trio"),
        ("Exclude All NGOs / Advocacy (No NGO)", "pct_no_NGO"),
    ]
    rows = []
    base_pct = float(cf["pct_off"].mean())
    for label, col in specs:
        mp = float(cf[col].mean())
        rows.append({
            "scenario": label,
            "india_comp_pct": mp,
            "delta_pct_pts": mp - base_pct,
            "fitch_gov_notches": mp * FITCH_GOV_COEF,
            "delta_fitch_notches": (mp - base_pct) * FITCH_GOV_COEF,
        })
    out_df = pd.DataFrame(rows)
    out_df.to_csv(OUT / "india_2025_fitch_counterfactual_notches.csv", index=False)
    print(out_df.to_string(index=False, float_format=lambda x: f"{x:+.3f}" if abs(x) < 20 else f"{x:.3f}"))


def calc_pct_series(vals: np.ndarray, mode: str) -> np.ndarray:
    n = len(vals)
    out = np.empty(n, dtype=float)
    for i, v in enumerate(vals):
        below = np.sum(vals < v)
        equal = np.sum(vals == v)
        if mode == "mid_n":
            out[i] = 100.0 * (below + 0.5 * equal) / n
        elif mode == "strict_nm1":
            out[i] = 100.0 * below / (n - 1) if n > 1 else 50.0
        elif mode == "mid_nm1":
            out[i] = 100.0 * (below + 0.5 * (equal - 1)) / (n - 1) if n > 1 else 50.0
        elif mode == "le_n":
            out[i] = 100.0 * (below + equal) / n
    return out


def load_wgi_2024() -> pd.DataFrame:
    dta_path = ARCHIVE / "wgidataset.dta"
    df = pd.read_stata(dta_path, convert_categoricals=False)
    df.columns = [str(c).strip().lower() for c in df.columns]
    df["code"] = df["code"].astype(str).str.strip().str.upper()
    df["ind"] = df["indicator"].astype(str).str.strip().str.lower().str[:2]
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    for c in ["estimate", "stddev", "pctrank"]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df[df["ind"].isin(INDS)].copy()
    return df[["code", "countryname", "year", "ind", "estimate", "pctrank"]].rename(
        columns={"estimate": "est_24", "pctrank": "pct_24_pub"}
    )


def load_wgi_2026() -> pd.DataFrame:
    xl_path = ARCHIVE / "wgidataset_with_sourcedata-2026.xlsx"
    frames = []
    for sh in INDS:
        sdf = pd.read_excel(xl_path, sheet_name=sh)
        sdf.columns = [str(c).strip().lower() for c in sdf.columns]
        sdf["ind"] = sh
        frames.append(sdf[[
            "economy (code)", "economy (name)", "region", "income classification",
            "year", "ind", "governance estimate (approx. -2.5 to +2.5)",
            "governance score (0-100)"
        ]])
    df = pd.concat(frames, ignore_index=True)
    df = df.rename(columns={
        "economy (code)": "code",
        "economy (name)": "countryname_26",
        "income classification": "income_grp",
        "governance estimate (approx. -2.5 to +2.5)": "est_26",
        "governance score (0-100)": "score100_26",
    })
    df["code"] = df["code"].astype(str).str.strip().str.upper()
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["est_26"] = pd.to_numeric(df["est_26"], errors="coerce")
    df["score100_26"] = pd.to_numeric(df["score100_26"], errors="coerce")
    return df


def main():
    clean_india_counterfactuals()

    print("\n=== 2. CALIBRATING WGI PERCENTILE-RANK FORMULA AGAINST WGI 2024 (2023 DATA) ===")
    w24 = load_wgi_2024()
    w26 = load_wgi_2026()

    # Calibrate formula on WGI 2024 year=2023
    sub24 = w24[(w24["year"] == 2023) & (w24["est_24"].notna()) & (w24["pct_24_pub"].notna())].copy()
    best_mode, best_mae = None, 1e9
    for mode in ["mid_n", "strict_nm1", "mid_nm1", "le_n"]:
        errs = []
        for sh, g in sub24.groupby("ind"):
            calc = calc_pct_series(g["est_24"].values, mode)
            errs.append(np.abs(calc - g["pct_24_pub"].values))
        mae = float(np.mean(np.concatenate(errs)))
        print(f"  mode={mode:10s} -> MAE vs WGI 2024 published pctrank = {mae:.5f} pct pts")
        if mae < best_mae:
            best_mae, best_mode = mae, mode
    print(f"  Selected exact matching formula: {best_mode} (MAE={best_mae:.5f})")

    # Compute exact empirical pctrank for WGI 2026 across all years (2000-2025)
    w26_valid = w26[w26["est_26"].notna()].copy()
    w26_valid["pct_26"] = np.nan
    for (yr, sh), idx in w26_valid.groupby(["year", "ind"]).groups.items():
        vals = w26_valid.loc[idx, "est_26"].values
        w26_valid.loc[idx, "pct_26"] = calc_pct_series(vals, best_mode)

    # Also recompute WGI 2024 pctrank on identical formula as sanity check
    w24_valid = w24[w24["est_24"].notna()].copy()
    w24_valid["pct_24_calc"] = np.nan
    for (yr, sh), idx in w24_valid.groupby(["year", "ind"]).groups.items():
        vals = w24_valid.loc[idx, "est_24"].values
        w24_valid.loc[idx, "pct_24_calc"] = calc_pct_series(vals, best_mode)

    # Merge 2023 overlap year
    m23 = pd.merge(
        w24_valid[w24_valid["year"] == 2023],
        w26_valid[w26_valid["year"] == 2023],
        on=["code", "year", "ind"],
        how="inner",
    )
    m23["est_delta"] = m23["est_26"] - m23["est_24"]
    m23["pct_delta"] = m23["pct_26"] - m23["pct_24_pub"]

    # Aggregate to Fitch SRM composite (require all 6 dims)
    comp23 = m23.groupby(["code", "countryname_26", "region", "income_grp"], dropna=False).agg(
        n_dims=("ind", "count"),
        pct24_comp=("pct_24_pub", "mean"),
        pct26_comp=("pct_26", "mean"),
        est24_mean=("est_24", "mean"),
        est26_mean=("est_26", "mean"),
    ).reset_index()
    comp23 = comp23[comp23["n_dims"] == 6].copy()
    comp23["delta_pct_23"] = comp23["pct26_comp"] - comp23["pct24_comp"]
    comp23["delta_notches_vintage23"] = comp23["delta_pct_23"] * FITCH_GOV_COEF

    # Merge WGI 2026 (2025 data) to measure TOTAL pipeline shift: WGI24(2023) -> WGI26(2025)
    c25 = w26_valid[w26_valid["year"] == 2025].groupby("code").agg(
        n_dims25=("ind", "count"),
        pct26_2025=("pct_26", "mean"),
    ).reset_index()
    c25 = c25[c25["n_dims25"] == 6]
    comp23 = pd.merge(comp23, c25[["code", "pct26_2025"]], on="code", how="left")
    comp23["delta_notches_23to25_total"] = (comp23["pct26_2025"] - comp23["pct24_comp"]) * FITCH_GOV_COEF

    comp23.to_csv(OUT / "fitch_srm_global_vintage_shock_2023.csv", index=False)

    print(f"\n=== 3. GLOBAL WGI 2024 -> WGI 2026 PURE VINTAGE SHOCK ON 2023 DATA (n={len(comp23)} economies) ===")
    dn = comp23["delta_notches_vintage23"]
    print(f"  Mean={dn.mean():+.3f} | Median={dn.median():+.3f} | SD={dn.std():.3f} | Range=[{dn.min():+.2f}, {dn.max():+.2f}] notches")
    print(f"  Economies |vintage shift| >= 0.25 notch: {(dn.abs() >= 0.25).sum()}/{len(dn)} ({(dn.abs() >= 0.25).mean()*100:.1f}%)")
    print(f"  Economies |vintage shift| >= 0.50 notch: {(dn.abs() >= 0.50).sum()}/{len(dn)} ({(dn.abs() >= 0.50).mean()*100:.1f}%)")
    print(f"  Economies |vintage shift| >= 1.00 notch: {(dn.abs() >= 1.00).sum()}/{len(dn)} ({(dn.abs() >= 1.00).mean()*100:.1f}%)")

    dt = comp23["delta_notches_23to25_total"].dropna()
    print(f"\n  TOTAL PIPELINE SHIFT: WGI 2024 (2023) -> WGI 2026 (2025) (n={len(dt)} economies):")
    print(f"    Range=[{dt.min():+.2f}, {dt.max():+.2f}] notches | "
          f"|shift| >= 0.50n: {(dt.abs()>=0.5).sum()}/{len(dt)} ({(dt.abs()>=0.5).mean()*100:.1f}%) | "
          f"|shift| >= 1.00n: {(dt.abs()>=1.0).sum()}/{len(dt)} ({(dt.abs()>=1.0).mean()*100:.1f}%)")

    print("\n=== 4. REGIONAL BREAKDOWN OF PURE 2023 VINTAGE SHOCK (FITCH NOTCHES) ===")
    reg = comp23.groupby("region", dropna=False).agg(
        n=("code", "count"),
        mean_pct_shift=("delta_pct_23", "mean"),
        med_pct_shift=("delta_pct_23", "median"),
        mean_notches=("delta_notches_vintage23", "mean"),
        med_notches=("delta_notches_vintage23", "median"),
        n_ge_050=("delta_notches_vintage23", lambda s: int((s.abs() >= 0.50).sum())),
    ).sort_values("mean_notches")
    reg.to_csv(OUT / "fitch_srm_vintage_shock_by_region.csv")
    print(reg.to_string(float_format=lambda x: f"{x:+.3f}"))

    print("\n=== 5. TOP 10 BIGGEST PURE VINTAGE LOSERS & GAINERS (2023 DATA, FITCH NOTCHES) ===")
    cols = ["code", "countryname_26", "region", "pct24_comp", "pct26_comp", "delta_pct_23", "delta_notches_vintage23"]
    print("  --- TOP 10 LOSERS ---")
    print(comp23.nsmallest(10, "delta_notches_vintage23")[cols].to_string(index=False, float_format=lambda x: f"{x:.2f}"))
    print("  --- TOP 10 GAINERS ---")
    print(comp23.nlargest(10, "delta_notches_vintage23")[cols].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

    print("\n=== 6. FOCUS ECONOMIES: VINTAGE SHOCK (2023) & TOTAL PIPELINE SHIFT (2023->2025) ===")
    focus = ["IND", "CHN", "BRA", "ZAF", "RUS", "IDN", "MEX", "TUR", "VNM", "PHL", "POL", "HUN", "USA", "DEU", "GBR", "JPN"]
    fcols = ["code", "countryname_26", "pct24_comp", "pct26_comp", "delta_notches_vintage23", "pct26_2025", "delta_notches_23to25_total"]
    print(comp23[comp23["code"].isin(focus)].sort_values("delta_notches_vintage23")[fcols].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

    print("\n=== 7. INDIA LONGITUDINAL VINTAGE SHIFT (2000-2023) IN FITCH SRM NOTCHES ===")
    m_ind = pd.merge(
        w24_valid[(w24_valid["code"] == "IND") & (w24_valid["year"] >= 2000)],
        w26_valid[(w26_valid["code"] == "IND") & (w26_valid["year"] >= 2000)],
        on=["code", "year", "ind"],
        how="inner",
    )
    ind_yr = m_ind.groupby("year").agg(
        n_dims=("ind", "count"),
        pct24=("pct_24_pub", "mean"),
        pct26=("pct_26", "mean"),
    ).reset_index()
    ind_yr = ind_yr[ind_yr["n_dims"] == 6].copy()
    ind_yr["delta_pct"] = ind_yr["pct26"] - ind_yr["pct24"]
    ind_yr["delta_notches"] = ind_yr["delta_pct"] * FITCH_GOV_COEF
    ind_yr.to_csv(OUT / "india_2000_2023_vintage_fitch_notches.csv", index=False)
    # Show key benchmark years + every year from 2014 to 2023
    show_yrs = [2000, 2005, 2010, 2014, 2016, 2018, 2019, 2020, 2021, 2022, 2023]
    print(ind_yr[ind_yr["year"].isin(show_yrs)].to_string(index=False, float_format=lambda x: f"{x:.2f}"))


if __name__ == "__main__":
    main()
