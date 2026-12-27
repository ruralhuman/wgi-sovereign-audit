#!/usr/bin/env python3
"""
Phase 1 Forensic Audit: World Bank WGI 2026 Source-Weight Decomposition,
Upstream NGO Contagion (V-Dem / Freedom House / RSF), Leave-Out Counterfactuals,
and 2024-vs-2026 Vintage Revision Check.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ARCHIVE = Path("archive")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

DIMS = ["va", "pv", "ge", "rq", "rl", "cc"]
DIM_NAMES = {
    "va": "Voice & Accountability",
    "pv": "Political Stability",
    "ge": "Government Effectiveness",
    "rq": "Regulatory Quality",
    "rl": "Rule of Law",
    "cc": "Control of Corruption",
}

# Source categories per World Bank WGI 2026 Documentation
SOURCE_GROUPS = {
    # NGO Expert Assessments
    "BTI": "NGO_Expert", "CCR": "NGO_Expert", "FRH": "NGO_Expert",
    "GII": "NGO_Expert", "HER": "NGO_Expert", "HRM": "NGO_Expert",
    "HUM": "NGO_Expert", "IRP": "NGO_Expert", "MSI": "NGO_Expert",
    "OBI": "NGO_Expert", "RSF": "NGO_Expert", "VDM": "NGO_Expert",
    "WJP": "NGO_Expert",
    # Commercial Data Providers (Expert)
    "EIU": "Commercial_Expert", "IJT": "Commercial_Expert",
    "PRS": "Commercial_Expert", "WMO": "Commercial_Expert",
    # Multilateral / IO Expert Assessments
    "ADB": "IO_Expert", "ASD": "IO_Expert", "EBR": "IO_Expert",
    "IFD": "IO_Expert", "PIA": "IO_Expert",
    # Surveys (Household & Firm)
    "AFR": "Survey", "ARB": "Survey", "ASB": "Survey", "BPS": "Survey",
    "EQI": "Survey", "EUB": "Survey", "GCB": "Survey", "GCS": "Survey",
    "GWP": "Survey", "LBO": "Survey", "VAB": "Survey", "WBS": "Survey",
    "WCY": "Survey",
}


def detect_source_cols(df: pd.DataFrame, param_sources: set[str]) -> dict[str, str]:
    """Map uppercase 3-letter source code -> actual column name in wgidataset_with_sourcedata."""
    mapping = {}
    for col in df.columns:
        c_up = col.strip().upper()
        if c_up in param_sources:
            mapping[c_up] = col
        else:
            # Handle possible prefixes/suffixes like src_vdm or vdm_score
            for src in param_sources:
                if c_up == f"SRC_{src}" or c_up.endswith(f"_{src}"):
                    mapping[src] = col
    return mapping


def test_ucm_formulas(df26: pd.DataFrame, params: pd.DataFrame, src_map: dict[str, str]):
    """Check standard UCM posterior formulas against official 2025 estimates across all countries."""
    sub = df26[df26["wgi_year"] == 2025].copy()
    p_idx = params.set_index(["dimension", "source"])

    formulas = {
        "kkm_sigma2 (w ~ 1/sigma^2, signal=(y-a)/b)": lambda y, a, b, s: (1.0 / (s ** 2), (y - a) / b),
        "linear_b2_s2 (w ~ b^2/sigma^2, signal=(y-a)/b)": lambda y, a, b, s: ((b ** 2) / (s ** 2), (y - a) / b),
        "kkm_sigma1 (w ~ 1/sigma, signal=(y-a)/b)": lambda y, a, b, s: (1.0 / s, (y - a) / b),
        "linear_b2_s1 (w ~ b^2/sigma, signal=(y-a)/b)": lambda y, a, b, s: ((b ** 2) / s, (y - a) / b),
    }

    results = {}
    for fname, fn in formulas.items():
        errs = []
        for dim in DIMS:
            dsub = sub[sub["dimension"] == dim]
            for _, row in dsub.iterrows():
                if pd.isna(row["estimate"]):
                    continue
                precs, sigs = [], []
                for src, col in src_map.items():
                    val = row[col]
                    if pd.notna(val) and (dim, src) in p_idx.index:
                        pr = p_idx.loc[(dim, src)]
                        if pd.notna(pr["sigma"]) and pr["sigma"] > 0 and pd.notna(pr["beta"]) and pr["beta"] != 0:
                            prec, sig = fn(float(val), float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"]))
                            precs.append(prec)
                            sigs.append(sig)
                if precs:
                    denom = 1.0 + sum(precs)
                    est_hat = sum(p * s for p, s in zip(precs, sigs)) / denom
                    errs.append(abs(est_hat - float(row["estimate"])))
        results[fname] = (float(np.median(errs)), float(np.max(errs)), len(errs))

    best_name = min(results, key=lambda k: results[k][0])
    return best_name, formulas[best_name], results


def reconstruct_estimate(row: pd.Series, dim: str, p_idx: pd.DataFrame, src_map: dict[str, str], fn, exclude: set[str] | None = None):
    exclude = exclude or set()
    items = []
    for src, col in src_map.items():
        if src in exclude:
            continue
        val = row[col]
        if pd.notna(val) and (dim, src) in p_idx.index:
            pr = p_idx.loc[(dim, src)]
            if pd.notna(pr["sigma"]) and pr["sigma"] > 0 and pd.notna(pr["beta"]) and pr["beta"] != 0:
                prec, sig = fn(float(val), float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"]))
                items.append((src, float(val), float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"]), prec, sig))
    if not items:
        return np.nan, np.nan, []
    sum_prec = sum(x[5] for x in items)
    denom = 1.0 + sum_prec
    est_hat = sum(x[5] * x[6] for x in items) / denom
    se_hat = np.sqrt(1.0 / denom)
    enriched = []
    for src, val, a, b, s, prec, sig in items:
        w_abs = prec / denom             # Exact UCM weight (sums to <1 because of prior 1.0)
        w_share = prec / sum_prec        # Share of active source weight (sums to 100%)
        enriched.append({
            "dimension": dim,
            "source": src,
            "group": SOURCE_GROUPS.get(src, "Other"),
            "raw_rescaled_0_1": val,
            "alpha": a,
            "beta": b,
            "sigma": s,
            "implied_signal": sig,
            "ucm_weight_abs": w_abs,
            "source_weight_share_pct": w_share * 100.0,
            "contribution_to_estimate": w_abs * sig,
        })
    return est_hat, se_hat, enriched


def main():
    df26 = pd.read_stata(ARCHIVE / "wgidataset_with_sourcedata-2026.dta")
    params = pd.read_stata(ARCHIVE / "wgiparameterestimates-2026.dta")

    df26["dimension"] = df26["dimension"].astype(str).str.strip().str.lower()
    df26["econ_code"] = df26["econ_code"].astype(str).str.strip().str.upper()
    df26["wgi_year"] = df26["wgi_year"].astype(int)

    params["dimension"] = params["dimension"].astype(str).str.strip().str.lower()
    params["source"] = params["source"].astype(str).str.strip().str.upper()

    param_sources = set(params["source"].unique())
    src_map = detect_source_cols(df26, param_sources)
    print(f"Detected {len(src_map)}/{len(param_sources)} source columns in wgidataset_with_sourcedata-2026.dta")
    missing_src = sorted(param_sources - set(src_map.keys()))
    if missing_src:
        print("  Unmatched source codes:", missing_src)
        print("  All columns in df26:", list(df26.columns))

    print("\n=== 1. VERIFYING EXACT UCM FORMULA AGAINST OFFICIAL 2025 ESTIMATES ===")
    best_name, best_fn, f_res = test_ucm_formulas(df26, params, src_map)
    for k, (med_e, max_e, n) in f_res.items():
        mark = " <-- BEST MATCH" if k == best_name else ""
        print(f"  {k:48s} | n={n:4d} | median_err={med_e:.6f} | max_err={max_e:.6f}{mark}")

    p_idx = params.set_index(["dimension", "source"])

    print("\n=== 2. INDIA 2025 SOURCE-WEIGHT & CONTAGION DECOMPOSITION ===")
    ind25 = df26[(df26["econ_code"] == "IND") & (df26["wgi_year"] == 2025)].copy()
    ind13 = df26[(df26["econ_code"] == "IND") & (df26["wgi_year"] == 2013)].copy()

    all_source_rows = []
    pillar_summary = []

    # Global 2025 reference distribution for percentile ranks
    g25 = df26[df26["wgi_year"] == 2025].copy()

    for dim in DIMS:
        r25 = ind25[ind25["dimension"] == dim].iloc[0]
        r13 = ind13[ind13["dimension"] == dim].iloc[0]
        est_hat, se_hat, s_rows = reconstruct_estimate(r25, dim, p_idx, src_map, best_fn)
        all_source_rows.extend(s_rows)
        sdf = pd.DataFrame(s_rows).sort_values("source_weight_share_pct", ascending=False)

        # Exact percentile rank of official estimate among 2025 peers
        peers = g25[(g25["dimension"] == dim) & g25["estimate"].notna()]["estimate"].values
        pct_off = float((peers < r25["estimate"]).mean() * 100.0)

        # Counterfactuals
        est_no_vdm, _, _ = reconstruct_estimate(r25, dim, p_idx, src_map, best_fn, exclude={"VDM"})
        est_no_trio, _, _ = reconstruct_estimate(r25, dim, p_idx, src_map, best_fn, exclude={"VDM", "FRH", "RSF"})
        pct_no_vdm = float((peers < est_no_vdm).mean() * 100.0)
        pct_no_trio = float((peers < est_no_trio).mean() * 100.0)

        w_vdm = sdf.loc[sdf["source"] == "VDM", "source_weight_share_pct"].sum()
        w_frh = sdf.loc[sdf["source"] == "FRH", "source_weight_share_pct"].sum()
        w_rsf = sdf.loc[sdf["source"] == "RSF", "source_weight_share_pct"].sum()
        w_ngo = sdf.loc[sdf["group"] == "NGO_Expert", "source_weight_share_pct"].sum()
        w_comm = sdf.loc[sdf["group"] == "Commercial_Expert", "source_weight_share_pct"].sum()
        w_surv = sdf.loc[sdf["group"] == "Survey", "source_weight_share_pct"].sum()

        pillar_summary.append({
            "dim": dim,
            "name": DIM_NAMES[dim],
            "nsource": int(r25["nsource"]),
            "est_2013": float(r13["estimate"]),
            "est_2025": float(r25["estimate"]),
            "delta_2013_2025": float(r25["estimate"] - r13["estimate"]),
            "se_2025": float(r25["estimate_se"]),
            "score_2025": float(r25["score"]) if "score" in r25 else np.nan,
            "pct_rank_2025": pct_off,
            "recon_err": abs(est_hat - float(r25["estimate"])),
            "w_VDM_pct": w_vdm,
            "w_FRH_pct": w_frh,
            "w_RSF_pct": w_rsf,
            "w_trio_pct": w_vdm + w_frh + w_rsf,
            "w_NGO_total_pct": w_ngo,
            "w_Commercial_pct": w_comm,
            "w_Survey_pct": w_surv,
            "est_no_VDM": est_no_vdm,
            "est_no_VDM_FRH_RSF": est_no_trio,
            "delta_no_trio": est_no_trio - float(r25["estimate"]),
            "pct_no_trio": pct_no_trio,
        })

        print(f"\n--- {dim.upper()} ({DIM_NAMES[dim]}) | n={int(r25['nsource'])} | 2013={r13['estimate']:+.3f} -> 2025={r25['estimate']:+.3f} (SE={r25['estimate_se']:.3f}) | PctRank={pct_off:.1f} ---")
        print(f"    Weights -> VDM: {w_vdm:.1f}% | FRH: {w_frh:.1f}% | RSF: {w_rsf:.1f}% | Trio: {w_vdm+w_frh+w_rsf:.1f}% | All NGO: {w_ngo:.1f}% | Commercial: {w_comm:.1f}% | Surveys: {w_surv:.1f}%")
        print(f"    Leave-out -> No VDM: {est_no_vdm:+.3f} (Pct {pct_no_vdm:.1f}) | No VDM+FRH+RSF: {est_no_trio:+.3f} (Delta {est_no_trio-r25['estimate']:+.3f}, Pct {pct_no_trio:.1f})")
        top5 = sdf.head(5)[["source", "group", "raw_rescaled_0_1", "implied_signal", "source_weight_share_pct"]]
        for _, tr in top5.iterrows():
            print(f"      Top source: {tr['source']:3s} ({tr['group']:17s}) | raw={tr['raw_rescaled_0_1']:.3f} | signal={tr['implied_signal']:+.3f} | share={tr['source_weight_share_pct']:5.1f}%")

    ps_df = pd.DataFrame(pillar_summary)
    sr_df = pd.DataFrame(all_source_rows)
    ps_df.to_csv(OUT_DIR / "india_2025_pillar_summary.csv", index=False)
    sr_df.to_csv(OUT_DIR / "india_2025_source_weights_detail.csv", index=False)

    print("\n=== 3. FITCH 6-PILLAR COMPOSITE PERCENTILE PREVIEW (INDIA 2025) ===")
    off_comp_pct = ps_df["pct_rank_2025"].mean()
    no_trio_comp_pct = ps_df["pct_no_trio"].mean()
    econ4_pct = ps_df[ps_df["dim"].isin(["ge", "rq", "rl", "cc"])]["pct_rank_2025"].mean()
    print(f"  Official 6-pillar mean percentile (Fitch SRM input): {off_comp_pct:.2f}")
    print(f"  Without VDM+FRH+RSF (6-pillar mean percentile):      {no_trio_comp_pct:.2f} (Delta: {no_trio_comp_pct - off_comp_pct:+.2f} pct pts)")
    print(f"  4-pillar administrative subset (GE/RQ/RL/CC only):   {econ4_pct:.2f} (Delta: {econ4_pct - off_comp_pct:+.2f} pct pts)")

    print("\n=== 4. VINTAGE REVISION CHECK: WGI 2024 (wgidataset.dta) vs WGI 2026 (2000-2023) ===")
    old = pd.read_stata(ARCHIVE / "wgidataset.dta")
    old["indicator"] = old["indicator"].astype(str).str.strip().str.lower()
    old["code"] = old["code"].astype(str).str.strip().str.upper()
    old["year"] = old["year"].astype(int)

    # Align indicator codes (old uses vae/pve/gee/rqe/rle/cce or va/pv/ge/rq/rl/cc)
    old["dim"] = old["indicator"].str[:2]
    m = old[(old["year"] >= 2000) & (old["year"] <= 2023)].merge(
        df26[(df26["wgi_year"] >= 2000) & (df26["wgi_year"] <= 2023)][["econ_code", "wgi_year", "dimension", "estimate", "region"]],
        left_on=["code", "year", "dim"],
        right_on=["econ_code", "wgi_year", "dimension"],
        suffixes=("_2024", "_2026"),
    )
    m["rev_delta"] = m["estimate_2026"] - m["estimate_2024"]
    m_ind = m[m["code"] == "IND"]
    print(f"  Matched global country-year-dimension cells (2000-2023): {len(m):,}")
    for dim in DIMS:
        sub_i = m_ind[m_ind["dim"] == dim]
        sub_g = m[m["dim"] == dim]
        neg_i = int((sub_i["rev_delta"] < 0).sum())
        print(f"  {dim.upper()} | India mean rev (2026-2024): {sub_i['rev_delta'].mean():+.4f} ({neg_i}/{len(sub_i)} yrs negative) | Global mean: {sub_g['rev_delta'].mean():+.4f}")

    m_ind.to_csv(OUT_DIR / "india_vintage_2024_vs_2026.csv", index=False)
    print("\nSaved CSVs to outputs/: india_2025_pillar_summary.csv, india_2025_source_weights_detail.csv, india_vintage_2024_vs_2026.csv")


if __name__ == "__main__":
    main()
