#!/usr/bin/env python3
"""
Phase 2 Forensic Audit:
1. Exact 0.000000 replication of 5. UCM.do (including global_mean & undocumented Sec 3.5 r(sd) scaling).
2. Zero-offset India 2025 counterfactuals (No VDM, No VDM+FRH+RSF, No NGOs, Equal-Weighted).
3. Correlated-Error True SE Audit (quantifying how much WGI understates uncertainty by assuming Cov=0).
4. Negative-beta / anomalous parameter check & Truncated score_se check.
5. Testing the 'r >= 0.97 Robustness' illusion: percentile-rank & absolute-score swings under Equal Weighting.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ARCHIVE = Path("archive")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

DIMS = ["va", "pv", "ge", "rq", "rl", "cc"]

# Representative sources per WGI 2026 Methodology Annex 3 (pp. 54-66)
REP_SOURCES = {
    "va": ["EIU", "FRH", "GWP", "OBI", "PRS", "RSF", "VDM", "WJP"],
    "pv": ["EIU", "HUM", "IJT", "PRS", "VDM", "WBS", "WJP", "WMO"],
    "ge": ["EIU", "GCS", "GWP", "IJT", "PRS", "WBS", "WMO"],
    "rq": ["EIU", "GCS", "HER", "PRS", "WBS", "WJP", "WMO"],
    "rl": ["EIU", "FRH", "GCS", "GWP", "IJT", "PRS", "VDM", "WBS", "WJP", "WMO"],
    "cc": ["EIU", "GCS", "GWP", "PRS", "VDM", "WBS", "WMO"],
}


def compute_exact_ucm_components(df26: pd.DataFrame, params: pd.DataFrame, src_map: dict[str, str]):
    """
    Reproduce 5. UCM.do lines 166-178 (global_mean) and 268-315 (estimate, r(sd) standardization, score)
    to verify exact 0.000000 replication and extract global_mean(t), base_mean, base_sd, pot_b, pot_w.
    """
    p_idx = params.set_index(["dimension", "source"])
    meta = {}

    for dim in DIMS:
        d = df26[df26["dimension"] == dim].copy()
        # Infer representative sources directly or use Annex 3 list (verify via global_mean)
        rep_list = [s for s in REP_SOURCES[dim] if s in src_map and (dim, s) in p_idx.index]

        # Step 1: Compute annual global_mean mu(t) per lines 166-178 of 5. UCM.do
        # src_mean_by_year = mean(src) per year; src_mean_resc = (mean_by_year - alpha)/beta
        # global_mean(t) = sum_k(src_mean_resc * sigma^-2) / sum_k(sigma^-2)
        mu_t = {}
        for yr, ydf in d.groupby("wgi_year"):
            num, den = 0.0, 0.0
            for s in rep_list:
                col = src_map[s]
                vals = ydf[col].dropna()
                if len(vals) > 0:
                    pr = p_idx.loc[(dim, s)]
                    a, b, sig = float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"])
                    m_resc = (float(vals.mean()) - a) / b
                    inv_s2 = sig ** -2
                    num += m_resc * inv_s2
                    den += inv_s2
            mu_t[int(yr)] = num / den if den > 0 else 0.0

        # Step 2: Raw UCM estimate & SE (lines 268-278)
        all_s = [s for s in src_map if (dim, s) in p_idx.index]
        raw_est = np.zeros(len(d))
        sum_prec = np.zeros(len(d))
        mu_vec = d["wgi_year"].map(mu_t).values

        for s in all_s:
            col = src_map[s]
            pr = p_idx.loc[(dim, s)]
            a, b, sig = float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"])
            if pd.isna(sig) or sig <= 0 or pd.isna(b) or b == 0:
                continue
            y = d[col].values.astype(float)
            mask = ~np.isnan(y)
            inv_s2 = sig ** -2
            resc = np.where(mask, (y - a - b * mu_vec) / b, 0.0)
            raw_est += np.where(mask, resc * inv_s2, 0.0)
            sum_prec += np.where(mask, inv_s2, 0.0)

        has_any = sum_prec > 0
        raw_est = np.where(has_any, mu_vec + raw_est / (1.0 + sum_prec), np.nan)
        raw_se = np.where(has_any, (1.0 + sum_prec) ** -0.5, np.nan)

        # Potential best / worst (lines 244-278)
        pb_num, pw_num, p_den = 0.0, 0.0, 0.0
        for s in rep_list:
            pr = p_idx.loc[(dim, s)]
            a, b, sig = float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"])
            inv_s2 = sig ** -2
            pb_num += ((1.0 - a) / b) * inv_s2
            pw_num += ((0.0 - a) / b) * inv_s2
            p_den += inv_s2
        pot_b_raw = pb_num / (1.0 + p_den)
        pot_w_raw = pw_num / (1.0 + p_den)

        # Step 3: Undocumented Section 3.5 pooled re-standardization (lines 290-292)
        # Base sample in 2026 = all real economies in 1996-2025
        base_mean = float(np.nanmean(raw_est))
        base_sd = float(np.nanstd(raw_est, ddof=1))

        est_hat = (raw_est - base_mean) / base_sd
        se_hat = raw_se / base_sd
        pot_b = (pot_b_raw - base_mean) / base_sd
        pot_w = (pot_w_raw - base_mean) / base_sd
        score_hat = 100.0 * (est_hat - pot_w) / (pot_b - pot_w)

        est_err = np.nanmax(np.abs(est_hat - d["estimate"].values))
        se_err = np.nanmax(np.abs(se_hat - d["estimate_se"].values))
        sc_err = np.nanmax(np.abs(score_hat - d["score"].values))

        meta[dim] = {
            "mu_t": mu_t,
            "base_mean": base_mean,
            "base_sd": base_sd,
            "pot_b": pot_b,
            "pot_w": pot_w,
            "max_est_err": float(est_err),
            "max_se_err": float(se_err),
            "max_score_err": float(sc_err),
        }
        print(
            f"  {dim.upper()} | base_mean={base_mean:+.6f} | base_sd={base_sd:.6f} (SE inflated by {1/base_sd:.4f}x) "
            f"| mu_2025={mu_t.get(2025, np.nan):+.4f} | max_err(est={est_err:.6f}, se={se_err:.6f}, score={sc_err:.4f})"
        )

    return meta


def exact_country_estimate(row: pd.Series, dim: str, p_idx: pd.DataFrame, src_map: dict[str, str], m: dict, exclude: set[str] | None = None):
    exclude = exclude or set()
    mu = m["mu_t"][int(row["wgi_year"])]
    num, den = 0.0, 0.0
    for s, col in src_map.items():
        if s in exclude or (dim, s) not in p_idx.index:
            continue
        val = row[col]
        if pd.notna(val):
            pr = p_idx.loc[(dim, s)]
            a, b, sig = float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"])
            if pd.notna(sig) and sig > 0 and pd.notna(b) and b != 0:
                inv_s2 = sig ** -2
                num += ((float(val) - a - b * mu) / b) * inv_s2
                den += inv_s2
    if den == 0:
        return np.nan, np.nan, np.nan
    raw_est = mu + num / (1.0 + den)
    raw_se = (1.0 + den) ** -0.5
    est = (raw_est - m["base_mean"]) / m["base_sd"]
    se = raw_se / m["base_sd"]
    score = 100.0 * (est - m["pot_w"]) / (m["pot_b"] - m["pot_w"])
    return est, se, score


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

    print("=== 1. EXACT 5. UCM.do REPLICATION CHECK (1996-2025, ALL 33,682 ROWS) ===")
    meta = compute_exact_ucm_components(df26, params, src_map)

    print("\n=== 2. PARAMETER ANOMALY & TRUNCATED score_se CHECK ===")
    neg_betas = params[params["beta"] <= 0]
    huge_sig = params[params["sigma"] > 2.0].sort_values("sigma", ascending=False)
    print(f"  Negative or zero beta rows in wgiparameterestimates-2026: {len(neg_betas)}")
    if len(neg_betas):
        print(neg_betas.to_string(index=False))
    print(f"  Extreme sigma (>2.0) rows (silenced sources): {len(huge_sig)}")
    print(huge_sig[["dimension", "source", "beta", "sigma", "weight"]].head(12).to_string(index=False))

    sub25 = df26[df26["wgi_year"] == 2025].copy()
    clipped = sub25[(sub25["scorelower"] <= 0.0001) | (sub25["scoreupper"] >= 99.9999)]
    print(f"  2025 country-dimension cells with clipped CI distorting score_se: {len(clipped)}/{len(sub25)}")

    print("\n=== 3. ZERO-OFFSET INDIA 2025 COUNTERFACTUALS (EXACT UCM) ===")
    ind25 = sub25[sub25["econ_code"] == "IND"].copy()
    NGO_ALL = {"BTI", "CCR", "FRH", "GII", "HER", "HRM", "HUM", "IRP", "MSI", "OBI", "RSF", "VDM", "WJP"}
    rows_cf = []
    for dim in DIMS:
        r = ind25[ind25["dimension"] == dim].iloc[0]
        m = meta[dim]
        peers = sub25[(sub25["dimension"] == dim) & sub25["estimate"].notna()]["estimate"].values
        e_off, se_off, sc_off = float(r["estimate"]), float(r["estimate_se"]), float(r["score"])
        e_chk, _, _ = exact_country_estimate(r, dim, p_idx, src_map, m, exclude=set())
        e_novdm, _, sc_novdm = exact_country_estimate(r, dim, p_idx, src_map, m, exclude={"VDM"})
        e_notrio, _, sc_notrio = exact_country_estimate(r, dim, p_idx, src_map, m, exclude={"VDM", "FRH", "RSF"})
        e_nongo, _, sc_nongo = exact_country_estimate(r, dim, p_idx, src_map, m, exclude=NGO_ALL)

        pct_off = float((peers < e_off).mean() * 100.0)
        pct_novdm = float((peers < e_novdm).mean() * 100.0)
        pct_notrio = float((peers < e_notrio).mean() * 100.0)
        pct_nongo = float((peers < e_nongo).mean() * 100.0)

        rows_cf.append({
            "dim": dim, "est_off": e_off, "exact_recon_err": abs(e_chk - e_off),
            "pct_off": pct_off, "score_off": sc_off,
            "est_no_VDM": e_novdm, "d_no_VDM": e_novdm - e_off, "pct_no_VDM": pct_novdm,
            "est_no_trio": e_notrio, "d_no_trio": e_notrio - e_off, "pct_no_trio": pct_notrio,
            "est_no_NGO": e_nongo, "d_no_NGO": e_nongo - e_off, "pct_no_NGO": pct_nongo,
        })
        print(
            f"  {dim.upper()} | err={abs(e_chk-e_off):.6f} | Off={e_off:+.3f} (Pct {pct_off:4.1f}) "
            f"| NoVDM={e_novdm:+.3f} ({e_novdm-e_off:+.3f}, Pct {pct_novdm:4.1f}) "
            f"| NoTrio={e_notrio:+.3f} ({e_notrio-e_off:+.3f}, Pct {pct_notrio:4.1f}) "
            f"| NoNGO={e_nongo:+.3f} ({e_nongo-e_off:+.3f}, Pct {pct_nongo:4.1f})"
        )
    cf_df = pd.DataFrame(rows_cf)
    cf_df.to_csv(OUT_DIR / "india_2025_exact_counterfactuals.csv", index=False)
    print(f"  6-Pillar Mean Pct | Official: {cf_df['pct_off'].mean():.2f} | No VDM: {cf_df['pct_no_VDM'].mean():.2f} "
          f"| No Trio: {cf_df['pct_no_trio'].mean():.2f} | No NGOs: {cf_df['pct_no_NGO'].mean():.2f}")

    print("\n=== 4. CORRELATED-ERROR TRUE SE AUDIT (HOW MUCH DOES WGI UNDERSTATE UNCERTAINTY?) ===")
    # Using exact 2025 empirical residual covariance matrix Cov(e_j, e_k) across India's active sources:
    # Var_indep = sum(w_k^2 * sigma_k^2) vs Var_corr = w' * Cov_emp * w (scaled by base_sd^-2)
    se_rows = []
    for dim in DIMS:
        d = sub25[sub25["dimension"] == dim].copy()
        r_ind = ind25[ind25["dimension"] == dim].iloc[0]
        m = meta[dim]
        mu = m["mu_t"][2025]
        active = []
        for s, col in src_map.items():
            if pd.notna(r_ind[col]) and (dim, s) in p_idx.index:
                pr = p_idx.loc[(dim, s)]
                if pd.notna(pr["sigma"]) and pr["sigma"] > 0 and pd.notna(pr["beta"]) and pr["beta"] != 0:
                    active.append(s)

        # Build residual matrix on 2025 global cross-section
        res_df = pd.DataFrame(index=d.index)
        w_vec = []
        sig_vec = []
        den = 1.0 + sum(float(p_idx.loc[(dim, s), "sigma"]) ** -2 for s in active)
        for s in active:
            pr = p_idx.loc[(dim, s)]
            a, b, sig = float(pr["alpha"]), float(pr["beta"]), float(pr["sigma"])
            # Implied signal minus raw estimate (before base_sd scaling)
            raw_g = d["estimate"] * m["base_sd"] + m["base_mean"]
            res_df[s] = (d[src_map[s]] - a - b * mu) / b - (raw_g - mu)
            w_vec.append((sig ** -2) / den)
            sig_vec.append(sig)
        w = np.array(w_vec)
        sig_arr = np.array(sig_vec)

        # Pairwise empirical residual correlation matrix
        cmat = res_df.corr(min_periods=20).fillna(0.0).to_numpy(copy=True)
        np.fill_diagonal(cmat, 1.0)
        # Positive-part check & full covariance using model sigmas * empirical correlation
        cov_model_corr = np.outer(sig_arr, sig_arr) * cmat
        var_indep_data = float(np.sum((w ** 2) * (sig_arr ** 2)))
        var_corr_data = float(w @ cov_model_corr @ w)
        # Ratio of data-error SD under correlated errors vs independent errors
        ratio_data = np.sqrt(max(var_corr_data, 0.0) / var_indep_data) if var_indep_data > 0 else np.nan
        # Full posterior SE adding prior shrinkage term: Var_post_indep = 1/den; excess = var_corr_data - var_indep_data
        var_post_indep = 1.0 / den
        var_post_corr = max(var_post_indep + (var_corr_data - var_indep_data), 1e-9)
        se_pub = float(r_ind["estimate_se"])
        se_corr = np.sqrt(var_post_corr) / m["base_sd"]
        se_rows.append({
            "dim": dim, "n_active": len(active), "se_published": se_pub,
            "se_with_emp_corr": se_corr, "se_inflation_pct": (se_corr / se_pub - 1.0) * 100.0,
            "off_diag_contrib": var_corr_data - var_indep_data,
        })
        print(f"  {dim.upper()} (k={len(active):2d}) | Published SE={se_pub:.4f} | Corr-Adjusted SE={se_corr:.4f} ({(se_corr/se_pub-1)*100:+5.1f}%)")
    pd.DataFrame(se_rows).to_csv(OUT_DIR / "india_2025_correlated_se_audit.csv", index=False)

    print("\n=== 5. TESTING THE 'r >= 0.97 ROBUSTNESS' ILLUSION: UCM vs. EQUAL WEIGHTING (2025) ===")
    ew_summary = []
    for dim in DIMS:
        d = sub25[sub25["dimension"] == dim].copy()
        all_s = [s for s in src_map if (dim, s) in p_idx.index]
        # Compute simple average of rescaled signals (y - a)/b across available sources (equal weights)
        sigs = pd.DataFrame(index=d.index)
        for s in all_s:
            pr = p_idx.loc[(dim, s)]
            a, b = float(pr["alpha"]), float(pr["beta"])
            if pd.notna(b) and b != 0:
                sigs[s] = (d[src_map[s]] - a) / b
        d["ew_raw"] = sigs.mean(axis=1)
        valid = d[["econ_code", "econ_name", "estimate", "ew_raw"]].dropna()
        r_corr = valid["estimate"].corr(valid["ew_raw"])
        valid["pct_ucm"] = valid["estimate"].rank(pct=True) * 100.0
        valid["pct_ew"] = valid["ew_raw"].rank(pct=True) * 100.0
        valid["pct_shift"] = valid["pct_ew"] - valid["pct_ucm"]
        valid["abs_shift"] = valid["pct_shift"].abs()

        ind_row = valid[valid["econ_code"] == "IND"].iloc[0]
        p95_shift = float(valid["abs_shift"].quantile(0.95))
        max_shift = float(valid["abs_shift"].max())
        gt5 = int((valid["abs_shift"] >= 5.0).sum())
        gt10 = int((valid["abs_shift"] >= 10.0).sum())
        print(
            f"  {dim.upper()} | Global r={r_corr:.4f} | Economies moving >=5 pct pts: {gt5}/{len(valid)} (>=10: {gt10}) "
            f"| 95th-pct swing={p95_shift:.1f} | India: UCM={ind_row['pct_ucm']:.1f} -> EW={ind_row['pct_ew']:.1f} ({ind_row['pct_shift']:+.1f} pts)"
        )
        ew_summary.append({
            "dim": dim, "global_r": r_corr, "n_econ": len(valid), "n_move_ge5": gt5, "n_move_ge10": gt10,
            "p95_abs_shift": p95_shift, "max_abs_shift": max_shift,
            "india_pct_ucm": ind_row["pct_ucm"], "india_pct_ew": ind_row["pct_ew"], "india_shift": ind_row["pct_shift"],
        })
    ew_df = pd.DataFrame(ew_summary)
    ew_df.to_csv(OUT_DIR / "global_2025_ucm_vs_equal_weight_illusion.csv", index=False)
    print(f"  India 6-pillar mean percentile | UCM={ew_df['india_pct_ucm'].mean():.2f} -> Equal-Weight={ew_df['india_pct_ew'].mean():.2f} "
          f"(Delta: {ew_df['india_pct_ew'].mean() - ew_df['india_pct_ucm'].mean():+.2f} pct pts)")


if __name__ == "__main__":
    main()
