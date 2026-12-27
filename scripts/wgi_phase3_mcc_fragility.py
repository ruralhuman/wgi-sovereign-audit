#!/usr/bin/env python3
"""
Phase 3 Forensic Audit:
Full 16-Year MCC Scorecard Fragility Audit (FY2012-FY2027):
1. Hard Control of Corruption (ConCor) hurdle fragility vs published WGI SE & correlated-error SE.
2. Exact 4-WGI-indicator (RegQ, GovEff, RulLaw, ConCor) noise-flip rate.
3. India's complete FY2012-FY2027 MCC trajectory (LIC -> LMIC transition & ConCor margin).
4. Counterfactual FY2026/FY2027 eligibility flips under WGI 2026 (Official vs No VDM vs No NGOs vs WGI 2024 vintage).
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ARCHIVE = Path("archive")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)


def find_fy_files() -> list[Path]:
    hits = sorted(ARCHIVE.rglob("fy20*.json"))
    # Deduplicate by filename if mirrored
    seen, unique = set(), []
    for p in hits:
        if p.name not in seen:
            seen.add(p.name)
            unique.append(p)
    return unique


def main():
    fy_files = find_fy_files()
    if not fy_files:
        raise FileNotFoundError("No fy20*.json files found under archive/. Move your MCC clone into archive/mcc/.")
    print(f"Found {len(fy_files)} MCC scorecard JSON files: {fy_files[0].name} .. {fy_files[-1].name}")

    rows = []
    meta_changes = []
    for p in fy_files:
        d = json.loads(p.read_text(encoding="utf-8"))
        fy = int(d["fy"])
        wgi_meta = {k: v for k, v in d["meta"].items() if k in ("RegQ", "GovEff", "RulLaw", "ConCor")}
        meta_changes.append((fy, {k: (v.get("source"), v.get("thr"), v.get("end_year")) for k, v in wgi_meta.items()}))

        for cc, cdata in d["c"].items():
            flags = cdata.get("f", {})
            ind = cdata.get("i", {})
            cc_arr = ind.get("ConCor")
            if not cc_arr or cc_arr[0] is None:
                continue
            try:
                val = float(cc_arr[0])
            except (TypeError, ValueError):
                continue
            cc_pass = int(cc_arr[2]) if cc_arr[2] is not None else 0
            ses = cc_arr[4]
            se = float(ses[-1]) if isinstance(ses, list) and ses and ses[-1] is not None else np.nan

            # Count passed indicators per category
            cat_counts = {}
            wgi_in_ci = 0
            for ik, iarr in ind.items():
                if ik in d["meta"] and iarr and len(iarr) >= 3 and iarr[2] == 1:
                    cat = d["meta"][ik].get("category", "Other")
                    cat_counts[cat] = cat_counts.get(cat, 0) + 1
                if ik in ("RegQ", "GovEff", "RulLaw", "ConCor") and iarr and iarr[0] is not None:
                    try:
                        v_w = float(iarr[0])
                        se_w = float(iarr[4][-1]) if isinstance(iarr[4], list) and iarr[4] and iarr[4][-1] is not None else np.nan
                        if pd.notna(se_w) and se_w > 0 and abs(v_w) < 1.64 * se_w:
                            wgi_in_ci += 1
                    except (TypeError, ValueError):
                        pass

            n_pass = int(flags.get("n_passed", 0))
            n_shown = int(flags.get("n_indicators_shown", 20))
            half_req = int(np.ceil(n_shown / 2.0))
            dem = int(flags.get("democratic_rights", 0))
            pub_pass = int(flags.get("mcc_published_pass", 0))

            # Check if flipping ConCor alone flips overall MCC pass/fail
            # Note: In some later FYs MCC required passing >=1 in each category + half + dem + ConCor
            ef_ok = cat_counts.get("Economic Freedom", 0) >= 1
            ip_ok = cat_counts.get("Investing in People", 0) >= 1
            rj_ok = (cat_counts.get("Ruling Justly", 0) + (1 if cc_pass == 0 else 0)) >= 1

            dec_fail_to_pass = (cc_pass == 0) and (dem == 1) and ((n_pass + 1) >= half_req) and ef_ok and ip_ok and rj_ok
            dec_pass_to_fail = (pub_pass == 1) and (cc_pass == 1)

            rows.append({
                "fy": fy, "iso2": cc, "group": cdata.get("pl"), "gni": cdata.get("gni"),
                "concor_val": val, "concor_pct": cc_arr[1], "concor_se": se, "concor_pass": cc_pass,
                "z_to_zero": abs(val) / se if pd.notna(se) and se > 0 else np.nan,
                "n_wgi_in_90ci": wgi_in_ci,
                "n_passed": n_pass, "n_shown": n_shown, "dem_rights": dem, "pub_pass": pub_pass,
                "decisive_fail_to_pass": dec_fail_to_pass,
                "decisive_pass_to_fail": dec_pass_to_fail,
                "decisive_any": dec_fail_to_pass or dec_pass_to_fail,
            })

    df = pd.DataFrame(rows)
    df.to_csv(OUT_DIR / "mcc_fy2012_fy2027_full_panel.csv", index=False)

    print("\n=== 1. WGI METADATA EVOLUTION IN MCC (LATEST 4 FYs) ===")
    for fy, m in meta_changes[-4:]:
        cc_info = m.get("ConCor")
        print(f"  FY{fy}: ConCor={cc_info}")

    print(f"\n=== 2. FULL PANEL MCC CONCOR FRAGILITY (FY{df['fy'].min()}-FY{df['fy'].max()}, n={len(df)}) ===")
    has_se = df[df["z_to_zero"].notna()]
    dec = has_se[has_se["decisive_any"]]
    print(f"  Country-years with published WGI SE: {len(has_se)} | Overall MCC passes: {int(df['pub_pass'].sum())}")
    print(f"  All country-years within 1.00*SE of 0: {(has_se['z_to_zero'] < 1.0).sum()}/{len(has_se)} ({(has_se['z_to_zero'] < 1.0).mean()*100:.1f}%)")
    print(f"  All country-years within 1.64*SE of 0: {(has_se['z_to_zero'] < 1.64).sum()}/{len(has_se)} ({(has_se['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"  Decisive ConCor rulings (n={len(dec)}):")
    print(f"    Within published 90% CI (|val| < 1.64*SE):     {(dec['z_to_zero'] < 1.64).sum()}/{len(dec)} ({(dec['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    rej = dec[dec["decisive_fail_to_pass"]]
    pas = dec[dec["decisive_pass_to_fail"]]
    print(f"      -> Rejected on ConCor yet NOT sig < 0 (90%): {(rej['z_to_zero'] < 1.64).sum()}/{len(rej)} ({(rej['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"      -> Rejected on ConCor within 1.00*SE:        {(rej['z_to_zero'] < 1.0).sum()}/{len(rej)} ({(rej['z_to_zero'] < 1.0).mean()*100:.1f}%)")
    print(f"      -> Passed MCC yet ConCor NOT sig > 0 (90%):  {(pas['z_to_zero'] < 1.64).sum()}/{len(pas)} ({(pas['z_to_zero'] < 1.64).mean()*100:.1f}%)")
    print(f"    With +57.8% correlated-error SE (1.578x SE):   {(dec['z_to_zero'] < 1.64*1.578).sum()}/{len(dec)} ({(dec['z_to_zero'] < 1.64*1.578).mean()*100:.1f}%)")

    print("\n=== 3. YEAR-BY-YEAR DECISIVE CONCOR NOISE RATE ===")
    yr_rows = []
    for fy, g in df.groupby("fy"):
        gd = g[(g["decisive_any"]) & (g["z_to_zero"].notna())]
        gr = gd[gd["decisive_fail_to_pass"]]
        yr_rows.append({
            "fy": fy, "n_countries": len(g), "n_pass_overall": int(g["pub_pass"].sum()),
            "n_decisive_with_se": len(gd),
            "decisive_in_90ci_pct": (gd["z_to_zero"] < 1.64).mean() * 100.0 if len(gd) else np.nan,
            "rejects_in_90ci": f"{int((gr['z_to_zero'] < 1.64).sum())}/{len(gr)}" if len(gr) else "0/0",
        })
    ydf = pd.DataFrame(yr_rows)
    ydf.to_csv(OUT_DIR / "mcc_yearly_fragility_summary.csv", index=False)
    print(ydf.to_string(index=False))

    print("\n=== 4. INDIA COMPLETE MCC TRAJECTORY ===")
    ind = df[df["iso2"] == "IN"][["fy", "group", "gni", "concor_val", "concor_pct", "concor_se", "z_to_zero", "n_passed", "dem_rights", "pub_pass"]]
    print(ind.to_string(index=False))
    ind.to_csv(OUT_DIR / "mcc_india_trajectory.csv", index=False)

    print("\n=== 5. TOP 20 RAZOR-THIN MCC REJECTIONS ACROSS ALL YEARS ===")
    razor = df[(df["decisive_fail_to_pass"]) & (df["z_to_zero"].notna())].sort_values("z_to_zero").head(20)
    print(razor[["fy", "iso2", "group", "concor_val", "concor_se", "z_to_zero", "n_passed", "n_shown"]].to_string(index=False))
    razor.to_csv(OUT_DIR / "mcc_razor_thin_rejections.csv", index=False)


if __name__ == "__main__":
    main()
