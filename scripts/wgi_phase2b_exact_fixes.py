#!/usr/bin/env python3
"""
Phase 2B Forensic Audit:
1. Exact World Bank Section 5.2 z-score Equal-Weighting replication (apples-to-apples 'r >= 0.97' swing test).
2. Unbiased Correlated-Error SE Audit:
   (a) Empirical signal-covariance excess above cross-type baseline Var(g)
   (b) Parametric within-cluster error correlation stress test (rho = 0.25 and 0.50 within NGO / Commercial / Survey / IO)
3. Per-dimension Kish Effective Source Count (N_eff) showing how UCM concentration shrinks active source counts.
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

REP_SOURCES = {
    "va": ["EIU", "FRH", "GWP", "OBI", "PRS", "RSF", "VDM", "WJP"],
    "pv": ["EIU", "HUM", "IJT", "PRS", "VDM", "WBS", "WJP", "WMO"],
    "ge": ["EIU", "GCS", "GWP", "IJT", "PRS", "WBS", "WMO"],
    "rq": ["EIU", "GCS", "HER", "PRS", "WBS", "WJP", "WMO"],
    "rl": ["EIU", "FRH", "GCS", "GWP", "IJT", "PRS", "VDM", "WBS", "WJP", "WMO"],
    "cc": ["EIU", "GCS", "GWP", "PRS", "VDM", "WBS", "WMO"],
}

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

    print("=== 1. EXACT WORLD BANK SEC 5.2 EQUAL-WEIGHTING REPLICATION (2025) ===")
    ew_rows = []
    for dim in DIMS:
        d = df26[df26["dimension"] == dim].copy()
        all_s = [s for s in src_map if (dim, s) in p_idx.index and d[src_map[s]].notna().sum() > 10]
        rep_s = [s for s in REP_SOURCES[dim] if s in all_s]
        nonrep_s = [s for s in all_s if s not in rep_s]

        # Step A: z-score standardize representative sources across all years 1996-2025
        z_rep = pd.DataFrame(index=d.index)
        for s in rep_s:
            vals = d[src_map[s]].astype(float)
            sd = vals.std(ddof=1)
            if sd > 0:
                z_rep[s] = (vals - vals.mean()) / sd
        base_est = z_rep.mean(axis=1)

        # Step B: standardize non-rep sources and match mean & SD of base_est on their covered sample
        z_all = z_rep.copy()
        for s in nonrep_s:
            vals = d[src_map[s]].astype(float)
            mask = vals.notna() & base_est.notna()
            if mask.sum() >= 10 and vals[mask].std(ddof=1) > 0:
                z_nr = (vals - vals[mask].mean()) / vals[mask].std(ddof=1)
                z_all[s] = z_nr * base_est[mask].std(ddof=1) + base_est[mask].mean()

        ew_raw = z_all.mean(axis=1)
        d["ew_est"] = (ew_raw - ew_raw.mean()) / ew_raw.std(ddof=1)

        sub25 = d[d["wgi_year"] == 2025][["econ_code", "econ_name", "estimate", "ew_est"]].dropna().copy()
        r_val = float(sub25["estimate"].corr(sub25["ew_est"]))
        sub25["pct_ucm"] = sub25["estimate"].rank(pct=True) * 100.0
        sub25["pct_ew"] = sub25["ew_est"].rank(pct=True) * 100.0
        sub25["shift"] = sub25["pct_ew"] - sub25["pct_ucm"]
        sub25["abs_shift"] = sub25["shift"].abs()

        ind = sub25[sub25["econ_code"] == "IND"].iloc[0]
        gt5 = int((sub25["abs_shift"] >= 5.0).sum())
        gt10 = int((sub25["abs_shift"] >= 10.0).sum())
        p95 = float(sub25["abs_shift"].quantile(0.95))
        mx = float(sub25["abs_shift"].max())
        mx_ctry = sub25.loc[sub25["abs_shift"].idxmax(), "econ_name"]

        print(
            f"  {dim.upper()} | r={r_val:.4f} | Move>=5pct: {gt5:3d}/{len(sub25)} ({gt5/len(sub25)*100:4.1f}%) "
            f"| >=10pct: {gt10:2d} | 95th={p95:4.1f} | Max={mx:4.1f} ({mx_ctry}) "
            f"| India: {ind['pct_ucm']:4.1f} -> {ind['pct_ew']:4.1f} ({ind['shift']:+5.1f})"
        )
        ew_rows.append({
            "dim": dim, "global_r": r_val, "n_econ": len(sub25), "n_move_ge5": gt5, "n_move_ge10": gt10,
            "p95_swing": p95, "max_swing": mx, "max_country": mx_ctry,
            "india_ucm_pct": ind["pct_ucm"], "india_ew_pct": ind["pct_ew"], "india_shift": ind["shift"],
        })

    ew_df = pd.DataFrame(ew_rows)
    ew_df.to_csv(OUT_DIR / "global_2025_exact_sec52_equal_weight.csv", index=False)
    print(f"  India 6-pillar Mean Pct | Official UCM: {ew_df['india_ucm_pct'].mean():.2f} -> Exact Sec 5.2 EW: {ew_df['india_ew_pct'].mean():.2f} ({ew_df['india_shift'].mean():+.2f} pct pts)")

    print("\n=== 2. INDIA 2025 EFFECTIVE SOURCE COUNT (KISH N_eff) & CORRELATED-ERROR SE STRESS TEST ===")
    sub25_all = df26[df26["wgi_year"] == 2025].copy()
    ind25 = sub25_all[sub25_all["econ_code"] == "IND"].copy()
    se_rows = []
    for dim in DIMS:
        d25 = sub25_all[sub25_all["dimension"] == dim].copy()
        r_ind = ind25[ind25["dimension"] == dim].iloc[0]
        active = []
        for s, col in src_map.items():
            if pd.notna(r_ind[col]) and (dim, s) in p_idx.index:
                pr = p_idx.loc[(dim, s)]
                if pd.notna(pr["sigma"]) and pr["sigma"] > 0 and pd.notna(pr["beta"]) and pr["beta"] != 0:
                    active.append(s)

        sig_arr = np.array([float(p_idx.loc[(dim, s), "sigma"]) for s in active])
        prec = sig_arr ** -2
        den = 1.0 + prec.sum()
        w = prec / den
        w_share = prec / prec.sum()
        kish_neff = float((w_share.sum() ** 2) / np.sum(w_share ** 2))

        # Scale factor from model raw SE to published SE
        raw_se = float(den ** -0.5)
        pub_se = float(r_ind["estimate_se"])
        scale_f = pub_se / raw_se

        # (a) Parametric within-type correlation stress test (rho = 0.25 and 0.50 within NGO, Commercial, Survey, IO)
        types = [src_type(s) for s in active]
        def calc_cluster_se(rho: float) -> float:
            R = np.eye(len(active))
            for i in range(len(active)):
                for j in range(i + 1, len(active)):
                    if types[i] == types[j]:
                        R[i, j] = R[j, i] = rho
            Cov_eps = np.outer(sig_arr, sig_arr) * R
            var_tot = ((w.sum() - 1.0) ** 2) * 1.0 + float(w @ Cov_eps @ w)
            return float(np.sqrt(var_tot) * scale_f)

        se_rho25 = calc_cluster_se(0.25)
        se_rho50 = calc_cluster_se(0.50)

        # (b) Direct empirical signal covariance: S_k = (y_k - alpha_k) / beta_k on 2025 cross-section
        S_df = pd.DataFrame(index=d25.index)
        for s in active:
            pr = p_idx.loc[(dim, s)]
            S_df[s] = (d25[src_map[s]].astype(float) - float(pr["alpha"])) / float(pr["beta"])
        Cov_S = S_df.cov(min_periods=20)
        # Estimate latent Var(g) in 2025 as median Cov(S_i, S_j) across DIFFERENT source types
        cross_covs = []
        for i in range(len(active)):
            for j in range(i + 1, len(active)):
                if types[i] != types[j]:
                    c = Cov_S.iloc[i, j]
                    if pd.notna(c):
                        cross_covs.append(float(c))
        var_g_hat = float(np.median(cross_covs)) if cross_covs else 1.0
        Cov_eps_emp = Cov_S.to_numpy(copy=True) - var_g_hat
        # Replace NaNs with 0, keep model diagonal sig_arr^2
        Cov_eps_emp = np.nan_to_num(Cov_eps_emp, nan=0.0)
        np.fill_diagonal(Cov_eps_emp, sig_arr ** 2)
        var_emp = ((w.sum() - 1.0) ** 2) * var_g_hat + float(w @ Cov_eps_emp @ w)
        se_emp = float(np.sqrt(max(var_emp, 0.0)) * scale_f)

        print(
            f"  {dim.upper()} | Nominal k={len(active):2d} -> Kish N_eff={kish_neff:4.2f} "
            f"| Pub SE={pub_se:.3f} | rho=0.25: {se_rho25:.3f} ({(se_rho25/pub_se-1)*100:+4.1f}%) "
            f"| rho=0.50: {se_rho50:.3f} ({(se_rho50/pub_se-1)*100:+4.1f}%) "
            f"| Emp-Cov SE={se_emp:.3f} ({(se_emp/pub_se-1)*100:+4.1f}%)"
        )
        se_rows.append({
            "dim": dim, "nominal_k": len(active), "kish_neff": kish_neff,
            "pub_se": pub_se, "se_rho25": se_rho25, "se_rho50": se_rho50,
            "se_emp_cov": se_emp, "emp_inflation_pct": (se_emp / pub_se - 1.0) * 100.0,
            "var_g_cross_anchor": var_g_hat,
        })

    pd.DataFrame(se_rows).to_csv(OUT_DIR / "india_2025_neff_and_true_se.csv", index=False)
    print("\nSaved outputs/global_2025_exact_sec52_equal_weight.csv and outputs/india_2025_neff_and_true_se.csv")

if __name__ == "__main__":
    main()
