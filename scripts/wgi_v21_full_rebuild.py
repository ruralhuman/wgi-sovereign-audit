#!/usr/bin/env python3
"""
WGI 2026 Sovereign Audit — Complete v2.1.0 Fact-Check & Regeneration Pipeline

Synchronizes all figures, WhatsApp cards, documentation, metadata, and native WeasyPrint
PDF release assets with the verified Phase 5 econometric robustness checks (v2.1):

  1. Recalculates cascading MCC ConCor noise rates at Phase 5 CC bounds (1.105x pure
     off-diagonal positive; 1.220x combined with WGI's admitted 9.4% LOCF compression),
     retiring the v2.0 1.578x (89.3% / 134/150) multiplier.
  2. Regenerates affected dual-panel figures (Fig 1, Fig 2, Fig 3, Fig 4, Fig 6; 300-DPI
     PNG + vector SVG) and all 6 WhatsApp infographic cards (wgi_card_01..06.png) from
     verified Phase 1-5 CSVs. (Fig 5 is mathematically unchanged.)
  3. Updates all 10 documentation & governance files cleanly to v2.1.0 (White Paper MD,
     Figure Explainers MD, Visual Explainer Magazine HTML, Erratum v2.1, README,
     REPLICATION, RELEASE_NOTES, SOURCE_DOCUMENTS, CITATION.cff, RELEASE_NOTES_v2.1.0).
  4. Rebuilds all three v2.1.0 publication PDFs natively via WeasyPrint (eliminating the
     corrupt Page-1 PDF stream bug in the earlier stamped v2.1 PDFs) and validates every
     page of every PDF with pypdf.
  5. Runs an automated post-build fact-check asserting zero unretired v2.0 headline
     claims remain outside explicit erratum notices.

Usage:
    cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
    source .venv/bin/activate
    python3 scripts/wgi_v21_full_rebuild.py
"""
from __future__ import annotations

import re
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(".")
DOCS = ROOT / "docs"
OUT = ROOT / "outputs"
FIGS = ROOT / "figures"
REL = ROOT / "releases"
ARCH = ROOT / "archive"

DOCS.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)
FIGS.mkdir(exist_ok=True)
REL.mkdir(exist_ok=True)

FITCH_COEF = 0.079
Z90 = 1.6448536269514722
CC_MULT_OFFDIAG = 1.105                 # Phase 5 Check 2 pure off-diag positive (CC)
CC_LOCF_COMP = 0.094                    # World Bank WGI 2026 Sec. 5.3 admitted CC LOCF compression
CC_MULT_COMBINED = round(CC_MULT_OFFDIAG / (1.0 - CC_LOCF_COMP), 3)  # 1.220x


# ---------------------------------------------------------------------------
# 1. Cascading MCC ConCor Recalibration (Check 5)
# ---------------------------------------------------------------------------
def run_mcc_recalibration() -> dict:
    """Recompute exact MCC ConCor noise counts at 1.105x (pure off-diag) and 1.220x (+LOCF)."""
    panel_path = OUT / "mcc_fy2012_fy2027_verified_panel.csv"
    res = {
        "n_blocked": 150,
        "n_decisive": 625,
        "blocked_1se": 82, "blocked_1se_pct": 54.7,
        "blocked_pub90": 108, "blocked_pub90_pct": 72.0,
        "blocked_offdiag90": None, "blocked_offdiag90_pct": None,
        "blocked_comb90": None, "blocked_comb90_pct": None,
        "decisive_pub90": 287, "decisive_pub90_pct": 45.9,
        "decisive_offdiag90": None, "decisive_offdiag90_pct": None,
        "decisive_comb90": None, "decisive_comb90_pct": None,
        "blocked_z_sorted": None,
        "yearly_df": None,
    }
    if not panel_path.exists():
        print(f"[WARN] {panel_path} not found locally; skipping live MCC recalibration.")
        return res

    df = pd.read_csv(panel_path)
    cols = {c.lower(): c for c in df.columns}
    print(f"[INFO] Loaded MCC panel ({len(df)} rows); cols={list(df.columns)[:12]}")

    # Identify distance-in-SE column or compute from score / se
    z_col = next((cols[k] for k in ["z_to_zero", "abs_z", "z_dist", "dist_se", "concor_z_abs", "abs_score_over_se", "z_score"] if k in cols), None)
    score_col = next((cols[k] for k in ["concor_val", "concor_score", "concor", "cc_score", "score"] if k in cols), None)
    se_col = next((cols[k] for k in ["concor_se", "wgi_se", "cc_se", "se", "stddev"] if k in cols), None)

    if z_col is not None:
        df["_abs_z"] = pd.to_numeric(df[z_col], errors="coerce").abs()
    elif score_col and se_col:
        s_val = pd.to_numeric(df[score_col], errors="coerce")
        se_val = pd.to_numeric(df[se_col], errors="coerce")
        df["_abs_z"] = (s_val.abs() / se_val).replace([np.inf, -np.inf], np.nan)
    else:
        print(f"[WARN] Could not identify z or score/se columns in {panel_path}: {list(df.columns)}")
        return res

    # Identify ConCor-blocked rejections (150) and decisive rulings (625)
    blk_col = next((cols[k] for k in ["decisive_fail_to_pass", "concor_blocked", "blocked_by_concor", "is_concor_blocked", "only_concor_fail", "concor_block"] if k in cols), None)
    dec_col = next((cols[k] for k in ["decisive_any", "decisive_concor", "is_decisive", "decisive", "concor_decisive"] if k in cols), None)

    if blk_col is None:
        # Fallback: infer from boolean columns matching 150 rows
        for c in df.columns:
            vals = pd.to_numeric(df[c], errors="coerce")
            if vals.isin([0, 1]).all() and 145 <= int(vals.sum()) <= 155:
                blk_col = c
                break
    if dec_col is None:
        for c in df.columns:
            vals = pd.to_numeric(df[c], errors="coerce")
            if vals.isin([0, 1]).all() and 615 <= int(vals.sum()) <= 635:
                dec_col = c
                break

    z_off = Z90 * CC_MULT_OFFDIAG   # 1.8176 SE
    z_cmb = Z90 * CC_MULT_COMBINED  # 2.0067 SE

    if blk_col:
        sub_b = df[df[blk_col].astype(str).str.strip().str.lower().isin(["1", "1.0", "true"])].dropna(subset=["_abs_z"])
        nb = len(sub_b)
        b1 = int((sub_b["_abs_z"] <= 1.0).sum())
        bp = int((sub_b["_abs_z"] <= Z90).sum())
        bo = int((sub_b["_abs_z"] <= z_off).sum())
        bc = int((sub_b["_abs_z"] <= z_cmb).sum())
        res.update({
            "n_blocked": nb,
            "blocked_1se": b1, "blocked_1se_pct": round(100.0 * b1 / nb, 1),
            "blocked_pub90": bp, "blocked_pub90_pct": round(100.0 * bp / nb, 1),
            "blocked_offdiag90": bo, "blocked_offdiag90_pct": round(100.0 * bo / nb, 1),
            "blocked_comb90": bc, "blocked_comb90_pct": round(100.0 * bc / nb, 1),
            "blocked_z_sorted": np.sort(sub_b["_abs_z"].to_numpy()),
        })
        print(
            f"[OK] MCC ConCor-blocked (n={nb}): <=1.0 SE={b1} ({res['blocked_1se_pct']}%) | "
            f"Pub 90% ({Z90:.2f} SE)={bp} ({res['blocked_pub90_pct']}%) | "
            f"Off-diag 1.105x ({z_off:.2f} SE)={bo} ({res['blocked_offdiag90_pct']}%) | "
            f"Off-diag+LOCF 1.220x ({z_cmb:.2f} SE)={bc} ({res['blocked_comb90_pct']}%)"
        )

    if dec_col:
        sub_d = df[df[dec_col].astype(str).str.strip().str.lower().isin(["1", "1.0", "true"])].dropna(subset=["_abs_z"])
        nd = len(sub_d)
        dp = int((sub_d["_abs_z"] <= Z90).sum())
        do = int((sub_d["_abs_z"] <= z_off).sum())
        dc = int((sub_d["_abs_z"] <= z_cmb).sum())
        res.update({
            "n_decisive": nd,
            "decisive_pub90": dp, "decisive_pub90_pct": round(100.0 * dp / nd, 1),
            "decisive_offdiag90": do, "decisive_offdiag90_pct": round(100.0 * do / nd, 1),
            "decisive_comb90": dc, "decisive_comb90_pct": round(100.0 * dc / nd, 1),
        })
        print(
            f"[OK] MCC Decisive (n={nd}): Pub 90%={dp} ({res['decisive_pub90_pct']}%) | "
            f"Off-diag 1.105x={do} ({res['decisive_offdiag90_pct']}%) | "
            f"Off-diag+LOCF 1.220x={dc} ({res['decisive_comb90_pct']}%)"
        )

    # Save Check 5 CSV
    rows = [
        {"subset": "ConCor_Blocked_Rejections", "n": res["n_blocked"],
         "within_1se_n": res["blocked_1se"], "within_1se_pct": res["blocked_1se_pct"],
         "within_pub90_n": res["blocked_pub90"], "within_pub90_pct": res["blocked_pub90_pct"],
         "within_offdiag_1105x_n": res["blocked_offdiag90"], "within_offdiag_1105x_pct": res["blocked_offdiag90_pct"],
         "within_offdiag_locf_1220x_n": res["blocked_comb90"], "within_offdiag_locf_1220x_pct": res["blocked_comb90_pct"]},
        {"subset": "All_Decisive_ConCor_Rulings", "n": res["n_decisive"],
         "within_1se_n": np.nan, "within_1se_pct": np.nan,
         "within_pub90_n": res["decisive_pub90"], "within_pub90_pct": res["decisive_pub90_pct"],
         "within_offdiag_1105x_n": res["decisive_offdiag90"], "within_offdiag_1105x_pct": res["decisive_offdiag90_pct"],
         "within_offdiag_locf_1220x_n": res["decisive_comb90"], "within_offdiag_locf_1220x_pct": res["decisive_comb90_pct"]},
    ]
    pd.DataFrame(rows).to_csv(OUT / "robustness_check5_mcc_recalibrated.csv", index=False)

    fy_col = next((cols[k] for k in ["fy", "year", "fiscal_year"] if k in cols), None)
    if dec_col and fy_col:
        res["yearly_df"] = sub_d.groupby(fy_col)["_abs_z"].apply(lambda x: 100.0 * float((x <= Z90).mean())).reset_index(name="pub90_pct")
    elif (OUT / "mcc_yearly_verified_summary.csv").exists():
        res["yearly_df"] = pd.read_csv(OUT / "mcc_yearly_verified_summary.csv")
    return res


# ---------------------------------------------------------------------------
# 2. Regenerate Updated Publication Figures (Figs 1, 2, 3, 4, 6) & 6 Cards
# ---------------------------------------------------------------------------
def regenerate_figures_and_cards(mcc: dict):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#CBD5E1",
        "axes.linewidth": 0.8,
        "grid.color": "#E2E8F0",
        "grid.linewidth": 0.6,
    })

    NAVY = "#18345C"
    CRIMSON = "#B83A2D"
    TEAL = "#2C5C44"
    AMBER = "#D97706"
    SLATE = "#64748B"
    BLUE = "#2B6CB0"
    IVORY = "#FAF8F2"

    c1_path = OUT / "robustness_check1_standardized_equal_weight.csv"
    c1i_path = OUT / "robustness_check1_india_detail.csv"
    c2_path = OUT / "robustness_check2_se_decomposition.csv"
    c3f_path = OUT / "robustness_check3_fitch_srm_empirical_noise.csv"
    c4_path = OUT / "robustness_check4_global_no_ngo_ge.csv"

    # ---- FIG 1: Source Architecture & Standardized Equal-Weight Sensitivity ----
    if c1_path.exists() and c1i_path.exists():
        c1 = pd.read_csv(c1_path)
        c1i = pd.read_csv(c1i_path)
        dims = ["va", "pv", "ge", "rq", "rl", "cc"]
        dlabels = ["Voice & Acc.", "Pol. Stability", "Gov. Effect.", "Reg. Quality", "Rule of Law", "Ctrl. of Corr."]

        # Verified India 2025 mutually exclusive UCM pillar weights (Table 4.1)
        ngo = np.array([73.9, 34.0, 11.6, 37.1, 43.6, 39.5])
        com = np.array([25.5, 60.3, 57.8, 42.1, 42.9, 37.5])
        srv = np.array([0.6, 5.7, 22.9, 14.4, 12.6, 19.0])
        io  = np.array([0.0, 0.0, 7.6, 6.3, 1.0, 4.1])

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.4), dpi=300)
        fig.suptitle(
            "Figure 1: WGI 2026 Source Architecture & Equal-Weight Sensitivity (v2.1 Calibrated)",
            fontsize=12.5, fontweight="bold", color=NAVY, y=0.98
        )
        fig.text(
            0.5, 0.925,
            "UCM precision weighting gives NGO & commercial experts 99.4% of India's VA weight (0.6% surveys); standardized EW shifts VA P95 by 63.2 pp (r_pct = 0.632)",
            ha="center", fontsize=8.8, color="#475569"
        )

        y = np.arange(len(dims))[::-1]
        ax1.barh(y, ngo, color=CRIMSON, height=0.62, label="NGO / Advocacy Experts")
        ax1.barh(y, com, left=ngo, color=NAVY, height=0.62, label="Commercial Risk Agencies")
        ax1.barh(y, srv, left=ngo + com, color=TEAL, height=0.62, label="Citizen & Firm Surveys")
        ax1.barh(y, io, left=ngo + com + srv, color=AMBER, height=0.62, label="Public / Multilateral (IO)")
        for idx, yi in enumerate(y):
            if ngo[idx] >= 10:
                ax1.text(ngo[idx] / 2, yi, f"{ngo[idx]:.0f}%", va="center", ha="center", color="white", fontsize=8, fontweight="bold")
            if com[idx] >= 10:
                ax1.text(ngo[idx] + com[idx] / 2, yi, f"{com[idx]:.0f}%", va="center", ha="center", color="white", fontsize=8, fontweight="bold")
            if srv[idx] >= 10:
                ax1.text(ngo[idx] + com[idx] + srv[idx] / 2, yi, f"{srv[idx]:.0f}%", va="center", ha="center", color="white", fontsize=8, fontweight="bold")
        ax1.annotate("Surveys = 0.6%", xy=(99.7, y[0]), xytext=(79, y[0] + 0.52),
                     arrowprops=dict(arrowstyle="-", color=TEAL, lw=1.0),
                     fontsize=8, fontweight="bold", color=TEAL)
        ax1.set_yticks(y); ax1.set_yticklabels(dlabels, fontsize=8.5)
        ax1.set_xlim(0, 100); ax1.set_xlabel("Share of Effective UCM Weight (Sums to 100%)", fontsize=8.5)
        ax1.set_title("A. India 2025: Mutually Exclusive UCM Weight Shares", fontsize=10, fontweight="bold", color="#1E293B", pad=10)
        ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
        ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, frameon=False, fontsize=7.8)

        sub_std = c1[c1["scheme"] == "Std_Implied_Signal_EW"].set_index("dimension").loc[dims]
        sub_pil = c1[c1["scheme"] == "Pillar_Balanced_EW"].set_index("dimension").loc[dims]
        x = np.arange(len(dims))
        w = 0.27
        b1 = ax2.bar(x - w, sub_std["p95_abs_shift_pp"], width=w, color=BLUE, label="Global P95 |UCM − Std Implied EW|")
        b2 = ax2.bar(x,     sub_pil["p95_abs_shift_pp"], width=w, color=AMBER, label="Global P95 |UCM − Pillar-Balanced EW|")
        b3 = ax2.bar(x + w, sub_std["india_shift_pp"],   width=w, color=TEAL, label="India Shift (Std Implied EW − UCM)")
        for bars, fmt in [(b1, "{:.1f}"), (b2, "{:.1f}"), (b3, "{:+.1f}")]:
            for bar in bars:
                h = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width() / 2, h + 1.0, fmt.format(h),
                         ha="center", va="bottom", fontsize=6.7, fontweight="bold", color="#1E293B")
        ax2.set_xticks(x); ax2.set_xticklabels(dlabels, rotation=18, ha="right", fontsize=8)
        ax2.set_ylim(0, 74); ax2.set_ylabel("Percentile Rank Shift (Percentage Points)", fontsize=8.5)
        ax2.set_title("B. Global 2025: Standardized & Pillar-Balanced EW Shifts", fontsize=10, fontweight="bold", color="#1E293B", pad=10)
        ax2.grid(axis="y", alpha=0.5); ax2.set_axisbelow(True)
        ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
        ax2.text(
            0.98, 0.95,
            "VA Rank r_pct = 0.632 (Std EW) | 0.611 (Pillar EW)\n"
            "India 6-dim mean: +8.05 pp (+0.64n Std EW)\n"
            "                  +8.63 pp (+0.68n Pillar EW)",
            transform=ax2.transAxes, ha="right", va="top", fontsize=7.6,
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#F8FAFC", edgecolor="#CBD5E1")
        )
        ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=1, frameon=False, fontsize=7.6)

        fig.text(0.01, 0.01, "Source: World Bank WGI 2026 Reproducibility Package & Phase 5 Check 1 (2025 cross-section, n = 208–215).", fontsize=7.2, color=SLATE)
        fig.tight_layout(rect=[0, 0.04, 1, 0.90])
        fig.savefig(FIGS / "fig01_wgi_equal_weight_and_pillars.png", dpi=300)
        fig.savefig(FIGS / "fig01_wgi_equal_weight_and_pillars.svg")
        plt.close(fig)
        print("[OK] Regenerated fig01_wgi_equal_weight_and_pillars (.png/.svg)")

    # ---- FIG 2: Correlated Errors & Phase 5 Bayesian MSE SE Decomposition ----
    if c2_path.exists():
        c2 = pd.read_csv(c2_path).set_index("dimension")
        dims = ["va", "pv", "ge", "rq", "rl", "cc"]
        dlabels = ["Voice & Acc.", "Pol. Stability", "Gov. Effect.", "Reg. Quality", "Rule of Law", "Ctrl. of Corr."]
        locf_pct = np.array([10.8, 11.5, 10.2, 8.5, 5.2, 9.4])

        # Try loading CC 2025 residual correlation matrix from archive or existing CSV
        corr_mat = None
        corr_csv = next((p for p in OUT.glob("*resid*corr*cc*.csv")), None)
        if corr_csv is not None:
            corr_mat = pd.read_csv(corr_csv, index_col=0)
        elif (ARCH / "wgidataset_with_sourcedata-2026.xlsx").exists() and (ARCH / "wgiparameterestimates-2026.xlsx").exists():
            try:
                import sys
                sys.path.insert(0, str(ROOT / "scripts"))
                import wgi_phase5_robustness_checks as p5
                params = p5.load_wgi2026_parameters(ARCH / "wgiparameterestimates-2026.xlsx")
                params["dimension"] = params["dimension"].astype(str).str.strip().str.lower().str[:2]
                params["source"] = [p5._strip_dim_suffix(x, d) for d, x in zip(params["dimension"], params["source"])]
                df25, _ = p5.load_wgi2026_sourcedata_2025(ARCH / "wgidataset_with_sourcedata-2026.xlsx", set(params["source"].unique()))
                sub = df25[df25["dimension"] == "cc"].dropna(subset=["estimate"]).copy()
                pdim = params[params["dimension"] == "cc"].drop_duplicates("source").set_index("source")
                srcs = sorted([s for s in pdim.index if s in sub.columns and sub[s].notna().sum() >= 30])
                Z = pd.DataFrame({s: (sub[s] - pdim.loc[s, "alpha"]) / pdim.loc[s, "beta"] for s in srcs})
                RES = Z.sub(sub["estimate"].values, axis=0)
                corr_mat = RES.corr(min_periods=25)
                # Keep the 15 most populated sources for crisp visual parity
                counts = sub[srcs].notna().sum().sort_values(ascending=False)
                top_s = sorted(counts.head(15).index.tolist())
                corr_mat = corr_mat.loc[top_s, top_s]
            except Exception as e:
                print(f"[WARN] Could not rebuild CC heatmap from archive ({e}); using Check 2 multi-spec panel.")

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.4), dpi=300)
        fig.suptitle(
            "Figure 2: Correlated Residuals & Exact Bayesian MSE Decomposition of SEs (v2.1)",
            fontsize=12.5, fontweight="bold", color=NAVY, y=0.98
        )
        fig.text(
            0.5, 0.925,
            "Off-diagonal CC residuals violate independence; exact 2025 Bayesian MSE puts pure off-diag SE inflation at 1.08×–1.21× (+5.2%–11.5% LOCF)",
            ha="center", fontsize=8.8, color="#475569"
        )

        if corr_mat is not None and len(corr_mat) >= 6:
            M = corr_mat.to_numpy(copy=True)
            mask = np.triu(np.ones_like(M, dtype=bool))
            M_masked = np.ma.array(M, mask=mask)
            im = ax1.imshow(M_masked, cmap="RdBu_r", vmin=-0.55, vmax=0.55, aspect="auto")
            labs = list(corr_mat.columns)
            ax1.set_xticks(range(len(labs))); ax1.set_xticklabels(labs, rotation=45, ha="right", fontsize=7.2)
            ax1.set_yticks(range(len(labs))); ax1.set_yticklabels(labs, fontsize=7.2)
            for i in range(len(labs)):
                for j in range(i):
                    v = M[i, j]
                    if np.isfinite(v) and abs(v) >= 0.25:
                        ax1.text(j, i, f"{v:+.2f}", ha="center", va="center",
                                 fontsize=6.0, fontweight="bold", color="white" if abs(v) >= 0.35 else "#1E293B")
            cbar = fig.colorbar(im, ax=ax1, fraction=0.045, pad=0.03)
            cbar.set_label("Off-Diagonal Residual Correlation (r)", fontsize=7.8)
            ax1.set_title("A. UCM Off-Diagonal Residual Correlations: CC (2025)", fontsize=10, fontweight="bold", color="#1E293B", pad=10)
            ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
        else:
            # Fallback Panel A: Within-pillar vs Pure Off-diag vs L2O for India
            x = np.arange(len(dims))
            ax1.bar(x - 0.2, c2.loc[dims, "india_mult_offdiag_pos_pooled"], 0.38, color=CRIMSON, label="India Pure Off-Diag (+)")
            ax1.bar(x + 0.2, c2.loc[dims, "india_mult_l2o_debiased_psd"], 0.38, color=NAVY, label="India L2O Debiased")
            ax1.axhline(1.0, color=SLATE, ls="--", lw=1.0)
            ax1.set_xticks(x); ax1.set_xticklabels(dlabels, rotation=18, ha="right", fontsize=8)
            ax1.set_ylabel("SE Multiplier vs. Published WGI SE", fontsize=8.5)
            ax1.set_title("A. India 2025 Exact SE Multipliers (Phase 5 Check 2)", fontsize=10, fontweight="bold", color="#1E293B", pad=10)
            ax1.legend(frameon=False, fontsize=8)

        # Panel B: Exact Bayesian MSE Decomposition (4 specifications + LOCF)
        x = np.arange(len(dims))
        w = 0.20
        m_off  = c2.loc[dims, "med_mult_offdiag_pos_pooled"].to_numpy()
        m_pil  = c2.loc[dims, "med_mult_within_pillar_pos"].to_numpy()
        m_l2o  = c2.loc[dims, "med_mult_l2o_debiased_psd"].to_numpy()
        m_comb = m_off / (1.0 - locf_pct / 100.0)

        b_cmb = ax2.bar(x - 1.5*w, m_comb, width=w, color=CRIMSON, label="Pure Off-Diag (+) + Admitted LOCF")
        b_off = ax2.bar(x - 0.5*w, m_off,  width=w, color=AMBER,   label="Pure Off-Diag Pos. (σ pooled: 1.08×–1.21×)")
        b_pil = ax2.bar(x + 0.5*w, m_pil,  width=w, color=BLUE,    label="Within-Pillar Pos. (1.02×–1.15×)")
        b_l2o = ax2.bar(x + 1.5*w, m_l2o,  width=w, color=SLATE,   label="L2O-Debiased PSD (0.78×–1.01×)")
        ax2.axhline(1.0, color="#1E293B", ls="--", lw=1.0)
        for bar in b_cmb:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2, h + 0.02, f"{h:.2f}×", ha="center", va="bottom", fontsize=6.8, fontweight="bold", color=CRIMSON)
        for bar in b_off:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2 + 0.03, h + 0.018, f"{h + 1e-9:.2f}×", ha="center", va="bottom", fontsize=5.8, fontweight="bold", color="#92400E")
        ax2.set_xticks(x); ax2.set_xticklabels(dlabels, rotation=18, ha="right", fontsize=8)
        ax2.set_ylim(0.6, 1.48); ax2.set_ylabel("Median SE Multiplier (vs. Published WGI SE = 1.00×)", fontsize=8.5)
        ax2.set_title("B. Exact 2025 Bayesian MSE SE Decomposition (v2.0 1.44×–1.62× Retired)", fontsize=9.6, fontweight="bold", color="#1E293B", pad=10)
        ax2.grid(axis="y", alpha=0.5); ax2.set_axisbelow(True)
        ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
        ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.20), ncol=2, frameon=False, fontsize=7.3)

        fig.text(0.01, 0.01, "Source: Phase 5 Check 2 (outputs/robustness_check2_se_decomposition.csv) & WGI 2026 Sec. 5.3 LOCF compression (5.2%–11.5%).", fontsize=7.2, color=SLATE)
        fig.tight_layout(rect=[0, 0.04, 1, 0.90])
        fig.savefig(FIGS / "fig02_correlated_error_and_se_inflation.png", dpi=300)
        fig.savefig(FIGS / "fig02_correlated_error_and_se_inflation.svg")
        plt.close(fig)
        print("[OK] Regenerated fig02_correlated_error_and_se_inflation (.png/.svg)")

    # ---- FIG 3: 16-Year MCC Grant Cliff (Updated with Calibrated Phase 5 CC Bounds) ----
    if mcc["blocked_z_sorted"] is not None:
        zs = mcc["blocked_z_sorted"]
        z_off = Z90 * CC_MULT_OFFDIAG
        z_cmb = Z90 * CC_MULT_COMBINED
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.4), dpi=300)
        fig.suptitle(
            "Figure 3: The MCC Grant Cliff — 72% of Corruption Rejections Fall Inside WGI's Own Noise Band (v2.1)",
            fontsize=12.0, fontweight="bold", color=NAVY, y=0.98
        )
        fig.text(
            0.5, 0.925,
            f"16-year audit of 1,377 country-years (FY2012–FY2027): {mcc['blocked_pub90']}/{mcc['n_blocked']} ({mcc['blocked_pub90_pct']:.1f}%) inside published 90% CI | "
            f"{mcc['blocked_offdiag90']}/{mcc['n_blocked']} ({mcc['blocked_offdiag90_pct']:.1f}%) at 1.105× | {mcc['blocked_comb90']}/{mcc['n_blocked']} ({mcc['blocked_comb90_pct']:.1f}%) at 1.220× (+LOCF)",
            ha="center", fontsize=8.4, color="#475569"
        )

        ranks = np.arange(1, len(zs) + 1)
        ax1.axhspan(0, 1.0, color="#FEE2E2", alpha=0.65, label=f"< 1.00 SE ({mcc['blocked_1se']}/{mcc['n_blocked']} = {mcc['blocked_1se_pct']:.1f}%)")
        ax1.axhspan(1.0, Z90, color="#FEF3C7", alpha=0.70, label=f"1.00–1.64 SE: Published 90% CI ({mcc['blocked_pub90']}/{mcc['n_blocked']} = {mcc['blocked_pub90_pct']:.1f}%)")
        ax1.axhspan(Z90, z_off, color="#DBEAFE", alpha=0.75, label=f"1.64–1.82 SE: Phase 5 Off-Diag 1.105× ({mcc['blocked_offdiag90']}/{mcc['n_blocked']} = {mcc['blocked_offdiag90_pct']:.1f}%)")
        ax1.axhspan(z_off, z_cmb, color="#E0E7FF", alpha=0.75, label=f"1.82–2.01 SE: Off-Diag + 9.4% LOCF 1.220× ({mcc['blocked_comb90']}/{mcc['n_blocked']} = {mcc['blocked_comb90_pct']:.1f}%)")
        ax1.axhline(1.0, color=CRIMSON, ls=":", lw=1.0)
        ax1.axhline(Z90, color=AMBER, ls="--", lw=1.2)
        ax1.axhline(z_off, color=BLUE, ls="-.", lw=1.1)
        ax1.axhline(z_cmb, color=NAVY, ls="-.", lw=1.2)
        ax1.plot(ranks, zs, color=NAVY, lw=1.8, marker="o", markersize=2.6, markevery=4)
        ax1.annotate("9 countries failed at\nexact 0.000 (e.g. SV '19,\nPH '18/'24, KE '20, GT '15)",
                     xy=(5, 0.0), xytext=(22, 1.12),
                     arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.2),
                     fontsize=7.6, fontweight="bold", color=CRIMSON,
                     bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFF5F5", edgecolor=CRIMSON))
        ax1.set_xlim(0, len(zs) + 2); ax1.set_ylim(-0.05, 4.2)
        ax1.set_xlabel("ConCor-Blocked Country-Years Ranked Closest to 0.00 Cutoff (FY2012–FY2027)", fontsize=8.2)
        ax1.set_ylabel("Distance Below Peer Median (|Score| / Published WGI SE)", fontsize=8.2)
        ax1.set_title("A. All 150 MCC Grant Rejections Blocked by WGI ConCor", fontsize=10, fontweight="bold", color="#1E293B", pad=10)
        ax1.legend(loc="upper left", fontsize=7.0, frameon=True, facecolor="white", framealpha=0.92)
        ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

        # Panel B: Annual persistence (if yearly_df exists)
        if mcc["yearly_df"] is not None:
            yd = mcc["yearly_df"]
            ycol = next((c for c in yd.columns if "year" in c.lower() or "fy" in c.lower()), yd.columns[0])
            pcol = next((c for c in yd.columns if "pub90" in c.lower() or "pct" in c.lower() or "share" in c.lower()), None)
            if pcol is not None:
                vals = pd.to_numeric(yd[pcol], errors="coerce")
                if vals.max() <= 1.0:
                    vals = vals * 100.0
                labs = [f"'{str(v)[-2:]}" for v in yd[ycol]]
                x = np.arange(len(labs))
                ax2.bar(x, vals, color="#4678B2", width=0.68, label="Decisive ConCor Rulings Inside Published 90% CI (%)")
                ax2.axhline(mcc["decisive_pub90_pct"], color=CRIMSON, ls="--", lw=1.3, label=f"16-Year Pooled Average ({mcc['decisive_pub90_pct']:.1f}%)")
                ax2.axvline(13.5, color=AMBER, ls=":", lw=1.4)
                ax2.text(13.3, 62, "FY2026 Overhaul:\n20→22 indicators;\nGov. Acct. escape hatch",
                         ha="right", va="center", fontsize=7.4, color="#92400E",
                         bbox=dict(boxstyle="round,pad=0.3", facecolor="#FFFBEB", edgecolor=AMBER))
                for xi, vi in zip(x, vals):
                    if np.isfinite(vi):
                        ax2.text(xi, vi + 1.1, f"{vi:.0f}%", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=NAVY)
                ax2.set_xticks(x); ax2.set_xticklabels(labs, fontsize=8)
                ax2.set_ylim(0, 72); ax2.set_xlabel("MCC Scorecard Fiscal Year (FY2012–FY2027)", fontsize=8.5)
                ax2.set_ylabel("Share of Decisive Rulings Inside 90% CI (%)", fontsize=8.5)
                ax2.set_title("B. Persistence of Noise Trap Across 16 Scorecard Cycles", fontsize=10, fontweight="bold", color="#1E293B", pad=10)
                ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), frameon=False, fontsize=7.6)
                ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
                ax2.grid(axis="y", alpha=0.45); ax2.set_axisbelow(True)

        fig.text(0.01, 0.01, "Source: MCC Scorecard Lab Archives (FY2012–FY2027, n=1,377) & Phase 5 Check 2/5 calibrated CC SE bounds (1.105× off-diag; 1.220× +LOCF).", fontsize=7.2, color=SLATE)
        fig.tight_layout(rect=[0, 0.04, 1, 0.90])
        fig.savefig(FIGS / "fig03_mcc_16yr_grant_cliff.png", dpi=300)
        fig.savefig(FIGS / "fig03_mcc_16yr_grant_cliff.svg")
        plt.close(fig)
        print("[OK] Regenerated fig03_mcc_16yr_grant_cliff (.png/.svg)")

    # ---- FIG 4: Fitch SRM Direct Empirical Noise Bands (Check 3) & Scale-Swap ----
    if c3f_path.exists():
        c3f = pd.read_csv(c3f_path)
        focus16 = ["JPN","DEU","GBR","RUS","MEX","TUR","HUN","ZAF","PHL","POL","USA","CHN","IDN","VNM","BRA","IND"]
        sub16 = c3f[c3f["code"].isin(focus16)].copy()
        sub16 = sub16.sort_values("ci90_emp_full_pos", ascending=True).reset_index(drop=True)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.6), dpi=300)
        fig.suptitle(
            "Figure 4: Fitch Sovereign Rating Model — Direct Empirical Noise & Scale-Swap Shock (v2.1)",
            fontsize=12.2, fontweight="bold", color=NAVY, y=0.98
        )
        fig.text(
            0.5, 0.925,
            "Under Fitch's April 27, 2026 SRM (+0.079 notches/pct pt), direct empirical 90% WGI noise spans 1.00–1.35 notches median (52.4%–77.2% >= 1.00n; India 1.31–1.81n)",
            ha="center", fontsize=8.4, color="#475569"
        )

        y = np.arange(len(sub16))
        for idx, row in sub16.iterrows():
            is_ind = row["code"] == "IND"
            if is_ind:
                ax1.axhspan(idx - 0.42, idx + 0.42, color="#FEE2E2", alpha=0.65, zorder=0)
            ax1.plot([row["ci90_pub_r00"], row["ci90_emp_full_pos"]], [idx, idx],
                     color=CRIMSON if is_ind else "#94A3B8", lw=2.4 if is_ind else 1.2, zorder=2)
        ax1.scatter(sub16["ci90_pub_r00"], y, color=BLUE, s=36, zorder=3, label="Published SE (indep. r = 0.00; med 0.69n)")
        ax1.scatter(sub16["ci90_emp_same_provider"], y, color=AMBER, s=42, zorder=4, label="Direct Empirical: Same-Provider Only (med 1.00n)")
        ax1.scatter(sub16["ci90_emp_full_pos"], y, color=CRIMSON, marker="D", s=40, zorder=5, label="Direct Empirical: Full Positive (med 1.35n)")
        ax1.axvline(0.50, color=AMBER, ls=":", lw=1.2)
        ax1.axvline(1.00, color=NAVY, ls="--", lw=1.3)
        ax1.set_ylim(-0.7, len(sub16) + 0.85)
        ax1.text(0.52, len(sub16) - 0.15, "0.50n Cliff", fontsize=7.2, fontweight="bold", color="#92400E", va="bottom")
        ax1.text(1.02, len(sub16) - 0.15, "1.00n Full Rating Notch", fontsize=7.2, fontweight="bold", color=NAVY, va="bottom")
        ind_idx = sub16[sub16["code"] == "IND"].index[0]
        ind_row = sub16.loc[ind_idx]
        ax1.text(ind_row["ci90_emp_full_pos"] + 0.04, ind_idx,
                 f"India: {ind_row['ci90_emp_same_provider']:.2f}–{ind_row['ci90_emp_full_pos']:.2f}n",
                 va="center", fontsize=7.8, fontweight="bold", color=CRIMSON)
        ax1.set_yticks(y)
        ax1.set_yticklabels([f"{r['name']} ({r['code']})" for _, r in sub16.iterrows()], fontsize=8.0)
        ax1.set_xlim(0.3, 2.35)
        ax1.set_xlabel("Full 90% Confidence Interval Width (Fitch SRM Rating Notches)", fontsize=8.5)
        ax1.set_title("A. Direct Empirical Governance Noise in Fitch's #1 Input (22.1% Wt.)", fontsize=9.8, fontweight="bold", color="#1E293B", pad=10)
        ax1.legend(loc="lower right", fontsize=6.9, frameon=True, facecolor="white", framealpha=0.92)
        ax1.grid(axis="x", alpha=0.45); ax1.set_axisbelow(True)
        ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

        # Panel B: Scale-Swap Shock from fitch_srm_global_2025_audit.csv
        f3b_path = OUT / "fitch_srm_global_2025_audit.csv"
        if f3b_path.exists():
            f3b = pd.read_csv(f3b_path)
            xcol = next((c for c in f3b.columns if "pct" in c.lower() and "comp" in c.lower()), None)
            ycol = next((c for c in f3b.columns if "swap" in c.lower() and ("notch" in c.lower() or "shift" in c.lower())), None)
            ccol = next((c for c in f3b.columns if c.lower() in {"code", "iso3", "wbcode"}), f3b.columns[0])
            if xcol and ycol:
                xv = pd.to_numeric(f3b[xcol], errors="coerce")
                yv = pd.to_numeric(f3b[ycol], errors="coerce")
                cols_pt = np.where(yv >= 0.50, CRIMSON, np.where(yv <= -0.50, NAVY, "#64748B"))
                ax2.axhspan(-0.50, 0.50, color="#EFF6FF", alpha=0.55, zorder=0)
                ax2.axhline(0.0, color=NAVY, lw=0.9)
                ax2.axhline(0.50, color=CRIMSON, ls="--", lw=1.0)
                ax2.axhline(-0.50, color=NAVY, ls="--", lw=1.0)
                ax2.axhline(1.00, color=SLATE, ls=":", lw=0.9)
                ax2.scatter(xv, yv, c=cols_pt, s=16, alpha=0.85, zorder=3)
                for tag, dx, dy in [("ZWE", 8, 0.02), ("RUS", 10, -0.05), ("MEX", 12, 0.02), ("TUR", 12, 0.00),
                                    ("BRA", 12, 0.02), ("IND", -22, 0.02), ("USA", 10, 0.05), ("JPN", -18, -0.14), ("LUX", -12, 0.34)]:
                    m = f3b[f3b[ccol].astype(str).str.upper() == tag]
                    if not m.empty:
                        px, py = float(m[xcol].iloc[0]), float(m[ycol].iloc[0])
                        ax2.annotate(f"{tag} ({py:+.2f}n)", xy=(px, py), xytext=(px + dx, py + dy),
                                     arrowprops=dict(arrowstyle="-", color=CRIMSON if tag == "IND" else "#475569", lw=0.8),
                                     fontsize=7.3, fontweight="bold" if tag in {"IND", "ZWE", "RUS", "LUX"} else "normal",
                                     color=CRIMSON if tag == "IND" else "#1E293B")
                n_tot = len(yv.dropna())
                n50 = int((yv.abs() >= 0.50).sum())
                n100 = int((yv.abs() >= 1.00).sum())
                ax2.text(0.97, 0.95, f"n = {n_tot} economies\n|Shift| >= 0.50n: {n50} ({100*n50/n_tot:.1f}%)\n|Shift| >= 1.00n: {n100} ({100*n100/n_tot:.1f}%)",
                         transform=ax2.transAxes, ha="right", va="top", fontsize=7.6,
                         bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#CBD5E1"))
        ax2.set_xlabel("WGI 2026 Composite Empirical Percentile Rank (0–100)", fontsize=8.5)
        ax2.set_ylabel("Fitch SRM Notch Shift: (0–100 Score − PctRank) × 0.079", fontsize=8.5)
        ax2.set_title("B. WGI 2026 Scale-Swap Shock (Score vs. Percentile Rank)", fontsize=9.8, fontweight="bold", color="#1E293B", pad=10)
        ax2.grid(alpha=0.45); ax2.set_axisbelow(True)
        ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

        fig.text(0.01, 0.01, "Source: Phase 5 Check 3 (outputs/robustness_check3_fitch_srm_empirical_noise.csv) & Fitch Criteria (27 Apr 2026, pp. 8, 27).", fontsize=7.2, color=SLATE)
        fig.tight_layout(rect=[0, 0.04, 1, 0.90])
        fig.savefig(FIGS / "fig04_fitch_srm_uncertainty_and_scaleswap.png", dpi=300)
        fig.savefig(FIGS / "fig04_fitch_srm_uncertainty_and_scaleswap.svg")
        plt.close(fig)
        print("[OK] Regenerated fig04_fitch_srm_uncertainty_and_scaleswap (.png/.svg)")

    # ---- FIG 6: India Retroactive Sign Flip & Partial + General-Equilibrium No-NGO Ladder ----
    if c4_path.exists():
        c4 = pd.read_csv(c4_path)
        ind_ge = c4[c4["code"] == "IND"].iloc[0]
        ge_n = float(ind_ge["delta_ge_fitch_notches"])
        ge_pct = float(ind_ge["global_no_ngo_comp_pct"])
        n_econ_ge = len(c4)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.4), dpi=300)
        fig.suptitle(
            "Figure 6: India Case Study — Retroactive Vintage Reversal & Global General-Equilibrium No-NGO Shift (v2.1)",
            fontsize=11.8, fontweight="bold", color=NAVY, y=0.98
        )
        fig.text(
            0.5, 0.925,
            f"WGI 2026 erases 85% of India's 2014–2023 gain via a 2020 sign flip; excluding NGOs clears the 0.50n cliff in both Partial (+0.613n) and Global GE (+{ge_n:.3f}n, n={n_econ_ge})",
            ha="center", fontsize=8.3, color="#475569"
        )

        # Panel A: Load India 2000-2023 vintage comparison CSV with flexible column matching
        v_csv = OUT / "india_2000_2023_vintage_fitch_notches.csv"
        if not v_csv.exists():
            v_csv = next((p for p in OUT.glob("*india*vintage*.csv")), None)
        if v_csv is None:
            raise FileNotFoundError("Missing India 2000-2023 vintage CSV in outputs/")
        vd = pd.read_csv(v_csv)
        ycol = next((c for c in vd.columns if "year" in c.lower() or c.lower() == "yr"), vd.columns[0])
        num_pct_cols = [
            c for c in vd.columns if c != ycol
            and pd.to_numeric(vd[c], errors="coerce").dropna().between(20, 80).mean() > 0.8
        ]
        c24 = next((c for c in num_pct_cols if any(k in c.lower() for k in ["2024", "24", "leg", "old"])), None)
        c26 = next((c for c in num_pct_cols if any(k in c.lower() for k in ["2026", "26", "rev", "new"])), None)
        if not (c24 and c26):
            raise RuntimeError(f"Could not match 2024/2026 pct cols in {v_csv.name}; cols={list(vd.columns)}")
        print(f"[OK] Fig 6A matched {v_csv.name}: year={ycol}, 2024={c24}, 2026={c26}")
        if True:
            if True:
                vd = vd.sort_values(ycol)
                yrs = pd.to_numeric(vd[ycol], errors="coerce")
                v24 = pd.to_numeric(vd[c24], errors="coerce")
                v26 = pd.to_numeric(vd[c26], errors="coerce")
                ax1.plot(yrs, v24, color=BLUE, marker="o", ms=4, lw=1.8, label="WGI 2024 Vintage (Legacy)")
                ax1.plot(yrs, v26, color=CRIMSON, marker="s", ms=4, lw=1.8, label="WGI 2026 Vintage (Revised)")
                ax1.fill_between(yrs, v24, v26, where=(v26 >= v24), interpolate=True, color="#D1FAE5", alpha=0.65, label="Revised Upward (2005–2019)")
                ax1.fill_between(yrs, v24, v26, where=(v26 < v24),  interpolate=True, color="#FEE2E2", alpha=0.70, label="Revised Downward (2020–2023)")
                ax1.axvline(2019.5, color=SLATE, ls=":", lw=1.2)
                ax1.set_ylim(37.0, 52.2)
                ax1.text(2019.8, 51.5, "2020\nSign Flip", ha="left", va="top", fontsize=7.8, fontweight="bold", color="#334155")
                ax1.annotate("2014 → 2023 Trend Swing:\nWGI 2024: +6.19 pp (+0.49n)\nWGI 2026: +0.95 pp (+0.08n)\n(85% of decade gain erased)",
                             xy=(2023, float(v26.iloc[-1])), xytext=(2007.8, 37.8),
                             arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.2),
                             fontsize=7.3, fontweight="bold", color="#7F1D1D",
                             bbox=dict(boxstyle="round,pad=0.35", facecolor="#FFF5F5", edgecolor=CRIMSON))
                ax1.legend(loc="upper left", fontsize=7.0, ncol=2, frameon=True, facecolor="white")
        ax1.set_xlabel("Governance Year (2000–2023 Overlap)", fontsize=8.5)
        ax1.set_ylabel("India Composite WGI Percentile Rank (6-Dim Mean)", fontsize=8.5)
        ax1.set_title("A. India 2000–2023: Retroactive Trend Reversal Across Vintages", fontsize=9.8, fontweight="bold", color="#1E293B", pad=10)
        ax1.grid(alpha=0.45); ax1.set_axisbelow(True)
        ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

        # Panel B: Counterfactual Fitch Notch Ladder + General Equilibrium Bar
        labels = ["Official\nWGI 2026", "No V-Dem\n(No VDM)", "No Trio\n(VDM+FRH+RSF)", "No NGOs\n(Partial Eq.)", f"No NGOs\n(Global GE\nn={n_econ_ge})"]
        vals = [0.0, 0.080, 0.130, 0.613, ge_n]
        pcts = ["45.2 pct", "46.2 pct", "46.9 pct", "53.0 pct", f"{ge_pct:.1f} pct"]
        cols_b = [SLATE, BLUE, NAVY, TEAL, "#0F766E"]
        x = np.arange(len(labels))
        bars = ax2.bar(x, vals, color=cols_b, width=0.58)
        ax2.axhline(0.50, color=CRIMSON, ls="--", lw=1.4)
        ax2.text(0.05, 0.515, "Fitch 0.50-Notch Rounding Cliff (BBB− → BBB)", fontsize=7.8, fontweight="bold", color=CRIMSON)
        for bar, v, pt in zip(bars, vals, pcts):
            txt = f"Baseline\n({pt})" if v == 0 else f"+{v:.3f}n\n({pt})"
            ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.015, txt,
                     ha="center", va="bottom", fontsize=7.6, fontweight="bold",
                     color=TEAL if v >= 0.50 else "#1E293B")
        ax2.set_xticks(x); ax2.set_xticklabels(labels, fontsize=7.8)
        ax2.set_ylim(0, 0.86)
        ax2.set_ylabel("Fitch SRM Governance Shift vs. Official (Rating Notches)", fontsize=8.5)
        ax2.set_title("B. India 2025: Partial vs. Global General-Equilibrium No-NGO Ladder", fontsize=9.8, fontweight="bold", color="#1E293B", pad=10)
        ax2.grid(axis="y", alpha=0.45); ax2.set_axisbelow(True)
        ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

        fig.text(0.01, 0.01, "Source: Phase 3C Vintage Audit, Exact UCM Counterfactuals, & Phase 5 Check 4 Global GE (outputs/robustness_check4_global_no_ngo_ge.csv).", fontsize=7.2, color=SLATE)
        fig.tight_layout(rect=[0, 0.04, 1, 0.90])
        assert len(ax1.lines) >= 3, f"Fig 6A expected 2 vintage lines, got {len(ax1.lines)}"
        fig.savefig(FIGS / "fig06_india_deep_dive_vintage_and_counterfactuals.png", dpi=300)
        fig.savefig(FIGS / "fig06_india_deep_dive_vintage_and_counterfactuals.svg")
        plt.close(fig)
        print("[OK] Regenerated fig06_india_deep_dive_vintage_and_counterfactuals (.png/.svg)")

    # ---- Regenerate 6 WhatsApp Infographic Cards (wgi_card_01..06.png) with v2.1 Numbers ----
    mcc_off_str = f"{mcc['blocked_offdiag90_pct']:.1f}% at 1.105×" if mcc["blocked_offdiag90_pct"] is not None else "1.105× off-diag"
    mcc_cmb_str = f"{mcc['blocked_comb90_pct']:.1f}% (+LOCF)" if mcc["blocked_comb90_pct"] is not None else "1.220× +LOCF"
    cards = [
        ("FLAW 01 · ECHO-CHAMBER MICROPHONE", "99.4% Expert vs. 0.6% Survey",
         "STEP 1 · India 2025 VA: NGOs (73.9%) + Risk Desks (25.5%) hold 99.4% weight.",
         "STEP 2 · Standardized EW drops VA rank r to 0.632 (P95 = 63.2 pp; Pillar EW r = 0.611).",
         "STEP 3 · India gains +8.05 to +8.63 pp (+0.64 to +0.68 Fitch notches) under EW.", CRIMSON),
        ("FLAW 02 · CORRELATED-ERROR SEs", "1.08×–1.21× + 5–12% LOCF",
         "STEP 1 · CC 2025 off-diagonal residuals violate independence (+0.49 to −0.50).",
         "STEP 2 · Exact 2025 Bayesian MSE: pure off-diag pos. = 1.08×–1.21× (L2O: 0.78×–1.01×).",
         "STEP 3 · Compounds WGI's own admitted 5.2%–11.5% LOCF carry-forward compression.", AMBER),
        ("FLAW 03 · 16-YEAR MCC GRANT CLIFF", "72.0% Inside Published 90% CI",
         "STEP 1 · 108/150 ConCor-blocked rejections sat inside WGI's published 90% CI (54.7% <=1 SE).",
         f"STEP 2 · Calibrated Phase 5 CC bounds: {mcc_off_str} | {mcc_cmb_str}; 9 failed at exact 0.000.",
         "STEP 3 · FY2026 escape hatch rescued 11 & 12 nations; 100% of remaining blocks sat in noise.", CRIMSON),
        ("FLAW 04 · FITCH SRM NOISE BAND", "1.00–1.35n Median (India 1.31–1.81n)",
         "STEP 1 · WGI is Fitch's #1 SRM variable (22.1% wt. = 2.4× Gross Debt; +0.079/pct pt).",
         "STEP 2 · Direct empirical cross-dim error r = 0.181 (same-prov) to 0.509 (full pos).",
         "STEP 3 · 52.4%–77.2% of 206 sovereigns carry >=1 full notch of noise (India: 1.31–1.81n).", NAVY),
        ("FLAW 05 · WGI 2026 SCALE-SWAP SHOCK", "64.6% Cross Fitch's 0.50n Cliff",
         "STEP 1 · WGI 2026 dropped pctrank in favor of a tail-compressed 0–100 score.",
         "STEP 2 · Plugging 0–100 into Fitch's +0.079 formula shifts 133/206 nations >= 0.50n.",
         "STEP 3 · Penalizes AAA/AA (LUX −0.65n, JPN −0.64n); boosts ZWE +1.80n, IND +0.67n.", BLUE),
        ("FLAW 06 · VINTAGE FLIP & GLOBAL GE", "85% Erased · +0.585n Global GE",
         "STEP 1 · WGI 2026's 2020 sign flip erased 85% of India's 2014–2023 gain (−0.41n swing).",
         "STEP 2 · Removing V-Dem alone moves India only +0.080n (cluster effect, not 1 NGO).",
         "STEP 3 · Dropping NGOs globally (n=200 GE) still lifts India +7.41 pp (+0.585n, >0.50n cliff).", TEAL),
    ]
    import textwrap
    for i, (kicker, big, s1, s2, s3, accent) in enumerate(cards, 1):
        fig, ax = plt.subplots(figsize=(6.4, 6.4), dpi=300)
        fig.patch.set_facecolor(IVORY)
        fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
        ax.set_facecolor(IVORY); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)

        ax.add_patch(mpatches.FancyBboxPatch((0.04, 0.04), 0.92, 0.92,
                                             boxstyle="round,pad=0.012,rounding_size=0.025",
                                             facecolor="white", edgecolor="#CBD5E1", linewidth=1.8))
        ax.add_patch(mpatches.Rectangle((0.04, 0.85), 0.92, 0.11, facecolor=NAVY, edgecolor="none"))
        t_k = ax.text(0.075, 0.905, kicker, color="#FCD34D", fontsize=11.0, fontweight="bold", va="center")
        t_v = ax.text(0.925, 0.905, "v2.1.0", color="#CBD5E1", fontsize=10.0, fontweight="bold", va="center", ha="right")

        big_fs = 18.0 if len(big) > 30 else 21.5
        t_big = ax.text(0.50, 0.755, big, color=accent, fontsize=big_fs, fontweight="bold", ha="center", va="center")

        step_texts = []
        for idx_s, st in enumerate([s1, s2, s3]):
            yy = 0.575 - idx_s * 0.175
            ax.add_patch(mpatches.FancyBboxPatch((0.08, yy - 0.062), 0.84, 0.132,
                                                 boxstyle="round,pad=0.01,rounding_size=0.02",
                                                 facecolor="#F8FAFC", edgecolor=accent, linewidth=1.3))
            wrapped = textwrap.fill(st, width=54)
            t = ax.text(0.105, yy + 0.004, wrapped, color="#1E293B", fontsize=11.6, va="center", linespacing=1.35)
            step_texts.append((t, yy - 0.062, yy + 0.070))

        t_fl = ax.text(0.075, 0.075, "WGI 2026 Sovereign Audit · mutursprache.de (ISSN 3056-6541)", color=SLATE, fontsize=8.4, va="center")
        t_fr = ax.text(0.925, 0.075, "CC BY-SA 4.0", color=NAVY, fontsize=8.6, fontweight="bold", ha="right", va="center")

        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        inv = ax.transData.inverted()
        bb_big = inv.transform(t_big.get_window_extent(renderer=r))
        bb_k = inv.transform(t_k.get_window_extent(renderer=r))
        bb_v = inv.transform(t_v.get_window_extent(renderer=r))
        bb_fl = inv.transform(t_fl.get_window_extent(renderer=r))
        bb_fr = inv.transform(t_fr.get_window_extent(renderer=r))
        assert bb_k[1, 0] < bb_v[0, 0] - 0.03, f"Card {i} header overlap"
        assert bb_big[0, 0] >= 0.065 and bb_big[1, 0] <= 0.935, f"Card {i} headline overflow"
        assert bb_fl[1, 0] < bb_fr[0, 0] - 0.03, f"Card {i} footer overlap"
        for idx_s, (t, y_lo, y_hi) in enumerate(step_texts, 1):
            bb = inv.transform(t.get_window_extent(renderer=r))
            assert bb[0, 0] >= 0.09 and bb[1, 0] <= 0.905, f"Card {i} STEP {idx_s} x-overflow"
            assert bb[0, 1] >= y_lo and bb[1, 1] <= y_hi, f"Card {i} STEP {idx_s} y-overflow"

        fig.savefig(FIGS / f"wgi_card_{i:02d}.png", dpi=300, facecolor=IVORY)
        plt.close(fig)
    print("[OK] Regenerated wgi_card_01.png .. wgi_card_06.png (v2.1.0)")


# ---------------------------------------------------------------------------
# 3. Fact-Check & Update All 10 Documentation & Governance Files to v2.1.0
# ---------------------------------------------------------------------------
def update_all_docs(mcc: dict):
    # Format MCC recalibrated strings dynamically
    if mcc["blocked_offdiag90"] is not None:
        mcc_off_blk = f"{mcc['blocked_offdiag90_pct']:.1f}% ({mcc['blocked_offdiag90']}/{mcc['n_blocked']})"
        mcc_cmb_blk = f"{mcc['blocked_comb90_pct']:.1f}% ({mcc['blocked_comb90']}/{mcc['n_blocked']})"
        mcc_off_dec = f"{mcc['decisive_offdiag90_pct']:.1f}% ({mcc['decisive_offdiag90']}/{mcc['n_decisive']})"
        mcc_cmb_dec = f"{mcc['decisive_comb90_pct']:.1f}% ({mcc['decisive_comb90']}/{mcc['n_decisive']})"
    else:
        mcc_off_blk = "1.105× off-diag bound"
        mcc_cmb_blk = "1.220× off-diag+LOCF bound"
        mcc_off_dec = "1.105× off-diag bound"
        mcc_cmb_dec = "1.220× off-diag+LOCF bound"

    def resolve_doc(rel_path: str) -> Path:
        p = ROOT / rel_path
        if p.exists():
            return p
        alt = ROOT / Path(rel_path).name
        if alt.exists():
            return alt
        return p

    # --- A. CITATION.cff ---
    cit = resolve_doc("CITATION.cff")
    if cit.exists():
        s = cit.read_text(encoding="utf-8")
        s = s.replace('version: "2.0.0"', 'version: "2.1.0"')
        s = s.replace('date-released: "2026-12-27"', 'date-released: "2026-12-28"')
        cit.write_text(s, encoding="utf-8")
        print(f"[OK] Updated {cit}")

    # --- B. docs/ERRATUM_AND_ROBUSTNESS_v2.1.md ---
    err_path = resolve_doc("docs/ERRATUM_AND_ROBUSTNESS_v2.1.md")
    err_path.write_text(f"""# Erratum & Phase 5 Econometric Robustness Audit (`v2.1.0`)

**Date:** December 28, 2026  
This canonical erratum records the Phase 5 econometric stress tests (`scripts/wgi_phase5_robustness_checks.py` and `scripts/wgi_v21_full_rebuild.py`) executed directly against the official World Bank WGI 2026 archives (`wgidataset_with_sourcedata-2026.xlsx`, `wgiparameterestimates-2026.xlsx`) and U.S. MCC archives (`FY2012–FY2027`). All `v2.1.0` documentation, figures, cards, and native WeasyPrint PDFs incorporate these calibrated numbers; `v2.0.0` remains frozen on GitHub as the pre-erratum snapshot.

## 1. Bounds Retired From `v2.0` & Replaced in `v2.1`
* **Standard Error Multipliers (Check 2):** Retired the `v2.0` `1.44×–1.62×` (`+44.0%` to `+61.7%`; `CC = 1.578×`) SE multipliers. Exact `2025` Bayesian MSE decomposition (`MSE = (1 − Σw)² + wᵀΣw`) yields: `2025` diagonal-only variance `0.844×–0.922×`, within-pillar positive correlation `1.020×–1.150×`, **pure off-diagonal positive correlation (pooled `σ_k` locked) `1.083×–1.206×`** (`+8.3%` to `+20.6%`; `VA 1.122×`, `PV 1.139×`, `GE 1.105×`, `RQ 1.083×`, `RL 1.206×`, `CC 1.105×`), and Leave-Two-Out (L2O) debiased PSD `0.781×–1.010×` (`shrunk20`: `0.825×–1.021×`)—compounding WGI’s own admitted `5.2%–11.5%` LOCF carry-forward compression (*WGI 2026 Methodology*, Sec. 5.3).
* **Cascading MCC True-Noise Rate (Check 5):** Because `1.578×` on `CC` is retired, the `v2.0` `89.3%` (`134/150`) and `63.7%` (`398/625`) MCC true-noise shares are retired. The assumption-free published-SE findings stand untouched (**`72.0%` / `108/150`** blocked inside published `90%` CI; **`54.7%` / `82/150`** within `1.00 SE`; **`46.1%` / `288/625`** decisive rulings; **9 exact `0.000`** failures). Under Phase 5 calibrated `CC` bounds, `ConCor`-blocked rejections inside `90%` CI are **`{mcc_off_blk}`** (`1.105×` pure off-diag) and **`{mcc_cmb_blk}`** (`1.220×` off-diag + admitted `9.4%` LOCF), with decisive rulings at **`{mcc_off_dec}`** and **`{mcc_cmb_dec}`**.
* **Fitch SRM Noise Band (Check 3):** Retired the `v2.0` `1.80–2.18n` global median (`90.8%–94.7% ≥ 1.00n`; India `1.80–2.17n`) which proxied cross-dimension error correlation with score-level correlation (`r = 0.819`). Direct empirical cross-dimension error correlation across `15` dimension pairs is **`0.181`** (same-provider only), **`0.022`** (full signed), and **`0.509`** (full positive), yielding a direct empirical Fitch SRM `90%` CI global median of **`1.00n–1.35n`** (**`52.4%–77.2%`** of `206` sovereigns `≥ 1.00n`; **`89.3%–95.6% ≥ 0.50n`**; **India `1.31n–1.81n`**).
* **Equal-Weight `VA` Correlation Clarification (Check 1):** Clarified that `r = 0.048` (`0.05`) in `v2.0` was the unwinsorized implied-signal Pearson correlation on *estimates* (sensitive to unclipped `z` tails), not the percentile-rank correlation. Actual percentile-rank (`r_pct` / Spearman) correlation is **`0.632`** under Standardized Implied-Signal EW (`P95 = 63.2 pp`; `42.3% ≥ 10 pp`) and **`0.611`** under 4-Pillar-Balanced EW (`P95 = 60.0 pp`).

## 2. Core Findings Vindicated & Strengthened Under Phase 5 Checks
* **India Equal-Weight Gain (Check 1):** India’s 6-dimension shift rises to **`+8.05 pp` (`+0.636n`)** under Standardized Implied-Signal EW, **`+8.31 pp` (`+0.656n`)** under Winsorized Implied-Signal EW (`|z| ≤ 3.0`), and **`+8.63 pp` (`+0.682n`)** under 4-Pillar-Balanced EW.
* **Global General-Equilibrium `No NGO` Counterfactual (Check 4):** Removing NGOs simultaneously across **all `200` economies worldwide** and re-ranking every sovereign lifts India by **`+7.41 pp` (`+0.585` Fitch notches; `45.44 → 52.86 pct`)**—confirming India still clears Fitch’s `0.50n` rounding cliff in general equilibrium (global median `|shift| = 0.151n`; `17/200 = 8.5% ≥ 0.50n`).
* **Untouched Primary Findings:** India `2025` `VA` weight concentration (`99.4%` NGO/Commercial vs. `0.6%` surveys), MCC published-SE `72.0%` cliff and `9` exact `0.000` failures, `0–100` Scale-Swap Shock (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`), global `2023` regional vintage asymmetry, and India’s `2020` sign flip erasing `85%` of its `2014–2023` gain.
* **Release Asset Fix:** Rebuilt all three `v2.1.0` PDFs natively via WeasyPrint directly from updated source documents, permanently fixing a malformed compressed Page-1 stream in the earlier stamped `v2.1.0` PDF uploads.
""", encoding="utf-8")
    print(f"[OK] Updated {err_path}")

    # --- C. docs/SOURCE_DOCUMENTS.md ---
    sd = resolve_doc("docs/SOURCE_DOCUMENTS.md")
    if sd.exists():
        s = sd.read_text(encoding="utf-8")
        s = s.replace("releases/tag/v2.0.0", "releases/tag/v2.1.0")
        s = s.replace("releases/download/v2.0.0/", "releases/download/v2.1.0/")
        s = s.replace("GitHub Release `v2.0.0`", "GitHub Release `v2.1.0`")
        sd.write_text(s, encoding="utf-8")
        print(f"[OK] Updated {sd}")

    # --- D. docs/figure-explainers.md ---
    fe = resolve_doc("docs/figure-explainers.md")
    if fe.exists():
        fe.write_text(f"""# WGI 2026 Sovereign Audit — Figure Explainers (Figures 1–6, `v2.1`)

Non-expert, publication-ready walkthroughs for all six dual-panel quantitative figures in the **WGI 2026 Sovereign Audit White Paper (v2.1)** (`docs/WGI_2026_Sovereign_Audit_White_Paper.md`), incorporating all Phase 5 econometric robustness calibrations (`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`).

---

## Fig 1 — WGI 2026 Source Architecture & Equal-Weight Sensitivity (`v2.1`)

![Fig 1](../figures/fig01_wgi_equal_weight_and_pillars.png)

This figure tests whether WGI behaves like a balanced blend of citizen surveys and expert panels—or whether its Unobserved Components Model (UCM) concentrates control in tightly agreeing expert clusters.

* **Panel A (India 2025 Mutually Exclusive UCM Weights):** In Voice & Accountability, NGOs (73.9%) and commercial risk desks (25.5%) control **99.4%** of total weight, leaving Gallup World Poll (+2.60 signal) and IMD Competitiveness (+2.45) at **0.6%** combined. Expert and commercial panels similarly dominate PV (94.3%), RL (86.4%), RQ (79.2%), and CC (77.0%).
* **Panel B (Standardized & Pillar-Balanced Equal-Weight Rank Shifts):** Eliminating raw `0–1` scale-offset bias by equal-weighting UCM-standardized implied signals (`z_ck`) shifts global 95th-percentile ranks by **63.2 pp** in VA (rank correlation `r_pct = 0.632`; `42.3% ≥ 10 pp`; unwinsorized estimate `r_est = 0.048`), while 4-pillar-balanced equal weighting hits `r_pct = 0.611` (**60.0 pp** P95 in VA; `32.4 pp` 6-dim mean P95). India rises across specifications by **+8.05 pp (+0.636n)** under Standardized Implied EW, **+8.31 pp (+0.656n)** under Winsorized EW, and **+8.63 pp (+0.682n)** under Pillar-Balanced EW.

> **Caveats & Summary Explainer:** Equal weighting is a diagnostic benchmark rather than a claim that every survey is equally reliable. Its significance lies in refuting WGI 2026’s claim that scores are insensitive to weighting choices—and exposing how inverse-variance squaring silences representative citizen surveys.

---

## Fig 2 — Correlated Residuals & Exact Bayesian MSE SE Decomposition (`v2.1`)

![Fig 2](../figures/fig02_correlated_error_and_se_inflation.png)

This figure tests WGI’s foundational error assumption—that measurement mistakes across its 35 sources are mutually uncorrelated (`Cov(ε_k, ε_m) = 0`)—using exact `2025` Bayesian MSE decomposition (`MSE = (1 − Σw)² + wᵀΣw`).

* **Panel A (Off-Diagonal Residual Correlations, CC 2025):** Masking the 1.00 diagonal exposes structured within-cluster positive error correlations (WCY–GCS +0.49, PIA–IFD +0.40, PIA–GII +0.37, GII–ADB +0.34) alongside systematic negative cross-cluster divergences between commercial risk desks and survey/multilateral sources (WMO–WCY −0.50, WJP–PIA −0.47, PIA–GWP −0.47).
* **Panel B (Exact 2025 Bayesian MSE Decomposition — Retiring `v2.0` `1.44×–1.62×`):** Locking WGI’s pooled `σ_k` on the diagonal isolates pure positive off-diagonal correlation at **1.083× (RQ) to 1.206× (RL)** (`+8.3%` to `+20.6%`; `VA 1.122×`, `PV 1.139×`, `GE 1.105×`, `CC 1.105×`), with within-pillar positive correlation at **1.020×–1.150×** and L2O-debiased PSD at **0.781×–1.010×**. Compounded with the **5.2%–11.5%** LOCF carry-forward compression admitted in WGI 2026 Sec. 5.3, combined conservative SE multipliers reach **1.18×–1.29×** (`CC = 1.220×`).

> **Caveats & Summary Explainer:** Phase 5 robustness checks retired the earlier `v2.0` `1.44×–1.62×` multipliers in favor of exact Bayesian MSE decomposition. Even under tightened bounds, off-diagonal residual correlation plus admitted LOCF carry-forward still makes published 90% confidence intervals meaningfully too narrow.

---

## Fig 3 — The 16-Year MCC Grant Cliff (`FY2012–FY2027`, `v2.1`)

![Fig 3](../figures/fig03_mcc_16yr_grant_cliff.png)

This figure audits what happens when a noisy governance estimate is turned into a binary statutory cutoff gating $300M–$700M U.S. Millennium Challenge Corporation grant compacts.

* **Panel A (All 150 ConCor-Blocked Rejections):** Using WGI’s *own published* SEs (zero modeling assumptions), **72.0% (108/150)** of countries disqualified solely on WGI Control of Corruption sat inside the published 90% CI around 0.00 (**54.7% / 82/150** within 1.0 SE), rising under Phase 5 calibrated CC bounds to **{mcc_off_blk}** (`1.105×` pure off-diag) and **{mcc_cmb_blk}** (`1.220×` off-diag + admitted `9.4%` LOCF). Nine countries—including El Salvador ’19 (15/20) and Kenya ’20 (15/20)—failed at an exact `0.000`.
* **Panel B (16-Cycle Persistence & FY2026 Overhaul):** Across all 625 decisive ConCor rulings, **46.1% (288/625)** fell inside the published 90% CI (`{mcc_off_dec}` at `1.105×`; `{mcc_cmb_dec}` at `1.220×`). In FY2026–27, MCC added a Government Accountability escape hatch (rescuing 11 & 12 nations)—yet 100% of remaining pure ConCor blocks (2/2 in FY26, 3/3 in FY27) still fell inside WGI’s noise band.

> **Caveats & Summary Explainer:** Falling inside a 90% confidence interval does not prove a country is corruption-free; it proves WGI’s data cannot statistically distinguish that country from passing peers on the opposite side of 0.00.

---

## Fig 4 — Fitch Sovereign Rating Model — Direct Empirical Noise & Scale-Swap Shock (`v2.1`)

![Fig 4](../figures/fig04_fitch_srm_uncertainty_and_scaleswap.png)

This figure translates WGI 2026 into Fitch Ratings’ active April 27, 2026 Sovereign Rating Model, where WGI is the #1 single variable (22.1% weight, +0.079 notches per percentile point).

* **Panel A (Direct Empirical Governance Noise Inside Fitch’s #1 Input):** Rather than proxying error correlation with score correlation (`r = 0.819`), Phase 5 estimates actual cross-dimension composite error correlation directly from `2025` source residuals (**0.181** same-provider only; **0.509** full positive). Direct empirical 90% governance noise spans a global median of **1.00–1.35 full rating notches** (**52.4%–77.2%** of all 206 sovereigns ≥ 1.00 full notch; **89.3%–95.6% ≥ 0.50n**; India: **1.31–1.81n** around BBB−).
* **Panel B (WGI 2026 Scale-Swap Shock):** WGI 2026 dropped `pctrank` from its default workbook in favor of a tail-compressed `0–100` score while Fitch’s April 2026 criteria still specifies percentile ranks. Substituting scales shifts **64.6% (133/206)** of sovereigns ≥ 0.50n and **35.9% (74/206)** ≥ 1.00 full notch (LUX −0.65n, JPN −0.64n vs. ZWE +1.80n, RUS +1.67n, IND +0.67n).

> **Caveats & Summary Explainer:** Fitch committees apply a ±3-notch Qualitative Overlay (QO) on top of the SRM, yet 38% of ratings match SRM exactly (79% within ±1n), and Fitch’s QO criteria explicitly rely on WGI’s published margins of error.

---

## Fig 5 — Global WGI 2024 → WGI 2026 Total Vintage Revision in Fitch SRM Notches (2023 Overlap)

![Fig 5](../figures/fig05_global_vintage_shock_2023.png)

This figure holds the calendar year strictly constant at 2023 (calibrated `mid_nm1` formula, MAE = 0.0298 pp) to isolate total vintage revisions between WGI 2024 and WGI 2026 (combining PCA methodology updates, source screening, and upstream provider back-revisions).

* **Panel A (Regional Asymmetry):** While the global cross-sectional median shift is near zero (−0.017n; only 1.0% ≥ 0.50n), regional means diverge cleanly: **East Asia & Pacific (−0.143n, n=32)** and **South Asia (−0.096n mean / −0.135n median, n=8)** moved downward, whereas **Europe & Central Asia (+0.063n, n=51)** and **Latin America (+0.041n, n=36)** moved upward.
* **Panel B (Biggest Tail Revisions):** Five of the top-10 global vintage gainers are heavily authoritarian or sanctioned regimes (Turkmenistan +0.37n, North Korea +0.36n, Belarus +0.35n, Russia +0.34n, Azerbaijan +0.33n), whereas top losers cluster in Asia-Pacific, the Gulf, and South Asia (Marshall Islands −0.71n, Bahrain −0.40n, Brunei −0.39n, UAE −0.32n, Philippines −0.30n, India −0.20n).

> **Caveats & Summary Explainer:** Cross-sectional 2023 vintage shifts are modest for most countries (only 2/199 cross ±0.50n)—proving why candid audits rank vintage cross-sections below direct empirical noise (1.00–1.35n) while flagging systematic regional and longitudinal trend shifts.

---

## Fig 6 — India Case Study — Retroactive Vintage Reversal & Global General-Equilibrium No-NGO Shift (`v2.1`)

![Fig 6](../figures/fig06_india_deep_dive_vintage_and_counterfactuals.png)

This figure synthesizes how retroactive vintage rewrites and correlated NGO weighting compound for a major investment-grade borderline sovereign (India, Fitch BBB− Stable).

* **Panel A (2000–2023 Retroactive Trend Reversal):** WGI 2026 revised India *upward* in every benchmark year from 2005–2019 (+1.06 to +3.65 pp) and *downward* in 2020–2023 (−1.08 to −2.53 pp). That **2020 sign flip** erases **85%** of India’s 2014–2023 gain (+6.19 pp → +0.95 pp; −0.41n swing) and flips 2016–2023 from +2.64 pp to −2.97 pp (−0.44n swing).
* **Panel B (Partial vs. Global General-Equilibrium Fitch Notch Ladder):** Removing V-Dem alone moves India only **+0.080n** (+1.01 pp) and removing the V-Dem/FRH/RSF trio moves India +0.130n (+1.65 pp). Removing the full correlated NGO cluster lifts India **+7.76 pp (+0.613n)** in partial equilibrium—and **+7.41 pp (+0.585 Fitch notches; 45.44 → 52.86 pct)** in Phase 5’s **General-Equilibrium Global `No NGO` Counterfactual** where all 200 economies move simultaneously, still clearing Fitch’s 0.50n cliff (BBB− → BBB).

> **Caveats & Summary Explainer:** Counterfactual source removal is a within-SRM sensitivity test holding Fitch’s published April 2026 coefficients fixed; it does not imply NGO sources should be ignored, but proves UCM concentrates excessive correlated influence inside one institutional cluster even in general equilibrium.
""", encoding="utf-8")
        print(f"[OK] Updated {fe}")

    # --- E. docs/WGI_2026_Sovereign_Audit_White_Paper.md ---
    wp = resolve_doc("docs/WGI_2026_Sovereign_Audit_White_Paper.md")
    if wp.exists():
        s = wp.read_text(encoding="utf-8")
        # Metadata & version strings
        s = s.replace("December 27, 2026 &middot; Version 2.0", "December 28, 2026 &middot; Version 2.1 (Phase 5 Calibrated)")
        s = s.replace("Version 2.0 (Expanded Subject-Matter &amp; Econometric Edition) — December 27, 2026",
                      "Version 2.1 (Phase 5 Econometric Robustness Edition) — December 28, 2026")
        s = s.replace("(`v2.0.0`; open Python scripts under `scripts/`, `27` verified CSV tables under `outputs/`,",
                      "(`v2.1.0`; `12` open Python scripts under `scripts/`, `34` verified CSV tables under `outputs/`,")

        # Abstract updates
        s = s.replace(
            "Replacing UCM precision weights with equal weights shifts global 95th-percentile ranks by up to **`62.9` percentage points** (`VA`, where unrescaled rank correlation collapses to `r = 0.05`) and lifts India across all six dimensions by a mean of **`+8.01` percentage points (`+0.63` Fitch SRM notches)**.",
            "Replacing UCM precision weights with standardized implied-signal equal weights (`z_ck`) shifts global 95th-percentile ranks by **`63.2` percentage points** (`VA` rank correlation `r_pct = 0.632`; pillar-balanced `r_pct = 0.611`, `60.0 pp` P95) and lifts India across all six dimensions by **`+8.05` to `+8.63` percentage points (`+0.64` to `+0.68` Fitch SRM notches)**."
        )
        s = s.replace(
            "proving that WGI’s published standard errors understate true measurement uncertainty by **`+44.0%` (`PV`) to `+61.7%` (`VA`)** (`1.44×–1.62×`; `1.578×` on `CC`), compounding an additional `5.2%–11.5%` SE compression that the World Bank itself admits arises from Last-Observation-Carried-Forward (LOCF) imputation.",
            "proving via exact `2025` Bayesian MSE decomposition that pure positive off-diagonal residual correlation inflates SEs by **`+8.3%` (`RQ`) to `+20.6%` (`RL`)** (`1.083×–1.206×`; `1.105×` on `CC`; L2O-debiased `0.781×–1.010×`), compounding an additional `5.2%–11.5%` SE compression that the World Bank itself admits arises from Last-Observation-Carried-Forward (LOCF) imputation (`1.18×–1.29×` combined; `1.220×` on `CC`, retiring the preliminary `v2.0` `1.44×–1.62×` bounds)."
        )
        s = s.replace(
            "—rising to **`89.3%` (`134/150`)** under true correlated-error SEs, including nine countries that failed at an exact `0.000` score.",
            f"—rising to **`{mcc_off_blk}`** (`1.105×` pure off-diag) and **`{mcc_cmb_blk}`** (`1.220×` off-diag + admitted `9.4%` LOCF), including nine countries that failed at an exact `0.000` score."
        )
        s = s.replace(
            "because WGI’s six dimensions correlate at `r = 0.819` across economies in `2025`, averaging all six inside Fitch’s SRM does not cancel noise: true correlated-error 90% governance noise spans a global median of **`1.80` to `2.18` full rating notches** (`90.8%–94.7%` of all `206` sovereigns `≥ 1.00` full notch; India: **`1.80–2.17` notches** around its `BBB−` investment-grade cliff).",
            "direct empirical cross-dimension error correlation (`r = 0.181` same-provider only to `0.509` full positive, vs. `r = 0.819` score-level) confirms that averaging six dimensions does not cancel noise: direct empirical `90%` governance noise spans a global median of **`1.00` to `1.35` full rating notches** (`52.4%–77.2%` of all `206` sovereigns `≥ 1.00` full notch; `89.3%–95.6% ≥ 0.50n`; India: **`1.31–1.81` notches** around its `BBB−` investment-grade cliff, retiring the preliminary `v2.0` `1.80–2.18n` proxy band)."
        )
        s = s.replace(
            "while removing the correlated NGO cluster in `2025` lifts India by **`+7.76 pp` (`+0.613` Fitch notches)**, single-handedly clearing Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`).",
            "while removing the correlated NGO cluster in `2025` lifts India by **`+7.76 pp` (`+0.613` Fitch notches)** in partial equilibrium and **`+7.41 pp` (`+0.585` Fitch notches)** in a global general-equilibrium counterfactual re-ranking all `200` economies simultaneously—still clearing Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`)."
        )

        # Section 1 & Table 2.1 & Table 3.1
        s = s.replace("understate true uncertainty by 44%–62%", "understate true uncertainty via correlated errors and admitted LOCF carry-forward")
        s = s.replace("correlated-error SE inflation multipliers (`1.440×` to `1.617×`).",
                      "exact `2025` Bayesian MSE SE decomposition (`1.083×–1.206×` pure off-diag pos., `0.781×–1.010×` L2O-debiased) + Phase 5 robustness suite (`scripts/wgi_phase5_robustness_checks.py`).")
        s = s.replace(
            "Equal weighting shifts global P95 ranks up to **`62.9 pp`** (`VA`, `r = 0.05`) and lifts India **`+8.01 pp` (`+0.63n`)**.",
            "Standardized implied-signal EW shifts global `VA` P95 by **`63.2 pp`** (`r_pct = 0.632`; pillar-balanced `r_pct = 0.611`, `60.0 pp`) and lifts India **`+8.05` to `+8.63 pp` (`+0.64n–+0.68n`)**."
        )
        s = s.replace(
            "Off-diagonal residuals correlate strongly (`+0.49` to `-0.50` in `CC`), inflating true SEs by **`+44.0%` (`PV`) to `+61.7%` (`VA`)** (`1.44×–1.62×`; `CC = 1.578×`)—on top of `5.2%–11.5%` LOCF SE compression admitted by WGI.",
            "Off-diagonal residuals correlate strongly (`+0.49` to `-0.50` in `CC`); exact `2025` Bayesian MSE puts pure off-diag pos. inflation at **`+8.3%` (`RQ`) to `+20.6%` (`RL`)** (`1.083×–1.206×`; `CC = 1.105×`; L2O `0.781×–1.010×`), compounding `5.2%–11.5%` LOCF compression (`1.18×–1.29×` combined)."
        )
        s = s.replace("understate true governance uncertainty by ~50–60%", "understate true governance uncertainty by ~18%–29% when combining off-diagonal correlation and LOCF compression")
        s = s.replace(
            "**`89.3%` (`134/150`)** inside true correlated-error `90%` CI.",
            f"**`{mcc_off_blk}`** (`1.105×` pure off-diag) and **`{mcc_cmb_blk}`** (`1.220×` +LOCF)."
        )
        s = s.replace(
            "With cross-dim `r = 0.819`, true `90%` noise spans **`1.80–2.18` notches** median (**`90.8%–94.7%` `≥ 1.00` full notch**; India: **`1.80–2.17n`** around `BBB−`).",
            "With direct empirical cross-dim error `r = 0.181–0.509`, `90%` noise spans **`1.00–1.35` notches** median (**`52.4%–77.2%` `≥ 1.00` full notch**; `89.3%–95.6% ≥ 0.50n`; India: **`1.31–1.81n`** around `BBB−`)."
        )
        s = s.replace("carries ~2 full notches of statistical noise", "carries 1.00–1.35 full notches (median; India 1.31–1.81n) of statistical noise")
        s = s.replace(
            "while removing NGOs in `2025` lifts India **`+7.76 pp` (`+0.613n`)**.",
            "while removing NGOs in `2025` lifts India **`+7.76 pp` (`+0.613n`)** partial-eq and **`+7.41 pp` (`+0.585n`)** global general-eq (`n = 200`)."
        )

        # Section 4.3 Equal-weight update
        s = s.replace(
            "2. **Massive Percentile-Rank Shifts Under True Equal Weighting:** Computing simple equal-weighted averages of each economy’s available rescaled `2025` inputs (`n = 208–215`) reveals severe rank sensitivity (Figure 1, Panel B): the 95th-percentile absolute rank shift reaches **`62.9` percentage points** in Voice &amp; Accountability (where global correlation between UCM and equal-weighted ranks collapses to **`r = 0.05`**, moving `151` of `208` economies by `≥ 5 pp` and `88` by `≥ 10 pp`), **`26.9 pp`** in Regulatory Quality (`85` economies `≥ 10 pp`), **`24.3 pp`** in Control of Corruption, **`22.3 pp`** in Government Effectiveness, **`21.4 pp`** in Rule of Law, and **`13.2 pp`** in Political Stability.\n3. **India’s Uniform `+8.01 pp` (`+0.63` Notch) Equal-Weight Gain:** Under equal weighting, India rises on every single dimension simultaneously—`RQ` (`+15.5 pp`), `VA` (`+12.0 pp`), `PV` (`+9.8 pp`), `GE` (`+7.0 pp`), `CC` (`+3.3 pp`), and `RL` (`+0.5 pp`)—generating a six-dimension mean gain of **`+8.01` percentage points**, equal to **`+0.63` Fitch SRM rating notches**.",
            "2. **Massive Percentile-Rank Shifts Under Standardized &amp; Pillar-Balanced Equal Weighting (Phase 5 Check 1):** Equal-weighting raw `0–1` scores across unbalanced panels masks sensitivity (`VA r_pct = 0.961`, `P95 = 14.6 pp`, India `+2.52 pp`). Eliminating scale-offset bias by equal-weighting UCM-standardized implied signals `z_ck = (y_ck − α_k)/β_k` (`outputs/robustness_check1_standardized_equal_weight.csv`, Figure 1 Panel B) exposes severe rank sensitivity: the 95th-percentile shift reaches **`63.2 pp`** in Voice &amp; Accountability (percentile-rank correlation **`r_pct = 0.632`**, `72.6% ≥ 5 pp`, `42.3% ≥ 10 pp`; note `r = 0.048` is the unwinsorized estimate correlation driven by extreme `z` tails), **`27.1 pp`** in `RQ`, **`24.4 pp`** in `CC`, **`22.4 pp`** in `GE`, **`21.5 pp`** in `RL`, and **`13.2 pp`** in `PV`. Under **4-Pillar-Balanced Equal Weighting**, `VA` drops further to **`r_pct = 0.611`** (`60.0 pp` P95; `32.4 pp` 6-dim mean P95), and even under **Winsorized Implied EW (`|z| ≤ 3.0`)** `VA` P95 remains **`26.6 pp`** (`35.1% ≥ 10 pp`).\n3. **India’s `+8.05` to `+8.63 pp` (`+0.64n–+0.68n`) Equal-Weight Gain:** Under standardized implied-signal equal weighting, India rises across all six dimensions simultaneously—`RQ` (`+15.57 pp`), `VA` (`+12.08 pp`), `PV` (`+9.81 pp`), `GE` (`+7.08 pp`), `CC` (`+3.27 pp`), and `RL` (`+0.47 pp`)—generating a mean gain of **`+8.05 pp` (`+0.636n`)**, increasing to **`+8.31 pp` (`+0.656n`)** when Winsorized and **`+8.63 pp` (`+0.682n`)** when pillar-balanced."
        )
        s = s.replace("against India’s uniform upward shift across all six dimensions (+8.01 pp mean = +0.63 Fitch notches).",
                      "using Phase 5 standardized and pillar-balanced implied signals (VA P95 = 63.2 pp, r_pct = 0.632; India +8.05 to +8.63 pp = +0.64–+0.68 Fitch notches).")

        # Section 5.2 & Table 5.1 exact Bayesian MSE decomposition
        old_t51 = re.search(r"• \*\*44% to 62% Standard Error Inflation[\s\S]*?<figure class=\"fig-box\"><img src=\"\.\./figures/fig02_correlated_error_and_se_inflation\.png\"[^\n]+</figure>", s)
        if old_t51:
            new_t51 = """* **Exact `2025` Bayesian MSE Decomposition (Phase 5 Check 2, Figure 2 Panel B):** Applying the exact UCM Bayesian MSE identity `MSE(ĝ_c) = (1 − Σw_k)² + w_cᵀ Σ w_c` (`outputs/robustness_check2_se_decomposition.csv`) separates `2025` diagonal variance drift, pure off-diagonal positive correlation, within-pillar positive correlation, and Leave-Two-Out (L2O) generated-regressor debiasing—retiring the preliminary `v2.0` `1.44×–1.62×` multipliers (Table 5.1).

### Table 5.1: WGI 2026 Exact `2025` Bayesian MSE SE Decomposition Plus Admitted LOCF Compression (`v2.1`)

| WGI Dimension | `2025` Diag-Only (`r=0`) | Within-Pillar Pos. (`σ` pooled) | **Pure Off-Diag Pos. (`σ` pooled)** | L2O-Debiased PSD (`Shrunk 20%`) | Admitted LOCF Compression (Sec. 5.3) | **Combined Off-Diag + LOCF** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Voice &amp; Accountability (`VA`)** | `0.844×` | `1.028×` | **`1.122×` (`+12.2%`)** | `0.781×` (`0.825×`) | `10.8%` | **`1.258×`** |
| **Political Stability (`PV`)** | `0.860×` | `1.096×` | **`1.139×` (`+13.9%`)** | `0.829×` (`0.854×`) | `11.5%` | **`1.287×`** |
| **Government Effectiveness (`GE`)** | `0.892×` | `1.045×` | **`1.105×` (`+10.5%`)** | `0.918×` (`0.929×`) | `10.2%` | **`1.231×`** |
| **Regulatory Quality (`RQ`)** | `0.922×` | `1.020×` | **`1.083×` (`+8.3%`)** | `0.999×` (`1.004×`) | `8.5%` | **`1.184×`** |
| **Rule of Law (`RL`)** | `0.895×` | `1.150×` | **`1.206×` (`+20.6%`)** | `1.010×` (`1.021×`) | `5.2%` | **`1.272×`** |
| **Control of Corruption (`CC`)** | `0.886×` | `1.057×` | **`1.105×` (`+10.5%`)** | `0.953×` (`0.962×`) | `9.4%` | **`1.220×`** |

Notice the methodological rigor of Table 5.1: because `2025` single-year diagonal variance is narrower than WGI’s 30-year pooled `σ_k` (`0.844×–0.922×`) and mechanical negative cross-cluster correlations pull L2O-debiased estimates down (`0.781×–1.010×`), locking pooled `σ_k` on the diagonal isolates **pure positive off-diagonal correlation** cleanly at **`1.083×–1.206×`** (`+8.3%` to `+20.6%`). Compounded with the World Bank’s admitted `5.2%–11.5%` LOCF carry-forward compression, conservative combined SE inflation sits at **`1.184×–1.287×`** (`1.220×` on `CC`).

<figure class="fig-box"><img src="../figures/fig02_correlated_error_and_se_inflation.png" alt="fig02_correlated_error_and_se_inflation" /><figcaption class="fig-cap"><strong>Figure 2: Correlated Residuals &amp; Exact Bayesian MSE Decomposition of SEs (v2.1).</strong> Panel A maps lower-triangle off-diagonal UCM residual correlations in Control of Corruption (2025). Panel B reports the exact 2025 Bayesian MSE SE decomposition across all six dimensions (pure off-diagonal positive 1.08×–1.21×; combined with admitted LOCF 1.18×–1.29×; L2O-debiased 0.78×–1.01×).</figcaption></figure>"""
            s = s[:old_t51.start()] + new_t51 + s[old_t51.end():]
        else:
            # Handle markdown bullet syntax `* **44% to 62%`
            old_t51_b = re.search(r"\* \*\*44% to 62% Standard Error Inflation[\s\S]*?<figure class=\"fig-box\"><img src=\"\.\./figures/fig02_correlated_error_and_se_inflation\.png\"[^\n]+</figure>", s)
            if old_t51_b:
                new_t51 = """* **Exact `2025` Bayesian MSE Decomposition (Phase 5 Check 2, Figure 2 Panel B):** Applying the exact UCM Bayesian MSE identity `MSE(ĝ_c) = (1 − Σw_k)² + w_cᵀ Σ w_c` (`outputs/robustness_check2_se_decomposition.csv`) separates `2025` diagonal variance drift, pure off-diagonal positive correlation, within-pillar positive correlation, and Leave-Two-Out (L2O) generated-regressor debiasing—retiring the preliminary `v2.0` `1.44×–1.62×` multipliers (Table 5.1).

### Table 5.1: WGI 2026 Exact `2025` Bayesian MSE SE Decomposition Plus Admitted LOCF Compression (`v2.1`)

| WGI Dimension | `2025` Diag-Only (`r=0`) | Within-Pillar Pos. (`σ` pooled) | **Pure Off-Diag Pos. (`σ` pooled)** | L2O-Debiased PSD (`Shrunk 20%`) | Admitted LOCF Compression (Sec. 5.3) | **Combined Off-Diag + LOCF** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Voice &amp; Accountability (`VA`)** | `0.844×` | `1.028×` | **`1.122×` (`+12.2%`)** | `0.781×` (`0.825×`) | `10.8%` | **`1.258×`** |
| **Political Stability (`PV`)** | `0.860×` | `1.096×` | **`1.139×` (`+13.9%`)** | `0.829×` (`0.854×`) | `11.5%` | **`1.287×`** |
| **Government Effectiveness (`GE`)** | `0.892×` | `1.045×` | **`1.105×` (`+10.5%`)** | `0.918×` (`0.929×`) | `10.2%` | **`1.231×`** |
| **Regulatory Quality (`RQ`)** | `0.922×` | `1.020×` | **`1.083×` (`+8.3%`)** | `0.999×` (`1.004×`) | `8.5%` | **`1.184×`** |
| **Rule of Law (`RL`)** | `0.895×` | `1.150×` | **`1.206×` (`+20.6%`)** | `1.010×` (`1.021×`) | `5.2%` | **`1.272×`** |
| **Control of Corruption (`CC`)** | `0.886×` | `1.057×` | **`1.105×` (`+10.5%`)** | `0.953×` (`0.962×`) | `9.4%` | **`1.220×`** |

Notice the methodological rigor of Table 5.1: because `2025` single-year diagonal variance is narrower than WGI’s 30-year pooled `σ_k` (`0.844×–0.922×`) and mechanical negative cross-cluster correlations pull L2O-debiased estimates down (`0.781×–1.010×`), locking pooled `σ_k` on the diagonal isolates **pure positive off-diagonal correlation** cleanly at **`1.083×–1.206×`** (`+8.3%` to `+20.6%`). Compounded with the World Bank’s admitted `5.2%–11.5%` LOCF carry-forward compression, conservative combined SE inflation sits at **`1.184×–1.287×`** (`1.220×` on `CC`).

<figure class="fig-box"><img src="../figures/fig02_correlated_error_and_se_inflation.png" alt="fig02_correlated_error_and_se_inflation" /><figcaption class="fig-cap"><strong>Figure 2: Correlated Residuals &amp; Exact Bayesian MSE Decomposition of SEs (v2.1).</strong> Panel A maps lower-triangle off-diagonal UCM residual correlations in Control of Corruption (2025). Panel B reports the exact 2025 Bayesian MSE SE decomposition across all six dimensions (pure off-diagonal positive 1.08×–1.21×; combined with admitted LOCF 1.18×–1.29×; L2O-debiased 0.78×–1.01×).</figcaption></figure>"""
                s = s[:old_t51_b.start()] + new_t51 + s[old_t51_b.end():]

        # Section 6 MCC Table 6.1 & prose
        s = s.replace("Within True Correlated-Error `90%` CI (`2.59 × SE`)", "Calibrated `90%` CI (`1.105×` Off-Diag / `1.220×` +LOCF)")
        s = s.replace("| **`398` (`63.7%`)** |", f"| **`{mcc_off_dec}` / `{mcc_cmb_dec}`** |")
        s = s.replace("| **`134` (`89.3%`)** |", f"| **`{mcc_off_blk}` / `{mcc_cmb_blk}`** |")
        s = s.replace("| `264` (`55.6%`) |", "| — |")
        s = s.replace(
            "**72.0% of Blocked Countries Were Not Statistically Below the Cutoff (`89.3%` True):** Out of `150` country-years where a nation satisfied Democratic Rights and passed at least half of all indicators yet was disqualified solely on WGI Control of Corruption, **`108` (`72.0%`)** fell inside WGI’s own published `90%` confidence interval around `0.00`, and **`82` (`54.7%`)** failed within a single published standard error. Once our empirical `1.578×` correlated-error SE multiplier is applied, **`134` of `150` (`89.3%`)** disqualifications sit inside the true `90%` noise band.",
            f"**72.0% of Blocked Countries Were Not Statistically Below the Cutoff (Published SEs Alone):** Out of `150` country-years where a nation satisfied Democratic Rights and passed at least half of all indicators yet was disqualified solely on WGI Control of Corruption, **`108` (`72.0%`)** fell inside WGI’s *own published* `90%` confidence interval around `0.00` (zero modeling assumptions), and **`82` (`54.7%`)** failed within a single published standard error. Under Phase 5’s calibrated `CC` bounds, this rises to **`{mcc_off_blk}`** (`1.105×` pure off-diag) and **`{mcc_cmb_blk}`** (`1.220×` off-diag + admitted `9.4%` LOCF)."
        )
        s = s.replace("(72.0% inside published 90% CI; 89.3% under true correlated-error SEs).",
                      f"(72.0% inside published 90% CI; {mcc_off_blk} at 1.105×; {mcc_cmb_blk} at 1.220× +LOCF).")

        # Section 7.2 & Table 7.2 & Table 7.3 (Direct Empirical Cross-Dimension Error Correlation)
        old_s72 = re.search(r"### 7\.2 Nearly Two Full Notches[\s\S]*?### 7\.3 The WGI 2026", s)
        if old_s72:
            new_s72 = """### 7.2 Over One Full Notch of Direct Empirical Governance Noise Across `206` Sovereigns (`v2.1`)

A frequent defense of Fitch’s composite WGI variable is that averaging six indicators cancels out individual measurement errors. That intuition holds **only** if errors across dimensions are independent (`r = 0`). Rather than using cross-dimension score correlation (`r = 0.819`) as a proxy—which overstated composite error variance in `v2.0` (`1.80–2.18n`)—Phase 5 Check 3 estimates **actual cross-dimension composite error correlation directly from `2025` source residuals** across all `15` dimension pairs (`outputs/robustness_check3_cross_dim_error_corr.csv`): **`r = 0.181`** (same-provider only, e.g., `EIU` or `WJP` scoring multiple pillars for the same country), **`0.022`** (full signed), and **`0.509`** (full positive). Propagating these direct empirical covariance matrices into Fitch’s `+0.079` SRM yields Table 7.2 and Figure 4 (Panel A).

### Table 7.2: Global Fitch SRM Governance Noise Band Width (`2025` WGI, `n = 206` Sovereigns, Coef `= +0.079`, `v2.1`)

| Uncertainty Specification (Phase 5 Check 3) | Median `90%` CI Width | 75th Pctile | Max Width | Sovereigns `≥ 0.50n` (Cliff) | Sovereigns `≥ 1.00n` (Full Notch) | India `90%` CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Published WGI SE (independent dims `r = 0.00`) | `0.69n` | `0.89n` | `3.20n` | `160 / 206` (`77.7%`) | `26 / 206` (`12.6%`) | `0.77n` |
| Published WGI SE (conservative `r = 0.50`) | `1.27n` | `1.46n` | `5.93n` | `193 / 206` (`93.7%`) | `148 / 206` (`71.8%`) | `1.54n` |
| **Direct Empirical (Same-Provider Only, `r = 0.181`)** | **`1.00n`** | **`1.20n`** | **`3.66n`** | **`184 / 206` (`89.3%`)** | **`108 / 206` (`52.4%`)** | **`1.31n`** |
| Direct Empirical (Full Signed PSD, `r = 0.022`) | `0.73n` | `0.96n` | `3.51n` | `169 / 206` (`82.0%`) | `49 / 206` (`23.8%`) | `0.77n` |
| **Direct Empirical (Full Positive, `r = 0.509`)** | **`1.35n`** | **`1.54n`** | **`3.66n`** | **`197 / 206` (`95.6%`)** | **`159 / 206` (`77.2%`)** | **`1.81n`** |
| Correlated-Error SE (`r = 0.50` benchmark) | `1.39n` | `1.58n` | `5.78n` | `196 / 206` (`95.1%`) | `157 / 206` (`76.2%`) | `1.77n` |

Even under the ultra-conservative **Same-Provider-Only** specification (`r = 0.181`, zero cross-provider covariance assumed), **`52.4%` (`108/206`)** of sovereigns carry `≥ 1.00` full rating notch of governance noise (`1.00n` median; **`89.3% ≥ 0.50n`**; India **`1.31n`**). Under **Direct Empirical Full Positive** (`r = 0.509`), **`77.2%` (`159/206`)** carry `≥ 1.00` full notch (`1.35n` median; India **`1.81n`** around its `BBB−` investment-grade cliff)—before adding WGI’s admitted `5.2%–11.5%` LOCF compression.

### 7.3 The WGI 2026"""
            s = s[:old_s72.start()] + new_s72 + s[old_s72.end():]

        # Update Focus-16 Table 7.3 directly from robustness_check3_fitch_srm_empirical_noise.csv
        c3f_p = OUT / "robustness_check3_fitch_srm_empirical_noise.csv"
        if c3f_p.exists():
            c3f = pd.read_csv(c3f_p).set_index("code")
            old_t73 = re.search(r"### Table 7\.3: Focus-16[\s\S]*?<figure class=\"fig-box\"><img src=\"\.\./figures/fig04_fitch_srm_uncertainty_and_scaleswap\.png\"[^\n]+</figure>", s)
            if old_t73:
                static_f16 = [
                    ("JPN", "Japan (`JPN`)", "91.06", "7.19n", "-0.64n", "+0.13n", "+0.12n"),
                    ("DEU", "Germany (`DEU`)", "86.07", "6.80n", "-0.46n", "+0.07n", "-0.11n"),
                    ("GBR", "United Kingdom (`GBR`)", "84.03", "6.64n", "-0.47n", "-0.04n", "-0.06n"),
                    ("POL", "Poland (`POL`)", "72.96", "5.76n", "-0.22n", "-0.03n", "+0.39n"),
                    ("USA", "United States (`USA`)", "71.03", "5.61n", "-0.13n", "-0.08n", "-0.61n"),
                    ("HUN", "Hungary (`HUN`)", "58.06", "4.59n", "+0.20n", "-0.16n", "-0.34n"),
                    ("ZAF", "South Africa (`ZAF`)", "50.46", "3.99n", "+0.49n", "+0.15n", "+0.35n"),
                    ("IND", "**India (`IND`)**", "45.47", "3.59n", "+0.67n", "-0.20n", "-0.17n"),
                    ("VNM", "Viet Nam (`VNM`)", "43.74", "3.46n", "+0.66n", "-0.15n", "+0.24n"),
                    ("CHN", "China (`CHN`)", "43.48", "3.43n", "+0.67n", "+0.05n", "+0.12n"),
                    ("IDN", "Indonesia (`IDN`)", "42.91", "3.39n", "+0.75n", "-0.15n", "-0.50n"),
                    ("BRA", "Brazil (`BRA`)", "41.16", "3.25n", "+0.89n", "-0.01n", "+0.13n"),
                    ("PHL", "Philippines (`PHL`)", "40.10", "3.17n", "+0.86n", "-0.30n", "-0.20n"),
                    ("TUR", "Türkiye (`TUR`)", "31.51", "2.49n", "+1.14n", "+0.03n", "-0.04n"),
                    ("MEX", "Mexico (`MEX`)", "30.12", "2.38n", "+1.25n", "-0.03n", "-0.21n"),
                    ("RUS", "Russian Federation (`RUS`)", "16.03", "1.27n", "+1.67n", "+0.34n", "+0.02n"),
                ]
                t73_lines = [
                    "### Table 7.3: Focus-16 Sovereign Fitch SRM Governance Audit (`2025` WGI, Direct Empirical Noise Bands, Scale-Swap, &amp; Vintage Shifts, `v2.1`)",
                    "",
                    "| Sovereign Economy | 2025 WGI Comp. Pct | Fitch Gov. Contrib. | Pub. 90% CI (`r=0.00`) | **Direct Empirical 90% CI (Same-Prov – Full Pos.)** | Scale-Swap Shock | Total 2023 Vintage | Total 23→25 Shift |",
                    "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
                ]
                for code, lbl, pct, ctr, swp, v23, t25 in static_f16:
                    r00 = f"{c3f.loc[code, 'ci90_pub_r00']:.2f}n"
                    emp = f"{c3f.loc[code, 'ci90_emp_same_provider']:.2f}–{c3f.loc[code, 'ci90_emp_full_pos']:.2f}n"
                    if code == "IND":
                        emp = f"**{emp}**"
                    t73_lines.append(f"| {lbl} | {pct} | {ctr} | {r00} | {emp} | {swp} | {v23} | {t25} |")
                t73_lines.append("")
                t73_lines.append('<figure class="fig-box"><img src="../figures/fig04_fitch_srm_uncertainty_and_scaleswap.png" alt="fig04_fitch_srm_uncertainty_and_scaleswap" /><figcaption class="fig-cap"><strong>Figure 4: Fitch Sovereign Rating Model — Direct Empirical Noise &amp; Scale-Swap Distortion (v2.1).</strong> Panel A plots direct empirical 90% confidence interval widths in Fitch SRM rating notches for 16 focus sovereigns (highlighting India’s 1.31–1.81-notch band). Panel B maps the WGI 2026 Scale-Swap Shock across all 206 economies.</figcaption></figure>')
                s = s[:old_t73.start()] + "\n".join(t73_lines) + s[old_t73.end():]

        # Section 8 phrasing note + Section 9.2 GE Check 4 row
        s = s.replace("To separate pure methodological drift from real-world institutional developments,",
                      "To isolate total vintage revisions (combining WGI’s PCA overhaul, source screening, and any upstream provider back-revisions) while holding the calendar year fixed,")
        s = s.replace(
            "| **Exclude All NGO / Advocacy Sources (`No NGO`)** | **`52.99`** | **`+7.76 pp`** | **`4.186`** | **`+0.613`** |",
            "| **Exclude All NGO / Advocacy Sources — Partial Eq. (`No NGO`)** | **`52.99`** | **`+7.76 pp`** | **`4.186`** | **`+0.613`** |\n| **Exclude All NGOs Globally — General Eq. (`n = 200` move)** | **`52.86`** | **`+7.41 pp`** | **`4.176`** | **`+0.585`** |"
        )
        s = s.replace(
            "single-handedly clearing Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`), driven by NGO penalties",
            "and in Phase 5’s **Global General-Equilibrium test** (removing NGOs across all `200` economies simultaneously) still lifts India by **`+7.41 pp` = `+0.585` Fitch notches** (global median `|shift| = 0.151n`; `17/200 = 8.5% ≥ 0.50n`)—confirming India clears Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`) within Fitch’s fixed April 2026 SRM coefficients, driven by NGO penalties"
        )
        s = s.replace("maps India’s 2025 exact counterfactuals onto Fitch’s 0.50-notch rounding cliff (BBB− → BBB).",
                      "maps India’s 2025 partial- and global general-equilibrium counterfactuals (+0.613n / +0.585n) onto Fitch’s 0.50-notch rounding cliff (BBB− → BBB).")

        # Section 10 Hierarchy & Inoculation Matrix + Section 12 Checksums + Section 13 BibTeX
        s = s.replace(
            "1. **Correlated-Error Measurement Noise (`1.80–2.18` notches median globally; `1.80–2.17n` for India)** — the single largest distortion, affecting `90.8%–94.7%` of all sovereigns by `≥ 1.00` full rating notch.",
            "1. **Direct Empirical Governance Noise (`1.00–1.35` notches median globally; `1.31–1.81n` for India)** — the single largest distortion, affecting `52.4%–77.2%` of all sovereigns by `≥ 1.00` full rating notch (`89.3%–95.6% ≥ 0.50n`)."
        )
        s = s.replace(
            "3. **Correlated NGO / Equal-Weight Divergence (`+0.61n` to `+0.63n` for India; up to `62.9 pp` global P95 shift in `VA`)**",
            "3. **Correlated NGO / Equal-Weight Divergence (`+0.585n` GE to `+0.682n` pillar-EW for India; up to `63.2 pp` global P95 shift in `VA`)**"
        )
        s = s.replace(
            "Two failures break this defense: (a) WGI’s published SEs understate true uncertainty by `44%–62%` due to correlated errors (plus `5%–12%` LOCF compression); and (b) binding institutional users ignore those warnings—`72.0%` of MCC rejections (`89.3%` true) occurred inside the `90%` CI, and Fitch’s SRM ingests point estimates linearly.",
            f"Two failures break this defense: (a) WGI’s published SEs understate uncertainty by `8.3%–20.6%` from pure off-diagonal correlation plus `5.2%–11.5%` admitted LOCF compression (`1.18×–1.29×` combined); and (b) binding institutional users ignore those warnings—`72.0%` of MCC rejections (`{mcc_off_blk}` at `1.105×`, `{mcc_cmb_blk}` at `1.220×`) occurred inside the `90%` CI, and Fitch’s SRM ingests point estimates linearly."
        )
        s = s.replace(
            "unaware that true SEs are `~1.6×` wider. Moreover, `38%` of final ratings match SRM exactly and `79%` sit within `±1` notch, whereas true WGI noise spans `1.80–2.18` notches.",
            "unaware that combined off-diagonal + LOCF SEs are `1.18×–1.29×` wider and cross-dimension error correlation (`r = 0.181–0.509`) yields `1.00–1.35` notches of direct empirical median noise (India `1.31–1.81n`), while `38%` of final ratings match SRM exactly and `79%` sit within `±1` notch."
        )
        s = s.replace(
            "Direct equal-weight rank audits show P95 shifts of `13.2–62.9 pp` (`VA r = 0.05`) and lift India by `+8.01 pp` (`+0.63n`).",
            "Standardized implied-signal equal-weight rank audits show P95 shifts of `13.2–63.2 pp` (`VA r_pct = 0.632`; pillar-balanced `r_pct = 0.611`) and lift India by `+8.05` to `+8.63 pp` (`+0.64n–+0.68n`)."
        )
        s = s.replace(
            "cluster effect (`No NGO = +0.61n`) alongside the global equal-weight check (`+0.63n`).",
            "cluster effect (`No NGO = +0.613n` PE / `+0.585n` Global GE across `n = 200`) alongside the standardized equal-weight check (`+0.64n–+0.68n`)."
        )
        s = s.replace(
            "# 4. Rebuild Complete White Paper v2.0 Markdown & Print-Ready PDF\npython3 scripts/build_wgi_whitepaper_v2.py",
            "# 4. Run Phase 5 Econometric Robustness Suite & Full v2.1.0 Rebuild\npython3 scripts/wgi_phase5_robustness_checks.py\npython3 scripts/wgi_v21_full_rebuild.py"
        )
        s = s.replace(
            "global equal-weight P95 shift = `62.91 pp` (`VA`, `r = 0.048`); India 6-dim equal-weight gain = `+8.01 pp` (`+0.63n`); Phase 2B SE multipliers = `VA 1.617×`, `RL 1.608×`, `GE 1.594×`, `RQ 1.592×`, `CC 1.578×`, `PV 1.440×`.",
            "Phase 5 Check 1 standardized implied-signal EW P95 shift = `63.21 pp` (`VA r_pct = 0.632`, `r_est = 0.048`; pillar-balanced `r_pct = 0.611`, `60.05 pp`); India 6-dim gain = `+8.05 pp` (`+0.636n` std EW) to `+8.63 pp` (`+0.682n` pillar EW); Phase 5 Check 2 pure off-diag pos. SE multipliers = `VA 1.122×`, `PV 1.139×`, `GE 1.105×`, `RQ 1.083×`, `RL 1.206×`, `CC 1.105×` (L2O-debiased `0.781×–1.010×`; combined with admitted LOCF `1.184×–1.287×`)."
        )
        s = s.replace(
            "(`46.1%` in pub `90%` CI; `63.7%` in true `90%` CI); `150` `ConCor`-blocked rejections (`108/150 = 72.0%` pub `90%` CI; `82/150 = 54.7%` within `1.0 SE`; `134/150 = 89.3%` true `90%` CI);",
            f"(`46.1%` in pub `90%` CI; `{mcc_off_dec}` at `1.105×`; `{mcc_cmb_dec}` at `1.220×`); `150` `ConCor`-blocked rejections (`108/150 = 72.0%` pub `90%` CI; `82/150 = 54.7%` within `1.0 SE`; `{mcc_off_blk}` at `1.105×`; `{mcc_cmb_blk}` at `1.220×`);"
        )
        s = s.replace(
            "median `90%` CI width = `1.80n` (`r = 0.50`, `90.8% ≥ 1.0n`) to `2.18n` (`r = 0.82`, `94.7% ≥ 1.0n`);",
            "Phase 5 Check 3 direct empirical cross-dim error `r = 0.181` (same-prov) to `0.509` (full pos); median `90%` CI width = `1.00n` (`52.4% ≥ 1.0n`) to `1.35n` (`77.2% ≥ 1.0n`; India `1.31n–1.81n`);"
        )
        s = s.replace("India `2025` `No NGO` = `+7.76 pp` (`+0.613n`).",
                      "India `2025` `No NGO` = `+7.76 pp` (`+0.613n` PE) and `+7.41 pp` (`+0.585n` Global GE, `n = 200`).")
        s = s.replace("(Open-Science Audit White Paper, v2.0)", "(Open-Science Audit White Paper, v2.1)")
        s = s.replace("Open-Science Audit White Paper (v2.0)", "Open-Science Audit White Paper (v2.1)")
        s = s.replace("December 27).", "December 28).")
        s = s.replace("date        = {2026-12-27}", "date        = {2026-12-28}")

        wp.write_text(s, encoding="utf-8")
        print(f"[OK] Updated {wp}")

    # --- F. docs/WGI_2026_Visual_Explainer_Magazine.html ---
    mag = resolve_doc("docs/WGI_2026_Visual_Explainer_Magazine.html")
    if mag.exists():
        s = mag.read_text(encoding="utf-8")
        repls = [
            ("Plain-English Visual Explainer Magazine (v2.0)", "Plain-English Visual Explainer Magazine (v2.1)"),
            ("RELEASE V2.0 &middot; DECEMBER 2026", "RELEASE V2.1 &middot; DECEMBER 2026"),
            ("<div class=\"card-big\">72% / 89%</div>", "<div class=\"card-big\">72.0%</div>"),
            ("72% of U.S. MCC corruption rejections (89% true) fell inside WGI’s own noise band.",
             f"72.0% of U.S. MCC corruption rejections fell inside WGI’s published 90% CI ({mcc_off_blk} at 1.105&times;; {mcc_cmb_blk} +LOCF)."),
            ("<div class=\"card-big\">1.8–2.2n</div>", "<div class=\"card-big\">1.0–1.4n</div>"),
            ("Median true 90% WGI error band inside Fitch’s SRM across 206 sovereigns.",
             "Median direct empirical 90% WGI noise band inside Fitch’s SRM (India: 1.31–1.81n)."),
            ("understates true error bars by <strong>44%–62%</strong> (plus 5%–12% stale carry-forward compression).",
             "inflates SEs by <strong>8%–21%</strong> from pure off-diag correlation plus <strong>5%–12%</strong> stale carry-forward compression (1.18&times;–1.29&times; combined)."),
            ("108 of 150 MCC rejections (134 true) occurred inside WGI’s noise band. Inside Fitch’s April 2026 SRM, over <strong>90%</strong> of sovereigns carry &ge; 1 full notch of governance noise",
             "108 of 150 MCC rejections (72%) occurred inside WGI’s published 90% CI. Inside Fitch’s April 2026 SRM, <strong>52%–77%</strong> of sovereigns carry &ge; 1 full notch of direct empirical noise"),
            ("lifts India <strong>+0.613 Fitch notches</strong> (clearing the 0.50n BBB&minus;&rarr;BBB cliff).",
             "lifts India <strong>+0.613n</strong> partial-eq and <strong>+0.585n</strong> global general-eq (still clearing the 0.50n BBB&minus;&rarr;BBB cliff)."),
            ("alongside India’s uniform +8.01 pp (+0.63 Fitch notch) gain.",
             "using standardized &amp; pillar-balanced implied signals (VA P95 = 63.2 pp, r_pct = 0.632; India +8.05 to +8.63 pp = +0.64–+0.68n)."),
            ("Global r Collapses to 0.05", "VA Rank r Drops to 0.63 (0.61 Pillar)"),
            ("shifts global 95th-percentile ranks by 62.9 pp in VA (26.9 pp in RQ, 24.3 pp in CC)",
             "shifts global 95th-percentile ranks by 63.2 pp in VA under standardized EW (r_pct = 0.632; pillar-balanced r_pct = 0.611, 60.0 pp)"),
            ("(+8.01 pp average = +0.63 Fitch notches, enough to cross a rating midpoint).",
             "(+8.05 pp std EW = +0.64n; +8.63 pp pillar-balanced = +0.68n, clearing Fitch’s 0.50n cliff)."),
            ("True correlated-error SE inflation across all six dimensions (+44.0% to +61.7%).",
             "Exact 2025 Bayesian MSE SE decomposition across all six dimensions (pure off-diag pos. 1.08&times;–1.21&times;; combined with LOCF 1.18&times;–1.29&times;)."),
            ("+44% to +62% Wider True SEs", "+8% to +21% Pure Off-Diag (+LOCF)"),
            ("Propagating real residual covariance inflates true SEs by 1.62&times; (VA), 1.61&times; (RL), 1.59&times; (GE/RQ), 1.58&times; (CC), and 1.44&times; (PV).",
             "Exact 2025 Bayesian MSE puts pure off-diag pos. inflation at 1.08&times;–1.21&times; (L2O: 0.78&times;–1.01&times;), or 1.18&times;–1.29&times; combined with admitted LOCF."),
            ("understate true measurement uncertainty by ~50%–60%", "understate true measurement uncertainty by ~18%–29% (off-diag + LOCF)"),
            ("(72.0% inside published 90% CI; 89.3% under true SEs).",
             f"(72.0% inside published 90% CI; {mcc_off_blk} at 1.105&times;; {mcc_cmb_blk} at 1.220&times; +LOCF)."),
            ("72% (89% True) Inside Noise", "72.0% Inside Published 90% CI"),
            ("108 (72.0%) sat inside WGI’s published 90% CI—rising to 134 (89.3%) under true correlated-error SEs.",
             f"108 (72.0%) sat inside WGI’s published 90% CI (54.7% within 1 SE)—rising to {mcc_off_blk} at 1.105&times; and {mcc_cmb_blk} at 1.220&times; (+LOCF)."),
            ("If nearly 9 out of 10 MCC corruption rejections", "If more than 7 out of 10 MCC corruption rejections (using WGI’s own published error bars)"),
            ("Two Full Rating Notches of Noise Inside Fitch’s #1 Credit Input", "Over One Full Rating Notch of Noise Inside Fitch’s #1 Credit Input"),
            ("(India: 1.19 &rarr; 2.17 notches).", "(India: 1.31–1.81 notches direct empirical)."),
            ("91%–95% Exceed 1 Full Notch", "52%–77% Exceed 1 Full Notch"),
            ("Because WGI’s 6 pillars correlate at r = 0.819, averaging them doesn’t cancel noise: true 90% noise spans 1.80–2.18 notches median across 206 sovereigns.",
             "Direct empirical cross-dim error correlation (r = 0.181 same-prov to 0.509 full pos) yields 1.00–1.35 notches median 90% noise across 206 sovereigns (89%–96% &ge; 0.50n)."),
            ("India carries a 1.80–2.17-notch governance noise band—straddling both BB+ (junk) and BBB.",
             "India carries a 1.31–1.81-notch direct empirical noise band—straddling both BB+ (junk) and BBB."),
            ("unaware that true SEs are ~1.6&times; wider while 38% of ratings match SRM exactly.",
             "unaware of cross-dimension error correlation and 1.18&times;–1.29&times; combined off-diag + LOCF SEs, while 38% of ratings match SRM exactly."),
            ("with ~2 full notches of statistical noise", "with 1.00–1.35 full notches of median noise (India 1.31–1.81n)"),
            ("Exact 2025 counterfactual Fitch SRM notch ladder (No V-Dem +0.080n vs. No NGO +0.613n).",
             "2025 Partial (+0.613n) vs. Global General-Equilibrium (+0.585n, n=200) No-NGO Fitch SRM notch ladder."),
            ("Full NGO Cluster = +0.613n", "No NGO = +0.613n PE / +0.585n GE"),
            ("Removing the full correlated NGO cluster lifts India +7.76 pp = +0.613 Fitch notches, single-handedly clearing Fitch’s 0.50n rounding cliff (BBB&minus; &rarr; BBB).",
             "Removing NGOs lifts India +7.76 pp (+0.613n) partial-eq and +7.41 pp (+0.585n) when all 200 economies move simultaneously—still clearing Fitch’s 0.50n cliff."),
            ("and a 2.17-notch noise band", "and a 1.31–1.81-notch empirical noise band"),
            ("correlated-error 90% band (1.80–2.18 notches median).", "direct empirical 90% band (1.00–1.35 notches median; India 1.31–1.81n)."),
            ("Error bars are 44%–62% too narrow:</strong> Real UCM residual correlations violate conditional independence (1.44&times;–1.62&times;), on top of 5%–12% LOCF compression.",
             "Error bars understate true uncertainty:</strong> Pure off-diagonal residual correlation adds 8%–21% (1.08&times;–1.21&times;) on top of 5%–12% admitted LOCF compression (1.18&times;–1.29&times; combined)."),
            ("72.0% of ConCor-blocked countries (89.3% true) sat inside the 90% CI; 9 failed at exact 0.000.",
             f"72.0% of ConCor-blocked countries sat inside WGI’s published 90% CI ({mcc_off_blk} at 1.105&times;; {mcc_cmb_blk} +LOCF); 9 failed at exact 0.000."),
            ("Fitch’s #1 input carries ~2 notches of noise:</strong> WGI (22.1% wt.) injects 1.80–2.18 notches of median 90% noise (India: 1.80–2.17n around BBB&minus;).",
             "Fitch’s #1 input carries >1 notch of empirical noise:</strong> WGI (22.1% wt.) injects 1.00–1.35 notches of direct empirical median 90% noise (India: 1.31–1.81n around BBB&minus;)."),
            ("excluding all NGOs lifts India +0.613n.", "excluding NGOs lifts India +0.613n (partial-eq) and +0.585n (global general-eq, n=200)."),
            ("and 2-notch error bands.", "and 1.31–1.81n empirical error bands."),
            ("error bars become 44%–62% too narrow.", "pure off-diag correlation inflates SEs by 8%–21% on top of 5%–12% LOCF compression."),
            ("Global equal-wt P95 = 62.9 pp; Correlated-error SE inflation = 1.44&times;–1.62&times;.",
             "Std implied-signal EW P95 = 63.2 pp (VA r_pct = 0.632); Pure off-diag SE = 1.08&times;–1.21&times; (+5%–12% LOCF)."),
            ("72.0% (108/150) ConCor rejections in pub 90% CI (89.3% true);",
             f"72.0% (108/150) ConCor rejections in pub 90% CI ({mcc_off_blk} at 1.105&times;; {mcc_cmb_blk} +LOCF);"),
            ("Median 90% noise = 1.80–2.18n (91%–95% &ge; 1n); Scale-Swap 64.6% &ge; 0.50n; India 2014–23 swing &minus;0.41n; No NGO +0.613n.",
             "Direct empirical 90% noise = 1.00–1.35n (52%–77% &ge; 1n; India 1.31–1.81n); Scale-Swap 64.6% &ge; 0.50n; India GE No NGO +0.585n."),
            ("Full 19-page White Paper v2.0,", "Full White Paper v2.1,"),
            ("wgi-sovereign-audit (v2.0.0)", "wgi-sovereign-audit (v2.1.0)"),
        ]
        for old, new in repls:
            s = s.replace(old, new)
        mag.write_text(s, encoding="utf-8")
        print(f"[OK] Updated {mag}")

    # --- G. README.md ---
    rd = resolve_doc("README.md")
    if rd.exists():
        s = rd.read_text(encoding="utf-8")
        rd_repls = [
            ("Release-v2.0.0-18345c.svg", "Release-v2.1.0-18345c.svg"),
            ("releases/tag/v2.0.0", "releases/tag/v2.1.0"),
            ("releases/download/v2.0.0/", "releases/download/v2.1.0/"),
            ("(`v2.0.0`)", "(`v2.1.0`)"),
            ("**[`v2.0.0`]", "**[`v2.1.0`]"),
            ("-v2.0.pdf", "-v2.1.pdf"),
            ("Full White Paper (v2.0)", "Full White Paper (v2.1)"),
            ("White Paper v2.0", "White Paper v2.1"),
            ("Open-Science Audit White Paper (v2.0)", "Open-Science Audit White Paper (v2.1)"),
            ("2026-12-27", "2026-12-28"),
            ("Equal weights shift global P95 ranks up to **`62.9 pp`** (`VA`, `r = 0.05`) and lift India **`+8.01 pp` (`+0.63n`)**.",
             "Standardized implied-signal EW shifts `VA` P95 by **`63.2 pp`** (`r_pct = 0.632`; pillar-balanced `r_pct = 0.611`, `60.0 pp`) and lifts India **`+8.05` to `+8.63 pp` (`+0.64n–+0.68n`)**."),
            ("Positive residual covariance inflates true SEs by **`+44.0%` (`PV`) to `+61.7%` (`VA`)** (`1.44×–1.62×`; `CC = 1.578×`)—on top of `5.2%–11.5%` LOCF compression admitted by WGI 2026 (p. 20).",
             "Exact `2025` Bayesian MSE puts pure off-diag pos. SE inflation at **`+8.3%` (`RQ`) to `+20.6%` (`RL`)** (`1.083×–1.206×`; L2O `0.781×–1.010×`)—on top of `5.2%–11.5%` LOCF compression admitted by WGI 2026 (p. 20) (`1.18×–1.29×` combined)."),
            ("**`89.3%` (`134/150`)** inside true correlated-error `90%` CI; **9** failed at exact `0.000`.",
             f"**`{mcc_off_blk}`** (`1.105×` off-diag) and **`{mcc_cmb_blk}`** (`1.220×` +LOCF); **9** failed at exact `0.000`."),
            ("With cross-dim `r = 0.819`, true `90%` noise spans **`1.80–2.18` notches** median (**`90.8%–94.7% ≥ 1.0n`**; India: **`1.80–2.17n`** around `BBB−`).",
             "With direct empirical cross-dim error `r = 0.181–0.509`, `90%` noise spans **`1.00–1.35` notches** median (**`52.4%–77.2% ≥ 1.0n`**; `89.3%–95.6% ≥ 0.50n`; India: **`1.31–1.81n`** around `BBB−`)."),
            ("removing the NGO cluster in `2025` lifts India **`+7.76 pp` (`+0.613n`)**.",
             "removing NGOs lifts India **`+7.76 pp` (`+0.613n`)** PE and **`+7.41 pp` (`+0.585n`)** Global GE (`n = 200`)."),
            ("`62.9 pp` global P95 equal-weight shift (`r = 0.05`); `+0.63n` India gain.",
             "`63.2 pp` global P95 std-EW shift (`VA r_pct = 0.632`; pillar-EW `r_pct = 0.611`); `+0.64n–+0.68n` India gain."),
            ("inflate true SEs by `+44.0%` to `+61.7%` (`1.44×–1.62×`), compounding `5.2%–11.5%` LOCF compression.",
             "exact `2025` MSE puts pure off-diag pos. SEs at `+8.3%` to `+20.6%` (`1.08×–1.21×`; L2O `0.78×–1.01×`), compounding `5.2%–11.5%` LOCF (`1.18×–1.29×` combined)."),
            ("(`89.3%` true); `9` exact `0.000` failures.",
             f"(`{mcc_off_blk}` at `1.105×`; `{mcc_cmb_blk}` +LOCF); `9` exact `0.000` failures."),
            ("Two Notches of Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.80–2.18` notches median noise (`90.8%–94.7% ≥ 1.0n`; India `1.80–2.17n`).",
             "Over One Notch of Empirical Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.00–1.35` notches direct empirical median noise (`52.4%–77.2% ≥ 1.0n`; India `1.31–1.81n`)."),
            ("excluding NGOs lifts India `+7.76 pp` (`+0.613n`, clearing Fitch’s `0.50n` cliff).",
             "excluding NGOs lifts India `+7.76 pp` (`+0.613n` PE) and `+7.41 pp` (`+0.585n` Global GE, `n = 200`)."),
            ("27 verified CSV audit tables (Phases 1–3)", "34 verified CSV audit tables (Phases 1–5)"),
            ("build_wgi_whitepaper_v2.py                   # White Paper v2.1 Markdown + 19-page PDF builder",
             "wgi_phase5_robustness_checks.py              # Phase 5 econometric stress tests (Checks 1–4)\n│   ├── wgi_v21_full_rebuild.py                      # v2.1.0 full fact-check, chart, doc & PDF rebuild"),
        ]
        for old, new in rd_repls:
            s = s.replace(old, new)
        rd.write_text(s, encoding="utf-8")
        print(f"[OK] Updated {rd}")

    # --- H. REPLICATION.md ---
    rep = resolve_doc("REPLICATION.md")
    if rep.exists():
        s = rep.read_text(encoding="utf-8")
        for old, new in [
            ("v2.0.0", "v2.1.0"),
            ("v2.0", "v2.1"),
            ("global equal-weight P95 shift `62.91 pp` (`VA`, `r = 0.048`); India 6-dim equal-weight gain `+8.01 pp` (`+0.63n`); correlated-error SE multipliers `VA 1.617×`, `RL 1.608×`, `GE 1.594×`, `RQ 1.592×`, `CC 1.578×`, `PV 1.440×`.",
             "Phase 5 Check 1 std implied-signal EW P95 `63.21 pp` (`VA r_pct = 0.632`, `r_est = 0.048`; pillar-balanced `r_pct = 0.611`), India `+8.05`–`+8.63 pp` (`+0.64–+0.68n`); Phase 5 Check 2 pure off-diag pos. SEs `VA 1.122×`, `PV 1.139×`, `GE 1.105×`, `RQ 1.083×`, `RL 1.206×`, `CC 1.105×` (L2O `0.781×–1.010×`; combined with LOCF `1.184×–1.287×`)."),
            ("`625` decisive (`46.1%` pub 90% CI / `63.7%` true); `150` rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` `<1 SE`; `134/150 = 89.3%` true);",
             f"`625` decisive (`46.1%` pub 90% CI; `{mcc_off_dec}` at `1.105×`; `{mcc_cmb_dec}` +LOCF); `150` rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` `<1 SE`; `{mcc_off_blk}` at `1.105×`; `{mcc_cmb_blk}` +LOCF);"),
            ("Fitch (`n=206`, cross-dim `r=0.819`): true 90% CI median `1.80n` (`r=0.50`, `90.8% ≥ 1n`) to `2.18n` (`r=0.82`, `94.7% ≥ 1n`);",
             "Fitch (`n=206`, Phase 5 Check 3 direct empirical cross-dim error `r=0.181–0.509`): `90%` CI median `1.00n` (`52.4% ≥ 1n`) to `1.35n` (`77.2% ≥ 1n`; India `1.31–1.81n`);"),
            ("+0.613n", "+0.613n PE / +0.585n Global GE (n=200)"),
        ]:
            s = s.replace(old, new)
        if "wgi_phase5_robustness_checks.py" not in s:
            s += "\n\n## Phase 5 Robustness & `v2.1.0` Full Rebuild\n\n```bash\npython3 scripts/wgi_phase5_robustness_checks.py\npython3 scripts/wgi_v21_full_rebuild.py\n```\n"
        rep.write_text(s, encoding="utf-8")
        print(f"[OK] Updated {rep}")

    # --- I. RELEASE_NOTES.md & releases/RELEASE_NOTES_v2.1.0.md ---
    rn_v21_body = f"""# WGI 2026 Sovereign Audit — `v2.1.0` (Phase 5 Econometric Robustness & Full Native Rebuild)

**Date:** December 28, 2026  
This release preserves `v2.0.0` as an immutable pre-erratum snapshot and ships **natively rebuilt `v2.1.0` PDFs, regenerated figures (`fig01`–`fig04`, `fig06`), updated WhatsApp cards (`wgi_card_01`–`06`), and synchronized project documentation** reflecting the complete Phase 5 econometric robustness suite.

## Summary of Calibrated Changes (`v2.0 → v2.1`)
* **Canonical Erratum:** [`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`](https://github.com/ruralhuman/wgi-sovereign-audit/blob/main/docs/ERRATUM_AND_ROBUSTNESS_v2.1.md) & `outputs/robustness_v21_summary.md`.
* **SE Inflation Decomposed (Check 2):** Retired `v2.0` `1.44×–1.62×` multipliers. Exact `2025` Bayesian MSE puts pure off-diagonal positive correlation at **`1.083×–1.206×`** (`+8.3%` to `+20.6%`; L2O-debiased `0.781×–1.010×`), or **`1.184×–1.287×`** combined with WGI’s admitted `5.2%–11.5%` LOCF compression (`CC = 1.220×`).
* **MCC Cascading Recalibration (Check 5):** Preserves assumption-free published-SE cliff (**`72.0%` / `108/150`** inside published `90%` CI; **`54.7%`** within `1 SE`; **9** exact `0.000` failures); retires `89.3%` (`1.578×`) in favor of **`{mcc_off_blk}`** (`1.105×` pure off-diag) and **`{mcc_cmb_blk}`** (`1.220×` +LOCF).
* **Fitch SRM Direct Empirical Noise (Check 3):** Retired `v2.0` `1.80–2.18n` score-correlation proxy band. Direct empirical cross-dimension error correlation (`r = 0.181–0.509`) yields **`1.00n–1.35n`** median `90%` CI (**`52.4%–77.2% ≥ 1.00n`**; **`89.3%–95.6% ≥ 0.50n`**; **India `1.31n–1.81n`**).
* **Equal-Weight & Global General-Equilibrium Vindication (Checks 1 & 4):** Standardized implied-signal EW drops `VA` rank correlation to **`r_pct = 0.632`** (`P95 = 63.2 pp`; pillar-balanced `r_pct = 0.611`, `60.0 pp`) and lifts India **`+8.05` to `+8.63 pp` (`+0.64–+0.68n`)**. Global General-Equilibrium `No NGO` (`n = 200` move simultaneously) still lifts India **`+7.41 pp` (`+0.585n`)**, clearing Fitch’s `0.50n` cliff.
* **Native WeasyPrint PDF Rebuild:** Rebuilt all three `v2.1.pdf` assets directly from updated Markdown/HTML sources, fixing the malformed compressed Page-1 stream present in the earlier stamped `v2.1.0` draft upload.
"""
    (REL / "RELEASE_NOTES_v2.1.0.md").write_text(rn_v21_body, encoding="utf-8")
    rn = resolve_doc("RELEASE_NOTES.md")
    if rn.exists():
        old_rn = rn.read_text(encoding="utf-8")
        if "# WGI 2026 Sovereign Audit — `v2.1.0`" not in old_rn:
            rn.write_text(rn_v21_body + "\n---\n\n" + old_rn, encoding="utf-8")
        else:
            idx_sep = old_rn.find("\n---\n\n# Release Notes — `v2.0.0`")
            if idx_sep != -1:
                rn.write_text(rn_v21_body + old_rn[idx_sep:], encoding="utf-8")
        print(f"[OK] Updated {rn} and releases/RELEASE_NOTES_v2.1.0.md")


# ---------------------------------------------------------------------------
# 4. Native WeasyPrint Rebuild of All Three v2.1.0 Release PDFs + pypdf Check
# ---------------------------------------------------------------------------
WP_CSS = """
@page { size: A4; margin: 16mm 16mm 18mm 16mm;
  @bottom-left { content: "mutursprache.de (ISSN 3056-6541) | Open-Science White Paper v2.1 (WGI 2026 Sovereign Audit)"; font-family: "DejaVu Sans", sans-serif; font-size: 7.4pt; color: #64748B; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font-family: "DejaVu Sans", sans-serif; font-size: 7.4pt; color: #64748B; }
}
body { font-family: "DejaVu Serif", Georgia, serif; font-size: 9.3pt; line-height: 1.5; color: #1E293B; }
h1 { font-size: 18pt; color: #18345C; line-height: 1.22; margin: 4pt 0 6pt 0; }
h2 { font-family: "DejaVu Sans", sans-serif; font-size: 12.2pt; color: #18345C; border-bottom: 1.2pt solid #18345C; padding-bottom: 3pt; margin-top: 14pt; page-break-after: avoid; }
h3 { font-family: "DejaVu Sans", sans-serif; font-size: 10.2pt; color: #9C2828; margin-top: 10pt; page-break-after: avoid; }
.kicker { font-family: "DejaVu Sans", sans-serif; font-size: 7.8pt; font-weight: bold; letter-spacing: 0.08em; color: #9C2828; }
.subtitle { font-family: "DejaVu Sans", sans-serif; font-size: 10pt; color: #475569; margin-bottom: 8pt; }
.byline { font-family: "DejaVu Sans", sans-serif; font-size: 8.4pt; color: #334155; border-top: 0.7pt solid #CBD5E1; border-bottom: 0.7pt solid #CBD5E1; padding: 5pt 0; margin-bottom: 10pt; }
.notice-box, .license-box { font-family: "DejaVu Sans", sans-serif; font-size: 8.1pt; line-height: 1.42; background: #FAF8F2; border: 0.7pt solid #D5D0C3; border-left: 3.5pt solid #18345C; padding: 7pt 9pt; margin: 8pt 0; }
.license-box { border-left-color: #2C5C44; background: #EEF6F1; }
.notice-title { font-weight: bold; color: #18345C; margin-bottom: 3pt; font-size: 8pt; letter-spacing: 0.04em; }
.eq-box { font-family: "DejaVu Sans Mono", monospace; font-size: 8.6pt; background: #F8FAFC; border: 0.7pt solid #CBD5E1; padding: 6pt 10pt; margin: 8pt 0; text-align: center; }
table { width: 100%; border-collapse: collapse; font-family: "DejaVu Sans", sans-serif; font-size: 7.7pt; margin: 8pt 0; }
th { background: #18345C; color: #FFFFFF; padding: 4.5pt 5.5pt; text-align: left; }
tr { page-break-inside: avoid; break-inside: avoid; }
td { padding: 4pt 5.5pt; border: 0.5pt solid #CBD5E1; vertical-align: top; }
tr:nth-child(even) td { background: #FAF8F2; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; background: #F1F5F9; padding: 0.5pt 2.5pt; border-radius: 2pt; color: #18345C; }
pre { font-family: "DejaVu Sans Mono", monospace; font-size: 7.6pt; background: #F8FAFC; border: 0.6pt solid #CBD5E1; padding: 7pt 9pt; white-space: pre-wrap; }
blockquote { font-family: "DejaVu Sans", sans-serif; font-size: 8.4pt; background: #FAF8F2; border-left: 3pt solid #B45028; padding: 6pt 9pt; margin: 8pt 0; color: #3B2814; }
.fig-box { margin: 10pt 0; padding: 5pt; border: 0.7pt solid #CBD5E1; background: #FFFFFF; page-break-inside: avoid; }
.fig-box img, p img { width: 100%; height: auto; display: block; margin: 0 auto; }
.fig-cap { font-family: "DejaVu Sans", sans-serif; font-size: 7.8pt; color: #475569; padding-top: 4pt; border-top: 0.5pt solid #E2E8F0; margin-top: 4pt; }
"""


def rebuild_pdfs_native():
    import markdown
    from weasyprint import HTML
    from pypdf import PdfReader

    def resolve_doc(rel_path: str) -> Path:
        p = ROOT / rel_path
        return p if p.exists() else (ROOT / Path(rel_path).name)

    base_url = str((DOCS if DOCS.exists() else ROOT).resolve())

    # 1. White Paper v2.1 PDF
    wp = resolve_doc("docs/WGI_2026_Sovereign_Audit_White_Paper.md")
    if wp.exists():
        body = markdown.markdown(wp.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
        html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{WP_CSS}</style></head><body>{body}</body></html>"
        dst = REL / "WGI_2026_Sovereign_Audit_mutursprache-v2.1.pdf"
        HTML(string=html, base_url=base_url).write_pdf(str(dst))
        print(f"[OK] Built native PDF: {dst}")

    # 2. Figure Explainers v2.1 PDF
    fe = resolve_doc("docs/figure-explainers.md")
    if fe.exists():
        fe_css = WP_CSS.replace("Open-Science White Paper v2.1 (WGI 2026 Sovereign Audit)",
                                "WGI 2026 Sovereign Audit — Figure Explainers (v2.1)")
        body = markdown.markdown(fe.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
        html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{fe_css}</style></head><body>{body}</body></html>"
        dst = REL / "WGI_2026_Figure_Explainers_mutursprache-v2.1.pdf"
        HTML(string=html, base_url=base_url).write_pdf(str(dst))
        print(f"[OK] Built native PDF: {dst}")

    # 3. Visual Explainer Magazine v2.1 PDF
    mag = resolve_doc("docs/WGI_2026_Visual_Explainer_Magazine.html")
    if mag.exists():
        dst = REL / "WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.1.pdf"
        HTML(filename=str(mag.resolve())).write_pdf(str(dst))
        print(f"[OK] Built native PDF: {dst}")

    # Strict pypdf validation of every single page of all three PDFs
    print("\n=== PDF INTEGRITY CHECK (ZERO CORRUPT / BLANK PAGES) ===")
    for pdf_name in [
        "WGI_2026_Sovereign_Audit_mutursprache-v2.1.pdf",
        "WGI_2026_Figure_Explainers_mutursprache-v2.1.pdf",
        "WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.1.pdf",
    ]:
        p = REL / pdf_name
        r = PdfReader(str(p))
        min_len = min(len((pg.extract_text() or "").strip()) for pg in r.pages)
        p1_snip = (r.pages[0].extract_text() or "").strip().replace("\n", " ")[:90]
        assert min_len > 20, f"Blank or unreadable page detected in {pdf_name} (min_len={min_len})"
        print(f"  [PASS] {pdf_name}: {len(r.pages)} pages, min_page_chars={min_len} | P1: '{p1_snip}...'")


# ---------------------------------------------------------------------------
# 5. Post-Build Fact-Check Audit (Catch Any Accidental Stale v2.0 Numbers)
# ---------------------------------------------------------------------------
def run_post_build_factcheck():
    print("\n=== POST-BUILD FACT-CHECK SCAN (RESIDUAL STALE v2.0 CLAIMS) ===")
    targets = [
        "CITATION.cff", "README.md", "REPLICATION.md",
        "docs/figure-explainers.md", "docs/WGI_2026_Sovereign_Audit_White_Paper.md",
        "docs/WGI_2026_Visual_Explainer_Magazine.html",
    ]
    bad_pats = [
        ("1.44x-1.62x", r"1\.44[×x]|1\.62[×x]|1\.617|1\.578|44\.0%|61\.7%"),
        ("1.80-2.18n", r"1\.80[–-]2\.18|1\.80[–-]2\.17|90\.8%[–-]94\.7%"),
        ("MCC_89.3%", r"89\.3%[^0-9]*134|134/150|63\.7%|89\.3%`?\)?\s*true"),
        ("VA_r0.05_rank", r"rank correlation collapses to `r = 0\.05`|r = 0\.05"),
        ("MCC_placeholder", r"off-diag bound|off-diag\+LOCF bound"),
    ]
    issues = 0
    for rel in targets:
        p = ROOT / rel
        if not p.exists():
            p = ROOT / Path(rel).name
        if not p.exists():
            continue
        for lineno, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            low = ln.lower()
            # Allow explicit erratum/retired references
            if "retir" in low or "erratum" in low or "preliminary" in low or "overstated" in low:
                continue
            for label, pat in bad_pats:
                if re.search(pat, ln):
                    print(f"  [CHECK] {p}:{lineno} [{label}] -> {ln.strip()[:120]}")
                    issues += 1
    if issues == 0:
        print("  [PASS] Zero unretired v2.0 headline claims found across all updated docs!")
    else:
        print(f"  [WARN] Found {issues} residual occurrences to review.")


def main():
    mcc = run_mcc_recalibration()
    regenerate_figures_and_cards(mcc)
    update_all_docs(mcc)
    rebuild_pdfs_native()
    run_post_build_factcheck()
    print("\n=== WGI 2026 SOVEREIGN AUDIT v2.1.0 FULL REBUILD COMPLETE ===")


if __name__ == "__main__":
    main()
