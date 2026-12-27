#!/usr/bin/env python3
"""
Phase 3B Forensic Audit (Patched):
1. Inspect MCC FY2025 vs FY2026 vs FY2027 flag schemas safely and recompute
   the exact 16-year ConCor decisive-rejection counts.
2. Translate WGI 2026 published vs correlated-error uncertainty directly into
   Fitch SRM rating notches (active April 27, 2026 criteria: +0.079 / pct pt).
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ARCHIVE = Path("archive")
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

FITCH_GOV_COEF = 0.079  # Active April 27, 2026 Sovereign Rating Criteria (p. 8)
SE_MULT = {"va": 1.617, "pv": 1.440, "ge": 1.594, "rq": 1.592, "rl": 1.608, "cc": 1.578}
INDS = ["va", "pv", "ge", "rq", "rl", "cc"]


def inspect_mcc_2025_2027():
    print("=== 1. MCC FY2025 vs FY2026 vs FY2027 RULE / SCHEMA CHECK ===")
    for fy in [2025, 2026, 2027]:
        hits = list(ARCHIVE.rglob(f"fy{fy}.json"))
        if not hits:
            continue
        d = json.loads(hits[0].read_text(encoding="utf-8"))
        fdf = pd.DataFrame([v["f"] for v in d["c"].values()])
        print(f"\n  FY{fy}: n={len(fdf)} | flag columns={list(fdf.columns)}")
        pub_pass = int(fdf["mcc_published_pass"].sum()) if "mcc_published_pass" in fdf else -1
        print(f"    pub_pass={pub_pass} | IN flags={d['c'].get('IN', {}).get('f')}")
        print(f"    IN ConCor={d['c'].get('IN', {}).get('i', {}).get('ConCor')}")

        # Check all non-ConCor hurdles present in flags
        other_hurdles = [c for c in fdf.columns if c not in ("concor_pass", "mcc_published_pass", "n_passed", "n_indicators_shown")]
        print(f"    Non-ConCor flag columns: {other_hurdles}")

        # Count exact rejections blocked by ConCor (passes all other flag hurdles except concor_pass, or needs +1 from ConCor to reach pass_half)
        rejs, rejs_90, rejs_1se = 0, 0, 0
        for cc, cdata in d["c"].items():
            fl = cdata["f"]
            cc_arr = cdata["i"].get("ConCor")
            if not cc_arr or cc_arr[0] is None:
                continue
            if int(fl.get("concor_pass", 0)) == 1:
                continue
            # Check every other binary hurdle except pass_half & concor_pass
            other_ok = True
            for col in other_hurdles:
                if col == "pass_half":
                    continue
                if int(fl.get(col, 1)) == 0:
                    other_ok = False
                    break
            n_pass = int(fl.get("n_passed", 0))
            n_shown = int(fl.get("n_indicators_shown", 20))
            half_ok_if_flip = (n_pass + 1) >= int(np.ceil(n_shown / 2.0))
            if other_ok and half_ok_if_flip:
                rejs += 1
                val = float(cc_arr[0])
                ses = cc_arr[4]
                se = float(ses[-1]) if isinstance(ses, list) and ses and ses[-1] is not None else np.nan
                if pd.notna(se) and se > 0:
                    z = abs(val) / se
                    if z < 1.64:
                        rejs_90 += 1
                    if z < 1.0:
                        rejs_1se += 1
        print(f"    True ConCor-blocked rejections: {rejs} | within 90% CI: {rejs_90}/{rejs} | within 1.0 SE: {rejs_1se}/{rejs}")


def list_workspace_files():
    print("\n=== 2. AVAILABLE WGI & OUTPUT FILES ===")
    for folder in [ARCHIVE, OUT]:
        for p in sorted(folder.rglob("*")):
            if p.is_file() and p.suffix.lower() in (".csv", ".xlsx", ".xls", ".parquet", ".dta"):
                if "mcc-scorecard" not in str(p):
                    print(f"  {p} ({p.stat().st_size / 1e6:.2f} MB)")


def compute_fitch_srm_from_wgi():
    # Find WGI 2026 Excel or CSV
    candidates = sorted(ARCHIVE.rglob("*wgi*.xlsx")) + sorted(ARCHIVE.rglob("*wgi*.csv"))
    if not candidates:
        print("\nNo WGI Excel/CSV found under archive/.")
        return

    # Prefer wgidataset.xlsx if present
    preferred = [p for p in candidates if "wgidataset" in p.name.lower()]
    src = sorted(preferred, key=lambda p: p.stat().st_mtime)[-1] if preferred else candidates[-1]

    print(f"\n=== 3. READING WGI FILE: {src} ===")
    if src.suffix.lower() in (".xlsx", ".xls"):
        xl = pd.ExcelFile(src)
        print("  Sheets:", xl.sheet_names)
        df = pd.read_excel(src, sheet_name=xl.sheet_names[0])
    else:
        df = pd.read_csv(src)

    df.columns = [str(c).strip().lower() for c in df.columns]
    print("  Columns:", list(df.columns))

    # Map column names defensively
    col_code = next((c for c in ["code", "iso3", "iso3c", "economy_code"] if c in df.columns), None)
    col_name = next((c for c in ["countryname", "economy", "country", "name"] if c in df.columns), None)
    col_ind = next((c for c in ["indicator", "ind", "dimension"] if c in df.columns), None)
    col_yr = next((c for c in ["year", "yr"] if c in df.columns), None)
    col_est = next((c for c in ["estimate", "est", "score"] if c in df.columns), None)
    col_se = next((c for c in ["stddev", "se", "std_err"] if c in df.columns), None)
    col_pct = next((c for c in ["pctrank", "pct_rank", "percentile", "pct"] if c in df.columns), None)
    col_lo = next((c for c in ["pctranklower", "pct_rank_lower", "pctrank_lower"] if c in df.columns), None)
    col_hi = next((c for c in ["pctrankupper", "pct_rank_upper", "pctrank_upper"] if c in df.columns), None)

    print(f"  Mapped: code={col_code}, name={col_name}, ind={col_ind}, yr={col_yr}, est={col_est}, se={col_se}, pct={col_pct}, lo={col_lo}, hi={col_hi}")
    if not all([col_code, col_ind, col_yr, col_pct]):
        print("  Schema differs from standard long WGI format; check columns above.")
        return

    latest_yr = int(pd.to_numeric(df[col_yr], errors="coerce").max())
    sub = df[pd.to_numeric(df[col_yr], errors="coerce") == latest_yr].copy()
    for c in [col_est, col_se, col_pct, col_lo, col_hi]:
        if c:
            sub[c] = pd.to_numeric(sub[c], errors="coerce")

    sub["ind_clean"] = sub[col_ind].astype(str).str.strip().str.lower().str[:2]
    sub = sub[sub["ind_clean"].isin(INDS)].copy()
    print(f"  Latest year={latest_yr} | matched indicator rows={len(sub)}")

    if col_lo and col_hi:
        sub["pub_ci90_pct_width"] = sub[col_hi] - sub[col_lo]
    else:
        sub["pub_ci90_pct_width"] = np.nan

    idx_cols = [col_code, col_name] if col_name else [col_code]
    piv_pct = sub.pivot_table(index=idx_cols, columns="ind_clean", values=col_pct)
    piv_est = sub.pivot_table(index=idx_cols, columns="ind_clean", values=col_est) if col_est else None
    piv_ciw = sub.pivot_table(index=idx_cols, columns="ind_clean", values="pub_ci90_pct_width")

    res = pd.DataFrame(index=piv_pct.index)
    res["n_dims"] = piv_pct.notna().sum(axis=1)
    res["wgi_comp_pct"] = piv_pct.mean(axis=1)
    res["fitch_gov_notches"] = res["wgi_comp_pct"] * FITCH_GOV_COEF

    mean_offdiag_rho = np.nan
    if piv_est is not None and piv_est.shape[1] == 6:
        cmat = piv_est.corr().values
        mean_offdiag_rho = (cmat.sum() - 6.0) / 30.0
        print(f"  Empirical mean cross-dimension correlation ({latest_yr}): r = {mean_offdiag_rho:.3f}")

    avg_se_mult = float(np.mean(list(SE_MULT.values())))
    mean_ciw = piv_ciw.mean(axis=1)
    res["pub_ind_ci90_pct_width"] = mean_ciw
    res["fitch_ci90_notches_indep_dims"] = (mean_ciw / np.sqrt(6.0)) * FITCH_GOV_COEF
    res["fitch_ci90_notches_pub_rho50"] = (mean_ciw * np.sqrt((1 + 5 * 0.50) / 6.0)) * FITCH_GOV_COEF
    res["fitch_ci90_notches_corr_err_rho50"] = res["fitch_ci90_notches_pub_rho50"] * avg_se_mult
    if pd.notna(mean_offdiag_rho):
        res["fitch_ci90_notches_corr_err_fullrho"] = (
            mean_ciw * np.sqrt((1 + 5 * mean_offdiag_rho) / 6.0) * avg_se_mult * FITCH_GOV_COEF
        )

    res = res[res["n_dims"] == 6].reset_index()
    res.to_csv(OUT / "fitch_srm_wgi_uncertainty_panel.csv", index=False)

    print(f"\n=== 4. FITCH SRM GOVERNANCE NOTCH UNCERTAINTY (n={len(res)} economies, {latest_yr}, coef={FITCH_GOV_COEF}) ===")
    for col, label in [
        ("fitch_ci90_notches_indep_dims", "Published WGI SE (independent dims)"),
        ("fitch_ci90_notches_pub_rho50", "Published WGI SE (cross-dim r=0.50)"),
        ("fitch_ci90_notches_corr_err_rho50", "Correlated-Source SE (+57% Phase 2B, cross-dim r=0.50)"),
        ("fitch_ci90_notches_corr_err_fullrho", "Correlated-Source SE (+57% Phase 2B, full empirical r)"),
    ]:
        if col not in res.columns:
            continue
        s = res[col].dropna()
        print(f"  {label}:")
        print(f"    Median 90% CI = {s.median():.2f} notches | P75 = {s.quantile(0.75):.2f} | Max = {s.max():.2f} | "
              f">=0.50 notch: {(s >= 0.5).sum()}/{len(s)} ({(s >= 0.5).mean()*100:.1f}%) | "
              f">=1.00 notch: {(s >= 1.0).sum()}/{len(s)} ({(s >= 1.0).mean()*100:.1f}%)")

    focus = ["IND", "CHN", "BRA", "ZAF", "RUS", "IDN", "MEX", "TUR", "VNM", "PHL", "POL", "HUN", "USA", "DEU", "GBR", "JPN"]
    fsub = res[res[col_code].isin(focus)].sort_values("wgi_comp_pct", ascending=False)
    print("\n=== 5. FOCUS ECONOMIES: FITCH SRM GOVERNANCE CONTRIBUTION & 90% NOISE BAND (NOTCHES) ===")
    show = [c for c in [col_code, col_name, "wgi_comp_pct", "fitch_gov_notches", "pub_ind_ci90_pct_width",
                        "fitch_ci90_notches_pub_rho50", "fitch_ci90_notches_corr_err_rho50"] if c and c in fsub.columns]
    print(fsub[show].to_string(index=False, float_format=lambda x: f"{x:.2f}"))


if __name__ == "__main__":
    inspect_mcc_2025_2027()
    list_workspace_files()
    compute_fitch_srm_from_wgi()
