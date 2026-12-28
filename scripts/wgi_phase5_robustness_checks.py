#!/usr/bin/env python3
"""
WGI 2026 Sovereign Audit — Phase 5: Referee-Proof Econometric Robustness Suite (v2.1)

Directly tests and quantifies the four sharpest econometric critiques of White Paper v2.0
against the official World Bank WGI 2026 primary Excel archives:

  CHECK 1 — Standardized Implied-Signal & Pillar-Balanced Equal Weighting
            Eliminates raw 0-1 scale-offset and unbalanced-panel composition bias by
            equal-weighting UCM-standardized implied signals z_ck = (y_ck - alpha_k)/beta_k,
            Winsorized implied signals (|z| <= 3.0), and 4-pillar-balanced averages.

  CHECK 2 — Exact Bayesian MSE Decomposition of SE Inflation (2025)
            Uses the exact UCM identity MSE = (1 - sum(w))^2 + w^T Sigma w to separate:
              (a) 2025 diagonal-only variance vs. pooled 1996-2025 sigma_k^2
              (b) Pure off-diagonal positive correlation (pooled sigma_k locked on diagonal)
              (c) Ultra-conservative within-pillar-only positive correlation
              (d) Leave-Two-Out (L2O) debiased empirical covariance (PSD-projected + 20% shrinkage)

  CHECK 3 — Direct Empirical Cross-Dimension Error Correlation & Fitch SRM Noise Bands
            Estimates actual cross-dimension composite error correlation directly from 2025
            source residuals (both Same-Provider-Only and Full Cross-Dimension), rather than
            using governance score correlation (r = 0.819) as a proxy, and propagates into
            Fitch's active April 27, 2026 SRM (+0.079 notches/pct pt, n = 206).

  CHECK 4 — General-Equilibrium Global "No NGO" Counterfactual (All 206 Sovereigns)
            Drops NGO_Expert sources simultaneously across ALL economies worldwide, re-estimates
            UCM globally, re-ranks all 206 economies (mid_nm1), and compares India's general-
            equilibrium Fitch SRM notch shift against the partial-equilibrium +0.613n result.

Outputs written to ./outputs/:
  - robustness_check1_standardized_equal_weight.csv
  - robustness_check1_india_detail.csv
  - robustness_check2_se_decomposition.csv
  - robustness_check3_cross_dim_error_corr.csv
  - robustness_check3_fitch_srm_empirical_noise.csv
  - robustness_check4_global_no_ngo_ge.csv
  - robustness_v21_summary.md

Usage:
    cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
    source .venv/bin/activate
    python3 scripts/wgi_phase5_robustness_checks.py
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(".")
ARCH_DIR = ROOT / "archive"
OUT_DIR = ROOT / "outputs"
OUT_DIR.mkdir(exist_ok=True)

DATA_XLSX = ARCH_DIR / "wgidataset_with_sourcedata-2026.xlsx"
PARAM_XLSX = ARCH_DIR / "wgiparameterestimates-2026.xlsx"
FITCH_COEF = 0.079  # Active Fitch Master Criteria (27 Apr 2026, pp. 8, 27)
Z90 = 1.6448536269514722
DIMS = ["va", "pv", "ge", "rq", "rl", "cc"]
DIM_LABELS = {
    "va": "Voice & Accountability (VA)",
    "pv": "Political Stability (PV)",
    "ge": "Government Effectiveness (GE)",
    "rq": "Regulatory Quality (RQ)",
    "rl": "Rule of Law (RL)",
    "cc": "Control of Corruption (CC)",
}

# Canonical mutually exclusive source-pillar taxonomy matching Phase 1-2 audit
SOURCE_PILLARS = {
    # NGO / Advocacy / Think-Tank Experts
    "BTI": "NGO_Expert", "FRH": "NGO_Expert", "GII": "NGO_Expert", "HER": "NGO_Expert",
    "HRM": "NGO_Expert", "HUM": "NGO_Expert", "OBI": "NGO_Expert", "RSF": "NGO_Expert",
    "VDM": "NGO_Expert", "WJP": "NGO_Expert", "FHT": "NGO_Expert", "CJA": "NGO_Expert",
    "CIR": "NGO_Expert", "PTS": "NGO_Expert", "TI": "NGO_Expert", "GWP_NGO": "NGO_Expert",
    # Commercial Country-Risk & Business Intelligence Agencies
    "EIU": "Commercial_Expert", "PRS": "Commercial_Expert", "WMO": "Commercial_Expert",
    "DRI": "Commercial_Expert", "SGP": "Commercial_Expert", "BER": "Commercial_Expert",
    "IJT": "Commercial_Expert", "MIG": "Commercial_Expert", "QCA": "Commercial_Expert",
    # Citizen & Enterprise Surveys
    "AFR": "Survey", "AMB": "Survey", "ASB": "Survey", "LBO": "Survey",
    "GWP": "Survey", "GCS": "Survey", "WCY": "Survey", "WBS": "Survey",
    "VAB": "Survey", "BEO": "Survey", "BEE": "Survey", "GALLUP": "Survey",
    # Public / Multilateral Development Banks & International Organizations
    "ADB": "IO_Expert", "AFD": "IO_Expert", "EBR": "IO_Expert", "IFD": "IO_Expert",
    "IPD": "IO_Expert", "PIA": "IO_Expert", "ASD": "IO_Expert", "CPIA": "IO_Expert",
    "IDA": "IO_Expert", "UN": "IO_Expert", "TRA": "IO_Expert",
}


def load_source_pillar_map() -> dict[str, str]:
    """Augment canonical source-pillar map with any verified mappings in outputs/."""
    pmap = dict(SOURCE_PILLARS)
    ref = OUT_DIR / "india_2025_source_weights_detail.csv"
    if ref.exists():
        try:
            df = pd.read_csv(ref)
            if {"source", "group"}.issubset(df.columns):
                for src, grp in zip(df["source"], df["group"]):
                    pmap[str(src).strip().upper()] = str(grp).strip()
        except Exception:
            pass
    return pmap


def mid_nm1_pctrank(values: pd.Series) -> pd.Series:
    """Calibrated WGI legacy percentile rank formula (MAE = 0.0298 pp vs. WGI 2024 pctrank)."""
    s = pd.to_numeric(values, errors="coerce")
    valid = s.dropna()
    n = len(valid)
    if n <= 1:
        return pd.Series(np.nan, index=values.index)
    arr = valid.to_numpy()
    # Vectorized mid-rank: 100 * (count(<x) + 0.5*(count(==x) - 1)) / (n - 1)
    sorted_arr = np.sort(arr)
    below = np.searchsorted(sorted_arr, arr, side="left")
    above_eq = np.searchsorted(sorted_arr, arr, side="right")
    equal = above_eq - below
    pct = 100.0 * (below + 0.5 * (equal - 1.0)) / (n - 1.0)
    out = pd.Series(np.nan, index=values.index, dtype=float)
    out.loc[valid.index] = pct
    return out


def nearest_psd(mat: np.ndarray, floor: float = 1e-8) -> np.ndarray:
    """Project symmetric matrix onto nearest positive-semidefinite cone."""
    sym = 0.5 * (mat + mat.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    eigvals_clipped = np.maximum(eigvals, floor)
    return eigvecs @ np.diag(eigvals_clipped) @ eigvecs.T


# ---------------------------------------------------------------------------
# Adaptive WGI 2026 Excel Ingestion (handles sheet/column naming variations)
# ---------------------------------------------------------------------------
def _strip_dim_suffix(src: str, dim: str) -> str:
    u = str(src).strip().upper()
    d = str(dim).strip().upper()
    if len(u) > len(d) + 1 and u.endswith(d):
        return u[:-len(d)]
    return u


def _norm_col(c: str) -> str:
    return str(c).strip().lower().replace("\n", " ")


def load_wgi2026_parameters(path: Path) -> pd.DataFrame:
    """
    Load WGI 2026 UCM parameters (alpha, beta, sigma) per (dimension, source).
    Supports both single-sheet long format and multi-sheet per-dimension format.
    """
    if not path.exists():
        raise FileNotFoundError(f"Missing WGI 2026 parameter workbook: {path}")
    xl = pd.ExcelFile(path)
    frames = []

    for sheet in xl.sheet_names:
        raw = pd.read_excel(path, sheet_name=sheet)
        if raw.empty:
            continue
        # Detect header row if first few rows are title banners
        df = raw.copy()
        cols_norm = [_norm_col(c) for c in df.columns]
        if not any("alpha" in c or "sigma" in c for c in cols_norm):
            for r_idx in range(min(8, len(raw))):
                row_vals = [_norm_col(v) for v in raw.iloc[r_idx].tolist()]
                if any("alpha" in v for v in row_vals) and any("sigma" in v for v in row_vals):
                    df = raw.iloc[r_idx + 1:].copy()
                    df.columns = raw.iloc[r_idx].tolist()
                    cols_norm = [_norm_col(c) for c in df.columns]
                    break

        col_map = {}
        for orig, nc in zip(df.columns, cols_norm):
            if nc in {"code", "source", "source_code", "src", "source code", "datasource"} or (
                "source" in nc and "name" not in nc and "type" not in nc and "desc" not in nc
            ):
                col_map.setdefault("source", orig)
            elif nc in {"indicator", "dimension", "dim", "wgi", "gov"} or "indicator" in nc:
                col_map.setdefault("dimension", orig)
            elif "alpha" in nc or nc in {"a", "a_k"}:
                col_map.setdefault("alpha", orig)
            elif "beta" in nc or nc in {"b", "b_k"}:
                col_map.setdefault("beta", orig)
            elif "sigma" in nc or "sd" == nc or "std" in nc:
                col_map.setdefault("sigma", orig)
            elif "year" in nc:
                col_map.setdefault("year", orig)

        if {"source", "alpha", "beta", "sigma"}.issubset(col_map.keys()):
            sub = pd.DataFrame({
                "source": df[col_map["source"]].astype(str).str.strip().str.upper(),
                "alpha": pd.to_numeric(df[col_map["alpha"]], errors="coerce"),
                "beta": pd.to_numeric(df[col_map["beta"]], errors="coerce"),
                "sigma": pd.to_numeric(df[col_map["sigma"]], errors="coerce"),
            })
            if "dimension" in col_map:
                sub["dimension"] = df[col_map["dimension"]].astype(str).str.strip().str.lower().str[:2]
            else:
                # Infer dimension from sheet name
                sn = sheet.strip().lower()
                inferred = next((d for d in DIMS if d in sn), None)
                if inferred is None:
                    continue
                sub["dimension"] = inferred
            if "year" in col_map:
                sub["year"] = pd.to_numeric(df[col_map["year"]], errors="coerce")
                # Keep 2025 or time-invariant rows
                if (sub["year"] == 2025).any():
                    sub = sub[sub["year"] == 2025]
            sub = sub.dropna(subset=["alpha", "beta", "sigma"])
            sub = sub[sub["dimension"].isin(DIMS)]
            # Keep 2-5 char alphabetic source codes
            sub = sub[sub["source"].str.match(r"^[A-Z]{2,5}$")]
            frames.append(sub[["dimension", "source", "alpha", "beta", "sigma"]])

    if not frames:
        raise RuntimeError(
            f"Could not parse alpha/beta/sigma from {path}. Sheets found: {xl.sheet_names}. "
            f"First sheet columns: {list(xl.parse(xl.sheet_names[0]).columns)}"
        )
    params = pd.concat(frames, ignore_index=True).drop_duplicates(subset=["dimension", "source"], keep="last")
    # Guard against sigma^2 vs sigma if values look suspiciously tiny or if column was named variance
    params["dimension"] = params["dimension"].astype(str).str.strip().str.lower().str[:2]
    params["source"] = params["source"].astype(str).str.strip().str.upper().str.replace("_MEAN", "", regex=False).str.replace(" MEAN", "", regex=False)
    print("[DEBUG] params dims:", params["dimension"].value_counts().to_dict(), "sample srcs:", sorted(params["source"].unique())[:10])
    return params


def load_wgi2026_sourcedata_2025(path: Path, valid_sources: set[str]) -> tuple[pd.DataFrame, list[str]]:
    if not path.exists():
        raise FileNotFoundError(f"Missing WGI 2026 source dataset workbook: {path}")
    xl = pd.ExcelFile(path)
    frames = []
    all_src_cols = set()

    for sheet in xl.sheet_names:
        sn = sheet.strip().lower()
        inferred_dim = next((d for d in DIMS if sn == d or sn.startswith(d + "_")), None)
        raw = pd.read_excel(path, sheet_name=sheet)
        if raw.empty:
            continue

        df = raw.copy()
        cols_norm = [_norm_col(c) for c in df.columns]
        if not any("year" == c or "estimate" in c for c in cols_norm):
            for r_idx in range(min(10, len(raw))):
                row_vals = [_norm_col(v) for v in raw.iloc[r_idx].tolist()]
                if any(v == "year" for v in row_vals) and any("est" in v for v in row_vals):
                    df = raw.iloc[r_idx + 1:].copy()
                    df.columns = raw.iloc[r_idx].tolist()
                    cols_norm = [_norm_col(c) for c in df.columns]
                    break

        col_map = {}
        for orig, nc in zip(df.columns, cols_norm):
            if nc in {"code", "economy (code)", "economy_code", "iso3", "wbcode", "countrycode"}:
                col_map.setdefault("code", orig)
            elif nc in {"countryname", "economy (name)", "economy_name", "country", "name"}:
                col_map.setdefault("name", orig)
            elif nc in {"indicator", "dimension", "dim", "governance dimension"}:
                col_map.setdefault("dimension", orig)
            elif nc == "year":
                col_map.setdefault("year", orig)
            elif nc.startswith("governance estimate") or nc in {"estimate", "est"}:
                col_map.setdefault("estimate", orig)
            elif nc in {"standard error (estimate)", "stddev", "se", "std_err", "stderr"}:
                col_map.setdefault("stddev", orig)

        if not {"code", "year", "estimate", "stddev"}.issubset(col_map.keys()):
            continue
        if "dimension" not in col_map and inferred_dim is None:
            continue

        df = df.copy()
        df["_year"] = pd.to_numeric(df[col_map["year"]], errors="coerce")
        df25 = df[df["_year"] == 2025].copy()
        if df25.empty:
            max_yr = int(df["_year"].dropna().max())
            df25 = df[df["_year"] == max_yr].copy()

        sub = pd.DataFrame({
            "code": df25[col_map["code"]].astype(str).str.strip().str.upper(),
            "name": df25[col_map["name"]].astype(str).str.strip() if "name" in col_map else df25[col_map["code"]].astype(str),
            "dimension": inferred_dim if inferred_dim else df25[col_map["dimension"]].astype(str).str.strip().str.lower().str[:2],
            "estimate": pd.to_numeric(df25[col_map["estimate"]], errors="coerce"),
            "stddev": pd.to_numeric(df25[col_map["stddev"]], errors="coerce"),
        })
        sub = sub[sub["dimension"].isin(DIMS)].copy()

        valid_upper = {str(v).strip().upper() for v in valid_sources}
        sheet_means = {}
        for orig in df25.columns:
            parts = str(orig).strip().rsplit(" ", 1)
            if len(parts) == 2 and parts[1].strip().lower() == "mean":
                code = parts[0].strip().upper()
                sheet_means[code] = orig
        matched_codes = [c for c in sorted(sheet_means) if c in valid_upper]
        if not matched_codes:
            matched_codes = sorted(sheet_means)
        for code in matched_codes:
            if code not in sub.columns:
                sub[code] = pd.to_numeric(df25[sheet_means[code]], errors="coerce").values
                all_src_cols.add(code)

        frames.append(sub)

    if not frames or len(all_src_cols) < 1:
        sample = pd.read_excel(path, sheet_name=xl.sheet_names[0], nrows=5)
        raise RuntimeError(f"Parsed {len(frames)} sheets, {len(all_src_cols)} sources. First sheet cols: {list(sample.columns)[:25]}")

    out = pd.concat(frames, ignore_index=True)
    print(f"[INFO] Loaded {len(out):,} rows across {out['dimension'].nunique()} dimension sheets ({len(all_src_cols)} matched sources)")
    return out, sorted(all_src_cols)


# ---------------------------------------------------------------------------
# CHECK 1: Standardized Implied-Signal & Pillar-Balanced Equal Weighting
# ---------------------------------------------------------------------------
def run_check1_equal_weight(df25: pd.DataFrame, params: pd.DataFrame, pmap: dict[str, str]):
    print("\n=== CHECK 1: STANDARDIZED IMPLIED-SIGNAL & PILLAR-BALANCED EQUAL WEIGHTING (2025) ===")
    summary_rows = []
    india_rows = []

    for dim in DIMS:
        sub = df25[df25["dimension"] == dim].dropna(subset=["estimate"]).copy().reset_index(drop=True)
        pdim = params[params["dimension"].astype(str).str.strip().str.lower().str[:2] == dim].assign(_s=lambda d: [_strip_dim_suffix(x, dim) for x in d["source"]]).drop_duplicates("_s").set_index("_s")
        pdim.index = pdim.index.astype(str).str.strip().str.upper()
        avail_srcs = [s for s in pdim.index if s in sub.columns and sub[s].notna().sum() > 0]

        # Compute implied signal matrix Z_ck = (y_ck - alpha_k) / beta_k and UCM exact reconstruction
        Z = pd.DataFrame(index=sub.index, columns=avail_srcs, dtype=float)
        Y_raw = pd.DataFrame(index=sub.index, columns=avail_srcs, dtype=float)
        sigmas = pd.Series(dtype=float)

        for s in avail_srcs:
            a, b, sig = float(pdim.loc[s, "alpha"]), float(pdim.loc[s, "beta"]), float(pdim.loc[s, "sigma"])
            if abs(b) < 1e-12 or sig <= 0:
                continue
            Y_raw[s] = sub[s].astype(float)
            Z[s] = (sub[s].astype(float) - a) / b
            sigmas[s] = sig

        avail_srcs = list(sigmas.index)
        Z = Z[avail_srcs]
        Y_raw = Y_raw[avail_srcs]

        # Replicate UCM check: g_hat = sum((z_k / sig_k^2)) / (1 + sum(1 / sig_k^2))
        inv_var = 1.0 / (sigmas ** 2)
        num = (Z.fillna(0.0) * (Z.notna().astype(float) * inv_var)).sum(axis=1)
        den = 1.0 + (Z.notna().astype(float) * inv_var).sum(axis=1)
        g_ucm_rec = num / den
        rec_mae = float((g_ucm_rec - sub["estimate"]).abs().mean())

        # Five composite estimators:
        # 1. Official UCM estimate
        pct_off = mid_nm1_pctrank(sub["estimate"])
        if not avail_srcs:
            print(f"  [WARN] {dim}: 0 matched sources in pdim; cols sample={list(sub.columns[:12])}"); continue
        # 2. Raw 0-1 Equal Weight (Phase 2A benchmark)
        raw_ew = Y_raw.mean(axis=1, skipna=True)
        pct_raw_ew = mid_nm1_pctrank(raw_ew)
        # 3. Standardized Implied-Signal Equal Weight (apples-to-apples scale!)
        z_ew = Z.mean(axis=1, skipna=True)
        pct_z_ew = mid_nm1_pctrank(z_ew)
        # 4. Winsorized Implied-Signal Equal Weight (clip |z| <= 3.0)
        z_win = Z.clip(lower=-3.0, upper=3.0).mean(axis=1, skipna=True)
        pct_z_win = mid_nm1_pctrank(z_win)
        # 5. Pillar-Balanced Equal Weight (average within each of 4 pillars, then equal-weight pillars)
        pillar_means = {}
        for grp in ["NGO_Expert", "Commercial_Expert", "Survey", "IO_Expert"]:
            g_srcs = [s for s in avail_srcs if pmap.get(s, "Other") == grp]
            if g_srcs:
                pillar_means[grp] = Z[g_srcs].mean(axis=1, skipna=True)
        pil_df = pd.DataFrame(pillar_means, index=sub.index)
        z_pil = pil_df.mean(axis=1, skipna=True)
        pct_z_pil = mid_nm1_pctrank(z_pil)

        # India row
        ind_mask = sub["code"] == "IND"
        ind_idx = sub[ind_mask].index[0] if ind_mask.any() else None

        for label, est_s, pct_s in [
            ("Raw_0_1_EW", raw_ew, pct_raw_ew),
            ("Std_Implied_Signal_EW", z_ew, pct_z_ew),
            ("Winsorized_Implied_EW", z_win, pct_z_win),
            ("Pillar_Balanced_EW", z_pil, pct_z_pil),
        ]:
            diff = (pct_s - pct_off).dropna()
            abs_diff = diff.abs()
            valid = pd.DataFrame({"off": pct_off, "alt": pct_s, "off_e": sub["estimate"], "alt_e": est_s}).dropna()
            r_est = float(valid["off_e"].corr(valid["alt_e"]))
            r_pct = float(valid["off"].corr(valid["alt"]))
            rho_s = float(valid["off"].corr(valid["alt"], method="spearman"))
            ind_shift = float(pct_s.loc[ind_idx] - pct_off.loc[ind_idx]) if ind_idx is not None else np.nan

            summary_rows.append({
                "dimension": dim,
                "scheme": label,
                "n_economies": len(valid),
                "ucm_replication_mae": round(rec_mae, 5),
                "pearson_r_est": round(r_est, 4),
                "pearson_r_pct": round(r_pct, 4),
                "spearman_rho": round(rho_s, 4),
                "median_abs_shift_pp": round(float(abs_diff.median()), 2),
                "p90_abs_shift_pp": round(float(abs_diff.quantile(0.90)), 2),
                "p95_abs_shift_pp": round(float(abs_diff.quantile(0.95)), 2),
                "pct_ge_5pp": round(100.0 * float((abs_diff >= 5.0).mean()), 1),
                "pct_ge_10pp": round(100.0 * float((abs_diff >= 10.0).mean()), 1),
                "india_shift_pp": round(ind_shift, 2),
                "india_fitch_notches": round(ind_shift * FITCH_COEF, 3),
            })

        if ind_idx is not None:
            india_rows.append({
                "dimension": dim,
                "official_pct": round(float(pct_off.loc[ind_idx]), 2),
                "raw_ew_shift_pp": round(float(pct_raw_ew.loc[ind_idx] - pct_off.loc[ind_idx]), 2),
                "std_z_ew_shift_pp": round(float(pct_z_ew.loc[ind_idx] - pct_off.loc[ind_idx]), 2),
                "winsor_z_ew_shift_pp": round(float(pct_z_win.loc[ind_idx] - pct_off.loc[ind_idx]), 2),
                "pillar_bal_shift_pp": round(float(pct_z_pil.loc[ind_idx] - pct_off.loc[ind_idx]), 2),
            })

    df_sum = pd.DataFrame(summary_rows)
    df_ind = pd.DataFrame(india_rows)
    # Add 6-dim composite mean row for India
    mean_row = {"dimension": "6DIM_MEAN"}
    for c in df_ind.columns[1:]:
        mean_row[c] = round(float(df_ind[c].mean()), 2)
    df_ind = pd.concat([df_ind, pd.DataFrame([mean_row])], ignore_index=True)

    df_sum.to_csv(OUT_DIR / "robustness_check1_standardized_equal_weight.csv", index=False)
    df_ind.to_csv(OUT_DIR / "robustness_check1_india_detail.csv", index=False)

    if not summary_rows:
        raise RuntimeError("Check 1 produced 0 rows; check [DEBUG] params output above.")
    for sc in ["Raw_0_1_EW", "Std_Implied_Signal_EW", "Winsorized_Implied_EW", "Pillar_Balanced_EW"]:
        ss = df_sum[df_sum["scheme"] == sc]
        va_row = ss[ss["dimension"] == "va"].iloc[0]
        ind_avg = float(ss["india_shift_pp"].mean())
        print(
            f"  [{sc:22s}] VA r_pct={va_row['pearson_r_pct']:.3f} (P95={va_row['p95_abs_shift_pp']:.1f} pp) | "
            f"6-dim mean P95={ss['p95_abs_shift_pp'].mean():.1f} pp | "
            f"India 6-dim shift={ind_avg:+.2f} pp ({ind_avg * FITCH_COEF:+.3f} Fitch notches)"
        )
    return df_sum, df_ind


# ---------------------------------------------------------------------------
# CHECK 2: Exact Bayesian MSE Decomposition of SE Inflation (2025)
# ---------------------------------------------------------------------------
def run_check2_se_decomposition(df25: pd.DataFrame, params: pd.DataFrame, pmap: dict[str, str]):
    print("\n=== CHECK 2: EXACT BAYESIAN MSE DECOMPOSITION OF SE INFLATION (2025) ===")
    rows = []
    # Also store per-dimension residuals & weights for Check 3!
    dim_store = {}

    for dim in DIMS:
        sub = df25[df25["dimension"] == dim].dropna(subset=["estimate", "stddev"]).copy().reset_index(drop=True)
        pdim_sub = params[params["dimension"].astype(str).str.strip().str.lower().str[:2] == dim].copy()
        pdim_sub["source"] = [_strip_dim_suffix(x, dim) for x in pdim_sub["source"]]
        pdim = pdim_sub.drop_duplicates("source").set_index("source")
        sub_cols_upper = {str(c).strip().upper(): c for c in sub.columns}
        avail_srcs = [src for src in pdim.index if src in sub_cols_upper and sub[sub_cols_upper[src]].notna().sum() > 0]
        if not avail_srcs and dim == "va":
            print("  [DEBUG] pdim dims:", params["dimension"].unique(), "srcs:", list(pdim.index[:10]))

        Z = pd.DataFrame(index=sub.index, columns=avail_srcs, dtype=float)
        sigmas = {}
        for s in avail_srcs:
            a, b, sig = float(pdim.loc[s, "alpha"]), float(pdim.loc[s, "beta"]), float(pdim.loc[s, "sigma"])
            if abs(b) < 1e-12 or sig <= 0:
                continue
            Z[s] = (sub[s].astype(float) - a) / b
            sigmas[s] = sig
        avail_srcs = list(sigmas.keys())
        Z = Z[avail_srcs]
        sig_vec = pd.Series(sigmas)

        # Standard residuals res_ck = z_ck - g_hat_c
        RES = Z.sub(sub["estimate"], axis=0)
        emp_corr = RES.corr(min_periods=20).fillna(0.0)
        C_emp = emp_corr.to_numpy(copy=True)
        np.fill_diagonal(C_emp, 1.0)
        emp_sd25 = RES.std(axis=0, ddof=1).fillna(sig_vec)

        # Pairwise Leave-Two-Out (L2O) Debiased Covariance Matrix S_l2o
        K = len(avail_srcs)
        S_l2o = np.zeros((K, K))
        inv_v = (1.0 / (sig_vec ** 2)).to_numpy()
        Z_mat = Z.to_numpy()
        obs_mat = ~np.isnan(Z_mat)

        # Precompute total precision and weighted sum per country
        Z_zero = np.where(obs_mat, Z_mat, 0.0)
        P_tot = obs_mat @ inv_v
        N_tot = (Z_zero * obs_mat) @ inv_v

        for k in range(K):
            # LOO excluding k
            valid_k = obs_mat[:, k]
            P_mk = P_tot[valid_k] - inv_v[k]
            valid_k2 = P_mk > 1e-9
            if valid_k2.sum() >= 20:
                g_mk = (N_tot[valid_k][valid_k2] - Z_zero[valid_k, k][valid_k2] * inv_v[k]) / (1.0 + P_mk[valid_k2])
                se2_mk = 1.0 / (1.0 + P_mk[valid_k2])
                diff_k = Z_mat[valid_k, k][valid_k2] - g_mk
                S_l2o[k, k] = max(float(np.var(diff_k, ddof=1) - np.mean(se2_mk)), (0.25 * sig_vec.iloc[k]) ** 2)
            else:
                S_l2o[k, k] = sig_vec.iloc[k] ** 2

        for k in range(K):
            for m in range(k + 1, K):
                both = obs_mat[:, k] & obs_mat[:, m]
                if both.sum() >= 25:
                    P_mkm = P_tot[both] - inv_v[k] - inv_v[m]
                    ok = P_mkm > 1e-9
                    if ok.sum() >= 25:
                        g_mkm = (
                            N_tot[both][ok]
                            - Z_zero[both, k][ok] * inv_v[k]
                            - Z_zero[both, m][ok] * inv_v[m]
                        ) / (1.0 + P_mkm[ok])
                        se2_mkm = 1.0 / (1.0 + P_mkm[ok])
                        dk = Z_mat[both, k][ok] - g_mkm
                        dm = Z_mat[both, m][ok] - g_mkm
                        cov_km = float(np.cov(dk, dm, ddof=1)[0, 1] - np.mean(se2_mkm))
                        S_l2o[k, m] = cov_km
                        S_l2o[m, k] = cov_km

        S_l2o_psd = nearest_psd(S_l2o, floor=1e-6)
        # 20% Ledoit-Wolf shrinkage toward diagonal
        S_l2o_shrunk = 0.80 * S_l2o_psd + 0.20 * np.diag(np.diag(S_l2o_psd))

        # Construct covariance matrices in source-index order:
        sig_arr = sig_vec.to_numpy()
        sd25_arr = emp_sd25.to_numpy()
        C_pos = np.maximum(C_emp, 0.0)
        np.fill_diagonal(C_pos, 1.0)

        # Within-pillar positive correlation only
        pillars = [pmap.get(s, "Other") for s in avail_srcs]
        C_within = np.eye(K)
        for i in range(K):
            for j in range(K):
                if i != j and pillars[i] == pillars[j] and C_emp[i, j] > 0:
                    C_within[i, j] = C_emp[i, j]

        S_pub = np.diag(sig_arr ** 2)
        S_diag25 = np.diag(sd25_arr ** 2)
        S_offdiag_pos = np.outer(sig_arr, sig_arr) * C_pos
        S_within_pil = np.outer(sig_arr, sig_arr) * C_within

        # Evaluate exact Bayesian MSE per country: MSE = (1 - sum(w))^2 + w^T Sigma w
        ratios = {k: [] for k in ["diag25_only", "within_pillar_pos", "offdiag_pos_pooled", "l2o_debiased_psd", "l2o_debiased_shrunk20"]}
        ind_ratios = {}

        for idx in range(len(sub)):
            mask = obs_mat[idx]
            if mask.sum() == 0:
                continue
            iv = inv_v[mask]
            P_c = float(iv.sum())
            w_c = iv / (1.0 + P_c)
            prior_term = (1.0 - w_c.sum()) ** 2
            se_pub_c = np.sqrt(prior_term + float(w_c @ S_pub[np.ix_(mask, mask)] @ w_c))

            for key, S_mat in [
                ("diag25_only", S_diag25),
                ("within_pillar_pos", S_within_pil),
                ("offdiag_pos_pooled", S_offdiag_pos),
                ("l2o_debiased_psd", S_l2o_psd),
                ("l2o_debiased_shrunk20", S_l2o_shrunk),
            ]:
                mse_c = prior_term + float(w_c @ S_mat[np.ix_(mask, mask)] @ w_c)
                rat = np.sqrt(max(mse_c, 1e-12)) / se_pub_c
                ratios[key].append(rat)
                if sub.loc[idx, "code"] == "IND":
                    ind_ratios[key] = rat

        row = {
            "dimension": dim,
            "n_sources": K,
            "n_economies": len(sub),
            "med_mult_diag25_only": round(float(np.median(ratios["diag25_only"])), 3),
            "med_mult_within_pillar_pos": round(float(np.median(ratios["within_pillar_pos"])), 3),
            "med_mult_offdiag_pos_pooled": round(float(np.median(ratios["offdiag_pos_pooled"])), 3),
            "med_mult_l2o_debiased_psd": round(float(np.median(ratios["l2o_debiased_psd"])), 3),
            "med_mult_l2o_shrunk20": round(float(np.median(ratios["l2o_debiased_shrunk20"])), 3),
            "india_mult_diag25_only": round(float(ind_ratios.get("diag25_only", np.nan)), 3),
            "india_mult_within_pillar_pos": round(float(ind_ratios.get("within_pillar_pos", np.nan)), 3),
            "india_mult_offdiag_pos_pooled": round(float(ind_ratios.get("offdiag_pos_pooled", np.nan)), 3),
            "india_mult_l2o_debiased_psd": round(float(ind_ratios.get("l2o_debiased_psd", np.nan)), 3),
        }
        rows.append(row)
        print(
            f"  [{dim.upper()}] diag25={row['med_mult_diag25_only']:.3f}x | "
            f"within-pillar={row['med_mult_within_pillar_pos']:.3f}x | "
            f"pure-offdiag(+)={row['med_mult_offdiag_pos_pooled']:.3f}x | "
            f"L2O-debiased={row['med_mult_l2o_debiased_psd']:.3f}x (shrunk20={row['med_mult_l2o_shrunk20']:.3f}x)"
        )

        # Store for Check 3
        RES_indexed = RES.copy()
        RES_indexed.index = sub["code"].values
        dim_store[dim] = {
            "sub": sub.set_index("code"),
            "RES": RES_indexed,
            "sigmas": sig_vec,
            "S_offdiag_pos": pd.DataFrame(S_offdiag_pos, index=avail_srcs, columns=avail_srcs),
            "S_within_pil": pd.DataFrame(S_within_pil, index=avail_srcs, columns=avail_srcs),
        }

    df_out = pd.DataFrame(rows)
    df_out.to_csv(OUT_DIR / "robustness_check2_se_decomposition.csv", index=False)
    return df_out, dim_store


# ---------------------------------------------------------------------------
# CHECK 3: Direct Empirical Cross-Dimension Error Correlation & Fitch SRM Noise
# ---------------------------------------------------------------------------
def run_check3_cross_dim_fitch(dim_store: dict):
    print("\n=== CHECK 3: DIRECT EMPIRICAL CROSS-DIMENSION ERROR CORRELATION & FITCH SRM NOISE ===")
    # Common universe of economies having all 6 dimensions in 2025
    common_codes = sorted(set.intersection(*(set(dim_store[d]["sub"].index) for d in DIMS)))
    print(f"  Full 6-dimension sovereign universe: n = {len(common_codes)}")

    # Compute empirical score-level correlation across the 6 dimensions (reference check: ~0.819)
    score_df = pd.DataFrame({d: dim_store[d]["sub"].loc[common_codes, "estimate"] for d in DIMS})
    score_corr = score_df.corr()
    mean_score_r = float(score_corr.values[np.triu_indices(6, 1)].mean())

    # Precompute cross-dimension source-residual correlation blocks for every pair (d1, d2)
    cross_pair_rows = []
    # For each economy c, build 6x6 composite error covariance matrices under:
    #   (A) Same-Provider-Only cross-dimension error correlation (ultra-conservative!)
    #   (B) Full empirical cross-dimension residual correlation (positive pairs clipped to >=0 for lower bound, and signed)
    cross_corr_same_prov = {}
    cross_corr_full_signed = {}
    cross_corr_full_pos = {}

    for i, d1 in enumerate(DIMS):
        R1 = dim_store[d1]["RES"].loc[common_codes]
        s1_sig = dim_store[d1]["sigmas"]
        for j in range(i + 1, 6):
            d2 = DIMS[j]
            R2 = dim_store[d2]["RES"].loc[common_codes]
            s2_sig = dim_store[d2]["sigmas"]

            # Build source-by-source cross-dimension residual correlation matrix C_12 (K1 x K2)
            K1, K2 = len(s1_sig), len(s2_sig)
            C_signed = np.zeros((K1, K2))
            C_pos = np.zeros((K1, K2))
            C_same = np.zeros((K1, K2))
            same_provider_corrs = []

            for a, src1 in enumerate(s1_sig.index):
                v1 = R1[src1]
                for b, src2 in enumerate(s2_sig.index):
                    v2 = R2[src2]
                    valid = v1.notna() & v2.notna()
                    if valid.sum() >= 25:
                        r_ab = float(v1[valid].corr(v2[valid]))
                        if not np.isnan(r_ab):
                            C_signed[a, b] = r_ab
                            C_pos[a, b] = max(r_ab, 0.0)
                            if src1 == src2:
                                C_same[a, b] = max(r_ab, 0.0)
                                same_provider_corrs.append(r_ab)

            # Scale by pooled sigmas to isolate pure correlation without diagonal drift
            S12_same = np.outer(s1_sig.to_numpy(), s2_sig.to_numpy()) * C_same
            S12_signed = np.outer(s1_sig.to_numpy(), s2_sig.to_numpy()) * C_signed
            S12_pos = np.outer(s1_sig.to_numpy(), s2_sig.to_numpy()) * C_pos

            cross_corr_same_prov[(d1, d2)] = S12_same
            cross_corr_full_signed[(d1, d2)] = S12_signed
            cross_corr_full_pos[(d1, d2)] = S12_pos

            # Compute median implied composite cross-dimension error correlation across countries
            r_same_list, r_signed_list, r_pos_list = [], [], []
            for code in common_codes:
                m1 = R1.loc[code].notna().to_numpy()
                m2 = R2.loc[code].notna().to_numpy()
                if m1.sum() == 0 or m2.sum() == 0:
                    continue
                iv1 = (1.0 / (s1_sig.to_numpy()[m1] ** 2))
                iv2 = (1.0 / (s2_sig.to_numpy()[m2] ** 2))
                w1 = iv1 / (1.0 + iv1.sum())
                w2 = iv2 / (1.0 + iv2.sum())
                # Denominator: within-dimension correlated SEs (offdiag_pos_pooled)
                S11 = dim_store[d1]["S_offdiag_pos"].to_numpy()[np.ix_(m1, m1)]
                S22 = dim_store[d2]["S_offdiag_pos"].to_numpy()[np.ix_(m2, m2)]
                sd1 = np.sqrt((1.0 - w1.sum()) ** 2 + float(w1 @ S11 @ w1))
                sd2 = np.sqrt((1.0 - w2.sum()) ** 2 + float(w2 @ S22 @ w2))
                if sd1 > 0 and sd2 > 0:
                    r_same_list.append(float(w1 @ S12_same[np.ix_(m1, m2)] @ w2) / (sd1 * sd2))
                    r_signed_list.append(float(w1 @ S12_signed[np.ix_(m1, m2)] @ w2) / (sd1 * sd2))
                    r_pos_list.append(float(w1 @ S12_pos[np.ix_(m1, m2)] @ w2) / (sd1 * sd2))

            cross_pair_rows.append({
                "dim_pair": f"{d1.upper()}-{d2.upper()}",
                "score_level_r": round(float(score_corr.loc[d1, d2]), 3),
                "n_shared_providers": len(same_provider_corrs),
                "mean_same_provider_resid_r": round(float(np.mean(same_provider_corrs)), 3) if same_provider_corrs else np.nan,
                "med_comp_err_r_same_prov_only": round(float(np.median(r_same_list)), 3),
                "med_comp_err_r_full_signed": round(float(np.median(r_signed_list)), 3),
                "med_comp_err_r_full_pos": round(float(np.median(r_pos_list)), 3),
            })

    df_cross = pd.DataFrame(cross_pair_rows)
    df_cross.to_csv(OUT_DIR / "robustness_check3_cross_dim_error_corr.csv", index=False)

    mean_r_same = float(df_cross["med_comp_err_r_same_prov_only"].mean())
    mean_r_signed = float(df_cross["med_comp_err_r_full_signed"].mean())
    mean_r_pos = float(df_cross["med_comp_err_r_full_pos"].mean())
    print(
        f"  Score-level mean r = {mean_score_r:.3f} | "
        f"Direct empirical cross-dim error r: Same-Provider-Only = {mean_r_same:.3f}, "
        f"Full-Signed = {mean_r_signed:.3f}, Full-Pos = {mean_r_pos:.3f}"
    )

    # Propagate into Fitch SRM 90% CI width (notches) across all 206 sovereigns!
    # Convert composite WGI z-score uncertainty into percentile-rank uncertainty via empirical local CDF density
    # (consistent with Phase 3B: delta_pct = pct(est + Z90*se) - pct(est - Z90*se) using empirical global distribution)
    comp_est = score_df.mean(axis=1)
    sorted_comp = np.sort(comp_est.to_numpy())
    n_tot = len(sorted_comp)

    def est_to_pct(val: float) -> float:
        below = np.searchsorted(sorted_comp, val, side="left")
        above = np.searchsorted(sorted_comp, val, side="right")
        return 100.0 * (below + 0.5 * max(above - below - 1, 0)) / (n_tot - 1.0)

    def ci90_notches(est_val: float, comp_se: float) -> float:
        hi = est_to_pct(est_val + Z90 * comp_se)
        lo = est_to_pct(est_val - Z90 * comp_se)
        return (hi - lo) * FITCH_COEF

    fitch_rows = []
    for code in common_codes:
        # Per-dimension published SE and pure-offdiag-pos correlated SE
        se_pub_vec = np.zeros(6)
        se_cor_vec = np.zeros(6)
        cov_same_6 = np.zeros((6, 6))
        cov_signed_6 = np.zeros((6, 6))
        cov_pos_6 = np.zeros((6, 6))

        w_list, m_list = [], []
        for idx_d, d in enumerate(DIMS):
            R_d = dim_store[d]["RES"]
            s_sig = dim_store[d]["sigmas"].to_numpy()
            m_d = R_d.loc[code].notna().to_numpy()
            iv = 1.0 / (s_sig[m_d] ** 2)
            w_d = iv / (1.0 + iv.sum())
            w_list.append(w_d)
            m_list.append(m_d)

            se_pub_vec[idx_d] = float(dim_store[d]["sub"].loc[code, "stddev"])
            S_dd = dim_store[d]["S_offdiag_pos"].to_numpy()[np.ix_(m_d, m_d)]
            var_cor_d = (1.0 - w_d.sum()) ** 2 + float(w_d @ S_dd @ w_d)
            se_cor_vec[idx_d] = np.sqrt(var_cor_d)
            cov_same_6[idx_d, idx_d] = var_cor_d
            cov_signed_6[idx_d, idx_d] = var_cor_d
            cov_pos_6[idx_d, idx_d] = var_cor_d

        for i in range(6):
            for j in range(i + 1, 6):
                d1, d2 = DIMS[i], DIMS[j]
                m1, m2 = m_list[i], m_list[j]
                w1, w2 = w_list[i], w_list[j]
                c_same = float(w1 @ cross_corr_same_prov[(d1, d2)][np.ix_(m1, m2)] @ w2)
                c_sgn = float(w1 @ cross_corr_full_signed[(d1, d2)][np.ix_(m1, m2)] @ w2)
                c_pos = float(w1 @ cross_corr_full_pos[(d1, d2)][np.ix_(m1, m2)] @ w2)
                cov_same_6[i, j] = cov_same_6[j, i] = c_same
                cov_signed_6[i, j] = cov_signed_6[j, i] = c_sgn
                cov_pos_6[i, j] = cov_pos_6[j, i] = c_pos

        # Composite mean SE = sqrt( (1/36) * 1^T Cov_6 1 )
        se_pub_r00 = np.sqrt(np.sum(se_pub_vec ** 2)) / 6.0
        se_pub_r50 = np.sqrt(np.sum(se_pub_vec ** 2) + 0.50 * (np.sum(se_pub_vec) ** 2 - np.sum(se_pub_vec ** 2))) / 6.0
        se_emp_same = np.sqrt(max(float(cov_same_6.sum()), 1e-12)) / 6.0
        se_emp_signed = np.sqrt(max(float(nearest_psd(cov_signed_6).sum()), 1e-12)) / 6.0
        se_emp_pos = np.sqrt(max(float(cov_pos_6.sum()), 1e-12)) / 6.0
        se_cor_r50 = np.sqrt(np.sum(se_cor_vec ** 2) + 0.50 * (np.sum(se_cor_vec) ** 2 - np.sum(se_cor_vec ** 2))) / 6.0

        est_c = float(comp_est.loc[code])
        fitch_rows.append({
            "code": code,
            "name": str(dim_store["va"]["sub"].loc[code, "name"]),
            "comp_est": round(est_c, 4),
            "ci90_pub_r00": round(ci90_notches(est_c, se_pub_r00), 3),
            "ci90_pub_r50": round(ci90_notches(est_c, se_pub_r50), 3),
            "ci90_emp_same_provider": round(ci90_notches(est_c, se_emp_same), 3),
            "ci90_emp_full_signed": round(ci90_notches(est_c, se_emp_signed), 3),
            "ci90_emp_full_pos": round(ci90_notches(est_c, se_emp_pos), 3),
            "ci90_cor_r50": round(ci90_notches(est_c, se_cor_r50), 3),
        })

    df_fitch = pd.DataFrame(fitch_rows)
    df_fitch.to_csv(OUT_DIR / "robustness_check3_fitch_srm_empirical_noise.csv", index=False)

    ind_f = df_fitch[df_fitch["code"] == "IND"].iloc[0] if (df_fitch["code"] == "IND").any() else None
    for col, lbl in [
        ("ci90_pub_r00", "Published SE (r=0.00)"),
        ("ci90_pub_r50", "Published SE (r=0.50)"),
        ("ci90_emp_same_provider", "Direct Empirical (Same-Provider Only)"),
        ("ci90_emp_full_signed", "Direct Empirical (Full Signed PSD)"),
        ("ci90_emp_full_pos", "Direct Empirical (Full Positive)"),
        ("ci90_cor_r50", "Correlated-Error SE (r=0.50)"),
    ]:
        med = float(df_fitch[col].median())
        pct1 = 100.0 * float((df_fitch[col] >= 1.0).mean())
        ind_v = f"{ind_f[col]:.2f}n" if ind_f is not None else "n/a"
        print(f"  [{lbl:38s}] Global median={med:.2f}n | >=1.00n: {pct1:5.1f}% | India={ind_v}")

    return df_cross, df_fitch


# ---------------------------------------------------------------------------
# CHECK 4: General-Equilibrium Global "No NGO" Counterfactual (All 206 Economies)
# ---------------------------------------------------------------------------
def run_check4_global_no_ngo(df25: pd.DataFrame, params: pd.DataFrame, pmap: dict[str, str]):
    print("\n=== CHECK 4: GENERAL-EQUILIBRIUM GLOBAL 'NO NGO' COUNTERFACTUAL (ALL 206 ECONOMIES) ===")
    dim_pct_off = {}
    dim_pct_ge = {}
    dim_pct_pe_india = {}

    for dim in DIMS:
        sub = df25[df25["dimension"] == dim].dropna(subset=["estimate"]).copy().set_index("code")
        pdim = params[params["dimension"].astype(str).str.strip().str.lower().str[:2] == dim].assign(_s=lambda d: [_strip_dim_suffix(x, dim) for x in d["source"]]).drop_duplicates("_s").set_index("_s")
        all_srcs = [s for s in pdim.index if s in sub.columns and sub[s].notna().sum() > 0]
        non_ngo_srcs = [s for s in all_srcs if pmap.get(s, "Other") != "NGO_Expert"]

        # Exact UCM estimate for EVERY economy excluding all NGO sources
        num = pd.Series(0.0, index=sub.index)
        den = pd.Series(1.0, index=sub.index)
        has_any = pd.Series(False, index=sub.index)

        for s in non_ngo_srcs:
            a, b, sig = float(pdim.loc[s, "alpha"]), float(pdim.loc[s, "beta"]), float(pdim.loc[s, "sigma"])
            if abs(b) < 1e-12 or sig <= 0:
                continue
            z_s = (sub[s].astype(float) - a) / b
            obs = z_s.notna()
            iv = 1.0 / (sig ** 2)
            num += np.where(obs, z_s.fillna(0.0) * iv, 0.0)
            den += np.where(obs, iv, 0.0)
            has_any |= obs

        est_no_ngo = pd.Series(np.where(has_any, num / den, np.nan), index=sub.index)
        pct_off = mid_nm1_pctrank(sub["estimate"])
        if not all_srcs:
            print(f"  [WARN] {dim}: 0 matched sources in pdim; cols sample={list(sub.columns[:12])}"); continue
        pct_ge = mid_nm1_pctrank(est_no_ngo)

        dim_pct_off[dim] = pct_off
        dim_pct_ge[dim] = pct_ge

        # Partial-equilibrium India (insert India's No-NGO estimate into unchanged global official distribution)
        if "IND" in sub.index and pd.notna(est_no_ngo.loc["IND"]):
            pe_series = sub["estimate"].copy()
            pe_series.loc["IND"] = est_no_ngo.loc["IND"]
            dim_pct_pe_india[dim] = float(mid_nm1_pctrank(pe_series).loc["IND"] - pct_off.loc["IND"])

    common = sorted(set.intersection(*(set(dim_pct_off[d].dropna().index).intersection(set(dim_pct_ge[d].dropna().index)) for d in DIMS)))
    off_comp = pd.DataFrame({d: dim_pct_off[d].loc[common] for d in DIMS}).mean(axis=1)
    ge_comp = pd.DataFrame({d: dim_pct_ge[d].loc[common] for d in DIMS}).mean(axis=1)
    delta_pp = ge_comp - off_comp

    # Pull country names
    names = df25[df25["dimension"] == "va"].drop_duplicates("code").set_index("code")["name"]
    out = pd.DataFrame({
        "code": common,
        "name": [names.get(c, c) for c in common],
        "official_comp_pct": off_comp.round(2).values,
        "global_no_ngo_comp_pct": ge_comp.round(2).values,
        "delta_ge_pp": delta_pp.round(2).values,
        "delta_ge_fitch_notches": (delta_pp * FITCH_COEF).round(3).values,
    }).sort_values("delta_ge_fitch_notches", ascending=False)
    out.to_csv(OUT_DIR / "robustness_check4_global_no_ngo_ge.csv", index=False)

    ind_row = out[out["code"] == "IND"].iloc[0] if (out["code"] == "IND").any() else None
    pe_mean_pp = float(np.mean(list(dim_pct_pe_india.values()))) if dim_pct_pe_india else np.nan
    print(f"  Global economies re-ranked simultaneously without NGOs: n = {len(out)}")
    print(f"  Global median |shift| = {out['delta_ge_fitch_notches'].abs().median():.3f}n | >=0.50n: {(out['delta_ge_fitch_notches'].abs() >= 0.50).sum()} ({100*(out['delta_ge_fitch_notches'].abs() >= 0.50).mean():.1f}%)")
    if ind_row is not None:
        print(
            f"  India Partial-Eq (India only):   {pe_mean_pp:+.2f} pp ({pe_mean_pp * FITCH_COEF:+.3f} Fitch notches)"
        )
        print(
            f"  India General-Eq (All {len(out)} move): {ind_row['delta_ge_pp']:+.2f} pp ({ind_row['delta_ge_fitch_notches']:+.3f} Fitch notches) "
            f"[{ind_row['official_comp_pct']:.2f} -> {ind_row['global_no_ngo_comp_pct']:.2f} pct]"
        )
    return out, pe_mean_pp


def write_markdown_summary(c1_sum, c1_ind, c2_se, c3_cross, c3_fitch, c4_ge, pe_ind_pp):
    lines = [
        "# WGI 2026 Sovereign Audit — Phase 5 Robustness Checks Summary (v2.1 Technical Appendix)",
        "",
        "Generated directly from `archive/wgidataset_with_sourcedata-2026.xlsx` and `archive/wgiparameterestimates-2026.xlsx`.",
        "",
        "## Check 1: Equal-Weight Sensitivity (Eliminating Raw 0–1 Scale-Offset Bias)",
        "",
        "| Weighting Scheme | VA Pearson `r` (Pct) | VA P95 Shift (pp) | 6-Dim Mean P95 (pp) | India 6-Dim Shift (pp) | India Fitch Notches |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ]
    for sc in ["Raw_0_1_EW", "Std_Implied_Signal_EW", "Winsorized_Implied_EW", "Pillar_Balanced_EW"]:
        ss = c1_sum[c1_sum["scheme"] == sc]
        va = ss[ss["dimension"] == "va"].iloc[0]
        m_p95 = float(ss["p95_abs_shift_pp"].mean())
        m_ind = float(ss["india_shift_pp"].mean())
        lines.append(
            f"| `{sc}` | `{va['pearson_r_pct']:.3f}` | `{va['p95_abs_shift_pp']:.1f}` | `{m_p95:.1f}` | `{m_ind:+.2f}` | `{m_ind * FITCH_COEF:+.3f}n` |"
        )

    lines.extend([
        "",
        "## Check 2: Exact Bayesian MSE Decomposition of SE Inflation (2025)",
        "",
        "| Dimension | 2025 Diag-Only (`r=0`) | Within-Pillar Pos. (`σ` pooled) | Pure Off-Diag Pos. (`σ` pooled) | L2O Debiased PSD | L2O Shrunk 20% |",
        "| :--- | :---: | :---: | :---: | :---: | :---: |",
    ])
    for _, r in c2_se.iterrows():
        lines.append(
            f"| **{r['dimension'].upper()}** | `{r['med_mult_diag25_only']:.3f}×` | `{r['med_mult_within_pillar_pos']:.3f}×` | `{r['med_mult_offdiag_pos_pooled']:.3f}×` | `{r['med_mult_l2o_debiased_psd']:.3f}×` | `{r['med_mult_l2o_shrunk20']:.3f}×` |"
        )

    ind_f = c3_fitch[c3_fitch["code"] == "IND"].iloc[0] if (c3_fitch["code"] == "IND").any() else None
    lines.extend([
        "",
        "## Check 3: Direct Empirical Cross-Dimension Error Correlation & Fitch SRM Noise Bands",
        "",
        f"* Empirical mean cross-dimension error correlation (15 pairs): **Same-Provider-Only = `{c3_cross['med_comp_err_r_same_prov_only'].mean():.3f}`**, **Full-Signed = `{c3_cross['med_comp_err_r_full_signed'].mean():.3f}`**, **Full-Positive = `{c3_cross['med_comp_err_r_full_pos'].mean():.3f}`** (vs. score-level `r = {c3_cross['score_level_r'].mean():.3f}`).",
        "",
        "| Fitch SRM Uncertainty Specification | Global Median 90% CI | Sovereigns `≥ 1.00n` | India 90% CI |",
        "| :--- | :---: | :---: | :---: |",
    ])
    for col, lbl in [
        ("ci90_pub_r00", "Published WGI SE (independent dims `r=0.00`)"),
        ("ci90_pub_r50", "Published WGI SE (conservative `r=0.50`)"),
        ("ci90_emp_same_provider", "**Direct Empirical (Same-Provider Only)**"),
        ("ci90_emp_full_signed", "**Direct Empirical (Full Signed PSD)**"),
        ("ci90_emp_full_pos", "**Direct Empirical (Full Positive)**"),
        ("ci90_cor_r50", "Correlated-Error SE (`r=0.50` benchmark)"),
    ]:
        med = float(c3_fitch[col].median())
        pct1 = 100.0 * float((c3_fitch[col] >= 1.0).mean())
        iv = f"`{ind_f[col]:.2f}n`" if ind_f is not None else "n/a"
        lines.append(f"| {lbl} | `{med:.2f}n` | `{pct1:.1f}%` | {iv} |")

    ind_ge = c4_ge[c4_ge["code"] == "IND"].iloc[0] if (c4_ge["code"] == "IND").any() else None
    lines.extend([
        "",
        "## Check 4: General-Equilibrium Global `No NGO` Counterfactual",
        "",
        f"* **Partial Equilibrium (India only):** `{pe_ind_pp:+.2f} pp` (`{pe_ind_pp * FITCH_COEF:+.3f}` Fitch notches).",
    ])
    if ind_ge is not None:
        lines.append(
            f"* **General Equilibrium (All `{len(c4_ge)}` economies re-ranked simultaneously without NGOs):** `{ind_ge['delta_ge_pp']:+.2f} pp` (`{ind_ge['delta_ge_fitch_notches']:+.3f}` Fitch notches; `{ind_ge['official_comp_pct']:.2f} → {ind_ge['global_no_ngo_comp_pct']:.2f}` pct)."
        )

    out_md = OUT_DIR / "robustness_v21_summary.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n[OK] Saved Markdown summary: {out_md}")


def main():
    pmap = load_source_pillar_map()
    params = load_wgi2026_parameters(PARAM_XLSX)
    params["source"] = params["source"].astype(str).str.strip().str.upper()
    params["dimension"] = params["dimension"].astype(str).str.strip().str.lower().str[:2]
    print(f"[INFO] Loaded {len(params)} (dimension, source) parameter rows across {params['dimension'].nunique()} dimensions.")
    norm_valid = set()
    for _d, _x in zip(params["dimension"], params["source"]):
        norm_valid.add(_strip_dim_suffix(_x, _d))
    df25, src_cols = load_wgi2026_sourcedata_2025(DATA_XLSX, norm_valid)
    print(f"[INFO] Loaded 2025 cross-section: {len(df25):,} economy-dimension rows, {len(src_cols)} source columns.")

    c1_sum, c1_ind = run_check1_equal_weight(df25, params, pmap)
    c2_se, dim_store = run_check2_se_decomposition(df25, params, pmap)
    c3_cross, c3_fitch = run_check3_cross_dim_fitch(dim_store)
    c4_ge, pe_ind_pp = run_check4_global_no_ngo(df25, params, pmap)
    write_markdown_summary(c1_sum, c1_ind, c2_se, c3_cross, c3_fitch, c4_ge, pe_ind_pp)
    print("\n=== PHASE 5 ROBUSTNESS SUITE COMPLETED SUCCESSFULLY ===")


if __name__ == "__main__":
    main()
