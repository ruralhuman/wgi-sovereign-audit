#!/usr/bin/env python3
"""
Phase 3 Complete Forensic Audit:
A. Verified 16-Year MCC Scorecard ConCor Hurdle Fragility (FY2012-FY2027),
   properly handling the FY2026 schema switch (concor_pass -> ctrlofcorrandacct,
   democratic_rights -> personal_freedom, 20 -> 22 indicators).
B. Global Fitch SRM Governance Notch Audit (2025 WGI data across all 6 sheets
   of archive/wgidataset_with_sourcedata-2026.xlsx) using Fitch's active
   April 27, 2026 coefficient (+0.079 notches / composite percentile point):
   1. Published vs Phase 2B correlated-error 90% CI width in Fitch notches.
   2. Scale-swap shock: WGI 2026 'governance score (0-100)' vs true empirical
      percentile rank (0-100) in Fitch notches.
   3. Exact Fitch notch translation of India's Phase 1/2 counterfactuals & vintage shifts.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ARCHIVE = Path("archive")
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)

FITCH_GOV_COEF = 0.079  # Active Fitch Sovereign Rating Criteria (27 Apr 2026, p. 8)
SE_MULT = {"va": 1.617, "pv": 1.440, "ge": 1.594, "rq": 1.592, "rl": 1.608, "cc": 1.578}
INDS = ["va", "pv", "ge", "rq", "rl", "cc"]


def run_mcc_audit():
    fy_files = sorted(ARCHIVE.rglob("fy20*.json"))
    seen, unique = set(), []
    for p in fy_files:
        if p.name not in seen:
            seen.add(p.name)
            unique.append(p)

    rows = []
    for p in unique:
        d = json.loads(p.read_text(encoding="utf-8"))
        fy = int(d["fy"])
        for cc, cdata in d["c"].items():
            fl = cdata.get("f", {})
            ind = cdata.get("i", {})
            cc_arr = ind.get("ConCor")
            if not cc_arr or cc_arr[0] is None:
                continue
            try:
                val = float(cc_arr[0])
            except (TypeError, ValueError):
                continue

            # Handle FY2012-2025 vs FY2026-2027 flag schemas cleanly
            cc_flag_key = "concor_pass" if "concor_pass" in fl else "ctrlofcorrandacct"
            rights_flag_key = "democratic_rights" if "democratic_rights" in fl else "personal_freedom"

            cc_pass = int(fl.get(cc_flag_key, 0))
            rights_pass = int(fl.get(rights_flag_key, 0))
            one_per_cat = int(fl.get("one_per_category", 1))  # Not enforced/absent in FY2026-2027
            n_pass = int(fl.get("n_passed", 0))
            n_shown = int(fl.get("n_indicators_shown", 20))
            half_req = int(np.ceil(n_shown / 2.0))
            pub_pass = int(fl.get("mcc_published_pass", 0))

            ses = cc_arr[4]
            se = float(ses[-1]) if isinstance(ses, list) and ses and ses[-1] is not None else np.nan
            z = abs(val) / se if pd.notna(se) and se > 0 else np.nan

            # Check whether ConCor alone is decisive:
            # 1) Failing ConCor (cc_pass==0): would PASS overall if ConCor flipped to 1?
            #    Note: For FY2012-2025, if one_per_category==0 solely because Ruling Justly had 0 passes,
            #    flipping ConCor fixes Ruling Justly too. Check exact category passes when present.
            if "one_per_category" in fl:
                cats = {}
                for ik, iarr in ind.items():
                    if ik in d["meta"] and iarr and len(iarr) >= 3 and iarr[2] == 1:
                        cat = d["meta"][ik].get("category", "")
                        cats[cat] = cats.get(cat, 0) + 1
                cat_ok_if_flip = (
                    cats.get("Economic Freedom", 0) >= 1
                    and cats.get("Investing in People", 0) >= 1
                    and (cats.get("Ruling Justly", 0) + 1) >= 1
                )
            else:
                cat_ok_if_flip = True

            # Note: In FY2026-2027, ctrlofcorrandacct may depend on ConCor plus/or another indicator;
            # verify directly whether cc_arr[2] == cc_pass
            cc_ind_pass = int(cc_arr[2]) if cc_arr[2] is not None else 0

            dec_fail_to_pass = (
                (cc_pass == 0)
                and (cc_ind_pass == 0)
                and (rights_pass == 1)
                and ((n_pass + 1) >= half_req)
                and cat_ok_if_flip
            )
            dec_pass_to_fail = (pub_pass == 1) and (cc_pass == 1) and (cc_ind_pass == 1)

            rows.append({
                "fy": fy, "iso2": cc, "group": cdata.get("pl"), "gni": cdata.get("gni"),
                "concor_val": val, "concor_pct": cc_arr[1], "concor_se": se, "z_to_zero": z,
                "cc_ind_pass": cc_ind_pass, "cc_hurdle_pass": cc_pass,
                "rights_pass": rights_pass, "n_passed": n_pass, "n_shown": n_shown,
                "pub_pass": pub_pass,
                "decisive_fail_to_pass": dec_fail_to_pass,
                "decisive_pass_to_fail": dec_pass_to_fail,
                "decisive_any": dec_fail_to_pass or dec_pass_to_fail,
            })

    df = pd.DataFrame(rows)
    df.to_csv(OUT / "mcc_fy2012_fy2027_verified_panel.csv", index=False)

    # Check if in FY2026-2027 cc_ind_pass ever differs from cc_hurdle_pass (ctrlofcorrandacct)
    print("=== A. MCC VERIFIED 16-YEAR CONCOR HURDLE AUDIT (FY2012-FY2027) ===")
    for fy in [2025, 2026, 2027]:
        g = df[df["fy"] == fy]
        mismatch = (g["cc_ind_pass"] != g["cc_hurdle_pass"]).sum()
        print(f"  FY{fy}: n={len(g)} | pub_pass={int(g['pub_pass'].sum())} | "
              f"cc_ind_pass != hurdle_flag mismatches={mismatch}")

    has_se = df[df["z_to_zero"].notna()]
    dec = has_se[has_se["decisive_any"]]
    rej = dec[dec["decisive_fail_to_pass"]]
    pas = dec[dec["decisive_pass_to_fail"]]

    print(f"\n  Full 16-Year Panel (n={len(has_se)} country-years with WGI SE; {int(df['pub_pass'].sum())} MCC passes):")
    print(f"    All country-years within 1.00*SE of 0:          {(has_se['z_to_zero'] < 1.0).sum()}/{len(has_se)} ({(has_se['z_to_zero'] < 1.0).mean()*100:.1f}%)")
    print(f"    All country-years within 1.64*SE of 0 (90% CI): {(has_se['z_to_zero'] < 1.64).sum()}/{len(has_se)} ({(has_se['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"    Decisive ConCor rulings (n={len(dec)}):")
    print(f"      Within published 90% CI (|val| < 1.64*SE):    {(dec['z_to_zero'] < 1.64).sum()}/{len(dec)} ({(dec['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"      -> Blocked/Rejected yet NOT sig < 0 (90% CI): {(rej['z_to_zero'] < 1.64).sum()}/{len(rej)} ({(rej['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"      -> Blocked/Rejected within 1.00*SE:           {(rej['z_to_zero'] < 1.0).sum()}/{len(rej)} ({(rej['z_to_zero'] < 1.0).mean()*100:.1f}%)")
    print(f"      -> Passed MCC yet NOT sig > 0 (90% CI):       {(pas['z_to_zero'] < 1.64).sum()}/{len(pas)} ({(pas['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"      Under Phase 2B correlated-error SE (1.578x):  {(dec['z_to_zero'] < 1.64*1.578).sum()}/{len(dec)} ({(dec['z_to_zero'] < 1.64*1.578).mean()*100:.1f}%)")
    print(f"      -> Blocked/Rejected under true 90% CI:        {(rej['z_to_zero'] < 1.64*1.578).sum()}/{len(rej)} ({(rej['z_to_zero'] < 1.64*1.578).mean()*100:.1f}%)")

    yr_rows = []
    for fy, g in has_se.groupby("fy"):
        gd = g[g["decisive_any"]]
        gr = gd[gd["decisive_fail_to_pass"]]
        yr_rows.append({
            "fy": fy, "n": len(g), "passes": int(g["pub_pass"].sum()),
            "decisive": len(gd),
            "dec_in_90ci_pct": round((gd["z_to_zero"] < 1.64).mean() * 100.0, 1) if len(gd) else np.nan,
            "rejects_in_90ci": f"{int((gr['z_to_zero'] < 1.64).sum())}/{len(gr)}" if len(gr) else "0/0",
            "rejects_in_1se": f"{int((gr['z_to_zero'] < 1.0).sum())}/{len(gr)}" if len(gr) else "0/0",
        })
    print("\n  Year-by-Year Verified Summary (FY2022-FY2027):")
    ydf = pd.DataFrame(yr_rows)
    ydf.to_csv(OUT / "mcc_yearly_verified_summary.csv", index=False)
    print(ydf[ydf["fy"] >= 2022].to_string(index=False))


def empirical_pctrank(val: float, dist: np.ndarray) -> float:
    """Standard WGI percentile rank: % strictly below + 0.5 * % equal (0 to 100)."""
    if np.isnan(val):
        return np.nan
    n = len(dist)
    below = np.sum(dist < val)
    equal = np.sum(dist == val)
    return 100.0 * (below + 0.5 * equal) / n


def run_fitch_srm_audit():
    print("\n=== B. GLOBAL FITCH SRM GOVERNANCE NOTCH AUDIT (WGI 2026 / 2025 DATA) ===")
    xl_path = ARCHIVE / "wgidataset_with_sourcedata-2026.xlsx"
    if not xl_path.exists():
        hits = list(ARCHIVE.rglob("wgidataset_with_sourcedata-2026.xlsx"))
        xl_path = hits[0]

    frames = []
    for sh in INDS:
        sdf = pd.read_excel(xl_path, sheet_name=sh)
        sdf.columns = [str(c).strip().lower() for c in sdf.columns]
        sdf = sdf[sdf["year"] == 2025].copy()
        sdf["ind"] = sh
        frames.append(sdf)

    all25 = pd.concat(frames, ignore_index=True)

    c_code = "economy (code)"
    c_name = "economy (name)"
    c_reg = "region"
    c_inc = "income classification"
    c_est = "governance estimate (approx. -2.5 to +2.5)"
    c_se = "standard error (estimate)"
    c_lo = "lower threshold (90% conf. int. estimate)"
    c_hi = "upper threshold (90% conf. int. estimate)"
    c_scr = "governance score (0-100)"

    for c in [c_est, c_se, c_lo, c_hi, c_scr]:
        all25[c] = pd.to_numeric(all25[c], errors="coerce")

    # Compute exact WGI percentile ranks & published + correlated-error 90% CI bounds in percentile rank space
    pct_records = []
    dist_by_ind = {}
    for sh in INDS:
        sub = all25[(all25["ind"] == sh) & (all25[c_est].notna())].copy()
        dist = sub[c_est].values
        dist_by_ind[sh] = dist
        mult = SE_MULT[sh]

        sub["pctrank"] = [empirical_pctrank(v, dist) for v in sub[c_est].values]
        sub["pct_lo_pub"] = [empirical_pctrank(v, dist) for v in sub[c_lo].values]
        sub["pct_hi_pub"] = [empirical_pctrank(v, dist) for v in sub[c_hi].values]
        sub["pub_ci90_pct_w"] = sub["pct_hi_pub"] - sub["pct_lo_pub"]

        # True correlated-error 90% CI in estimate space -> mapped to percentile rank space
        est_lo_true = sub[c_est].values - 1.64485 * sub[c_se].values * mult
        est_hi_true = sub[c_est].values + 1.64485 * sub[c_se].values * mult
        sub["pct_lo_true"] = [empirical_pctrank(v, dist) for v in est_lo_true]
        sub["pct_hi_true"] = [empirical_pctrank(v, dist) for v in est_hi_true]
        sub["true_ci90_pct_w"] = sub["pct_hi_true"] - sub["pct_lo_true"]

        pct_records.append(sub[[c_code, c_name, c_reg, c_inc, "ind", c_est, c_se, c_scr,
                                "pctrank", "pub_ci90_pct_w", "true_ci90_pct_w"]])

    pdf = pd.concat(pct_records, ignore_index=True)

    # Cross-dimension correlation of estimates across all countries
    piv_est = pdf.pivot_table(index=c_code, columns="ind", values=c_est)
    cmat = piv_est.corr().values
    emp_rho = (cmat.sum() - 6.0) / 30.0
    print(f"  2025 WGI empirical mean off-diagonal correlation across 6 dimensions: r = {emp_rho:.3f}")

    # Aggregate to Fitch SRM composite (simple average of 6 indicators)
    grp = pdf.groupby([c_code, c_name, c_reg, c_inc], dropna=False).agg(
        n_dims=("pctrank", "count"),
        wgi_comp_pct=("pctrank", "mean"),
        wgi_comp_score100=(c_scr, "mean"),
        mean_pub_ci90_pct_w=("pub_ci90_pct_w", "mean"),
        mean_true_ci90_pct_w=("true_ci90_pct_w", "mean"),
    ).reset_index()

    grp = grp[grp["n_dims"] == 6].copy()
    grp["fitch_notches_pctrank"] = grp["wgi_comp_pct"] * FITCH_GOV_COEF
    grp["fitch_notches_score100"] = grp["wgi_comp_score100"] * FITCH_GOV_COEF
    grp["scale_swap_diff_notches"] = grp["fitch_notches_score100"] - grp["fitch_notches_pctrank"]

    # Propagate 90% CI width to 6-dim composite under 3 cross-dimension error correlation assumptions:
    # rho_err = 0.0 (unrealistic independent), 0.50 (conservative), emp_rho (full empirical)
    for tag, rho_e in [("indep", 0.0), ("rho50", 0.50), ("fullrho", emp_rho)]:
        scale = np.sqrt((1.0 + 5.0 * rho_e) / 6.0)
        grp[f"pub_ci90_notches_{tag}"] = grp["mean_pub_ci90_pct_w"] * scale * FITCH_GOV_COEF
        grp[f"true_ci90_notches_{tag}"] = grp["mean_true_ci90_pct_w"] * scale * FITCH_GOV_COEF

    grp.to_csv(OUT / "fitch_srm_global_2025_audit.csv", index=False)

    print(f"\n  Global Fitch SRM Governance Uncertainty (n={len(grp)} full-6-dim economies, coef={FITCH_GOV_COEF}):")
    for col, lbl in [
        ("pub_ci90_notches_indep", "Published WGI SE (independent dims, lower bound)"),
        ("pub_ci90_notches_rho50", "Published WGI SE (cross-dim error r=0.50)"),
        ("true_ci90_notches_rho50", "Correlated-Source SE (Phase 2B, cross-dim r=0.50)"),
        ("true_ci90_notches_fullrho", f"Correlated-Source SE (Phase 2B, full r={emp_rho:.2f})"),
    ]:
        s = grp[col]
        print(f"    {lbl}:")
        print(f"      Median={s.median():.2f} | P75={s.quantile(0.75):.2f} | Max={s.max():.2f} notches | "
              f">=0.50n: {(s>=0.5).sum()}/{len(s)} ({(s>=0.5).mean()*100:.1f}%) | "
              f">=1.00n: {(s>=1.0).sum()}/{len(s)} ({(s>=1.0).mean()*100:.1f}%)")

    # Scale-swap shock summary (WGI 2026 0-100 score vs traditional percentile rank)
    sw = grp["scale_swap_diff_notches"]
    print(f"\n  WGI 2026 Scale-Swap Shock (if 0-100 score substituted for pctrank in Fitch SRM):")
    print(f"    Range: {sw.min():+.2f} to {sw.max():+.2f} notches | "
          f"|shift| >= 0.50 notch: {(sw.abs()>=0.5).sum()}/{len(sw)} ({(sw.abs()>=0.5).mean()*100:.1f}%) | "
          f"|shift| >= 1.00 notch: {(sw.abs()>=1.0).sum()}/{len(sw)} ({(sw.abs()>=1.0).mean()*100:.1f}%)")
    print("    Top 5 losers & gainers from Scale-Swap (0-100 score minus pctrank):")
    extr = pd.concat([grp.nsmallest(5, "scale_swap_diff_notches"), grp.nlargest(5, "scale_swap_diff_notches")])
    print(extr[[c_code, c_name, "wgi_comp_pct", "wgi_comp_score100", "scale_swap_diff_notches"]].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

    focus = ["IND", "CHN", "BRA", "ZAF", "RUS", "IDN", "MEX", "TUR", "VNM", "PHL", "POL", "HUN", "USA", "DEU", "GBR", "JPN"]
    fsub = grp[grp[c_code].isin(focus)].sort_values("wgi_comp_pct", ascending=False)
    print("\n  Focus Economies (2025 WGI -> Fitch SRM Governance Notches & 90% CI Width):")
    cols = [c_code, c_name, "wgi_comp_pct", "fitch_notches_pctrank", "pub_ci90_notches_rho50",
            "true_ci90_notches_rho50", "true_ci90_notches_fullrho", "scale_swap_diff_notches"]
    print(fsub[cols].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

    # C. Translate India's exact Phase 1/2 counterfactuals directly into Fitch SRM notches!
    print("\n=== C. INDIA PHASE 1/2 COUNTERFACTUALS -> EXACT FITCH SRM NOTCH TRANSLATION ===")
    cf_path = OUT / "india_2025_exact_counterfactuals.csv"
    if cf_path.exists():
        cf = pd.read_csv(cf_path)
        print("  india_2025_exact_counterfactuals.csv:")
        print(cf.to_string(index=False))

        # Map every estimate column in cf onto 2025 empirical global percentile ranks -> Fitch notches!
        ind_col = next((c for c in cf.columns if c.lower() in ("indicator", "ind", "dimension", "dim")), None)
        if ind_col:
            cf["ind_clean"] = cf[ind_col].astype(str).str.strip().str.lower().str[:2]
            num_cols = [c for c in cf.columns if c not in (ind_col, "ind_clean") and pd.api.types.is_numeric_dtype(cf[c])]
            # Detect estimate-scale columns (values between -3 and +3)
            est_cols = [c for c in num_cols if cf[c].abs().max() <= 3.5 and "se" not in c.lower() and "n_" not in c.lower() and "diff" not in c.lower() and "delta" not in c.lower()]
            if est_cols:
                print("\n  Translating India 2025 Counterfactual Estimates to Global Percentile Ranks & Fitch SRM Notches:")
                scen_rows = []
                for col in est_cols:
                    pcts = []
                    for _, r in cf.iterrows():
                        sh = r["ind_clean"]
                        if sh in dist_by_ind and pd.notna(r[col]):
                            pcts.append(empirical_pctrank(float(r[col]), dist_by_ind[sh]))
                    if len(pcts) == 6:
                        comp_pct = float(np.mean(pcts))
                        scen_rows.append({
                            "scenario": col,
                            "india_comp_pct": comp_pct,
                            "fitch_gov_notches": comp_pct * FITCH_GOV_COEF,
                        })
                if scen_rows:
                    sdf_out = pd.DataFrame(scen_rows)
                    base_n = sdf_out.iloc[0]["fitch_gov_notches"]
                    sdf_out["delta_notches_vs_base"] = sdf_out["fitch_gov_notches"] - base_n
                    sdf_out.to_csv(OUT / "india_2025_fitch_counterfactual_notches.csv", index=False)
                    print(sdf_out.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

    v_path = OUT / "india_vintage_2024_vs_2026.csv"
    if v_path.exists():
        vdf = pd.read_csv(v_path)
        print("\n  india_vintage_2024_vs_2026.csv (head):")
        print(vdf.head(10).to_string(index=False))


if __name__ == "__main__":
    run_mcc_audit()
    run_fitch_srm_audit()
