#!/usr/bin/env python3
"""
Phase 1B Forensic Audit:
1. Test WGI's 'Independent Measurement Errors' assumption (cross-source residual correlations).
2. Test regional asymmetry of the WGI 2024 -> 2026 methodology revision across all economies.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ARCHIVE = Path("archive")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

DIMS = ["va", "pv", "ge", "rq", "rl", "cc"]
NGO_SET = {"BTI", "CCR", "FRH", "GII", "HER", "HRM", "HUM", "IRP", "MSI", "OBI", "RSF", "VDM", "WJP"}
COMM_SET = {"EIU", "IJT", "PRS", "WMO"}
SURV_SET = {"AFR", "ARB", "ASB", "BPS", "EQI", "EUB", "GCB", "GCS", "GWP", "LBO", "VAB", "WBS", "WCY"}

def src_type(s):
    if s in NGO_SET: return "NGO"
    if s in COMM_SET: return "Commercial"
    if s in SURV_SET: return "Survey"
    return "IO"

def main():
    df26 = pd.read_stata(ARCHIVE / "wgidataset_with_sourcedata-2026.dta")
    params = pd.read_stata(ARCHIVE / "wgiparameterestimates-2026.dta")
    df26["dimension"] = df26["dimension"].astype(str).str.strip().str.lower()
    df26["econ_code"] = df26["econ_code"].astype(str).str.strip().str.upper()
    df26["wgi_year"] = df26["wgi_year"].astype(int)
    params["dimension"] = params["dimension"].astype(str).str.strip().str.lower()
    params["source"] = params["source"].astype(str).str.strip().str.upper()

    src_map = {s: next(c for c in df26.columns if c.strip().upper() == s) for s in params["source"].unique()}
    p_idx = params.set_index(["dimension", "source"])

    print("=== 1. TESTING WGI'S 'INDEPENDENT MEASUREMENT ERRORS' ASSUMPTION (2025 GLOBAL RESIDUALS) ===")
    print("Residual definition: e_jk = (y_jk - alpha_k)/beta_k - official_estimate_j")
    sub25 = df26[df26["wgi_year"] == 2025].copy()

    corr_summary = []
    for dim in DIMS:
        d = sub25[sub25["dimension"] == dim].copy()
        res_cols = {}
        for src, col in src_map.items():
            if (dim, src) not in p_idx.index:
                continue
            pr = p_idx.loc[(dim, src)]
            if pd.isna(pr["beta"]) or pr["beta"] == 0:
                continue
            vals = d[col]
            if vals.notna().sum() >= 30:
                res_cols[src] = (vals - float(pr["alpha"])) / float(pr["beta"]) - d["estimate"]

        rdf = pd.DataFrame(res_cols)
        cmat = rdf.corr(min_periods=25)
        cmat.to_csv(OUT_DIR / f"residual_corr_{dim}_2025.csv")

        # Extract upper-triangle pairs
        pairs = []
        cols = list(cmat.columns)
        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                r = cmat.iloc[i, j]
                if pd.notna(r):
                    t1, t2 = src_type(cols[i]), src_type(cols[j])
                    pair_cat = "-".join(sorted([t1, t2]))
                    pairs.append((cols[i], cols[j], pair_cat, float(r), int(rdf[[cols[i], cols[j]]].dropna().shape[0])))

        pdf = pd.DataFrame(pairs, columns=["src1", "src2", "pair_type", "r", "n_overlap"])
        ngo_ngo = pdf[pdf["pair_type"] == "NGO-NGO"]["r"]
        comm_comm = pdf[pdf["pair_type"] == "Commercial-Commercial"]["r"]
        ngo_surv = pdf[pdf["pair_type"] == "NGO-Survey"]["r"]
        print(f"\n--- {dim.upper()} (sources with n>=30: {len(cols)}) ---")
        print(f"  Mean residual r | NGO-NGO: {ngo_ngo.mean():+.3f} (k={len(ngo_ngo)}) | Comm-Comm: {comm_comm.mean():+.3f} (k={len(comm_comm)}) | NGO-Survey: {ngo_surv.mean():+.3f} (k={len(ngo_surv)})")
        top_pos = pdf.sort_values("r", ascending=False).head(5)
        for _, tr in top_pos.iterrows():
            print(f"    Top positive error corr: {tr['src1']}-{tr['src2']} ({tr['pair_type']:14s}) r={tr['r']:+.3f} (n={tr['n_overlap']})")
        corr_summary.append({
            "dim": dim,
            "mean_r_NGO_NGO": ngo_ngo.mean(),
            "mean_r_Comm_Comm": comm_comm.mean(),
            "mean_r_NGO_Survey": ngo_surv.mean(),
            "max_pos_pair": f"{top_pos.iloc[0]['src1']}-{top_pos.iloc[0]['src2']}" if len(top_pos) else "",
            "max_pos_r": top_pos.iloc[0]["r"] if len(top_pos) else np.nan,
        })

    pd.DataFrame(corr_summary).to_csv(OUT_DIR / "residual_corr_summary_2025.csv", index=False)

    print("\n=== 2. GLOBAL REGIONAL ASYMMETRY OF WGI 2024 -> 2026 REVISION (FIXED YEAR 2023) ===")
    old = pd.read_stata(ARCHIVE / "wgidataset.dta")
    old["dim"] = old["indicator"].astype(str).str.strip().str.lower().str[:2]
    old["code"] = old["code"].astype(str).str.strip().str.upper()
    old["year"] = old["year"].astype(int)

    m23 = old[old["year"] == 2023].merge(
        df26[df26["wgi_year"] == 2023][["econ_code", "dimension", "estimate", "region", "income_class"]],
        left_on=["code", "dim"],
        right_on=["econ_code", "dimension"],
        suffixes=("_2024", "_2026"),
    )
    m23["rev_delta"] = m23["estimate_2026"] - m23["estimate_2024"]

    reg_tbl = m23.groupby(["dim", "region"]).agg(
        n=("rev_delta", "count"),
        mean_rev=("rev_delta", "mean"),
        pct_neg=("rev_delta", lambda s: (s < 0).mean() * 100.0),
    ).reset_index()
    reg_tbl.to_csv(OUT_DIR / "global_2023_revision_by_region.csv", index=False)

    for dim in ["va", "rl", "pv", "ge"]:
        print(f"\n--- Fixed Year 2023 Revision by Region: {dim.upper()} ---")
        rsub = reg_tbl[reg_tbl["dim"] == dim].sort_values("mean_rev")
        for _, rr in rsub.iterrows():
            print(f"  {str(rr['region']):30s} | n={int(rr['n']):2d} | mean_rev={rr['mean_rev']:+.4f} | pct_neg={rr['pct_neg']:5.1f}%")

if __name__ == "__main__":
    main()
