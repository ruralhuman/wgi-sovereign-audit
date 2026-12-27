#!/usr/bin/env python3
"""
Phase 4 (v2 — Publication Polish): Chart Suite for WGI 2026 Sovereign Audit
Generates 6 dual-panel figures in both self-contained vector SVG (path-outlined
typography) and 300-DPI PNG inside ./figures/ directly from ./outputs/*.csv.

Fixes applied in v2:
- Switches font stack to DejaVu Sans (complete Unicode arrow/math coverage; zero missing glyphs)
  and sets svg.fonttype="path" so SVGs render identically across browsers, PDFs, and GitHub.
- Fig 1A: Plots exact mutually exclusive UCM source pillars summing to 100% (NGO, Commercial,
  Surveys, Public/IO) from india_2025_source_weights_detail.csv with non-overlapping legend.
- Fig 1B: Shows both Global P95 Shift and India's Shift under Equal Weighting (+8.0 pp / +0.63n).
- Fig 2A: Masks diagonal (1.00) so off-diagonal residual correlations stand out cleanly.
- Fig 3B: Moves legend & '19 bar label completely clear of bars and the 45.9% reference line.
- Fig 4A/B: Moves 0.50n/1.00n cliff labels to open top margin; de-conflicts all country tags.
- Fig 5A/B: Anchors Panel A labels clear of median dots; widens inter-panel gutter.
- Fig 6A/B: Moves Panel A callout below data troughs; replaces Panel B legend with direct line label.

Usage:
    cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
    python3 scripts/wgi_phase4_charts.py
"""
from __future__ import annotations

import traceback
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

# ---------------------------------------------------------------------------
# Paths & Global Styling
# ---------------------------------------------------------------------------
OUT_DIR = Path("outputs")
FIG_DIR = Path("figures")
FIG_DIR.mkdir(exist_ok=True)

FITCH_GOV_COEF = 0.079  # Fitch Sovereign Rating Criteria (27 Apr 2026, p. 8)
SE_MULT_CORR = {
    "va": 1.617, "pv": 1.440, "ge": 1.594,
    "rq": 1.592, "rl": 1.608, "cc": 1.578,
}
DIM_ORDER = ["va", "pv", "ge", "rq", "rl", "cc"]
DIM_LABELS = {
    "va": "Voice & Acc.",
    "pv": "Pol. Stability",
    "ge": "Gov. Effect.",
    "rq": "Reg. Quality",
    "rl": "Rule of Law",
    "cc": "Ctrl. of Corr.",
}

# Editorial palette
NAVY = "#1B365D"
SLATE = "#4A5568"
LIGHT_SLATE = "#94A3B8"
GRID = "#E2E8F0"
CRIMSON = "#B83A2D"
AMBER = "#D97706"
TEAL = "#0F766E"
STEEL = "#2B6CB0"
BG = "#FFFFFF"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Liberation Sans"],
    "axes.edgecolor": "#CBD5E0",
    "axes.linewidth": 0.85,
    "axes.titlesize": 11.0,
    "axes.titleweight": "bold",
    "axes.titlecolor": "#0F172A",
    "axes.labelsize": 9.2,
    "axes.labelcolor": "#1E293B",
    "xtick.labelsize": 8.3,
    "ytick.labelsize": 8.3,
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "legend.fontsize": 7.9,
    "legend.frameon": True,
    "legend.facecolor": "#FFFFFF",
    "legend.edgecolor": "#CBD5E0",
    "svg.fonttype": "path",  # Embed exact vector glyph paths for 100% cross-viewer fidelity
})


def style_ax(ax, grid_axis="x"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(False)
    if grid_axis in ("x", "y", "both"):
        ax.grid(True, axis=grid_axis, color=GRID, linestyle="--", linewidth=0.65, alpha=0.85)
        ax.set_axisbelow(True)


def add_header_footer(fig, title: str, subtitle: str, source: str):
    fig.text(0.03, 0.968, title, fontsize=13.2, fontweight="bold", color="#0F172A", ha="left", va="top")
    fig.text(0.03, 0.924, subtitle, fontsize=9.3, color="#475569", ha="left", va="top")
    fig.text(0.03, 0.014, source, fontsize=7.5, color="#64748B", ha="left", va="bottom")


def save_fig(fig, stem: str):
    svg_path = FIG_DIR / f"{stem}.svg"
    png_path = FIG_DIR / f"{stem}.png"
    fig.savefig(svg_path, format="svg", bbox_inches="tight", pad_inches=0.20)
    fig.savefig(png_path, format="png", dpi=300, bbox_inches="tight", pad_inches=0.20)
    plt.close(fig)
    print(f"  [OK] Saved {svg_path} and {png_path}")


# ---------------------------------------------------------------------------
# FIGURE 1: WGI 2026 Source Architecture & Equal-Weight Illusion (Phase 1/2A)
# ---------------------------------------------------------------------------
def build_fig01():
    p_weights = OUT_DIR / "india_2025_source_weights_detail.csv"
    p_pillar = OUT_DIR / "india_2025_pillar_summary.csv"
    p_illusion = OUT_DIR / "global_2025_ucm_vs_equal_weight_illusion.csv"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.2, 6.2), gridspec_kw={"width_ratios": [1.08, 1.0]})
    fig.subplots_adjust(left=0.08, right=0.97, top=0.81, bottom=0.20, wspace=0.28)

    # --- Panel A: Mutually Exclusive UCM Weight Pillars Summing to 100% ---
    if p_weights.exists():
        dfw = pd.read_csv(p_weights)
        dfw["dk"] = dfw["dimension"].astype(str).str.lower().str[:2]
        piv = dfw.pivot_table(index="dk", columns="group", values="source_weight_share_pct", aggfunc="sum").fillna(0.0)
        piv = piv.reindex(DIM_ORDER)
        pillar_specs = [
            ("NGO_Expert", "NGO / Advocacy Experts", CRIMSON),
            ("Commercial_Expert", "Commercial Risk Agencies", NAVY),
            ("Survey", "Citizen & Firm Surveys", TEAL),
            ("IO_Expert", "Public / Multilateral (IO)", AMBER),
        ]
    else:
        dfp = pd.read_csv(p_pillar)
        dfp["dk"] = dfp["dim"].astype(str).str.lower().str[:2]
        dfp = dfp.set_index("dk").reindex(DIM_ORDER)
        piv = pd.DataFrame(index=DIM_ORDER)
        piv["NGO_Expert"] = dfp["w_NGO_total_pct"]
        piv["Commercial_Expert"] = dfp["w_Commercial_pct"]
        piv["Survey"] = dfp["w_Survey_pct"]
        piv["IO_Expert"] = np.clip(100.0 - piv.sum(axis=1), 0.0, 100.0)
        pillar_specs = [
            ("NGO_Expert", "NGO / Advocacy Experts", CRIMSON),
            ("Commercial_Expert", "Commercial Risk Agencies", NAVY),
            ("Survey", "Citizen & Firm Surveys", TEAL),
            ("IO_Expert", "Public / Multilateral (IO)", AMBER),
        ]

    y_labels = [DIM_LABELS[d] for d in DIM_ORDER]
    y_pos = np.arange(len(DIM_ORDER))
    left = np.zeros(len(DIM_ORDER))

    for col, label, color in pillar_specs:
        vals = piv[col].values if col in piv.columns else np.zeros(len(DIM_ORDER))
        ax1.barh(y_pos, vals, left=left, height=0.58, label=label, color=color, edgecolor="white", linewidth=0.9)
        for j, v in enumerate(vals):
            if v >= 8.5:
                ax1.text(left[j] + v / 2.0, j, f"{v:.0f}%", ha="center", va="center",
                         color="white", fontsize=8.0, fontweight="bold")
        left += vals

    # Highlight the 0.6% citizen/firm survey share in Voice & Accountability
    va_surv = float(piv.loc["va", "Survey"]) if "Survey" in piv.columns else 0.6
    ax1.annotate(
        f"Surveys = {va_surv:.1f}%",
        xy=(99.7, 0), xytext=(80.0, -0.68),
        fontsize=7.6, fontweight="bold", color=TEAL,
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.0),
    )

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(y_labels)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 100)
    ax1.set_ylim(5.65, -0.95)
    ax1.xaxis.set_major_formatter(mtick.PercentFormatter())
    ax1.set_xlabel("Share of Effective UCM Weight (Sums to 100%)")
    ax1.set_title("A. India 2025: Mutually Exclusive UCM Weight Shares", loc="left", pad=10)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=2, frameon=False, fontsize=8.0)
    style_ax(ax1, "x")

    # --- Panel B: Global P95 Shift & India Shift Under Equal Weighting ---
    dfi = pd.read_csv(p_illusion)
    dfi["dk"] = dfi["dim"].astype(str).str.lower().str[:2]
    dfi = dfi.set_index("dk").reindex(DIM_ORDER)

    x = np.arange(len(DIM_ORDER))
    w = 0.36
    p95_vals = dfi["p95_abs_shift"].values
    ind_vals = dfi["india_shift"].values

    b1 = ax2.bar(x - w / 2, p95_vals, w, label="Global 95th-Pctile |UCM − Equal Weight| Shift", color=STEEL, edgecolor="white")
    b2 = ax2.bar(x + w / 2, ind_vals, w, label="India Shift (Equal Weight − Official UCM)", color=TEAL, edgecolor="white")

    for xi, v in zip(x - w / 2, p95_vals):
        ax2.text(xi, v + 1.0, f"{v:.1f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=NAVY)
    for xi, v in zip(x + w / 2, ind_vals):
        ax2.text(xi, v + 1.0, f"+{v:.1f}", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=TEAL)

    # Callout box on VA breakdown & India mean shift
    mean_ind = float(dfi["india_shift"].mean())
    va_r = float(dfi.loc["va", "global_r"])
    ax2.text(
        0.97, 0.95,
        f"Voice & Acc. global r(UCM, EW) = {va_r:.2f}\n"
        f"India 6-dim mean equal-weight gain:\n"
        f"+{mean_ind:.2f} pct pts (+{mean_ind * FITCH_GOV_COEF:.2f} Fitch notches)",
        transform=ax2.transAxes, ha="right", va="top", fontsize=7.8, color="#1E293B",
        bbox=dict(boxstyle="round,pad=0.35", fc="#F8FAFC", ec="#CBD5E0"),
    )

    ax2.set_xticks(x)
    ax2.set_xticklabels([DIM_LABELS[d] for d in DIM_ORDER], rotation=18)
    ax2.set_ylim(0, 74)
    ax2.set_ylabel("Percentile Rank Shift (Percentage Points)")
    ax2.set_title("B. Global 2025: UCM vs. Equal-Weight Rank Shifts", loc="left", pad=10)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.48, -0.19), ncol=1, frameon=False, fontsize=8.0)
    style_ax(ax2, "y")

    add_header_footer(
        fig,
        "Figure 1: WGI 2026 Source Architecture & The Equal-Weight Illusion",
        "UCM precision weighting gives NGO & commercial experts 99.4% of India's Voice & Accountability weight (0.6% citizen/firm surveys)",
        "Source: Author calculations from World Bank WGI 2026 Reproducibility Package (2025 cross-section, n = 208–215 economies)."
    )
    save_fig(fig, "fig01_wgi_equal_weight_and_pillars")


# ---------------------------------------------------------------------------
# FIGURE 2: Correlated-Error Residual Heatmap & SE Inflation (Phase 2B)
# ---------------------------------------------------------------------------
def build_fig02():
    mat_path = OUT_DIR / "residual_corr_cc_2025.csv"
    mat_dim_title = "Control of Corruption (CC)"
    if not mat_path.exists():
        mat_path = OUT_DIR / "residual_corr_va_2025.csv"
        mat_dim_title = "Voice & Accountability (VA)"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.0, 6.0), gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.subplots_adjust(left=0.07, right=0.96, top=0.82, bottom=0.15, wspace=0.28)

    # --- Panel A: Lower-Triangle Residual Correlation Heatmap (Diagonal Masked) ---
    if mat_path.exists():
        mdf = pd.read_csv(mat_path, index_col=0)
        num_cols = [c for c in mdf.columns if pd.api.types.is_numeric_dtype(mdf[c])]
        mdf = mdf[num_cols].copy()
        common = [c for c in mdf.columns if c in mdf.index]
        if len(common) >= 4:
            mdf = mdf.loc[common, common]
        if len(mdf) > 15:
            keep = mdf.notna().sum().sort_values(ascending=False).head(14).index
            mdf = mdf.loc[keep, keep]
        arr = mdf.values.astype(float)
        # Mask upper triangle AND diagonal (k=0) so off-diagonal residual correlations own the full color scale
        mask = np.triu(np.ones_like(arr, dtype=bool), k=0)
        masked = np.ma.array(arr, mask=mask)
        cmap = plt.cm.RdBu_r.copy()
        cmap.set_bad("#F8FAFC")
        im = ax1.imshow(masked, cmap=cmap, vmin=-0.55, vmax=0.55, aspect="auto")
        labels = [str(c).replace(" mean", "").upper() for c in mdf.columns]
        ax1.set_xticks(range(len(labels)))
        ax1.set_yticks(range(len(labels)))
        ax1.set_xticklabels(labels, rotation=45, ha="right", fontsize=7.6)
        ax1.set_yticklabels(labels, fontsize=7.6)
        for i in range(len(labels)):
            for j in range(i):
                v = arr[i, j]
                if np.isfinite(v) and abs(v) >= 0.25:
                    txt_c = "white" if abs(v) >= 0.36 else "#1E293B"
                    ax1.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=6.5, color=txt_c, fontweight="bold")
        cbar = fig.colorbar(im, ax=ax1, fraction=0.044, pad=0.03)
        cbar.set_label("Off-Diagonal Residual Correlation (r)", fontsize=8.4)
        ax1.set_title(f"A. UCM Off-Diagonal Residual Correlations: {mat_dim_title}", loc="left", pad=10)
        for sp in ["top", "right"]:
            ax1.spines[sp].set_visible(False)
    else:
        ax1.text(0.5, 0.5, "Missing residual_corr_*_2025.csv", ha="center", va="center")

    # --- Panel B: Correlated-Error SE Understatement by Dimension ---
    p_se = OUT_DIR / "india_2025_correlated_se_audit.csv"
    p_neff = OUT_DIR / "india_2025_neff_and_true_se.csv"
    plotted_b = False
    for path_cand in [p_se, p_neff]:
        if plotted_b or not path_cand.exists():
            continue
        sdf = pd.read_csv(path_cand)
        cols_l = {c.lower(): c for c in sdf.columns}
        dim_col = next((cols_l[k] for k in ["dim", "dimension", "indicator", "ind"] if k in cols_l), None)
        pub_col = next(
            (c for c in sdf.columns
             if any(k in c.lower() for k in ["pub_se", "se_pub", "se_indep", "published_se", "wgi_se", "stddev"])
             and pd.api.types.is_numeric_dtype(sdf[c])),
            None,
        )
        true_col = next(
            (c for c in sdf.columns
             if any(k in c.lower() for k in ["true_se", "se_true", "corr_se", "se_corr", "adjusted_se"])
             and pd.api.types.is_numeric_dtype(sdf[c])),
            None,
        )
        if dim_col and pub_col and true_col:
            sdf["dk"] = sdf[dim_col].astype(str).str.lower().str[:2]
            sdf = sdf.set_index("dk").reindex(DIM_ORDER)
            x = np.arange(len(DIM_ORDER))
            w = 0.36
            v_pub = sdf[pub_col].values
            v_true = sdf[true_col].values
            ax2.bar(x - w / 2, v_pub, w, label="WGI Published SE (Assumes Independent Errors)", color=LIGHT_SLATE)
            ax2.bar(x + w / 2, v_true, w, label="Empirical Correlated-Error True SE", color=CRIMSON)
            for xi, vp, vt in zip(x, v_pub, v_true):
                pct_inc = (vt / vp - 1.0) * 100.0 if vp > 0 else np.nan
                ax2.text(xi + w / 2, vt + 0.005, f"+{pct_inc:.0f}%\n({vt:.3f})", ha="center", va="bottom",
                         fontsize=7.4, fontweight="bold", color=CRIMSON)
            ax2.set_xticks(x)
            ax2.set_xticklabels([DIM_LABELS[d] for d in DIM_ORDER], rotation=18)
            ax2.set_ylim(0, float(np.max(v_true)) * 1.28)
            ax2.set_ylabel("Standard Error (WGI Estimate Units)")
            ax2.set_title("B. India 2025: Published vs. Correlated-Error SE", loc="left", pad=10)
            ax2.legend(loc="upper right")
            style_ax(ax2, "y")
            plotted_b = True

    if not plotted_b:
        mults = [(SE_MULT_CORR[d] - 1.0) * 100.0 for d in DIM_ORDER]
        ratios = [SE_MULT_CORR[d] for d in DIM_ORDER]
        bars = ax2.bar([DIM_LABELS[d] for d in DIM_ORDER], mults, width=0.56, color=CRIMSON, edgecolor="white")
        for b, m, r in zip(bars, mults, ratios):
            ax2.text(b.get_x() + b.get_width() / 2, m + 1.2, f"+{m:.1f}%\n({r:.2f}×)",
                     ha="center", va="bottom", fontsize=7.9, fontweight="bold", color=CRIMSON)
        ax2.set_ylim(0, 78)
        ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
        ax2.set_ylabel("True SE Inflation Over WGI Published SE (%)")
        ax2.set_title("B. Correlated-Error SE Inflation by Dimension (2025)", loc="left", pad=10)
        ax2.tick_params(axis="x", rotation=18)
        style_ax(ax2, "y")

    add_header_footer(
        fig,
        "Figure 2: Violation of Conditional Independence & Standard Error Understatement",
        "Correlated residuals across expert & NGO sources violate WGI's independence assumption, inflating true SEs by 44%–62%",
        "Source: Author UCM residual covariance audit on WGI 2026 underlying source panel (2025 cross-section; diagonal masked in Panel A)."
    )
    save_fig(fig, "fig02_correlated_error_and_se_inflation")


# ---------------------------------------------------------------------------
# FIGURE 3: MCC 16-Year Control of Corruption Grant Cliff (Phase 3A)
# ---------------------------------------------------------------------------
def build_fig03():
    df = pd.read_csv(OUT_DIR / "mcc_fy2012_fy2027_verified_panel.csv")
    ydf = pd.read_csv(OUT_DIR / "mcc_yearly_verified_summary.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.0, 6.1), gridspec_kw={"width_ratios": [1.15, 1.05]})
    fig.subplots_adjust(left=0.07, right=0.97, top=0.81, bottom=0.18, wspace=0.25)

    # --- Panel A: Ranked distribution of all 150 ConCor-blocked rejections ---
    rej = df[(df["decisive_fail_to_pass"] == True) & (df["z_to_zero"].notna())].sort_values("z_to_zero").reset_index(drop=True)
    n_rej = len(rej)
    n_1se = int((rej["z_to_zero"] < 1.0).sum())
    n_90 = int((rej["z_to_zero"] < 1.64).sum())
    n_true90 = int((rej["z_to_zero"] < 1.64 * SE_MULT_CORR["cc"]).sum())

    x_idx = np.arange(1, n_rej + 1)
    y_z = rej["z_to_zero"].values

    ax1.axhspan(0, 1.0, color="#FEE2E2", alpha=0.65, label=f"< 1.00 SE ({n_1se}/{n_rej} = {n_1se/n_rej*100:.1f}%)")
    ax1.axhspan(1.0, 1.64, color="#FEF3C7", alpha=0.65, label=f"1.00–1.64 SE: Published 90% CI ({n_90}/{n_rej} = {n_90/n_rej*100:.1f}%)")
    ax1.axhspan(1.64, 1.64 * 1.578, color="#E0F2FE", alpha=0.55, label=f"1.64–2.59 SE: Correlated-Error 90% CI ({n_true90}/{n_rej} = {n_true90/n_rej*100:.1f}%)")

    ax1.plot(x_idx, y_z, color=NAVY, linewidth=2.1, zorder=4)
    ax1.scatter(x_idx[::4], y_z[::4], color=NAVY, s=16, zorder=5)

    ax1.axhline(1.0, color=CRIMSON, linestyle=":", linewidth=1.1)
    ax1.axhline(1.64, color=AMBER, linestyle="--", linewidth=1.3)
    ax1.axhline(1.64 * 1.578, color=STEEL, linestyle="-.", linewidth=1.3)

    n_zero = int((rej["concor_val"].abs() < 1e-6).sum())
    ax1.annotate(
        f"{n_zero} countries failed at\nexact 0.000 (e.g. SV '19,\nPH '18/'24, KE '20, GT '15)",
        xy=(max(1, n_zero // 2), 0.02),
        xytext=(16, 1.25),
        fontsize=7.7, fontweight="bold", color=CRIMSON,
        arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=CRIMSON, alpha=0.95),
    )

    ax1.set_xlim(1, n_rej)
    ax1.set_ylim(-0.05, min(4.2, float(y_z.max()) * 1.05))
    ax1.set_xlabel("ConCor-Blocked Country-Years Ranked Closest to 0.00 Cutoff (FY2012–FY2027)")
    ax1.set_ylabel("Distance Below Peer Median (|Score| / Published WGI SE)")
    ax1.set_title(f"A. All {n_rej} MCC Grant Rejections Blocked by WGI ConCor", loc="left", pad=10)
    ax1.legend(loc="upper left", fontsize=7.5)
    style_ax(ax1, "x")

    # --- Panel B: Annual Decisive ConCor Noise Rate (FY2012-FY2027) ---
    ax2.bar(ydf["fy"], ydf["dec_in_90ci_pct"], width=0.66, color=STEEL, alpha=0.88, edgecolor="white",
            label="Decisive ConCor Rulings Inside Published 90% CI (%)")
    mean_rate = float(df[(df["decisive_any"] == True) & (df["z_to_zero"].notna())]["z_to_zero"].lt(1.64).mean() * 100.0)
    ax2.axhline(mean_rate, color=CRIMSON, linestyle="--", linewidth=1.4, label=f"16-Year Pooled Average ({mean_rate:.1f}%)")
    ax2.axvline(2025.5, color=AMBER, linestyle=":", linewidth=1.5)
    ax2.text(2025.25, 64.5, "FY2026 Overhaul:\n20 → 22 indicators;\nGov. Acct. escape hatch", ha="right", va="top",
             fontsize=7.5, color="#92400E", bbox=dict(boxstyle="round,pad=0.28", fc="#FFFBEB", ec=AMBER, lw=0.85))

    for _, r in ydf.iterrows():
        val = float(r["dec_in_90ci_pct"])
        fy = int(r["fy"])
        # Keep label clear of the 45.9% dashed line when a bar sits right below it (e.g. FY2019 = 43.6%)
        if (mean_rate - 4.5) <= val <= (mean_rate + 1.5):
            ax2.text(fy, val - 3.6, f"{val:.0f}%", ha="center", va="top", fontsize=7.0, color="white", fontweight="bold")
        else:
            ax2.text(fy, val + 1.1, f"{val:.0f}%", ha="center", va="bottom", fontsize=7.0, color=NAVY, fontweight="bold")

    ax2.set_ylim(0, 70)
    ax2.set_xticks(ydf["fy"].values)
    ax2.set_xticklabels([f"'{str(int(y))[2:]}" for y in ydf["fy"].values])
    ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax2.set_xlabel("MCC Scorecard Fiscal Year (FY2012–FY2027)")
    ax2.set_ylabel("Share of Decisive Rulings Inside 90% CI (%)")
    ax2.set_title("B. Persistence of Noise Trap Across 16 Scorecard Cycles", loc="left", pad=10)
    # Place legend cleanly below x-axis so it NEVER overlaps bars
    ax2.legend(loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=1, frameon=False, fontsize=7.9)
    style_ax(ax2, "y")

    add_header_footer(
        fig,
        "Figure 3: The MCC Grant Cliff — 72% of Control of Corruption Rejections Fall Inside WGI's Own Noise Band",
        "16-year forensic audit of 1,377 country-years (FY2012–FY2027): 108/150 rejections sit within published 90% CI (134/150 = 89.3% under true SEs)",
        "Source: Author calculations from MCC Scorecard Lab archives (FY2012–FY2027) and empirical correlated-error SE multiplier (1.578× on CC)."
    )
    save_fig(fig, "fig03_mcc_16yr_grant_cliff")


# ---------------------------------------------------------------------------
# FIGURE 4: Fitch SRM Notch Uncertainty & WGI 2026 Scale-Swap Shock (Phase 3B)
# ---------------------------------------------------------------------------
def build_fig04():
    df = pd.read_csv(OUT_DIR / "fitch_srm_global_2025_audit.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.4, 6.4), gridspec_kw={"width_ratios": [1.08, 1.1]})
    fig.subplots_adjust(left=0.11, right=0.97, top=0.81, bottom=0.14, wspace=0.25)

    # --- Panel A: Focus Economies 90% CI Width in Fitch SRM Notches ---
    focus = ["IND", "BRA", "ZAF", "VNM", "TUR", "MEX", "CHN", "IDN", "PHL", "POL", "HUN", "USA", "RUS", "GBR", "DEU", "JPN"]
    fsub = df[df["economy (code)"].isin(focus)].sort_values("true_ci90_notches_rho50", ascending=True).reset_index(drop=True)
    y = np.arange(len(fsub))

    for i, r in fsub.iterrows():
        c_line = CRIMSON if r["economy (code)"] == "IND" else "#94A3B8"
        lw = 2.6 if r["economy (code)"] == "IND" else 1.5
        ax1.hlines(i, r["pub_ci90_notches_rho50"], r["true_ci90_notches_fullrho"], color=c_line, linewidth=lw, zorder=2)

    ax1.scatter(fsub["pub_ci90_notches_rho50"], y, color=STEEL, s=44, zorder=4, label="Published WGI SE (cross-dim r = 0.50)")
    ax1.scatter(fsub["true_ci90_notches_rho50"], y, color=CRIMSON, s=54, zorder=5, label="Correlated-Error SE (cross-dim r = 0.50)")
    ax1.scatter(fsub["true_ci90_notches_fullrho"], y, color="#7F1D1D", marker="D", s=36, zorder=5, label="Correlated-Error SE (full r = 0.82)")

    ind_idx = fsub.index[fsub["economy (code)"] == "IND"].tolist()
    if ind_idx:
        ii = ind_idx[0]
        ax1.axhspan(ii - 0.42, ii + 0.42, color="#FEF2F2", zorder=0)
        rv = fsub.loc[ii]
        ax1.text(rv["true_ci90_notches_fullrho"] + 0.05, ii,
                 f"India: {rv['pub_ci90_notches_rho50']:.2f} → {rv['true_ci90_notches_fullrho']:.2f}n",
                 va="center", ha="left", fontsize=7.6, fontweight="bold", color=CRIMSON)

    ax1.axvline(0.50, color=AMBER, linestyle=":", linewidth=1.3)
    ax1.axvline(1.00, color=NAVY, linestyle="--", linewidth=1.3)
    # Place vertical-line labels cleanly in open top margin (above Brazil)
    ax1.text(0.52, 15.85, "0.50n\nRounding Cliff", fontsize=7.2, color="#92400E", va="bottom", ha="left", fontweight="bold")
    ax1.text(1.03, 15.85, "1.00 Full\nRating Notch", fontsize=7.2, color=NAVY, va="bottom", ha="left", fontweight="bold")

    ax1.set_yticks(y)
    ax1.set_yticklabels([f"{r['economy (name)']} ({r['economy (code)']})" for _, r in fsub.iterrows()], fontsize=8.0)
    ax1.set_xlim(0.35, 3.08)
    ax1.set_ylim(-0.8, 17.0)
    ax1.set_xlabel("Full 90% Confidence Interval Width (Fitch SRM Rating Notches)")
    ax1.set_title("A. Governance Noise Inside Fitch's #1 SRM Input (22.1% Wt.)", loc="left", pad=10)
    ax1.legend(loc="lower right", fontsize=7.3, framealpha=0.96)
    style_ax(ax1, "x")

    # --- Panel B: WGI 2026 Scale-Swap Shock (De-conflicted Country Tags) ---
    x_pct = df["wgi_comp_pct"].values
    y_sw = df["scale_swap_diff_notches"].values
    colors = np.where(y_sw >= 0.50, CRIMSON, np.where(y_sw <= -0.50, NAVY, "#64748B"))

    ax2.axhspan(-0.50, 0.50, color="#F1F5F9", alpha=0.85, zorder=0)
    ax2.axhline(0, color="#475569", linewidth=0.9, zorder=1)
    ax2.axhline(0.50, color=CRIMSON, linestyle="--", linewidth=1.0, alpha=0.8)
    ax2.axhline(-0.50, color=NAVY, linestyle="--", linewidth=1.0, alpha=0.8)
    ax2.axhline(1.00, color=CRIMSON, linestyle=":", linewidth=1.0, alpha=0.8)

    ax2.scatter(x_pct, y_sw, c=colors, s=26, alpha=0.82, edgecolors="white", linewidth=0.35, zorder=3)

    # Carefully separated absolute (xytext) positions so ZERO tags collide
    tag_targets = {
        "ZWE": (24, 1.84, "left"),
        "RUS": (29, 1.60, "left"),
        "MEX": (42, 1.32, "left"),
        "TUR": (45, 1.13, "left"),
        "BRA": (54, 0.91, "left"),
        "IND": (26, 0.72, "right"),
        "CHN": (25, 0.44, "right"),
        "USA": (81, 0.04, "left"),
        "DEU": (64, -0.58, "right"),
        "JPN": (71, -0.84, "right"),
        "LUX": (99, -0.26, "right"),
    }
    for code, (tx, ty, ha) in tag_targets.items():
        hit = df[df["economy (code)"] == code]
        if len(hit):
            px = float(hit["wgi_comp_pct"].iloc[0])
            py = float(hit["scale_swap_diff_notches"].iloc[0])
            fc = CRIMSON if code == "IND" else "#1E293B"
            ax2.annotate(
                f"{code} ({py:+.2f}n)",
                xy=(px, py), xytext=(tx, ty), ha=ha, va="center",
                fontsize=7.3, fontweight="bold" if code in ("IND", "ZWE", "RUS", "LUX") else "normal",
                color=fc,
                bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.82),
                arrowprops=dict(arrowstyle="-", color=fc, lw=0.7, alpha=0.75),
            )

    n_half = int((df["scale_swap_diff_notches"].abs() >= 0.50).sum())
    n_full = int((df["scale_swap_diff_notches"].abs() >= 1.00).sum())
    ax2.text(
        98.5, 1.85,
        f"n = {len(df)} economies\n|Shift| ≥ 0.50n: {n_half} ({n_half/len(df)*100:.1f}%)\n|Shift| ≥ 1.00n: {n_full} ({n_full/len(df)*100:.1f}%)",
        ha="right", va="top", fontsize=7.9, color="#1E293B",
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#CBD5E0"),
    )

    ax2.set_xlim(0, 103)
    ax2.set_ylim(-0.98, 2.02)
    ax2.set_xlabel("WGI 2026 Composite Empirical Percentile Rank (0–100)")
    ax2.set_ylabel("Fitch SRM Notch Shift: (0–100 Score − PctRank) × 0.079")
    ax2.set_title("B. WGI 2026 Scale-Swap Shock (Score vs. Percentile Rank)", loc="left", pad=10)
    style_ax(ax2, "both")

    add_header_footer(
        fig,
        "Figure 4: Fitch Sovereign Rating Model — Measurement Noise & Scale-Swap Distortion (2025 WGI)",
        "Under Fitch's active April 27, 2026 criteria (+0.079 notches/pct pt), true 90% WGI noise spans 1.80–2.18 notches (median) across 206 sovereigns",
        "Source: Author calculations from WGI 2026 (2025 cross-section) and Fitch Ratings Sovereign Rating Criteria (27 April 2026, pp. 8, 27)."
    )
    save_fig(fig, "fig04_fitch_srm_uncertainty_and_scaleswap")


# ---------------------------------------------------------------------------
# FIGURE 5: Global WGI 2024 -> 2026 Pure Vintage Shock (Phase 3C)
# ---------------------------------------------------------------------------
def build_fig05():
    df = pd.read_csv(OUT_DIR / "fitch_srm_global_vintage_shock_2023.csv")
    reg = pd.read_csv(OUT_DIR / "fitch_srm_vintage_shock_by_region.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.4, 6.1), gridspec_kw={"width_ratios": [0.98, 1.22]})
    fig.subplots_adjust(left=0.14, right=0.96, top=0.81, bottom=0.14, wspace=0.42)

    # --- Panel A: Regional Mean & Median Vintage Shift ---
    reg_clean = reg[reg["region"].notna() & (reg["region"].astype(str) != "NaN")].sort_values("mean_notches")
    y_r = np.arange(len(reg_clean))
    ax1.barh(
        y_r, reg_clean["mean_notches"], height=0.56,
        color=[CRIMSON if v < 0 else TEAL for v in reg_clean["mean_notches"]],
        alpha=0.86, edgecolor="white", label="Regional Mean Shift"
    )
    ax1.scatter(reg_clean["med_notches"], y_r, color=NAVY, s=46, zorder=5, label="Regional Median Shift")
    ax1.axvline(0, color="#334155", linewidth=1.0)

    # Anchor labels cleanly outside BOTH the bar AND the median dot so zero overlap occurs
    for i, r in enumerate(reg_clean.itertuples()):
        if r.mean_notches < 0:
            anchor = min(r.mean_notches, r.med_notches) - 0.012
            ha = "right"
        else:
            anchor = max(r.mean_notches, r.med_notches) + 0.012
            ha = "left"
        ax1.text(anchor, i, f"{r.mean_notches:+.3f}n (n={r.n})",
                 va="center", ha=ha, fontsize=7.6, fontweight="bold", color="#1E293B")

    ax1.set_yticks(y_r)
    ax1.set_yticklabels(reg_clean["region"], fontsize=8.3)
    ax1.set_xlim(-0.29, 0.19)
    ax1.set_xlabel("Pure Vintage Shift on 2023 Data (Fitch SRM Notches)")
    ax1.set_title("A. Regional Asymmetry (ECA vs. Asia-Pacific & South Asia)", loc="left", pad=10)
    ax1.legend(loc="lower right", fontsize=7.7)
    style_ax(ax1, "x")

    # --- Panel B: Top 8 Losers & Top 8 Gainers (+ India/Philippines context) ---
    losers = df.nsmallest(8, "delta_notches_vintage23")
    gainers = df.nlargest(8, "delta_notches_vintage23")
    extra = df[df["code"].isin(["IND", "PHL"]) & ~df["code"].isin(losers["code"])]
    extr = pd.concat([losers, extra, gainers]).sort_values("delta_notches_vintage23")

    y_e = np.arange(len(extr))
    bar_colors = []
    for _, r in extr.iterrows():
        if r["code"] == "IND":
            bar_colors.append(AMBER)
        elif r["delta_notches_vintage23"] < 0:
            bar_colors.append(CRIMSON)
        else:
            bar_colors.append(TEAL)

    ax2.barh(y_e, extr["delta_notches_vintage23"], height=0.65, color=bar_colors, alpha=0.88, edgecolor="white")
    ax2.axvline(0, color="#334155", linewidth=1.0)
    ax2.axvline(-0.50, color=CRIMSON, linestyle=":", linewidth=1.1, alpha=0.75)
    ax2.axvline(0.50, color=TEAL, linestyle=":", linewidth=1.1, alpha=0.75)

    for i, r in enumerate(extr.itertuples()):
        v = r.delta_notches_vintage23
        off = -0.020 if v < 0 else 0.020
        ha = "right" if v < 0 else "left"
        ax2.text(v + off, i, f"{v:+.2f}n", va="center", ha=ha, fontsize=7.6,
                 fontweight="bold" if r.code in ("IND", "MHL", "COK", "RUS", "TKM", "PRK") else "normal",
                 color="#1E293B")

    ax2.set_yticks(y_e)
    ax2.set_yticklabels([f"{r['countryname_26']} ({r['code']})" for _, r in extr.iterrows()], fontsize=8.0)
    ax2.set_xlim(-0.90, 0.80)
    ax2.set_xlabel("Pure Methodological Revision on Identical 2023 Year (Fitch Notches)")
    ax2.set_title("B. Biggest Tail Revisions (Top 8 Losers, Top 8 Gainers & IND/PHL)", loc="left", pad=10)
    style_ax(ax2, "x")

    add_header_footer(
        fig,
        "Figure 5: Global WGI 2024 → WGI 2026 Pure Vintage Revision in Fitch SRM Notches (2023 Overlap, n = 199)",
        "Cross-sectional median revision is near zero (−0.017n), but masks systematic Asia-Pacific/South Asia downgrades vs. authoritarian/ECA gains",
        "Source: Author calculations comparing WGI 2024 legacy release vs. WGI 2026 release on 2023 overlap (calibrated mid_nm1 pctrank, MAE = 0.03 pp)."
    )
    save_fig(fig, "fig05_global_vintage_shock_2023")


# ---------------------------------------------------------------------------
# FIGURE 6: India Deep Dive — Vintage Trend Reversal & Counterfactual Ladder
# ---------------------------------------------------------------------------
def build_fig06():
    vdf = pd.read_csv(OUT_DIR / "india_2000_2023_vintage_fitch_notches.csv").sort_values("year")
    cf_n = pd.read_csv(OUT_DIR / "india_2025_fitch_counterfactual_notches.csv")
    cf_d = pd.read_csv(OUT_DIR / "india_2025_exact_counterfactuals.csv")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.2, 6.1), gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.subplots_adjust(left=0.07, right=0.97, top=0.81, bottom=0.15, wspace=0.28)

    # --- Panel A: India 2000-2023 Retroactive Trend Reversal ---
    yrs = vdf["year"].values
    p24 = vdf["pct24"].values
    p26 = vdf["pct26"].values

    ax1.plot(yrs, p24, color=STEEL, linewidth=2.2, marker="o", markersize=4.2, label="WGI 2024 Vintage (Legacy)")
    ax1.plot(yrs, p26, color=CRIMSON, linewidth=2.4, marker="s", markersize=4.2, label="WGI 2026 Vintage (Revised)")

    ax1.fill_between(yrs, p24, p26, where=(p26 >= p24), interpolate=True, color=TEAL, alpha=0.16, label="Revised Upward (2005–2019)")
    ax1.fill_between(yrs, p24, p26, where=(p26 < p24), interpolate=True, color=CRIMSON, alpha=0.18, label="Revised Downward (2020–2023)")
    ax1.axvline(2019.5, color="#475569", linestyle=":", linewidth=1.2)

    y14_24 = float(vdf.loc[vdf["year"] == 2014, "pct24"].iloc[0])
    y23_24 = float(vdf.loc[vdf["year"] == 2023, "pct24"].iloc[0])
    y14_26 = float(vdf.loc[vdf["year"] == 2014, "pct26"].iloc[0])
    y23_26 = float(vdf.loc[vdf["year"] == 2023, "pct26"].iloc[0])

    # Place callout cleanly below the 2012-2014 trough so ZERO data points are covered
    ax1.annotate(
        f"2014 → 2023 Trend Swing:\n"
        f"WGI 2024: {y23_24 - y14_24:+.2f} pp (+0.49n)\n"
        f"WGI 2026: {y23_26 - y14_26:+.2f} pp (+0.08n)\n"
        f"(85% of decade gain erased)",
        xy=(2023, y23_26), xytext=(2009.0, 38.0),
        fontsize=7.7, fontweight="bold", color="#1E293B",
        arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.25),
        bbox=dict(boxstyle="round,pad=0.36", fc="white", ec=CRIMSON, alpha=0.96),
    )
    ax1.text(2019.25, 50.8, "2020\nSign Flip", ha="right", va="top", fontsize=7.6, color="#475569", fontweight="bold")

    ax1.set_xlim(1999.5, 2024.0)
    ax1.set_ylim(37.2, 51.8)
    ax1.set_xlabel("Governance Year (2000–2023 Overlap)")
    ax1.set_ylabel("India Composite WGI Percentile Rank (6-Dim Mean)")
    ax1.set_title("A. India 2000–2023: Retroactive Trend Reversal Across Vintages", loc="left", pad=10)
    ax1.legend(loc="upper left", fontsize=7.4, ncol=2)
    style_ax(ax1, "both")

    # --- Panel B: India 2025 Counterfactual Fitch SRM Notch Ladder ---
    scens = [
        "Official\nWGI 2026",
        "No V-Dem\n(No VDM)",
        "No Trio\n(VDM+FRH+RSF)",
        "No NGOs /\nAdvocacy",
    ]
    deltas = cf_n["delta_fitch_notches"].values
    pcts = cf_n["india_comp_pct"].values
    bar_cols = [LIGHT_SLATE, STEEL, NAVY, TEAL]

    x = np.arange(len(deltas))
    bars = ax2.bar(x, deltas, width=0.54, color=bar_cols, edgecolor="white", linewidth=0.9)
    ax2.axhline(0.50, color=CRIMSON, linestyle="--", linewidth=1.4)
    # Direct label right above the 0.50 dashed line (open whitespace; no colliding legend!)
    ax2.text(
        -0.38, 0.518, "Fitch 0.50-Notch Rounding Cliff (BBB− → BBB)",
        ha="left", va="bottom", fontsize=7.9, fontweight="bold", color=CRIMSON,
        bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.85),
    )

    for i, (b, d, p) in enumerate(zip(bars, deltas, pcts)):
        lbl = f"Baseline\n({p:.1f} pct)" if i == 0 else f"{d:+.3f}n\n({p:.1f} pct)"
        ax2.text(b.get_x() + b.get_width() / 2, d + 0.022, lbl, ha="center", va="bottom",
                 fontsize=8.1, fontweight="bold", color=TEAL if i == 3 else "#1E293B")

    if "pct_no_NGO" in cf_d.columns and "pct_off" in cf_d.columns:
        cf_d["d_ngo_pp"] = cf_d["pct_no_NGO"] - cf_d["pct_off"]
        lines = ["NGO Cluster Penalty by Dimension (2025):"]
        for _, r in cf_d.sort_values("d_ngo_pp", ascending=False).iterrows():
            dk = str(r["dim"]).lower()[:2]
            lines.append(f"  {DIM_LABELS.get(dk, dk.upper()):14s}: {r['d_ngo_pp']:+5.1f} pct pts")
        ax2.text(
            0.03, 0.96, "\n".join(lines), transform=ax2.transAxes,
            ha="left", va="top", fontsize=7.2, family="monospace", color="#1E293B",
            bbox=dict(boxstyle="round,pad=0.35", fc="#F8FAFC", ec="#CBD5E0"),
        )

    ax2.set_xticks(x)
    ax2.set_xticklabels(scens, fontsize=8.2)
    ax2.set_ylim(0, 0.86)
    ax2.set_ylabel("Fitch SRM Governance Shift vs. Official (Rating Notches)")
    ax2.set_title("B. India 2025: Exact Counterfactual Fitch SRM Notch Ladder", loc="left", pad=10)
    style_ax(ax2, "y")

    add_header_footer(
        fig,
        "Figure 6: India Case Study — Retroactive Vintage Reversal & The +0.61-Notch NGO Cluster Penalty",
        "WGI 2026 erases 85% of India's 2014–2023 gain via a 2020 sign flip; excluding correlated NGOs lifts India +7.76 pct pts (+0.61 Fitch notches)",
        "Source: Author UCM exact counterfactual reconstructions mapped to Fitch April 27, 2026 SRM (+0.079 notches/pct pt)."
    )
    save_fig(fig, "fig06_india_deep_dive_vintage_and_counterfactuals")


def main():
    print("=== PHASE 4 (v2): GENERATING PUBLICATION FIGURE SUITE (SVG + 300-DPI PNG) ===")
    builders = [
        ("Figure 1 (Equal-Weight & Pillars)", build_fig01),
        ("Figure 2 (Correlated Errors & SEs)", build_fig02),
        ("Figure 3 (MCC 16-Yr Grant Cliff)", build_fig03),
        ("Figure 4 (Fitch SRM Noise & Scale-Swap)", build_fig04),
        ("Figure 5 (Global Vintage Shock)", build_fig05),
        ("Figure 6 (India Deep Dive)", build_fig06),
    ]
    for name, fn in builders:
        print(f"\nBuilding {name}...")
        try:
            fn()
        except Exception as exc:
            print(f"  [ERROR] {name} failed: {exc}")
            traceback.print_exc()

    print("\nDone. Generated files in ./figures/:")
    for p in sorted(FIG_DIR.glob("*")):
        print(f"  {p} ({p.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
