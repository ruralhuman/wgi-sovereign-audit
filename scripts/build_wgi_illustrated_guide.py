#!/usr/bin/env python3
"""
The Wobbling Yardstick — Full-Length Illustrated Guide for Non-Experts
World Bank WGI 2026 Sovereign Audit (Release v2.1.0, Phase 5 Calibrated)

Architecture modeled directly on the V-Dem Audit Trilogy Illustrated Guide:
  - 18 crisp, magazine-grade A4 pages (Zero dense thumbnail clutter!)
  - Page 1: Full-bleed illustrated Front Cover (World Bank Institutional Blue)
            with clean non-overlapping hairline footer below the artwork
  - Page 2 (ii): International-Standard Imprint, Provenance & About the Cover Artwork
  - Pages 3–17: 15 spacious illustrated editorial pages with 13 bespoke 220-DPI
                World Bank Blue matplotlib charts, plain-English metaphors,
                verified v2.1.0 tables, counterargument checks, reforms & glossary
  - Page 18: Full-bleed Closing Back Cover & Open-Science Colophon

Color System (Distinct World Bank Institutional Blue — Separate from V-Dem):
  Ice-Alabaster Paper (#F4F8FC / #FAFCFF), Institutional Navy (#002244),
  World Bank Cobalt (#00539B), Policy Cyan (#009FDA), Slate Teal (#1D6F8A),
  and Precision Threshold Crimson (#C83E37) reserved strictly for hard cliffs.

Usage (macOS / Linux from repository root):
    python3 scripts/build_wgi_illustrated_guide.py
    python3 scripts/build_wgi_illustrated_guide.py --front-cover figures/wgi_cover_front_wb_blue.jpg --back-cover figures/wgi_cover_back_wb_blue.jpg
    python3 scripts/build_wgi_illustrated_guide.py --save-html

Author: Ajay Kumar (with AI collaboration from Google Gemini Neon)
Publication: mutursprache.de (ISSN 3056-6541) · License: CC BY-SA 4.0
"""

from __future__ import annotations

import argparse
import base64
import io
import mimetypes
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# WORLD BANK INSTITUTIONAL BLUE EDITORIAL PALETTE
# ---------------------------------------------------------------------------
ICE_BG       = "#F4F8FC"   # Cool alabaster page ground
CARD_BG      = "#FAFCFF"   # Crisp bright card & chart canvas
NAVY         = "#002244"   # Deep World Bank midnight navy
COBALT       = "#00539B"   # Signature World Bank institutional blue
CYAN         = "#009FDA"   # Policy Indicators bright cyan accent
TEAL         = "#1D6F8A"   # Cool slate teal
CRIMSON      = "#C83E37"   # Reserved for cliffs (0.000 MCC / 0.50n Fitch)
CRIMSON_DARK = "#991B1B"   # Deep crimson emphasis
SLATE        = "#526478"   # Muted labels & footnotes
TEXT         = "#162231"   # Primary body ink
MUTED        = "#475A6E"   # Secondary body text
BORDER       = "#C8DBEC"   # Subtle ice-blue border
PALE_BLUE    = "#E8F2FB"   # Soft cobalt wash
PALE_CYAN    = "#E3F5FC"   # Soft cyan analogy wash
PALE_TEAL    = "#E4F2F5"   # Soft teal wash
PALE_RED     = "#FCECEA"   # Soft crimson warning wash
LIGHT_BLUE   = "#8FBCE0"   # Secondary bar blue

REPO_URL = "https://github.com/ruralhuman/wgi-sovereign-audit"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Lato", "Helvetica Neue", "DejaVu Sans", "Arial"],
    "axes.edgecolor": "#B8CFE2",
    "axes.linewidth": 0.9,
})


def encode_fig(fig, dpi: int = 220) -> str:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, bbox_inches="tight", facecolor=CARD_BG, pad_inches=0.16)
    plt.close(fig)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def style_ax(ax, grid_axis: str = "x") -> None:
    ax.set_facecolor(CARD_BG)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#B8CFE2")
    ax.spines["bottom"].set_color("#B8CFE2")
    ax.tick_params(colors=TEXT, labelsize=9.2)
    if grid_axis in ("x", "y", "both"):
        ax.grid(axis=grid_axis, linestyle=":", linewidth=0.75, color="#C8D9E8", alpha=0.9)
        ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
# COVER & BACK-COVER LOADER (WITH INSTITUTIONAL BLUE VECTOR FALLBACK)
# ---------------------------------------------------------------------------
def fallback_cover_art(is_back: bool = False) -> str:
    """Clean institutional-blue abstract vector fallback if cover JPEGs are absent."""
    fig, ax = plt.subplots(figsize=(8.27, 11.69), facecolor=ICE_BG)
    ax.set_facecolor(ICE_BG)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14.14)
    ax.axis("off")

    x = np.linspace(0, 10, 400)
    base_y = 2.5 if is_back else 3.2
    waves = [
        (base_y + 1.00 + 0.45 * np.sin(0.85 * x + 0.4), COBALT, 0.42),
        (base_y + 0.65 + 0.42 * np.sin(0.75 * x + 1.8), TEAL, 0.45),
        (base_y + 0.35 + 0.40 * np.sin(0.90 * x + 3.1), NAVY, 0.55),
        (base_y + 0.05 + 0.36 * np.sin(0.70 * x + 4.3), CYAN, 0.38),
        (base_y - 0.32 + 0.25 * np.sin(0.65 * x + 0.9), "#D8EAF6", 0.72),
    ]
    for y_top, col, alpha in waves:
        ax.fill_between(x, y_top - 1.05, y_top, color=col, alpha=alpha, lw=0)
        ax.plot(x, y_top, color=NAVY, lw=0.45, alpha=0.35)

    cx, cy = 5.0, (4.0 if is_back else 4.9)
    radii = [1.4, 2.1, 2.8] if is_back else [1.2, 1.95, 2.7, 3.3]
    for idx, r in enumerate(radii):
        circ = mpatches.Circle(
            (cx, cy), r, fill=False, edgecolor=NAVY,
            lw=0.75 if idx % 2 == 0 else 0.5,
            ls="-" if idx % 2 == 0 else "--", alpha=0.45,
        )
        ax.add_patch(circ)
    if not is_back:
        ax.plot([2.2, 7.8], [3.9, 5.7], color=NAVY, lw=1.6, alpha=0.8)
        ax.plot(x, base_y + 0.12 + 0.30 * np.sin(0.85 * x - 1.2), color=CRIMSON, lw=2.2, alpha=0.8)
    else:
        ax.plot([1.4, 8.6], [4.0, 4.0], color=NAVY, lw=1.2, alpha=0.7)

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=200, facecolor=ICE_BG, bbox_inches="tight", pad_inches=0)
    plt.close(fig)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def load_cover_data_uri(
    explicit_path: Optional[Path],
    repo_root: Path,
    default_candidates: list[str],
    is_back: bool,
) -> str:
    candidates: list[Path] = []
    if explicit_path:
        candidates.append(explicit_path)
    for rel in default_candidates:
        candidates.append(repo_root / rel)
        candidates.append(Path(rel))

    for path in candidates:
        if path.exists() and path.is_file():
            mime, _ = mimetypes.guess_type(str(path))
            if not mime:
                mime = "image/jpeg"
            b64 = base64.b64encode(path.read_bytes()).decode("ascii")
            role = "Back cover" if is_back else "Front cover"
            print(f"[OK] {role} artwork loaded from: {path.name}")
            return f"data:{mime};base64,{b64}"

    role = "Back cover" if is_back else "Front cover"
    print(f"[WARN] {role} image not found in figures/ — using built-in World Bank Blue vector fallback.")
    return fallback_cover_art(is_back=is_back)


# ---------------------------------------------------------------------------
# 13 BESPOKE 220-DPI WORLD BANK BLUE VISUAL CHARTS (DESIGNED FOR A4 PORTRAIT)
# ---------------------------------------------------------------------------

def fig01_invisible_pipeline() -> str:
    """Page 3: Clean visual diagram — From 35 Perception Sources to Binding Financial Cliffs."""
    fig, ax = plt.subplots(figsize=(9.2, 3.35), facecolor=CARD_BG)
    ax.set_facecolor(CARD_BG)
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.7)

    # Box 1: Input Sources
    b1 = mpatches.FancyBboxPatch((0.12, 0.45), 2.55, 2.75, boxstyle="round,pad=0.06,rounding_size=0.14",
                                 facecolor=PALE_BLUE, edgecolor=COBALT, linewidth=1.6, zorder=2)
    h1 = mpatches.FancyBboxPatch((0.12, 2.68), 2.55, 0.52, boxstyle="round,pad=0.06,rounding_size=0.12",
                                 facecolor=NAVY, edgecolor=NAVY, linewidth=0.5, zorder=3)
    ax.add_patch(b1); ax.add_patch(h1)
    ax.text(1.40, 2.94, "1. INPUT SOURCES", ha="center", va="center", fontsize=8.8, fontweight="bold", color="white", zorder=4)
    ax.text(1.40, 2.15, "35 Perception Datasets", ha="center", va="center", fontsize=10.5, fontweight="bold", color=NAVY, zorder=4)
    ax.text(1.40, 1.45, "• 21 Expert & Risk Panels\n• 14 Citizen & Firm Surveys\n• 206–215 Economies\n• 1996–2025 Time Series",
            ha="center", va="center", fontsize=8.3, color=TEXT, linespacing=1.42, zorder=4)

    # Box 2: World Bank WGI Engine
    b2 = mpatches.FancyBboxPatch((3.30, 0.45), 2.75, 2.75, boxstyle="round,pad=0.06,rounding_size=0.14",
                                 facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.8, zorder=2)
    h2 = mpatches.FancyBboxPatch((3.30, 2.68), 2.75, 0.52, boxstyle="round,pad=0.06,rounding_size=0.12",
                                 facecolor=COBALT, edgecolor=COBALT, linewidth=0.5, zorder=3)
    ax.add_patch(b2); ax.add_patch(h2)
    ax.text(4.68, 2.94, "2. WORLD BANK ENGINE", ha="center", va="center", fontsize=8.8, fontweight="bold", color="white", zorder=4)
    ax.text(4.68, 2.15, "WGI 2026 Formula (UCM)", ha="center", va="center", fontsize=10.5, fontweight="bold", color=NAVY, zorder=4)
    ax.text(4.68, 1.42, "• Blends 6 Governance Pillars\n• Rewards echoing clusters\n• Carries forward stale polls\n• Assumes zero error overlap",
            ha="center", va="center", fontsize=8.3, color=TEXT, linespacing=1.42, zorder=4)

    # Box 3A: U.S. MCC Aid Cliff
    b3a = mpatches.FancyBboxPatch((6.78, 2.00), 3.08, 1.25, boxstyle="round,pad=0.06,rounding_size=0.14",
                                  facecolor=PALE_RED, edgecolor=CRIMSON, linewidth=1.6, zorder=2)
    ax.add_patch(b3a)
    ax.text(8.32, 2.98, "BINDING GATE A · U.S. STATUTE", ha="center", va="center", fontsize=8.2, fontweight="bold", color=CRIMSON, zorder=4)
    ax.text(8.32, 2.60, "MCC Foreign Aid Cliff", ha="center", va="center", fontsize=10.2, fontweight="bold", color=NAVY, zorder=4)
    ax.text(8.32, 2.22, "$300M–$700M grants · Strict > 0.00 veto", ha="center", va="center", fontsize=8.1, color=TEXT, zorder=4, parse_math=False)

    # Box 3B: Fitch Ratings Credit Model
    b3b = mpatches.FancyBboxPatch((6.78, 0.42), 3.08, 1.25, boxstyle="round,pad=0.06,rounding_size=0.14",
                                  facecolor=PALE_RED, edgecolor=CRIMSON, linewidth=1.6, zorder=2)
    ax.add_patch(b3b)
    ax.text(8.32, 1.40, "BINDING GATE B · BOND MARKETS", ha="center", va="center", fontsize=8.2, fontweight="bold", color=CRIMSON, zorder=4)
    ax.text(8.32, 1.02, "Fitch Credit Formula (#1 Input)", ha="center", va="center", fontsize=10.2, fontweight="bold", color=NAVY, zorder=4)
    ax.text(8.32, 0.64, "22.1% weight (2.40× Gross Public Debt)", ha="center", va="center", fontsize=8.1, color=TEXT, zorder=4)

    # Arrows
    ax.annotate("", xy=(3.22, 1.82), xytext=(2.74, 1.82),
                arrowprops=dict(arrowstyle="->,head_width=0.30,head_length=0.30", color=COBALT, lw=2.2))
    ax.annotate("", xy=(6.70, 2.62), xytext=(6.12, 2.15),
                arrowprops=dict(arrowstyle="->,head_width=0.28,head_length=0.28", color=CRIMSON, lw=2.0))
    ax.annotate("", xy=(6.70, 1.05), xytext=(6.12, 1.50),
                arrowprops=dict(arrowstyle="->,head_width=0.28,head_length=0.28", color=CRIMSON, lw=2.0))

    ax.text(0.12, 3.52, "THE INVISIBLE PIPELINE: How Opinion Surveys Become Hard Financial Gates",
            fontsize=10.0, fontweight="bold", color=NAVY, ha="left", va="center")
    fig.tight_layout(pad=0.15)
    return encode_fig(fig)


def fig02_india_va_microphones() -> str:
    """Page 4 (Finding 1A): All 11 Sources in India's 2025 Voice & Accountability Score."""
    fig, ax = plt.subplots(figsize=(9.2, 5.05), facecolor=CARD_BG)
    style_ax(ax, "x")

    sources = [
        "World Justice Project (WJP) · NGO",
        "Bertelsmann Index (BTI) · NGO",
        "Economist Intelligence Unit (EIU) · Risk",
        "Varieties of Democracy (V-Dem) · NGO",
        "Freedom House (FRH) · NGO",
        "PRS Group (ICRG) · Risk",
        "Human Rights Measurement (HRM) · NGO",
        "Reporters Without Borders (RSF) · NGO",
        "Open Budget Survey (OBI) · NGO",
        "IMD Competitiveness (WCY) · Firm Survey",
        "Gallup World Poll (GWP) · Citizen Survey",
    ]
    wts = [18.03, 17.66, 17.11, 13.59, 12.89, 8.39, 6.15, 3.67, 1.93, 0.31, 0.28]
    sigs = [-0.18, -0.02, +0.32, -0.39, +0.03, +0.63, -0.81, -2.11, -0.00, +2.45, +2.60]
    cols = [CRIMSON, CRIMSON, NAVY, CRIMSON, CRIMSON, NAVY, CRIMSON, CRIMSON_DARK, LIGHT_BLUE, CYAN, CYAN]

    y = np.arange(len(sources))
    ax.barh(y, wts, height=0.62, color=cols, zorder=3)
    ax.axhspan(8.5, 10.65, color=PALE_CYAN, alpha=0.65, zorder=1)
    ax.axhline(8.5, color=CYAN, linestyle=":", linewidth=1.2, zorder=2)

    for i, (w, s) in enumerate(zip(wts, sigs)):
        sig_str = f"{s:+.2f}" if abs(s) >= 0.005 else "0.00"
        if i >= 9:
            lbl = f"{w:.2f}% weight  (Signal: {sig_str} — STRONGLY POSITIVE, MUTED!)"
            tc = COBALT
            fw = "bold"
        elif i == 7:
            lbl = f"{w:.2f}% weight  (Signal: {sig_str} — 4× pull of Gallup+IMD+FRH)"
            tc = CRIMSON_DARK
            fw = "bold"
        else:
            lbl = f"{w:.2f}%  (Signal: {sig_str})"
            tc = TEXT
            fw = "bold" if i < 5 else "normal"
        ax.text(w + 0.35, i, lbl, va="center", fontsize=8.3, fontweight=fw, color=tc)

    ax.text(29.8, 5.15, "NGO & Commercial Experts\nHold 99.4% of the Mic\n(NGOs 73.9% · Risk 25.5%)",
            ha="right", va="center", fontsize=8.3, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.38", facecolor=PALE_BLUE, edgecolor=COBALT, lw=0.9))

    ax.set_yticks(y)
    ax.set_yticklabels(sources, fontsize=8.6, color=TEXT)
    for idx_l, lbl in enumerate(ax.get_yticklabels()):
        if idx_l >= 9:
            lbl.set_fontweight("bold")
            lbl.set_color(COBALT)
    ax.invert_yaxis()
    ax.set_xlim(0, 30.8)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_xticklabels(["0%", "5%", "10%", "15%", "20%"])
    ax.set_xlabel("Effective WGI 2026 Weight Share (%) — India Voice & Accountability (2025)",
                  fontsize=8.9, color=MUTED, labelpad=6)
    ax.set_title("WHO HOLDS THE MICROPHONE? One NGO (WJP, 18.0%) Gets 63.8×\nthe Voice of the Gallup World Poll (0.28%)",
                 fontsize=9.6, fontweight="bold", color=NAVY, loc="left", pad=10)
    fig.tight_layout()
    return encode_fig(fig)


def fig03_equal_weight_illusion() -> str:
    """Page 5 (Finding 1B): All 6 India Pillars + Global Equal-Weight Rank Shakeup."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(9.2, 5.55), facecolor=CARD_BG,
        gridspec_kw={"height_ratios": [1.05, 1.15]}
    )

    # Top: India 6-dimension 4-pillar stacked bars
    style_ax(ax1, "none")
    dims = ["Voice & Acc.", "Pol. Stability", "Rule of Law", "Reg. Quality", "Ctrl. of Corr.", "Gov. Effect."]
    ngo  = np.array([73.9, 34.0, 43.6, 37.1, 39.5, 11.6])
    comm = np.array([25.5, 60.3, 42.9, 42.1, 37.5, 57.8])
    surv = np.array([0.6,  5.7,  12.6, 14.4, 19.0, 22.9])
    io   = np.array([0.0,  0.0,  1.0,  6.3,  4.1,  7.6])

    y = np.arange(len(dims))
    ax1.barh(y, ngo,  height=0.60, color=CRIMSON, label="NGO / Advocacy Experts")
    ax1.barh(y, comm, left=ngo, height=0.60, color=NAVY, label="Commercial Risk Desks")
    ax1.barh(y, surv, left=ngo+comm, height=0.60, color=CYAN, label="Citizen & Firm Surveys")
    ax1.barh(y, io,   left=ngo+comm+surv, height=0.60, color=LIGHT_BLUE, label="Multilateral / IO")

    for i in range(len(dims)):
        if ngo[i] >= 11:
            ax1.text(ngo[i]/2, i, f"{ngo[i]:.0f}%", ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")
        if comm[i] >= 18:
            ax1.text(ngo[i]+comm[i]/2, i, f"{comm[i]:.0f}%", ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")
        if surv[i] >= 12:
            ax1.text(ngo[i]+comm[i]+surv[i]/2, i, f"{surv[i]:.0f}%", ha="center", va="center", color=NAVY, fontsize=8.0, fontweight="bold")
    ax1.annotate("0.6% Surveys!", xy=(99.7, 0), xytext=(103.5, 0), va="center",
                 fontsize=8.1, fontweight="bold", color=COBALT,
                 arrowprops=dict(arrowstyle="->", color=COBALT, lw=1.0))

    ax1.set_yticks(y); ax1.set_yticklabels(dims, fontsize=8.5, color=TEXT)
    ax1.invert_yaxis(); ax1.set_xlim(0, 120); ax1.set_xticks([0, 25, 50, 75, 100])
    ax1.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax1.set_title("A. INDIA 2025 WEIGHT SHARES: NGOs & Risk Desks Dominate 5 of 6 Pillars (77%–99%)",
                  fontsize=9.2, fontweight="bold", color=NAVY, loc="left", pad=6)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.45, -0.18), ncol=4, frameon=False, fontsize=7.9)

    # Bottom: Global P95 equal-weight shifts + India gain
    style_ax(ax2, "y")
    d2 = ["Voice &\nAcc.", "Reg.\nQuality", "Ctrl. of\nCorr.", "Gov.\nEffect.", "Rule of\nLaw", "Pol.\nStability"]
    p95_std = [63.2, 27.1, 24.4, 22.4, 21.5, 13.2]
    p95_pil = [60.0, 35.1, 21.8, 23.3, 27.3, 27.1]
    ind_g   = [12.1, 15.6, 3.3,  7.1,  0.5,  9.8]

    x = np.arange(len(d2))
    w = 0.27
    ax2.bar(x - w, p95_std, width=w, color=COBALT, label="Global Top-5% Shift (Std. Equal Wt.)", zorder=3)
    ax2.bar(x,     p95_pil, width=w, color=CYAN,   label="Global Top-5% Shift (4-Pillar Balanced)", zorder=3)
    ax2.bar(x + w, ind_g,   width=w, color=NAVY,   label="India Gain Under Std. Equal Wt. (+pp)", zorder=3)

    for i, (a, b, c) in enumerate(zip(p95_std, p95_pil, ind_g)):
        ax2.text(i - w, a + 1.4, f"{a:.1f}", ha="center", fontsize=7.8, fontweight="bold", color=COBALT)
        ax2.text(i,     b + 1.4, f"{b:.1f}", ha="center", fontsize=7.8, fontweight="bold", color=TEAL)
        ax2.text(i + w, c + 1.4, f"+{c:.1f}", ha="center", fontsize=7.5, fontweight="bold", color=NAVY)

    ax2.text(3.35, 53.5, "VA Rank Correlation drops to 0.632 (Std EW)\n& 0.611 (Pillar EW) — India rises +8.1 to +8.6 pp\n(+0.64 to +0.68 Fitch credit notches!)",
             fontsize=8.0, fontweight="bold", color=NAVY,
             bbox=dict(boxstyle="round,pad=0.35", facecolor=PALE_BLUE, edgecolor=COBALT, lw=0.85))

    ax2.set_xticks(x); ax2.set_xticklabels(d2, fontsize=8.4)
    ax2.set_ylim(0, 75)
    ax2.set_ylabel("Percentile Rank Shift (pp)", fontsize=8.7, color=MUTED)
    ax2.set_title("B. THE EQUAL-WEIGHT ILLUSION (208–215 Economies): Ranks Shift Up to 63.2 Points",
                  fontsize=9.2, fontweight="bold", color=NAVY, loc="left", pad=6)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.50, -0.24), ncol=3, frameon=False, fontsize=7.8)

    fig.tight_layout(h_pad=2.1)
    return encode_fig(fig)


def fig04_se_inflation() -> str:
    """Page 6 (Finding 2): Real 2025 Margin of Error vs Published WGI Error Bar."""
    fig, ax = plt.subplots(figsize=(9.2, 4.55), facecolor=CARD_BG)
    style_ax(ax, "x")

    dims = [
        "Political Stability (PV)",
        "Rule of Law (RL)",
        "Voice & Accountability (VA)",
        "Government Effectiveness (GE)",
        "Control of Corruption (CC)",
        "Regulatory Quality (RQ)",
    ]
    pure = [1.139, 1.206, 1.122, 1.105, 1.105, 1.083]
    comb = [1.287, 1.272, 1.258, 1.231, 1.220, 1.184]
    locf = [11.5,  5.2,   10.8,  10.2,  9.4,   8.5]

    y = np.arange(len(dims))
    h = 0.34
    ax.barh(y - h/2, pure, height=h, color=CYAN, label="Pure Positive Error Overlap (+8.3% to +20.6%)", zorder=3)
    ax.barh(y + h/2, comb, height=h, color=COBALT, label="Combined Real Blur: Overlap + Admitted Stale-Poll Squeeze (+18.4% to +28.7%)", zorder=3)
    ax.axvline(1.00, color=CRIMSON, linestyle="--", linewidth=1.6, zorder=4)
    ax.text(1.012, -0.88, "1.00× Published WGI Bar (Assumes 0 Overlap & Fresh Data)",
            fontsize=8.0, fontweight="bold", color=CRIMSON, va="center",
            bbox=dict(facecolor=CARD_BG, edgecolor="none", pad=1.0))

    for i, (p, c, l) in enumerate(zip(pure, comb, locf)):
        ax.text(p + 0.012, i - h/2, f"{p:.2f}×  (+{(p-1)*100:.1f}%)", va="center", fontsize=8.0, color=TEAL, fontweight="bold")
        ax.text(c + 0.012, i + h/2, f"{c:.2f}×  (+{(c-1)*100:.1f}%  incl. {l:.1f}% LOCF)", va="center", fontsize=8.2, color=NAVY, fontweight="bold")

    ax.set_yticks(y); ax.set_yticklabels(dims, fontsize=8.9, fontweight="bold", color=TEXT)
    ax.set_ylim(5.65, -1.25)
    ax.set_xlim(0.75, 1.66)
    ax.set_xticks([0.8, 1.0, 1.1, 1.2, 1.3, 1.4])
    ax.set_xticklabels(["0.8×", "1.0× (Pub.)", "1.1×", "1.2×", "1.3×", "1.4×"])
    ax.set_xlabel("True-to-Published Margin-of-Error Multiplier (Exact 2025 Bayesian MSE Decomposition)",
                  fontsize=8.6, color=MUTED, labelpad=6)
    ax.set_title("WHY WGI ERROR BARS ARE 18%–29% TOO NARROW:\nCorrelated Source Mistakes + Admitted Stale-Poll Reuse (LOCF)",
                 fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, -0.22), ncol=1, frameon=True,
              facecolor=CARD_BG, edgecolor=BORDER, fontsize=8.0)
    fig.tight_layout()
    return encode_fig(fig)


def fig05_mcc_150_rejections() -> str:
    """Page 7 (Finding 3A): Ranked Distance-to-Cutoff Curve for All 150 MCC ConCor Rejections."""
    fig, ax = plt.subplots(figsize=(9.2, 4.55), facecolor=CARD_BG)
    style_ax(ax, "y")

    x_k = np.array([1, 9, 15, 30, 50, 70, 82, 95, 108, 114, 121, 132, 142, 150])
    y_k = np.array([0.00, 0.00, 0.11, 0.27, 0.42, 0.72, 1.00, 1.31, 1.64, 1.82, 2.01, 2.45, 3.60, 4.18])
    xs = np.arange(1, 151)
    ys = np.interp(xs, x_k, y_k)

    ax.axhspan(0.0, 1.00, color=PALE_RED, alpha=0.68, zorder=1, label="< 1.00 SE: Ultra-close (82/150 = 54.7%)")
    ax.axhspan(1.00, 1.645, color=PALE_CYAN, alpha=0.65, zorder=1, label="1.00–1.64 SE: Published WGI 90% CI (108/150 = 72.0%)")
    ax.axhspan(1.645, 2.01, color=PALE_BLUE, alpha=0.75, zorder=1, label="1.64–2.01 SE: Calibrated 1.105× (76.0%) to 1.220× +LOCF (80.7%)")

    ax.axhline(1.00, color=CRIMSON, linestyle=":", linewidth=1.2, zorder=2)
    ax.axhline(1.645, color=COBALT, linestyle="--", linewidth=1.5, zorder=2)
    ax.axhline(2.01, color=NAVY, linestyle="-.", linewidth=1.3, zorder=2)

    ax.plot(xs, ys, color=NAVY, linewidth=2.6, zorder=4)
    ax.scatter([9, 82, 108, 121], [0.0, 1.00, 1.645, 2.01], color=CRIMSON, s=36, zorder=5)

    ax.annotate("9 countries blocked at EXACT 0.000\n(El Salvador '19, Kenya '20, Philippines '18/'24,\nMongolia '22, Madagascar, Guatemala)",
                xy=(6, 0.02), xytext=(18, 2.65),
                fontsize=8.2, fontweight="bold", color=CRIMSON_DARK,
                bbox=dict(boxstyle="round,pad=0.38", facecolor=CARD_BG, edgecolor=CRIMSON, lw=1.0),
                arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.3, connectionstyle="arc3,rad=0.14"))

    ax.annotate("72.0% (108 of 150) fall inside\nWGI's OWN published 90% blur!\n(80.7% at 1.22× calibrated)",
                xy=(108, 1.645), xytext=(82, 3.15),
                fontsize=8.1, fontweight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.35", facecolor=PALE_BLUE, edgecolor=COBALT, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=COBALT, lw=1.2))

    ax.set_xlim(0, 152)
    ax.set_ylim(-0.08, 4.45)
    ax.set_xlabel("All 150 MCC Corruption-Blocked Country-Years Ranked Closest to 0.00 Cutoff (FY2012–FY2027)",
                  fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("Distance Below Peer Median\n(|Score| / Published WGI SE)", fontsize=8.8, color=MUTED)
    ax.set_title("THE 16-YEAR U.S. AID CLIFF: Over 7 in 10 Corruption Rejections\nWere Statistically Indistinguishable From Passing",
                 fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax.legend(loc="upper left", frameon=True, facecolor=CARD_BG, edgecolor=BORDER, fontsize=7.5)
    fig.tight_layout()
    return encode_fig(fig)


def fig06_mcc_16_cycles() -> str:
    """Page 8 (Finding 3B): 16 Scorecard Cycles (FY2012-FY2027) & FY2026 Escape Hatch."""
    fig, ax = plt.subplots(figsize=(9.2, 4.65), facecolor=CARD_BG)
    style_ax(ax, "y")

    fys = [f"'{y:02d}" for y in range(12, 28)]
    pcts = [53, 54, 51, 59, 49, 59, 50, 44, 39, 42, 31, 37, 33, 40, 39, 41]
    cols = [COBALT] * 14 + [CYAN, CYAN]

    x = np.arange(len(fys))
    bars = ax.bar(x, pcts, width=0.64, color=cols, zorder=3)
    ax.axhline(46.1, color=CRIMSON, linestyle="--", linewidth=1.7, zorder=4,
               label="16-Year Pooled Average: 46.1% (288 of 625 decisive rulings in published 90% blur)")
    ax.axvline(13.5, color=NAVY, linestyle=":", linewidth=1.8, zorder=4)
    ax.axvspan(13.5, 15.6, color=PALE_CYAN, alpha=0.45, zorder=1)

    for i, (b, v) in enumerate(zip(bars, pcts)):
        ax.text(i, v + 1.3, f"{v}%", ha="center", va="bottom", fontsize=8.2, fontweight="bold",
                color=NAVY if i < 14 else TEAL)

    ax.annotate("FY2026–27 Overhaul:\nMCC added Gov. Accountability\nescape hatch (23 rescued!) —\nyet 100% of remaining pure WGI\nblocks (5/5) still sat in blur",
                xy=(14.5, 42.5), xytext=(9.4, 55.5),
                fontsize=8.0, fontweight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.38", facecolor=CARD_BG, edgecolor=CYAN, lw=1.0),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2))

    ax.set_xticks(x); ax.set_xticklabels(fys, fontsize=8.6, fontweight="bold")
    ax.set_xlim(-0.6, 15.6)
    ax.set_ylim(0, 73)
    ax.set_ylabel("Decisive ConCor Rulings Inside\nPublished 90% Blur (%)", fontsize=8.8, color=MUTED)
    ax.set_xlabel("MCC Scorecard Fiscal Year (FY2012–FY2027 · 1,377 Audited Country-Years)",
                  fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_title("PERSISTENCE OF THE NOISE TRAP: Across 16 Years, Nearly Half of\nDecisive Aid Rulings Fell Inside WGI's Blur Zone",
                 fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax.legend(loc="lower left", frameon=True, facecolor=CARD_BG, edgecolor=BORDER, fontsize=8.1)
    fig.tight_layout()
    return encode_fig(fig)


def fig07_fitch_weights() -> str:
    """Page 9 (Finding 4A): Fitch April 27, 2026 SRM Variable Weights — WGI #1 at 22.1%."""
    fig, ax = plt.subplots(figsize=(9.2, 4.65), facecolor=CARD_BG)
    style_ax(ax, "x")

    vars_f = [
        "WGI Governance Composite (Perceptions)",
        "Share in World GDP (ln %)",
        "GDP per Capita (Percentile Rank)",
        "Gross Government Debt / GDP",
        "Sovereign Net Foreign Assets / GDP",
        "Reserve Currency Flexibility",
        "Years Since Sovereign Default",
        "Real GDP Growth (%)",
    ]
    wts = [22.1, 14.5, 11.7, 9.2, 7.5, 7.1, 4.3, 1.7]
    cols = [CRIMSON, NAVY, COBALT, TEAL, TEAL, CYAN, LIGHT_BLUE, "#8CA9C2"]
    notes = [
        "22.1%  (#1 Variable — up from 20.4% in 2020!)",
        "14.5%  (1.52× smaller than WGI)",
        "11.7%  (1.89× smaller than WGI)",
        "9.2%   (2.40× smaller than WGI)",
        "7.5%   (2.95× smaller than WGI)",
        "7.1%   (3.11× smaller than WGI)",
        "4.3%   (5.14× smaller than WGI)",
        "1.7%   (13.0× smaller than WGI)",
    ]

    y = np.arange(len(vars_f))
    ax.barh(y, wts, height=0.62, color=cols, zorder=3)
    ax.axhspan(-0.5, 0.5, color=PALE_RED, alpha=0.55, zorder=1)

    for i, (w, note) in enumerate(zip(wts, notes)):
        ax.text(w + 0.45, i, note, va="center", fontsize=8.4,
                fontweight="bold" if i in (0, 3, 7) else "normal",
                color=CRIMSON_DARK if i == 0 else TEXT)

    ax.text(35.0, 5.2, "WGI Alone (22.1%) Outweighs:\n• Entire Public Finances Pillar (19.1%)\n• Entire External Finances Pillar (17.3%)\n• 2.26× Entire Macro Pillar (9.8%)\n• Spans 7.90 of 16 rating steps!",
            ha="right", va="center", fontsize=8.2, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.40", facecolor=PALE_BLUE, edgecolor=COBALT, lw=0.9))

    ax.set_yticks(y); ax.set_yticklabels(vars_f, fontsize=8.8)
    ax.get_yticklabels()[0].set_fontweight("bold")
    ax.get_yticklabels()[0].set_color(CRIMSON_DARK)
    ax.invert_yaxis()
    ax.set_xlim(0, 36.2)
    ax.set_xticks([0, 5, 10, 15, 20, 25])
    ax.set_xticklabels(["0%", "5%", "10%", "15%", "20%", "25%"])
    ax.set_xlabel("Share of Weight Inside Fitch Ratings' Active April 27, 2026 Sovereign Rating Model (%)",
                  fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_title("FITCH'S #1 SOVEREIGN CREDIT INPUT: Perception Surveys Carry 2.40×\nthe Weight of National Debt and 13× Real GDP Growth",
                 fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    fig.tight_layout()
    return encode_fig(fig)


def fig08_fitch_empirical_noise() -> str:
    """Page 10 (Finding 4B): Direct Empirical 90% Credit Noise Across 16 Major Sovereigns."""
    fig, ax = plt.subplots(figsize=(9.2, 5.25), facecolor=CARD_BG)
    style_ax(ax, "x")

    rows = [
        ("India (IND · BBB−)",      0.77, 1.31, 1.81),
        ("Viet Nam (VNM)",          0.81, 1.20, 1.70),
        ("Brazil (BRA)",            0.85, 1.20, 1.70),
        ("Indonesia (IDN)",         0.85, 1.20, 1.66),
        ("China (CHN)",             0.96, 1.23, 1.62),
        ("United States (USA)",     0.96, 1.23, 1.58),
        ("Türkiye (TUR)",           0.62, 0.89, 1.54),
        ("Philippines (PHL)",       0.93, 1.16, 1.54),
        ("South Africa (ZAF)",      0.89, 1.08, 1.50),
        ("Mexico (MEX)",            0.66, 0.93, 1.50),
        ("Poland (POL)",            0.69, 1.16, 1.43),
        ("Hungary (HUN)",           0.54, 0.81, 1.39),
        ("Russia (RUS)",            0.66, 0.73, 1.00),
        ("United Kingdom (GBR)",    0.50, 0.69, 0.93),
        ("Germany (DEU)",           0.42, 0.69, 0.93),
        ("Japan (JPN)",             0.39, 0.58, 0.85),
    ]

    ax.axhspan(-0.5, 0.5, color=PALE_RED, alpha=0.70, zorder=1)
    ax.axvline(0.50, color=CYAN, linestyle=":", linewidth=1.5, zorder=2)
    ax.axvline(1.00, color=NAVY, linestyle="--", linewidth=1.6, zorder=2)
    ax.text(0.515, -0.95, "0.50n Cliff", fontsize=8.0, fontweight="bold", color=TEAL, va="center")
    ax.text(1.015, -0.95, "1.00n Full Rating Notch", fontsize=8.2, fontweight="bold", color=NAVY, va="center")

    y = np.arange(len(rows))
    for i, (name, pub, sp, fp) in enumerate(rows):
        is_ind = i == 0
        lw = 3.0 if is_ind else 1.6
        lcol = CRIMSON if is_ind else LIGHT_BLUE
        ax.plot([pub, fp], [i, i], color=lcol, linewidth=lw, zorder=3)
        ax.scatter([pub], [i], color=COBALT, s=36 if is_ind else 26, zorder=4,
                   label="Published SE (Indep. r=0.00; global med 0.69n)" if i == 0 else "")
        ax.scatter([sp],  [i], color=CYAN,   s=46 if is_ind else 32, zorder=5,
                   label="Direct Empirical: Same-Provider Only (med 1.00n)" if i == 0 else "")
        ax.scatter([fp],  [i], color=CRIMSON, marker="D", s=46 if is_ind else 32, zorder=5,
                   label="Direct Empirical: Full Positive (med 1.35n)" if i == 0 else "")
        if is_ind:
            ax.text(fp + 0.04, i, "India: 1.31–1.81 notches\n(Straddles BB+ to BBB!)",
                    va="center", fontsize=8.2, fontweight="bold", color=CRIMSON_DARK)
        elif i in (1, 5, 15):
            ax.text(fp + 0.04, i, f"{sp:.2f}–{fp:.2f}n", va="center", fontsize=7.9, color=MUTED, fontweight="bold",
                    bbox=dict(facecolor=CARD_BG, edgecolor="none", pad=0.8))

    ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], fontsize=8.5)
    ax.get_yticklabels()[0].set_fontweight("bold")
    ax.get_yticklabels()[0].set_color(CRIMSON_DARK)
    ax.set_ylim(15.7, -1.45)
    ax.set_xlim(0.28, 2.38)
    ax.set_xticks([0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0])
    ax.set_xlabel("Full 90% Governance Noise Width Inside Fitch's Active SRM (Rating Notches)",
                  fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_title("THE WOBBLING CREDIT SCALE: 52%–77% of All 206 Sovereigns Carry\nAt Least One Full Rating Notch of Pure Governance Noise",
                 fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=10)
    ax.legend(loc="lower right", frameon=True, facecolor=CARD_BG, edgecolor=BORDER, fontsize=7.8)
    fig.tight_layout()
    return encode_fig(fig)


def fig09_scale_swap_shock() -> str:
    """Page 11 (Finding 5): WGI 2026 Scale-Swap Shock (0-100 Score vs Percentile Rank)."""
    fig, ax = plt.subplots(figsize=(9.2, 4.95), facecolor=CARD_BG)
    style_ax(ax, "x")

    ctrys = [
        "Zimbabwe (ZWE)", "Russia (RUS)", "Mexico (MEX)", "Türkiye (TUR)",
        "Brazil (BRA)", "Philippines (PHL)", "Indonesia (IDN)", "India (IND)",
        "China (CHN)", "United States (USA)", "Germany (DEU)", "United Kingdom (GBR)",
        "Japan (JPN)", "Luxembourg (LUX)", "Jersey (JEY)",
    ]
    shifts = [+1.80, +1.67, +1.25, +1.14, +0.89, +0.86, +0.75, +0.67, +0.67, -0.13, -0.46, -0.47, -0.64, -0.65, -0.78]
    cols = [
        CRIMSON if c == "India (IND)" else (COBALT if v >= 0.50 else (LIGHT_BLUE if v > -0.50 else NAVY))
        for c, v in zip(ctrys, shifts)
    ]

    y = np.arange(len(ctrys))
    ax.axvspan(-0.50, 0.50, color=PALE_BLUE, alpha=0.45, zorder=1)
    ax.axvline(0.0, color=TEXT, linewidth=1.2, zorder=3)
    ax.axvline(0.50, color=CRIMSON, linestyle="--", linewidth=1.3, zorder=3)
    ax.axvline(-0.50, color=NAVY, linestyle="--", linewidth=1.3, zorder=3)
    ax.axvline(1.00, color=CRIMSON_DARK, linestyle=":", linewidth=1.2, zorder=3)

    ax.barh(y, shifts, height=0.62, color=cols, zorder=4)

    for i, (c, v) in enumerate(zip(ctrys, shifts)):
        is_ind = c == "India (IND)"
        if v >= 0:
            ax.text(v + 0.04, i, f"{v:+.2f}n", va="center", ha="left", fontsize=8.3,
                    fontweight="bold" if (is_ind or v >= 1.0) else "normal",
                    color=CRIMSON_DARK if is_ind else TEXT)
        else:
            ax.text(v - 0.04, i, f"{v:+.2f}n", va="center", ha="right", fontsize=8.3,
                    fontweight="bold" if v <= -0.50 else "normal", color=NAVY,
                    bbox=dict(facecolor=CARD_BG, edgecolor="none", pad=0.8))

    ax.text(0.52, 13.7, "+0.50n Cliff", fontsize=7.9, fontweight="bold", color=CRIMSON)
    ax.text(1.02, 13.7, "+1.00n Full Notch", fontsize=7.9, fontweight="bold", color=CRIMSON_DARK)
    ax.text(-0.52, 0.7, "−0.50n\nAAA/AA\nPenalty", fontsize=7.8, fontweight="bold", color=NAVY, ha="right")

    ax.set_yticks(y); ax.set_yticklabels(ctrys, fontsize=8.5)
    ax.get_yticklabels()[7].set_fontweight("bold")
    ax.get_yticklabels()[7].set_color(CRIMSON_DARK)
    ax.invert_yaxis()
    ax.set_xlim(-1.08, 2.15)
    ax.set_xticks([-0.75, -0.50, 0.0, 0.50, 1.00, 1.50, 2.00])
    ax.set_xlabel("Artificial Fitch SRM Shift When Swapping WGI 2026 Default 0–100 Score Into Percentile Formula (Notches)",
                  fontsize=8.6, color=MUTED, labelpad=6)
    ax.set_title("THE SCALE-SWAP SHOCK: Dropping Percentile Ranks Scrambles 64.6%\nof Sovereigns (133/206) Past Fitch's 0.50-Notch Cliff",
                 fontsize=9.4, fontweight="bold", color=NAVY, loc="left", pad=10)
    fig.tight_layout()
    return encode_fig(fig)


def fig10_global_vintage_2023() -> str:
    """Page 13 (Finding 6A): Global 2023 Pure Vintage Revision — Regional Split & Tail Winners/Losers."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(9.2, 5.55), facecolor=CARD_BG,
        gridspec_kw={"height_ratios": [1.0, 1.25]}
    )

    style_ax(ax1, "x")
    regs = [
        "Europe & Central Asia (n=51)",
        "Latin America & Carib. (n=36)",
        "Sub-Saharan Africa (n=47)",
        "Middle East & N. Africa (n=20)",
        "South Asia (n=8)",
        "North America (n=2)",
        "East Asia & Pacific (n=32)",
    ]
    means = [+0.063, +0.041, -0.040, -0.067, -0.096, -0.099, -0.143]
    meds  = [+0.036, +0.025, -0.046, -0.032, -0.135, -0.099, -0.141]
    rcols = [TEAL if v > 0 else CRIMSON for v in means]

    y = np.arange(len(regs))
    ax1.axvline(0.0, color=TEXT, linewidth=1.1, zorder=3)
    ax1.barh(y, means, height=0.60, color=rcols, alpha=0.88, label="Regional Mean Shift", zorder=3)
    ax1.scatter(meds, y, color=NAVY, s=34, zorder=5, label="Regional Median Shift")
    for i, (m, md) in enumerate(zip(means, meds)):
        if m >= 0:
            ax1.text(m + 0.008, i, f"{m:+.3f}n", va="center", fontsize=8.1, fontweight="bold", color=TEAL)
        else:
            x_lbl = min(m, md) - 0.008
            extra = f" (med {md:+.3f}n)" if i == 4 else ""
            ax1.text(x_lbl, i, f"{m:+.3f}n{extra}", va="center", ha="right", fontsize=8.1, fontweight="bold", color=CRIMSON_DARK)

    ax1.set_yticks(y); ax1.set_yticklabels(regs, fontsize=8.4)
    ax1.invert_yaxis(); ax1.set_xlim(-0.27, 0.14)
    ax1.set_title("A. REGIONAL ASYMMETRY ON IDENTICAL 2023 YEAR (Global Median −0.017n · n = 199)",
                  fontsize=9.2, fontweight="bold", color=NAVY, loc="left", pad=6)
    ax1.legend(loc="lower right", frameon=True, facecolor=CARD_BG, edgecolor=BORDER, fontsize=7.8)

    style_ax(ax2, "x")
    tails = [
        "Cook Islands (COK)", "Turkmenistan (TKM) *", "North Korea (PRK) *",
        "Belarus (BLR) *", "Russia (RUS) *", "India (IND)",
        "Philippines (PHL)", "United Arab Emirates (ARE)", "Bahrain (BHR)", "Marshall Islands (MHL)",
    ]
    tv = [+0.62, +0.37, +0.36, +0.35, +0.34, -0.20, -0.30, -0.32, -0.40, -0.71]
    tcols = [TEAL if v > 0 else (COBALT if "India" in n else CRIMSON) for n, v in zip(tails, tv)]

    y2 = np.arange(len(tails))
    ax2.axvline(0.0, color=TEXT, linewidth=1.1, zorder=3)
    ax2.axvline(0.50, color=TEAL, linestyle=":", linewidth=1.1)
    ax2.axvline(-0.50, color=CRIMSON, linestyle=":", linewidth=1.1)
    ax2.barh(y2, tv, height=0.60, color=tcols, zorder=3)
    for i, (n, v) in enumerate(zip(tails, tv)):
        if v >= 0:
            ax2.text(v + 0.02, i, f"{v:+.2f}n", va="center", ha="left", fontsize=8.1, fontweight="bold", color=TEAL)
        else:
            ax2.text(v - 0.02, i, f"{v:+.2f}n", va="center", ha="right", fontsize=8.1, fontweight="bold",
                     color=COBALT if "India" in n else CRIMSON_DARK)

    ax2.set_yticks(y2); ax2.set_yticklabels(tails, fontsize=8.3)
    ax2.get_yticklabels()[5].set_fontweight("bold"); ax2.get_yticklabels()[5].set_color(COBALT)
    ax2.invert_yaxis(); ax2.set_xlim(-0.88, 0.78)
    ax2.set_xlabel("Pure Methodological Rewrite on Identical 2023 Calendar Year (Fitch Rating Notches)  ·  *Authoritarian/Sanctioned Gainers",
                   fontsize=8.3, color=MUTED, labelpad=5)
    ax2.set_title("B. SURPRISING TAIL WINNERS & LOSERS: Authoritarian States Gained While Asia-Pacific & Gulf Fell",
                  fontsize=9.2, fontweight="bold", color=NAVY, loc="left", pad=6)

    fig.tight_layout(h_pad=1.5)
    return encode_fig(fig)


def fig11_india_sign_flip_and_ladder() -> str:
    """Page 14 (Finding 6B): India 2000-2023 Sign Flip + 2025 Counterfactual Credit Ladder."""
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(9.2, 5.25), facecolor=CARD_BG,
        gridspec_kw={"height_ratios": [1.15, 1.0]}
    )

    style_ax(ax1, "y")
    yrs  = np.array([2000, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023])
    w24  = np.array([46.1, 43.0, 44.2, 43.4, 46.4, 46.6, 45.3, 45.1, 43.4, 43.0, 42.6, 41.0, 41.3, 41.4, 44.8, 44.9, 45.6, 46.8, 46.3, 46.7, 46.3, 47.9, 47.6])
    w26  = np.array([45.8, 43.3, 42.9, 46.0, 47.5, 48.3, 47.0, 47.9, 46.7, 46.6, 44.8, 43.5, 44.2, 44.1, 47.5, 48.0, 49.0, 49.4, 48.4, 45.6, 44.7, 45.9, 45.1])

    ax1.fill_between(yrs, w24, w26, where=(w26 >= w24), interpolate=True, color=PALE_CYAN, alpha=0.85, label="Revised Upward (2005–2019)")
    ax1.fill_between(yrs, w24, w26, where=(w26 <  w24), interpolate=True, color=PALE_RED,  alpha=0.85, label="Revised Downward (2020–2023)")
    ax1.plot(yrs, w24, color=COBALT, marker="o", linewidth=2.2, markersize=4.5, label="WGI 2024 Legacy Vintage", zorder=4)
    ax1.plot(yrs, w26, color=CRIMSON, marker="s", linewidth=2.3, markersize=4.5, label="WGI 2026 Revised Vintage", zorder=4)
    ax1.axvline(2019.5, color=NAVY, linestyle=":", linewidth=1.6, zorder=3)
    ax1.text(2019.7, 50.8, "2020\nSign Flip", fontsize=8.1, fontweight="bold", color=NAVY, va="top")

    ax1.annotate("2014–2023 Gain:\nWGI 2024: +6.19 pp (+0.49n)\nWGI 2026: +0.95 pp (+0.08n)\n(85% erased on paper!)",
                 xy=(2023, 45.1), xytext=(2005.2, 38.0),
                 fontsize=7.9, fontweight="bold", color=CRIMSON_DARK,
                 bbox=dict(boxstyle="round,pad=0.35", facecolor=CARD_BG, edgecolor=CRIMSON, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.2))

    ax1.set_ylim(37.2, 51.8); ax1.set_xlim(1999.5, 2023.8)
    ax1.set_ylabel("India Composite WGI\nPercentile Rank", fontsize=8.5, color=MUTED)
    ax1.set_title("A. INDIA 2000–2023: Pushing 2005–19 Up & 2020–23 Down Erased 85% of a Decade's Gain",
                  fontsize=9.1, fontweight="bold", color=NAVY, loc="left", pad=6)
    ax1.legend(loc="upper left", ncol=2, frameon=True, facecolor=CARD_BG, edgecolor=BORDER, fontsize=7.6)

    style_ax(ax2, "x")
    scens = [
        "Exclude V-Dem Alone (No VDM)",
        "Exclude Trio (V-Dem + FRH + RSF)",
        "Exclude NGO Cluster — Global GE (All 200 Move)",
        "Exclude NGO Cluster — Partial Eq. (India Only)",
        "4-Pillar Balanced Equal Weights (All Sources Kept)",
    ]
    lifts = [0.080, 0.130, 0.585, 0.613, 0.682]
    scols = [LIGHT_BLUE, COBALT, TEAL, NAVY, CYAN]
    snotes = [
        "+0.080n (+1.01 pp — NOT one rogue NGO!)",
        "+0.130n (+1.65 pp — still modest)",
        "+0.585n (+7.41 pp — clears 0.50n cliff globally!)",
        "+0.613n (+7.76 pp — clears BBB− to BBB)",
        "+0.682n (+8.63 pp — NGOs at balanced weight)",
    ]

    y2 = np.arange(len(scens))
    ax2.barh(y2, lifts, height=0.58, color=scols, zorder=3)
    ax2.axvline(0.50, color=CRIMSON, linestyle="--", linewidth=1.6, zorder=4)
    ax2.text(0.515, -0.78, "Fitch 0.50n Upgrade Cliff (BBB− to BBB)",
             fontsize=8.0, fontweight="bold", color=CRIMSON, va="center",
             bbox=dict(facecolor=CARD_BG, edgecolor="none", pad=1.0))

    for i, (v, note) in enumerate(zip(lifts, snotes)):
        ax2.text(v + 0.018, i, note, va="center", fontsize=8.0,
                 fontweight="bold" if v >= 0.50 else "normal",
                 color=NAVY if v >= 0.50 else TEXT,
                 bbox=dict(facecolor=CARD_BG, edgecolor="none", pad=0.8) if i < 2 else None)

    ax2.set_yticks(y2); ax2.set_yticklabels(scens, fontsize=8.3)
    ax2.set_ylim(4.65, -1.18); ax2.set_xlim(0, 1.38)
    ax2.set_xlabel("India 2025 Fitch SRM Governance Shift vs. Official WGI 2026 (Rating Notches)",
                   fontsize=8.5, color=MUTED, labelpad=5)
    ax2.set_title("B. NOT ONE ROGUE NGO: Cluster-Level Weighting Moves India Past Fitch's 0.50n Cliff",
                  fontsize=9.1, fontweight="bold", color=NAVY, loc="left", pad=6)

    fig.tight_layout(h_pad=1.5)
    return encode_fig(fig)


def fig12_distortion_hierarchy() -> str:
    """Page 15: Master Magnitude Hierarchy of Sovereign Credit Distortions."""
    fig, ax = plt.subplots(figsize=(9.2, 3.05), facecolor=CARD_BG)
    style_ax(ax, "x")

    items = [
        "#1  Direct Empirical Governance Noise",
        "#2  WGI 2026 Scale-Swap Shock (0–100 vs. Rank)",
        "#3  Correlated NGO / Equal-Weight Divergence",
        "#4  Retroactive Vintage Trend Rewriting (2014–23)",
    ]
    vals = [1.81, 1.80, 0.68, 0.44]
    cols = [CRIMSON, NAVY, COBALT, TEAL]
    notes = [
        "1.00–1.35n global median  |  India 1.31–1.81n  (52%–77% ≥ 1 full notch)",
        "Up to +1.80n / −0.78n globally  |  India +0.67n  (64.6% ≥ 0.50n cliff)",
        "India +0.585n (Global GE) to +0.682n (Pillar EW)  |  VA P95: 63.2 pp",
        "India −0.41n to −0.44n trend swing (85% erased; global 2023 med −0.017n)",
    ]

    y = np.arange(len(items))
    ax.barh(y, vals, height=0.58, color=cols, zorder=3)
    ax.axvline(0.50, color=CRIMSON, linestyle=":", linewidth=1.2, zorder=2)
    ax.axvline(1.00, color=NAVY, linestyle="--", linewidth=1.2, zorder=2)

    for i, (v, n) in enumerate(zip(vals, notes)):
        ax.text(v + 0.05, i, n, va="center", fontsize=8.0, fontweight="bold" if i < 2 else "normal", color=TEXT,
                bbox=dict(facecolor=CARD_BG, edgecolor="none", pad=1.0))

    ax.set_yticks(y); ax.set_yticklabels(items, fontsize=8.5, fontweight="bold", color=NAVY)
    ax.invert_yaxis(); ax.set_xlim(0, 4.75); ax.set_xticks([0.0, 0.5, 1.0, 1.5, 2.0])
    ax.set_xlabel("Maximum / India Peak Rating Distortion Inside Fitch's Active SRM (Notches)",
                  fontsize=8.4, color=MUTED, labelpad=4)
    ax.set_title("MASTER DISTORTION HIERARCHY: Ranked Strictly by Empirical Impact in Fitch's Credit Pipeline",
                 fontsize=9.2, fontweight="bold", color=NAVY, loc="left", pad=8)
    fig.tight_layout()
    return encode_fig(fig)


def fig13_three_question_litmus() -> str:
    """Page 17: Clean 3-Step Visual Litmus Test for Everyday Readers (World Bank Blue)."""
    fig, ax = plt.subplots(figsize=(9.2, 2.25), facecolor=CARD_BG)
    ax.set_facecolor(CARD_BG)
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.45)

    cards = [
        (0.12, "STEP 1 · CHECK THE BLUR", "How wide is the error band?",
         "Never treat a point score as razor-sharp.\nCheck whether a country's 90% blur crosses\nthe 0.000 aid line or 0.50n credit cliff.", NAVY),
        (3.54, "STEP 2 · CHECK THE MIC", "Who actually holds the weight?",
         "Ask if domestic citizen & business surveys\nwere heard—or muted to 0.6% behind an\nechoing cluster of outside expert panels.", COBALT),
        (6.96, "STEP 3 · CHECK UNITS & PAST", "Did scales or history shift?",
         "Verify whether 0–100 scores were swapped\nfor percentile ranks, or whether a formula\nrewrite tilted past decades on paper.", TEAL),
    ]
    for x0, tag, head, body, col in cards:
        box = mpatches.FancyBboxPatch((x0, 0.12), 2.92, 2.15,
                                      boxstyle="round,pad=0.06,rounding_size=0.14",
                                      facecolor=ICE_BG, edgecolor=col, linewidth=1.7, zorder=2)
        bar = mpatches.FancyBboxPatch((x0, 1.85), 2.92, 0.42,
                                      boxstyle="round,pad=0.06,rounding_size=0.12",
                                      facecolor=col, edgecolor=col, linewidth=0.5, zorder=3)
        ax.add_patch(box); ax.add_patch(bar)
        ax.text(x0 + 1.46, 2.06, tag, ha="center", va="center", fontsize=8.2, fontweight="bold", color="white", zorder=4)
        ax.text(x0 + 1.46, 1.45, head, ha="center", va="center", fontsize=9.6, fontweight="bold", color=TEXT, zorder=4)
        ax.text(x0 + 1.46, 0.74, body, ha="center", va="center", fontsize=7.9, color=MUTED, linespacing=1.35, zorder=4)

    for ax_x in (3.15, 6.57):
        ax.annotate("", xy=(ax_x + 0.30, 1.20), xytext=(ax_x, 1.20),
                    arrowprops=dict(arrowstyle="->,head_width=0.26,head_length=0.26", color=CYAN, lw=2.2))

    fig.tight_layout(pad=0.15)
    return encode_fig(fig)


# ---------------------------------------------------------------------------
# 18-PAGE HTML BUILDER (V-DEM EDITORIAL ARCHITECTURE IN WORLD BANK BLUE)
# ---------------------------------------------------------------------------
def build_html(charts: dict[str, str], front_cover_uri: str, back_cover_uri: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The Wobbling Yardstick — Plain-English Illustrated Guide to the WGI 2026 Sovereign Audit (v2.1.0)</title>
<meta name="author" content="Ajay Kumar (with Google Gemini Neon)">
<style>
  @page {{
    size: A4 portrait;
    margin: 10.5mm 11.5mm;
  }}
  @page cover {{
    size: A4 portrait;
    margin: 0;
  }}
  @page backcover {{
    size: A4 portrait;
    margin: 0;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Lato", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: {ICE_BG};
    color: {TEXT};
    margin: 0;
    padding: 0;
    line-height: 1.48;
    font-size: 11.2px;
  }}

  /* ---------- FULL-BLEED FRONT & BACK COVERS (V-DEM CLEAN PROPORTIONS) ---------- */
  .cover-page {{
    page: cover;
    position: relative;
    width: 210mm;
    height: 296.5mm;
    overflow: hidden;
    background: {ICE_BG};
    page-break-after: always;
    break-after: page;
  }}
  .backcover-page {{
    page: backcover;
    position: relative;
    width: 210mm;
    height: 296.5mm;
    overflow: hidden;
    background: {ICE_BG};
    page-break-before: always;
    break-before: page;
  }}
  .full-bleed-bg {{
    position: absolute;
    top: 0;
    left: 0;
    width: 210mm;
    height: 297mm;
    object-fit: cover;
    z-index: 1;
  }}
  .cover-top {{
    position: relative;
    z-index: 2;
    padding: 15mm 18mm 0 18mm;
  }}
  .cover-kicker-bar {{
    width: 100%;
    border-collapse: collapse;
    border-bottom: 1.8px solid {NAVY};
    margin-bottom: 9mm;
  }}
  .cover-kicker-bar td {{
    padding-bottom: 3mm;
    font-size: 9.4px;
    font-weight: 700;
    letter-spacing: 0.11em;
    text-transform: uppercase;
    color: {COBALT};
  }}
  .cover-title {{
    font-family: "Noto Serif", Georgia, "Times New Roman", serif;
    font-size: 38px;
    line-height: 1.10;
    font-weight: 700;
    color: {NAVY};
    margin: 0 0 4.5mm 0;
    letter-spacing: -0.012em;
  }}
  .cover-subtitle {{
    font-family: "Noto Serif", Georgia, "Times New Roman", serif;
    font-size: 16.5px;
    line-height: 1.36;
    font-weight: 400;
    color: {COBALT};
    margin: 0 0 5mm 0;
  }}
  .cover-deck {{
    font-size: 11.8px;
    line-height: 1.54;
    color: {MUTED};
    margin: 0 0 6mm 0;
    max-width: 168mm;
  }}
  .cover-pill {{
    display: inline-block;
    background: rgba(250, 252, 255, 0.92);
    border: 1px solid {BORDER};
    border-left: 3px solid {NAVY};
    border-radius: 4px;
    padding: 4px 10px;
    margin-right: 7px;
    font-size: 9.5px;
    font-weight: 700;
    color: {NAVY};
    letter-spacing: 0.03em;
  }}
  .cover-pill.cyan {{ border-left-color: {CYAN}; }}
  .cover-pill.crimson {{ border-left-color: {CRIMSON}; }}

  /* Whisper-clean transparent hairline footer sitting strictly BELOW artwork */
  .cover-bottom {{
    position: absolute;
    left: 18mm;
    right: 18mm;
    bottom: 7.5mm;
    z-index: 2;
    border-top: 1px solid rgba(0, 34, 68, 0.22);
    padding-top: 2.8mm;
  }}
  .cover-bottom table {{
    width: 100%;
    border-collapse: collapse;
  }}
  .cover-bottom td {{
    font-size: 9.2px;
    color: {NAVY};
    font-weight: 600;
  }}

  .back-content {{
    position: relative;
    z-index: 2;
    padding: 23mm 20mm 0 20mm;
    text-align: center;
  }}
  .back-eyebrow {{
    font-size: 9.5px;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: {COBALT};
    margin-bottom: 5.5mm;
  }}
  .back-quote {{
    font-family: "Noto Serif", Georgia, "Times New Roman", serif;
    font-size: 20px;
    line-height: 1.42;
    color: {NAVY};
    margin: 0 auto 6mm auto;
    max-width: 154mm;
  }}
  .back-rule {{
    width: 34mm;
    height: 2.2px;
    background: {CYAN};
    margin: 0 auto 6mm auto;
  }}
  .back-summary {{
    font-size: 11.3px;
    line-height: 1.56;
    color: {MUTED};
    margin: 0 auto 8mm auto;
    max-width: 150mm;
  }}
  .back-meta-table {{
    width: 100%;
    max-width: 158mm;
    margin: 0 auto;
    border-collapse: separate;
    border-spacing: 9px 0;
    table-layout: fixed;
  }}
  .back-meta-card {{
    background: rgba(250, 252, 255, 0.92);
    border: 1px solid {BORDER};
    border-top: 3px solid {NAVY};
    border-radius: 5px;
    padding: 10px 11px;
    text-align: left;
    vertical-align: top;
  }}
  .back-meta-card.cobalt {{ border-top-color: {COBALT}; }}
  .back-meta-card.cyan {{ border-top-color: {CYAN}; }}
  .back-meta-card .k {{
    font-size: 8.3px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: {SLATE};
    margin-bottom: 4px;
  }}
  .back-meta-card .v {{
    font-size: 9.9px;
    color: {TEXT};
    line-height: 1.42;
  }}
  .back-meta-card a {{
    color: {COBALT};
    text-decoration: none;
    font-weight: 700;
  }}

  /* ---------- INTERIOR FRAMED EDITORIAL PAGES ---------- */
  .page {{
    background: {CARD_BG};
    border: 1px solid {BORDER};
    border-radius: 8px;
    padding: 16px 20px 13px 20px;
    page-break-after: always;
    break-after: page;
  }}
  .page.last-content {{
    page-break-after: auto;
    break-after: auto;
  }}
  table.topbar {{
    width: 100%;
    border-collapse: collapse;
    border-bottom: 2.5px solid {NAVY};
    margin-bottom: 10px;
  }}
  table.topbar td {{
    padding: 0 0 5px 0;
    vertical-align: middle;
  }}
  .eyebrow {{
    font-size: 9.3px;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: {COBALT};
  }}
  .eyebrow.crimson {{ color: {CRIMSON}; }}
  .badge {{
    display: inline-block;
    background: {NAVY};
    color: #ffffff;
    padding: 3px 9px;
    border-radius: 4px;
    font-size: 8.8px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
  }}
  h1 {{
    font-family: "Noto Serif", Georgia, "Times New Roman", serif;
    font-size: 24px;
    line-height: 1.18;
    color: {NAVY};
    margin: 2px 0 8px 0;
  }}
  h2 {{
    font-family: "Noto Serif", Georgia, "Times New Roman", serif;
    font-size: 19.5px;
    line-height: 1.20;
    color: {NAVY};
    margin: 2px 0 6px 0;
  }}
  h3 {{
    font-family: "Noto Serif", Georgia, "Times New Roman", serif;
    font-size: 13.5px;
    color: {COBALT};
    margin: 8px 0 5px 0;
  }}
  .lead {{
    font-size: 11.7px;
    color: {MUTED};
    margin: 0 0 10px 0;
  }}
  .analogy {{
    background: {PALE_CYAN};
    border-left: 4px solid {CYAN};
    border-radius: 0 6px 6px 0;
    padding: 8px 12px;
    margin: 0 0 10px 0;
    font-size: 11.0px;
    color: {NAVY};
  }}
  .analogy strong {{ color: {COBALT}; text-transform: uppercase; font-size: 9.4px; letter-spacing: 0.05em; }}
  table.cols {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 9px 0;
    margin: 8px -9px;
    table-layout: fixed;
  }}
  table.cols td {{
    vertical-align: top;
  }}
  .kpi {{
    background: {ICE_BG};
    border: 1px solid {BORDER};
    border-top: 3.5px solid {COBALT};
    border-radius: 6px;
    padding: 9px 7px;
    text-align: center;
  }}
  .kpi.crimson {{ border-top-color: {CRIMSON}; background: {PALE_RED}; }}
  .kpi.cyan {{ border-top-color: {CYAN}; }}
  .kpi.navy {{ border-top-color: {NAVY}; }}
  .kpi .num {{
    font-family: "Noto Serif", Georgia, serif;
    font-size: 19px;
    font-weight: 700;
    color: {NAVY};
    line-height: 1.15;
  }}
  .kpi.crimson .num {{ color: {CRIMSON_DARK}; }}
  .kpi.cyan .num {{ color: {COBALT}; }}
  .kpi .lbl {{
    font-size: 9.5px;
    color: {MUTED};
    margin-top: 4px;
    line-height: 1.28;
  }}
  .chart-wrap {{
    background: {CARD_BG};
    border: 1px solid {BORDER};
    border-radius: 7px;
    padding: 7px 9px;
    margin: 8px 0 10px 0;
    text-align: center;
  }}
  .chart-wrap img {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .caption {{
    font-size: 9.1px;
    color: {SLATE};
    text-align: left;
    margin-top: 5px;
    line-height: 1.34;
  }}
  .card {{
    background: {ICE_BG};
    border: 1px solid {BORDER};
    border-radius: 6px;
    padding: 9px 11px;
    font-size: 10.7px;
  }}
  .card .ctitle {{
    font-size: 9.8px;
    font-weight: 700;
    color: {NAVY};
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
  }}
  .card.navy-top {{ border-top: 3.5px solid {NAVY}; }}
  .card.cobalt-top {{ border-top: 3.5px solid {COBALT}; }}
  .card.cyan-top {{ border-top: 3.5px solid {CYAN}; }}
  .card.teal-top {{ border-top: 3.5px solid {TEAL}; }}
  .card.crimson-top {{ border-top: 3.5px solid {CRIMSON}; }}
  .callout {{
    background: {PALE_BLUE};
    border-left: 4px solid {COBALT};
    border-radius: 0 6px 6px 0;
    padding: 9px 12px;
    margin: 8px 0;
    font-size: 10.8px;
  }}
  .callout.crimson {{ border-left-color: {CRIMSON}; background: {PALE_RED}; }}
  .callout.teal {{ border-left-color: {TEAL}; background: {PALE_TEAL}; }}
  .callout strong {{ color: {NAVY}; }}
  .dark-banner {{
    background: {NAVY};
    color: #F4F8FC;
    border-radius: 6px;
    border-left: 4px solid {CYAN};
    padding: 9px 13px;
    font-size: 10.9px;
    margin-top: 9px;
  }}
  .dark-banner strong {{ color: #8DD8FA; }}
  .dark-banner code {{ background: rgba(255, 255, 255, 0.14); color: #D8EEFF; }}
  .dark-banner .tag {{
    display: inline-block;
    background: {COBALT};
    color: #ffffff;
    font-size: 8.6px;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 3px;
    margin-right: 7px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }}
  .dark-banner .tag.crimson {{ background: {CRIMSON}; }}
  table.data {{
    width: 100%;
    border-collapse: collapse;
    margin: 7px 0;
    font-size: 10.1px;
  }}
  table.data th {{
    background: {NAVY};
    color: #ffffff;
    text-align: left;
    padding: 6px 8px;
    font-size: 9.2px;
    letter-spacing: 0.03em;
    text-transform: uppercase;
    border-bottom: 2px solid {CYAN};
  }}
  table.data th.c, table.data td.c {{ text-align: center; }}
  table.data th.r, table.data td.r {{ text-align: right; }}
  table.data td {{
    padding: 5.2px 8px;
    border-bottom: 1px solid {BORDER};
    vertical-align: top;
  }}
  table.data tr:nth-child(even) td {{
    background: {ICE_BG};
  }}
  table.data tr.hi td {{
    background: {PALE_RED};
  }}
  table.data tr.hi-blue td {{
    background: {PALE_BLUE};
  }}
  .red {{ color: {CRIMSON_DARK}; font-weight: 700; }}
  .blue {{ color: {COBALT}; font-weight: 700; }}
  ul.clean {{
    margin: 3px 0 0 0;
    padding-left: 16px;
  }}
  ul.clean li {{
    margin-bottom: 5.5px;
    font-size: 10.5px;
  }}
  code {{
    font-family: "SFMono-Regular", Menlo, "Noto Sans Mono", monospace;
    font-size: 9.4px;
    background: {PALE_BLUE};
    padding: 1px 4px;
    border-radius: 3px;
    color: {NAVY};
  }}
  .callout.crimson code {{
    background: rgba(200, 62, 55, 0.12);
    color: {CRIMSON_DARK};
  }}
  .palette-bar {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 6px 0;
    margin: 9px -6px 0 -6px;
    table-layout: fixed;
  }}
  .palette-bar td {{
    border-radius: 4px;
    padding: 6px 4px;
    text-align: center;
    font-size: 8.2px;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #ffffff;
  }}
  .reform-row {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 8px;
    background: {ICE_BG};
    border: 1px solid {BORDER};
    border-left: 4px solid {COBALT};
    border-radius: 5px;
  }}
  .reform-row td {{
    padding: 8px 10px;
    vertical-align: top;
    font-size: 10.7px;
  }}
  .rnum {{
    width: 34px;
    text-align: center;
    font-family: "Noto Serif", Georgia, serif;
    font-size: 15px;
    font-weight: 700;
    color: #ffffff;
    background: {NAVY};
  }}
  .rtag {{
    display: inline-block;
    background: {PALE_BLUE};
    color: {COBALT};
    border: 1px solid {BORDER};
    font-size: 8.4px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 3px;
    margin-left: 5px;
    text-transform: uppercase;
  }}
  table.footer {{
    width: 100%;
    border-collapse: collapse;
    border-top: 1px solid {BORDER};
    margin-top: 10px;
  }}
  table.footer td {{
    padding-top: 5px;
    font-size: 8.8px;
    color: {SLATE};
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: FULL-BLEED FRONT COVER ==================== -->
<section class="cover-page">
  <img class="full-bleed-bg" src="{front_cover_uri}" alt="Abstract Institutional Blue Front Cover — The Tilted Yardstick">
  <div class="cover-top">
    <table class="cover-kicker-bar"><tr>
      <td>WGI 2026 Sovereign Audit &middot; Plain-English Visual Guide</td>
      <td style="text-align:right; color:{NAVY};">Release v2.1.0 &middot; December 2026</td>
    </tr></table>

    <h1 class="cover-title">The Wobbling Yardstick</h1>
    <div class="cover-subtitle">How Noisy Governance Scores Move Sovereign Credit Ratings and Multi-Million-Dollar Aid Cliffs</div>
    <p class="cover-deck">An independent open-science audit of the World Bank’s overhauled 2026 Worldwide Governance Indicators (206+ economies, 35 sources), 16 years of U.S. foreign-aid scorecards, and Fitch Ratings’ active April 2026 sovereign credit model—translated into 13 clear charts for everyday readers.</p>

    <div>
      <span class="cover-pill">206+ Economies Audited</span>
      <span class="cover-pill cyan">13 Custom Visual Charts</span>
      <span class="cover-pill crimson">100% Open &amp; Reproducible</span>
    </div>
  </div>

  <div class="cover-bottom">
    <table><tr>
      <td>Ajay Kumar (with Google Gemini Neon) &middot; mutursprache.de (ISSN 3056-6541)</td>
      <td style="text-align:right; color:{MUTED};">github.com/ruralhuman/wgi-sovereign-audit &middot; CC BY-SA 4.0</td>
    </tr></table>
  </div>
</section>

<!-- ==================== PAGE 2 (ii): IMPRINT & ABOUT THE COVER ARTWORK ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Publication Record &amp; Editorial Notes</td>
    <td style="text-align:right;"><span class="badge">Page ii &middot; Imprint</span></td>
  </tr></table>

  <h1>Imprint, Provenance &amp; About the Cover Artwork</h1>

  <div class="card navy-top" style="margin-bottom:11px; line-height:1.58;">
    <div class="ctitle">International Bibliographic Record</div>
    <b>Title:</b> <i>The Wobbling Yardstick: How Noisy Governance Scores Move Sovereign Credit Ratings and Multi-Million-Dollar Aid Cliffs</i><br>
    <b>Subtitle:</b> A Plain-English Illustrated Guide to the WGI 2026 Sovereign Audit (<code>v2.1.0</code>, Phase 5 Econometric Robustness Edition)<br>
    <b>Author:</b> Ajay Kumar (with AI collaboration from Google Gemini Neon)<br>
    <b>Publisher:</b> mutursprache (<code>mutursprache.de</code>) &middot; Münster, Germany &middot; <b>ISSN:</b> <code>3056-6541</code><br>
    <b>Publication Date:</b> December 2026 &middot; <b>License:</b> Creative Commons Attribution-ShareAlike 4.0 International (<code>CC BY-SA 4.0</code>)<br>
    <b>Open-Science Archive:</b> <a href="{REPO_URL}" style="color:{COBALT}; font-weight:700; text-decoration:none;">{REPO_URL}</a> (<code>v2.1.0</code>; complete Python replication scripts, verified CSV outputs, Phase 5 Erratum, and cryptographic SHA-256 manifests; pre-erratum <code>v2.0.0</code> permanently preserved for transparency).<br>
    <b>Suggested Citation:</b> Kumar, Ajay (with AI collaboration from Google Gemini Neon). 2026. <i>The Wobbling Yardstick: How Noisy Governance Scores Move Sovereign Credit Ratings and Multi-Million-Dollar Aid Cliffs — A Plain-English Illustrated Guide to the WGI 2026 Sovereign Audit (v2.1.0).</i> Münster: mutursprache (ISSN 3056-6541).
  </div>

  <div class="card cyan-top" style="margin-bottom:11px; line-height:1.58;">
    <div class="ctitle" style="color:{COBALT};">About the Cover Artwork</div>
    <p style="margin:0 0 8px 0;">
      <b>Front Cover &mdash; <i>The Tilted Yardstick</i>:</b> The front-cover illustration pairs fine architectural drafting geometry with layered translucent watercolor strata in institutional navy, cobalt, cyan, and slate teal on cool ice-alabaster paper. At its center, a precision balance-beam scale rests within concentric calibrated measurement arcs—evoking the formal statistical machinery of global governance indices—yet tilts noticeably off-level above undulating blue currents. Cutting through those layered waves, a single crimson watercolor ribbon symbolizes the high-stakes fault lines wired into sovereign finance and foreign aid: notably the U.S. Millennium Challenge Corporation’s <code>0.000</code> pass/fail eligibility cliff and Fitch Ratings’ <code>0.50</code>-notch credit rounding threshold. The fluid currents beneath the beam represent the subjective perception inputs, correlated expert clusters, and retroactive formula revisions capable of tipping an economy across a binding threshold even when real-world governance has not changed.
    </p>
    <p style="margin:0 0 6px 0;">
      <b>Back Cover &mdash; <i>Toward Measured Equilibrium</i>:</b> The back-cover composition resolves the visual tension of the front cover. Using the same World Bank–inspired institutional blue watercolor palette and fine technical drafting linework, the tilted balance beam and crimson fault-line current give way to a single, level horizontal equilibrium horizon crowned by a symmetrical, unobstructed measurement arc. It expresses the constructive mission of this open-science audit: not discarding governance measurement, but stabilizing the yardstick through honest correlated margins of error, balanced institutional and citizen voices, transparent scale conventions, and fully reproducible public math.
    </p>

    <table class="palette-bar"><tr>
      <td style="background:{NAVY};">INSTITUTIONAL NAVY<br>#002244</td>
      <td style="background:{COBALT};">WORLD BANK COBALT<br>#00539B</td>
      <td style="background:{CYAN};">POLICY CYAN<br>#009FDA</td>
      <td style="background:{TEAL};">SLATE TEAL<br>#1D6F8A</td>
      <td style="background:{CRIMSON};">THRESHOLD CRIMSON<br>#C83E37</td>
    </tr></table>
  </div>

  <div class="dark-banner">
    <span class="tag">Verification Standard</span>
    Every chart, percentage, and table in this guide is reproduced directly from official public archives of the <b>World Bank</b> (<i>WGI 2024</i> &amp; <i>WGI 2026</i>), the <b>U.S. Millennium Challenge Corporation</b> (<i>FY2012–FY2027</i>), and <b>Fitch Ratings</b> (<i>2020–2026 Sovereign Criteria</i>). Zero proprietary black-box data are used.
  </div>

  <table class="footer"><tr>
    <td>Ajay Kumar (with Google Gemini Neon) &middot; mutursprache.de (ISSN 3056-6541)</td>
    <td style="text-align:right;">Edition v2.1.0 &middot; World Bank Institutional Blue Edition &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 3: EXECUTIVE OVERVIEW ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Executive Overview &middot; Why This Audit Matters</td>
    <td style="text-align:right;"><span class="badge">Page 3 of 18</span></td>
  </tr></table>

  <h1>Why a Quiet World Bank Spreadsheet Moves Billions</h1>
  <p class="lead">Most global country rankings only live in newspaper headlines and TV debates. The World Bank’s <b>Worldwide Governance Indicators (WGI)</b> are different: they are mathematically hard-wired into U.S. foreign-aid law and global sovereign credit ratings. We audited WGI’s overhauled 2026 release (35 sources, 206+ economies), 16 years of U.S. MCC scorecards, and Fitch Ratings’ active April 27, 2026 credit model.</p>

  <table class="cols"><tr>
    <td class="kpi">
      <div class="num">22.1%</div>
      <div class="lbl">WGI weight in Fitch’s credit formula (<b>#1 input</b>; 2.40&times; Gross Debt)</div>
    </td>
    <td class="kpi crimson">
      <div class="num">72.0%</div>
      <div class="lbl">MCC corruption rejections (108/150) inside WGI’s <b>own 90% blur</b></div>
    </td>
    <td class="kpi cyan">
      <div class="num">99.4% vs 0.6%</div>
      <div class="lbl">Expert/risk share vs. citizen &amp; firm surveys in India Voice (2025)</div>
    </td>
    <td class="kpi crimson">
      <div class="num">85%</div>
      <div class="lbl">Share of India’s 2014–23 gain erased on paper by WGI’s 2020 flip</div>
    </td>
  </tr></table>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f01']}" alt="The Invisible Pipeline">
    <div class="caption"><b>Figure 1:</b> How 35 perception-based surveys and expert panels flow through WGI’s six dimensions (Voice &amp; Accountability, Political Stability, Government Effectiveness, Regulatory Quality, Rule of Law, Control of Corruption) into legally and financially binding gates.</div>
  </div>

  <table class="cols"><tr>
    <td class="card navy-top">
      <div class="ctitle">What Changed in WGI 2026</div>
      Stewardship moved to World Bank <code>DECIG</code>, locking 30-year source weights (1996–2025), dropping 27 indicators, reusing stale polls (<code>LOCF</code>, shrinking errors <b>5.2%–11.5%</b>), and replacing percentile ranks with a squeezed 0–100 score.
    </td>
    <td class="card crimson-top">
      <div class="ctitle">U.S. MCC Aid Cliff (16 Years)</div>
      Auditing <code>1,377</code> country-years (<code>FY2012–FY2027</code>) proves <b>72.0%</b> of corruption-blocked rejections (<b>76%–81%</b> calibrated) sat inside WGI’s blur—including <b>9 nations</b> blocked at exact <code>0.000</code>.
    </td>
    <td class="card cobalt-top">
      <div class="ctitle">Fitch Credit Model (Apr 2026)</div>
      Direct empirical noise spans <b>1.00–1.35 full rating notches</b> globally (India <b>1.31–1.81n</b> around <code>BBB−</code>), while swapping WGI’s new 0–100 score shifts <b>64.6%</b> of sovereigns past the <code>0.50n</code> cliff.
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Fair Boundary</span>
    Questioning a wobbling statistical yardstick does <b>not</b> mean governance, press freedom, courts, or anti-corruption efforts do not matter. It insists on <b>honest error bars, balanced voices, and transparent math</b> whenever billions of dollars are on the line.
  </div>

  <table class="footer"><tr>
    <td>Source: WGI 2026 Sovereign Audit White Paper (v2.1.0, Sections 1–3) &middot; World Bank, U.S. MCC &amp; Fitch Primary Archives</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 4: FINDING 1A — ECHO-CHAMBER MICROPHONE ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow crimson">Finding 1 (Part A) &middot; Weighting &amp; Source Concentration</td>
    <td style="text-align:right;"><span class="badge">Page 4 of 18</span></td>
  </tr></table>

  <h2>The Echo-Chamber Microphone: 7 Bloggers Outvote 20,000 Diners</h2>
  <p class="lead">Because no physical ruler exists for “true governance,” WGI’s Unobserved Components Model (<code>UCM</code>) guesses how accurate each source is by checking how tightly it agrees with other sources. Tightly echoing expert panels get squared upward; representative citizen and business surveys get muted.</p>

  <div class="analogy">
    <strong>Plain-English Analogy &mdash; 7 Food Bloggers vs. 20,000 Diners:</strong> Imagine rating a restaurant by polling 7 bloggers who all read each other’s columns alongside 20,000 everyday diners. Because the 7 bloggers agree tightly, the math decides they are “more accurate” and hands them <b>99.4% of the vote</b>, shrinking the 20,000 diners to <b>0.6%</b>.
  </div>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f02']}" alt="India 2025 Voice & Accountability Weights">
    <div class="caption"><b>Figure 2:</b> Line-by-line decomposition of all 11 sources inside India’s 2025 Voice &amp; Accountability score (exact WGI 2026 parameter weights). Positive citizen and business surveys (cyan) are virtually silenced behind NGO and commercial panels.</div>
  </div>

  <table class="cols"><tr>
    <td class="card crimson-top">
      <div class="ctitle">63.8&times; Single-NGO Leverage</div>
      Inverse-variance squaring (<code>1/&sigma;&sup2;</code>) hands World Justice Project (<code>18.03%</code>) <b>63.8&times; the weight</b> of the Gallup World Poll (<code>0.28%</code>) and <b>57.9&times;</b> IMD’s business survey (<code>0.31%</code>). Reporters Without Borders alone (<code>3.67%</code> wt., signal <code>−2.11</code>) outweighs Gallup, IMD, and Freedom House combined by over <b>4 to 1</b>.
    </td>
    <td class="card cobalt-top">
      <div class="ctitle">Systematic Split Across Pillars</div>
      In Voice &amp; Accountability, both commercial risk desks (<code>+0.42</code>) and citizen/firm surveys (<code>+2.52</code>) rate India positively—only the NGO cluster is negative (<code>−0.29</code>), yet its <b>73.9% weight</b> pulls India’s official score negative (<code>−0.152</code>). In Rule of Law, WJP alone holds <b>28.6%</b> of total weight.
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Ask This Question</span>
    “When both nationally representative citizen polls (Gallup +2.60) and business surveys (IMD +2.45) rate governance strongly positive, why does WGI’s formula shrink their combined voice to 0.6%?”
  </div>

  <table class="footer"><tr>
    <td>Source: WGI 2026 Reproducibility Package (wgiparameterestimates-2026.xlsx) &middot; White Paper Section 4.1–4.2</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 5: FINDING 1B — EQUAL-WEIGHT ILLUSION ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Finding 1 (Part B) &middot; Global Equal-Weight Sensitivity</td>
    <td style="text-align:right;"><span class="badge">Page 5 of 18</span></td>
  </tr></table>

  <h2>The “Equal-Weight Illusion” Across 200+ Economies</h2>
  <p class="lead">Section 5.2 of WGI’s 2026 methodology paper assures readers that equal weighting correlates at <code>0.97+</code> with official scores. Auditing standardized signals globally shows why comparing extreme tails (Norway vs. Somalia) hides dramatic mid-table rank shifts.</p>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f03']}" alt="Equal-Weight Sensitivity and 4-Pillar Weights">
    <div class="caption"><b>Figure 3:</b> Top: Mutually exclusive 4-pillar UCM weights across all 6 Indian governance dimensions (2025). Bottom: Global 95th-percentile rank shifts when weighting standardized implied signals equally or balancing all 4 pillars equally, alongside India’s simultaneous gain across every dimension.</div>
  </div>

  <table class="cols"><tr>
    <td class="card cobalt-top">
      <div class="ctitle">63.2-Point Global Swing</div>
      On standardized implied signals, top-5% global rank shifts hit <b>63.2 pp</b> in Voice &amp; Accountability (rank correlation drops to <code>0.632</code>; <b>42.3%</b> move <code>&ge; 10 pp</code>), <code>27.1 pp</code> in Regulatory Quality, and <code>24.4 pp</code> in Control of Corruption.
    </td>
    <td class="card cyan-top">
      <div class="ctitle">4-Pillar Balance Drops r to 0.611</div>
      Giving NGOs, risk desks, citizen/firm surveys, and multilaterals equal pillar weight drops Voice rank correlation further to <code>0.611</code> (<code>60.0 pp</code> P95; <code>32.4 pp</code> 6-dim mean P95). Even Winsorized equal weights still swing Voice by <code>26.6 pp</code>.
    </td>
    <td class="card navy-top">
      <div class="ctitle">India Rises on All 6 Pillars</div>
      Under standardized equal weights, India climbs simultaneously on RQ (<code>+15.6</code>), VA (<code>+12.1</code>), PV (<code>+9.8</code>), GE (<code>+7.1</code>), CC (<code>+3.3</code>), and RL (<code>+0.5</code>)—averaging <b>+8.05 pp (+0.64n)</b>, and <b>+8.63 pp (+0.68n)</b> pillar-balanced.
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Ask This Question</span>
    “If a 0.97 correlation across extreme tails hides 63-point rank swings in the middle of the table, why not publish an equal-weight pillar benchmark right beside every UCM score?”
  </div>

  <table class="footer"><tr>
    <td>Source: Phase 5 Check 1 (outputs/robustness_check1_standardized_equal_weight.csv, n = 208–215) &middot; White Paper Section 4.3</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 6: FINDING 2 — TEN COPIES OF ONE NEWSPAPER ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow crimson">Finding 2 &middot; Understated Margins of Error &amp; Stale Polls</td>
    <td style="text-align:right;"><span class="badge">Page 6 of 18</span></td>
  </tr></table>

  <h2>Ten Copies of One Newspaper: Why Error Bars Are 18%–29% Too Narrow</h2>
  <p class="lead">WGI’s published margins of error rely on an independence shortcut: assuming mistakes across all 35 providers are completely unrelated (<code>Cov(&epsilon;_k, &epsilon;_m) = 0</code>). Auditing the actual 2025 residuals exposes two hidden squeezes.</p>

  <div class="analogy">
    <strong>Plain-English Analogy &mdash; Repeating One Story &ne; Ten Independent Witnesses:</strong> Averaging ten independent eyewitnesses shrinks error dramatically. Buying <b>ten copies of the same morning paper</b>—and photocopying last year’s pages when a fresh edition is missing—does <em>not</em> make your fact-check safer.
  </div>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f04']}" alt="2025 Bayesian MSE SE Decomposition">
    <div class="caption"><b>Figure 4:</b> Exact 2025 Bayesian MSE standard-error multipliers across all 6 WGI dimensions. Positive off-diagonal residual correlation (+8.3% to +20.6%) compounds with the World Bank’s admitted stale-poll carry-forward compression (LOCF, 5.2%–11.5%).</div>
  </div>

  <table class="data">
    <thead>
      <tr>
        <th>WGI Governance Pillar (2025)</th>
        <th class="c">Pure Off-Diag Overlap</th>
        <th class="c">Admitted LOCF Squeeze</th>
        <th class="c">Combined Real Blur</th>
        <th class="c">L2O-Debiased Note</th>
      </tr>
    </thead>
    <tbody>
      <tr class="hi"><td><b>Political Stability (PV)</b></td><td class="c">1.139&times; (+13.9%)</td><td class="c">11.5%</td><td class="c red">1.287&times; (+28.7%)</td><td class="c">0.829&times;</td></tr>
      <tr class="hi"><td><b>Rule of Law (RL)</b></td><td class="c">1.206&times; (+20.6%)</td><td class="c">5.2%</td><td class="c red">1.272&times; (+27.2%)</td><td class="c">1.010&times;</td></tr>
      <tr><td><b>Voice &amp; Accountability (VA)</b></td><td class="c">1.122&times; (+12.2%)</td><td class="c">10.8%</td><td class="c blue">1.258&times; (+25.8%)</td><td class="c">0.781&times;</td></tr>
      <tr><td><b>Government Effectiveness (GE)</b></td><td class="c">1.105&times; (+10.5%)</td><td class="c">10.2%</td><td class="c blue">1.231&times; (+23.1%)</td><td class="c">0.918&times;</td></tr>
      <tr><td><b>Control of Corruption (CC)</b></td><td class="c">1.105&times; (+10.5%)</td><td class="c">9.4%</td><td class="c blue">1.220&times; (+22.0%)</td><td class="c">0.953&times;</td></tr>
      <tr><td><b>Regulatory Quality (RQ)</b></td><td class="c">1.083&times; (+8.3%)</td><td class="c">8.5%</td><td class="c blue">1.184&times; (+18.4%)</td><td class="c">0.999&times;</td></tr>
    </tbody>
  </table>

  <div class="callout">
    <strong>Open-Science Self-Correction (v2.0 &rarr; v2.1):</strong> Our Phase 5 robustness audit retired preliminary <code>v2.0</code> upper SE bounds (<code>1.44&times;–1.62&times;</code>) in favor of exact 2025 Bayesian MSE math above (with L2O net debiasing shown candidly alongside pooled positive correlation). Even under tightened bounds, published WGI margins understate combined uncertainty by <b>18%–29%</b>.
  </div>

  <table class="footer"><tr>
    <td>Source: Phase 5 Check 2 (robustness_check2_se_decomposition.csv) &amp; WGI 2026 Methodology Section 5.3 (p. 20)</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 7: FINDING 3A — 16-YEAR MCC GRANT CLIFF ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow crimson">Finding 3 (Part A) &middot; The 16-Year U.S. Foreign Aid Cliff</td>
    <td style="text-align:right;"><span class="badge">Page 7 of 18</span></td>
  </tr></table>

  <h2>Disqualified by a Blurry Camera: 72% of Aid Blocks Sat in Noise</h2>
  <p class="lead">Under U.S. statute (<code>22 USC &sect;7706</code>), the Millennium Challenge Corporation (MCC) gates <b>$300M–$700M</b> five-year development grants using a strict <code>&gt; 0.00</code> cutoff on WGI Control of Corruption. Auditing all 16 fiscal cycles (<code>1,377</code> country-years) shows over 7 in 10 corruption-blocked rejections fell inside WGI’s <em>own</em> published blur.</p>

  <div class="analogy">
    <strong>Plain-English Analogy &mdash; 1-Millimeter Line, 30-Centimeter Blur:</strong> Imagine disqualifying an Olympic sprinter for missing a finish line by 1 millimeter—using a photo-finish camera whose motion blur is 30 centimeters wide.
  </div>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f05']}" alt="All 150 MCC Corruption Rejections">
    <div class="caption"><b>Figure 5:</b> All 150 MCC rejections blocked solely by WGI Control of Corruption (FY2012–FY2027), ranked by distance below 0.000 in published WGI standard errors. Using zero extra assumptions, 72.0% (108/150) fall inside WGI’s published 90% CI—rising to 76.0% (1.105&times;) and 80.7% (1.220&times; +LOCF).</div>
  </div>

  <table class="data">
    <thead>
      <tr>
        <th class="c">Fiscal Year</th>
        <th>Nine Countries Blocked at Exact 0.000</th>
        <th class="c">Indicators Passed</th>
        <th class="c">WGI Score</th>
        <th class="c">Published Blur (SE)</th>
        <th class="c">Distance to Cutoff</th>
      </tr>
    </thead>
    <tbody>
      <tr class="hi"><td class="c">FY2019</td><td><b>El Salvador</b> (LMIC)</td><td class="c"><b>15 / 20</b></td><td class="c red">+0.000</td><td class="c">&plusmn;0.130</td><td class="c red">0.00 SE</td></tr>
      <tr class="hi"><td class="c">FY2020</td><td><b>Kenya</b> (LIC)</td><td class="c"><b>15 / 20</b></td><td class="c red">+0.000</td><td class="c">&plusmn;0.127</td><td class="c red">0.00 SE</td></tr>
      <tr><td class="c">FY2022</td><td><b>Mongolia</b> (HISP) &amp; <b>Madagascar</b> (LISP)</td><td class="c">14/20 &amp; 12/20</td><td class="c red">+0.000</td><td class="c">&plusmn;0.139 / &plusmn;0.141</td><td class="c red">0.00 SE</td></tr>
      <tr><td class="c">FY18 / FY24</td><td><b>Philippines</b> (LMIC / MISC — twice!)</td><td class="c">12/20 &amp; 11/20</td><td class="c red">+0.000</td><td class="c">&plusmn;0.133 / &plusmn;0.147</td><td class="c red">0.00 SE</td></tr>
      <tr><td class="c">FY13 / FY15</td><td><b>Guatemala</b> (LMIC — twice!)</td><td class="c">10/20 &amp; 11/20</td><td class="c red">+0.000</td><td class="c">&plusmn;0.167 / &plusmn;0.149</td><td class="c red">0.00 SE</td></tr>
      <tr><td class="c">FY2027</td><td><b>Madagascar</b> (LISC) — <i>plus Nicaragua '12 (−0.001, 16/20) &amp; Armenia '17 (−0.002, 14/20)</i></td><td class="c">10 / 22</td><td class="c red">+0.000</td><td class="c">&plusmn;0.160</td><td class="c red">0.00 SE</td></tr>
    </tbody>
  </table>

  <table class="footer"><tr>
    <td>Source: U.S. MCC Scorecard Lab Archives (fy2012.json–fy2027.json; n = 1,377 with published WGI SEs) &middot; White Paper Section 6</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 8: FINDING 3B — 16 CYCLES & MCC ESCAPE HATCH ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Finding 3 (Part B) &middot; 16 Scorecard Cycles &amp; FY2026 Overhaul</td>
    <td style="text-align:right;"><span class="badge">Page 8 of 18</span></td>
  </tr></table>

  <h2>16 Years of Noise—And MCC’s Quiet FY2026 Escape Hatch</h2>
  <p class="lead">The noise trap was not a one-year fluke. Across every single fiscal year from FY2012 through FY2027, roughly one-third to nearly three-fifths of decisive corruption rulings fell inside WGI’s published 90% confidence interval.</p>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f06']}" alt="16 Cycles of MCC Noise">
    <div class="caption"><b>Figure 6:</b> Annual share of decisive MCC Control of Corruption rulings (passes and rejections combined, n = 625) falling inside WGI’s published 90% confidence interval across all 16 scorecard cycles, marking MCC’s FY2026 schema overhaul.</div>
  </div>

  <table class="cols"><tr>
    <td class="card cyan-top">
      <div class="ctitle">MCC’s Quiet Institutional Admission</div>
      In FY2026–FY2027, MCC quietly broke WGI Control of Corruption’s single-point veto by letting countries clear the renamed hurdle via a new <i>Government Accountability</i> indicator—rescuing <b>11 countries in FY2026</b> and <b>12 in FY2027</b>. Even with that escape hatch, <b>100% of remaining pure WGI rejections</b> (<code>2/2</code> in FY26; <code>3/3</code> in FY27) still occurred inside WGI’s published blur.
    </td>
    <td class="card navy-top">
      <div class="ctitle">India’s 16-Year MCC Trajectory</div>
      Grouped as Low Income (<code>FY2012–FY2019</code>), India passed MCC every year (<code>11–16/20</code> indicators; ConCor rising <code>+0.265 &rarr; +0.570</code>). Upon graduating to Lower-Middle Income in FY2020, India missed overall eligibility despite <code>+0.330</code> ConCor, then barely cleared the cliff by <code>+0.030</code> (<code>0.20 SE</code>) in FY2025 before rebounding to <code>+0.210</code> (FY26) and <code>+0.460</code> (FY27).
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Ask This Question</span>
    “Why did U.S. aid rules disqualify nine countries at an exact 0.000—and keep nearly half of all decisive rulings (46.1%–53.4%) inside statistical noise—when requiring the upper 90% bound to sit below zero fixes the trap cleanly?”
  </div>

  <table class="footer"><tr>
    <td>Source: U.S. MCC Scorecard Lab Archives (FY2012–FY2027, 625 decisive rulings) &middot; White Paper Section 6.2</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 9: FINDING 4A — FITCH #1 VARIABLE ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow crimson">Finding 4 (Part A) &middot; Sovereign Credit Ratings (Fitch SRM)</td>
    <td style="text-align:right;"><span class="badge">Page 9 of 18</span></td>
  </tr></table>

  <h2>The Wobbling Credit-Rating Scale: Fitch’s #1 Variable</h2>
  <p class="lead">While MCC governs bilateral grant aid, <b>Fitch Ratings</b> shapes borrowing costs across global bond markets. Under Fitch’s active <b>April 27, 2026 Sovereign Rating Criteria</b>, ratings start with an 18-variable mathematical equation (<code>SRM</code>) where WGI’s perception composite is the single heaviest driver.</p>

  <div class="analogy">
    <strong>Plain-English Analogy &mdash; A Bathroom Scale That Wobbles &plusmn;10 kg:</strong> Imagine stepping onto a scale that swings randomly by &plusmn;10 kilos when a single step decides whether you qualify for a prime low-interest mortgage or get pushed into expensive “junk” debt.
  </div>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f07']}" alt="Fitch April 2026 Sovereign Rating Model Weights">
    <div class="caption"><b>Figure 7:</b> Variable weights inside Fitch Ratings’ active April 27, 2026 Sovereign Rating Model (SRM). WGI’s weight has crept steadily upward from 20.4% (Apr 2020) to 22.0% (Oct 2024) and 22.1% (Sep 2025 / Apr 2026), at +0.079 notches per percentile point.</div>
  </div>

  <table class="cols"><tr>
    <td class="card navy-top">
      <div class="ctitle">38% Exact &middot; 79% Within &plusmn;1</div>
      Fitch’s own disclosure proves the SRM is not merely advisory: <b>38%</b> of final sovereign ratings match the formula output exactly, <b>79%</b> fall within &plusmn;1 notch, and <b>100%</b> sit within &plusmn;3 notches.
    </td>
    <td class="card cobalt-top">
      <div class="ctitle">Exact Notch Math (+0.079)</div>
      Every <b>12.66 WGI percentile points</b> equals <b>1.00 full credit notch</b>; just <b>6.33 points</b> crosses Fitch’s <code>0.50</code>-notch rounding cliff. Across 0–100, WGI spans <b>7.90 notches</b> (nearly half of Fitch’s 16-step scale).
    </td>
    <td class="card crimson-top">
      <div class="ctitle">Why One Notch Moves Billions</div>
      At the <code>BBB−</code> / <code>BB+</code> investment-grade cliff, a one-notch drop triggers forced selling by pension funds and insurers, raises national interest bills, and lowers corporate borrowing ceilings.
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Ask This Question</span>
    “Why does a composite of subjective perception surveys carry 2.40&times; the weight of a nation’s entire public debt—and 13&times; its real economic growth—inside sovereign credit ratings?”
  </div>

  <table class="footer"><tr>
    <td>Source: Fitch Ratings Master Sovereign Rating Criteria (27 Apr 2026, pp. 8, 10, 27) &amp; Interactive SRM Presentation (Feb 2025)</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 10: FINDING 4B — OVER ONE FULL NOTCH OF NOISE ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Finding 4 (Part B) &middot; Direct Empirical Credit Noise (206 Sovereigns)</td>
    <td style="text-align:right;"><span class="badge">Page 10 of 18</span></td>
  </tr></table>

  <h2>Over One Full Notch of Pure Governance Noise Across 206 Nations</h2>
  <p class="lead">Defenders assume averaging all six WGI dimensions cancels out individual measurement errors. It does not—because the <em>exact same providers</em> (EIU, WJP, PRS, BTI) score multiple dimensions for the same country, making errors correlate across pillars.</p>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f08']}" alt="Fitch SRM Direct Empirical Governance Noise">
    <div class="caption"><b>Figure 8:</b> Direct empirical 90% governance noise width (in Fitch SRM rating notches) across 16 major economies, computed directly from 2025 cross-dimension source residuals (r = 0.181 same-provider only to 0.509 full positive)—before even adding WGI’s 5.2%–11.5% LOCF squeeze.</div>
  </div>

  <table class="cols"><tr>
    <td class="card crimson-top">
      <div class="ctitle">52.4%–77.2% &ge; 1 Full Notch</div>
      Even under ultra-conservative Same-Provider-Only covariance (<code>r = 0.181</code>), <b>52.4% (108/206)</b> of sovereigns carry <b>&ge; 1.00 full notch</b> of blur (median <code>1.00n</code>; <code>89.3% &ge; 0.50n</code>). Under Full Positive covariance (<code>r = 0.509</code>), <b>77.2% (159/206)</b> exceed a full notch (median <code>1.35n</code>).
    </td>
    <td class="card navy-top">
      <div class="ctitle">India’s 1.31–1.81n Tightrope</div>
      Rated by Fitch at <code>BBB−</code> Stable (one step above speculative grade), India carries <b>1.31 to 1.81 full notches</b> of pure perception noise—spanning <code>BB+</code> (junk), <code>BBB−</code>, and <code>BBB</code> simultaneously.
    </td>
    <td class="card cobalt-top">
      <div class="ctitle">Fitch’s QO Blind Spot</div>
      Fitch’s April 27, 2026 criteria (p. 10) instruct analysts to check WGI’s published margins of error under the Qualitative Overlay—unaware those published bars assume zero cross-pillar overlap and ignore LOCF compression.
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Ask This Question</span>
    “When Fitch’s #1 quantitative variable wobbles by 1.00 to 1.81 full credit notches from perception noise alone, shouldn’t every sovereign rating report disclose that uncertainty range openly?”
  </div>

  <table class="footer"><tr>
    <td>Source: Phase 5 Check 3 (robustness_check3_fitch_srm_empirical_noise.csv, n = 206) &middot; White Paper Section 7.2</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 11: FINDING 5 — SCALE-SWAP SHOCK ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow crimson">Finding 5 &middot; The WGI 2026 Unit Mismatch</td>
    <td style="text-align:right;"><span class="badge">Page 11 of 18</span></td>
  </tr></table>

  <h2>Celsius Plugged Into a Fahrenheit Rule: The Scale-Swap Shock</h2>
  <p class="lead">WGI 2026 removed traditional empirical percentile ranks (<code>pctrank</code>) from its default Excel download in favor of a tail-compressed <code>0–100</code> absolute score anchored between synthetic bounds nobody reaches—while Fitch’s April 27, 2026 criteria still specifies percentile ranks.</p>

  <div class="analogy">
    <strong>Plain-English Analogy &mdash; Swapping Temperature Units Mid-Exam:</strong> Both Celsius and Fahrenheit work fine on their own. Plugging Celsius readings into a grading formula calibrated for Fahrenheit silently scrambles two-thirds of the class.
  </div>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f09']}" alt="WGI 2026 Scale-Swap Shock">
    <div class="caption"><b>Figure 9:</b> Mechanical Fitch SRM notch distortion across 15 benchmark economies when WGI 2026’s default 0–100 absolute score is substituted into Fitch’s +0.079 percentile-rank equation without re-estimating the regression model (global range: −0.78n to +1.80n).</div>
  </div>

  <table class="cols"><tr>
    <td class="kpi crimson">
      <div class="num">64.6%</div>
      <div class="lbl"><b>133 of 206</b> sovereigns shift past Fitch’s <b>0.50n</b> rounding cliff</div>
    </td>
    <td class="kpi navy">
      <div class="num">35.9%</div>
      <div class="lbl"><b>74 of 206</b> sovereigns shift by a <b>full credit notch (&ge; 1.00n)</b></div>
    </td>
    <td class="kpi cyan">
      <div class="num">1-Column Fix</div>
      <div class="lbl">Shipping <code>pctrank</code> beside <code>0–100</code> in WGI’s Excel fixes this overnight</div>
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag crimson">Operational Hazard</span>
    Tail compression mechanically penalizes AAA/AA sovereigns (Luxembourg <code>−0.65n</code>, Japan <code>−0.64n</code>, Germany <code>−0.46n</code>) while artificially boosting lower- and mid-tier scores (India <code>+0.67n</code>, Brazil <code>+0.89n</code>, Mexico <code>+1.25n</code>, Russia <code>+1.67n</code>, Zimbabwe <code>+1.80n</code>).
  </div>

  <table class="footer"><tr>
    <td>Source: WGI 2026 Default Workbook vs. Fitch April 27, 2026 SRM Criteria (n = 206) &middot; White Paper Section 7.3</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 12: GLOBAL 16-ECONOMY SOVEREIGN DASHBOARD ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Global Sovereign Dashboard &middot; 16 Major Economies</td>
    <td style="text-align:right;"><span class="badge">Page 12 of 18</span></td>
  </tr></table>

  <h2>Who Feels the Wobble Most? 16 Major Economies Side-by-Side</h2>
  <p class="lead">This audit is not about a single nation. Across developed and emerging bond markets alike, governance measurement blur peaks right in the middle of the sovereign credit ladder—where borrowing spreads react most sharply to every notch.</p>

  <table class="data">
    <thead>
      <tr>
        <th>Sovereign Economy</th>
        <th class="c">2025 WGI Rank</th>
        <th class="c">Fitch WGI Pts</th>
        <th class="c">Pub. Indep. 90% CI</th>
        <th class="c">Direct Empirical 90% Wobble</th>
        <th class="c">Scale-Swap Shock</th>
        <th class="c">Pure 2023 Rewrite</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><b>Japan (JPN)</b></td><td class="c">91.1</td><td class="c">7.19n</td><td class="c">0.39n</td><td class="c">0.58 – 0.85n</td><td class="c red">−0.64n</td><td class="c">+0.13n</td></tr>
      <tr><td><b>Germany (DEU)</b></td><td class="c">86.1</td><td class="c">6.80n</td><td class="c">0.42n</td><td class="c">0.69 – 0.93n</td><td class="c">−0.46n</td><td class="c">+0.07n</td></tr>
      <tr><td><b>United Kingdom (GBR)</b></td><td class="c">84.0</td><td class="c">6.64n</td><td class="c">0.50n</td><td class="c">0.69 – 0.93n</td><td class="c">−0.47n</td><td class="c">−0.04n</td></tr>
      <tr><td><b>Poland (POL)</b></td><td class="c">73.0</td><td class="c">5.76n</td><td class="c">0.69n</td><td class="c">1.16 – 1.43n</td><td class="c">−0.22n</td><td class="c">−0.03n</td></tr>
      <tr class="hi-blue"><td><b>United States (USA)</b></td><td class="c">71.0</td><td class="c">5.61n</td><td class="c">0.96n</td><td class="c blue">1.23 – 1.58n</td><td class="c">−0.13n</td><td class="c">−0.08n <i>(23&rarr;25: −0.61n)</i></td></tr>
      <tr><td><b>Hungary (HUN)</b></td><td class="c">58.1</td><td class="c">4.59n</td><td class="c">0.54n</td><td class="c">0.81 – 1.39n</td><td class="c">+0.20n</td><td class="c">−0.16n</td></tr>
      <tr><td><b>South Africa (ZAF)</b></td><td class="c">50.5</td><td class="c">3.99n</td><td class="c">0.89n</td><td class="c">1.08 – 1.50n</td><td class="c">+0.49n</td><td class="c">+0.15n</td></tr>
      <tr class="hi"><td><b>India (IND)</b></td><td class="c"><b>45.5</b></td><td class="c"><b>3.59n</b></td><td class="c">0.77n</td><td class="c red">1.31 – 1.81n</td><td class="c red">+0.67n</td><td class="c red">−0.20n</td></tr>
      <tr><td><b>Viet Nam (VNM)</b></td><td class="c">43.7</td><td class="c">3.46n</td><td class="c">0.81n</td><td class="c">1.20 – 1.70n</td><td class="c">+0.66n</td><td class="c">−0.15n</td></tr>
      <tr><td><b>China (CHN)</b></td><td class="c">43.5</td><td class="c">3.43n</td><td class="c">0.96n</td><td class="c">1.23 – 1.62n</td><td class="c">+0.67n</td><td class="c">+0.05n</td></tr>
      <tr><td><b>Indonesia (IDN)</b></td><td class="c">42.9</td><td class="c">3.39n</td><td class="c">0.85n</td><td class="c">1.20 – 1.66n</td><td class="c">+0.75n</td><td class="c">−0.15n <i>(23&rarr;25: −0.50n)</i></td></tr>
      <tr><td><b>Brazil (BRA)</b></td><td class="c">41.2</td><td class="c">3.25n</td><td class="c">0.85n</td><td class="c">1.20 – 1.70n</td><td class="c">+0.89n</td><td class="c">−0.01n</td></tr>
      <tr><td><b>Philippines (PHL)</b></td><td class="c">40.1</td><td class="c">3.17n</td><td class="c">0.93n</td><td class="c">1.16 – 1.54n</td><td class="c">+0.86n</td><td class="c red">−0.30n</td></tr>
      <tr><td><b>Türkiye (TUR)</b></td><td class="c">31.5</td><td class="c">2.49n</td><td class="c">0.62n</td><td class="c">0.89 – 1.54n</td><td class="c red">+1.14n</td><td class="c">+0.03n</td></tr>
      <tr><td><b>Mexico (MEX)</b></td><td class="c">30.1</td><td class="c">2.38n</td><td class="c">0.66n</td><td class="c">0.93 – 1.50n</td><td class="c red">+1.25n</td><td class="c">−0.03n</td></tr>
      <tr><td><b>Russia (RUS)</b></td><td class="c">16.0</td><td class="c">1.27n</td><td class="c">0.66n</td><td class="c">0.73 – 1.00n</td><td class="c red">+1.67n</td><td class="c blue">+0.34n</td></tr>
    </tbody>
  </table>

  <table class="cols"><tr>
    <td class="card cobalt-top">
      <div class="ctitle">2&times; Wider Blur in Emerging Markets</div>
      Major emerging economies—<b>India (1.31–1.81n)</b>, <b>Viet Nam (1.20–1.70n)</b>, <b>Brazil (1.20–1.70n)</b>, <b>Indonesia (1.20–1.66n)</b>, and <b>China (1.23–1.62n)</b>—absorb roughly twice the governance blur of Japan (<code>0.58–0.85n</code>) or Germany (<code>0.69–0.93n</code>).
    </td>
    <td class="card cyan-top">
      <div class="ctitle">Not Just Emerging Markets: USA −0.61n</div>
      Updating Fitch’s pipeline from WGI 2024 (2023 data) to WGI 2026 (2025 data) moves <b>9 of 199</b> sovereigns by <code>&ge; 0.50n</code>—led among major economies by the <b>United States (−0.61n total)</b> and <b>Indonesia (−0.50n total)</b>.
    </td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Global Takeaway</span>
    Because WGI’s noise band widens sharply wherever outside experts disagree with domestic surveys, middle-tier and politically polarized economies pay the highest statistical volatility penalty in global debt markets.
  </div>

  <table class="footer"><tr>
    <td>Source: WGI 2026 Sovereign Audit White Paper (Table 7.3, v2.1.0 Phase 5 Calibrated)</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 13: FINDING 6A — GLOBAL 2023 VINTAGE ASYMMETRY ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow crimson">Finding 6 (Part A) &middot; Retroactive Vintage Rewriting (n = 199)</td>
    <td style="text-align:right;"><span class="badge">Page 13 of 18</span></td>
  </tr></table>

  <h2>Rewriting Yesterday’s Weather: Regional Vintage Asymmetry</h2>
  <p class="lead">To measure how much WGI’s 2026 formula rewrite moved nations purely on paper, we held the calendar year strictly constant at <b>2023</b> and compared WGI 2024 against WGI 2026 across all 199 matched economies (calibrated to <code>0.03 pp</code> precision).</p>

  <div class="analogy">
    <strong>Plain-English Analogy &mdash; Updating Last Year’s Temperatures:</strong> Imagine opening an updated weather app and seeing it didn’t just change today’s forecast—it nudged Europe’s 2023 temperatures warmer while nudging Asia’s 2023 colder, even though 2023 already happened.
  </div>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f10']}" alt="Global 2023 Pure Vintage Revision">
    <div class="caption"><b>Figure 10:</b> Pure methodological revisions on the identical 2023 calendar year (WGI 2026 minus WGI 2024, expressed in Fitch SRM notches, n = 199). Top: Mean bars and median dots across all 7 World Bank regions. Bottom: Notable tail gainers vs. losers.</div>
  </div>

  <table class="cols"><tr>
    <td class="card navy-top">
      <div class="ctitle">Small Global Median, Sharp Regional Split</div>
      Globally, the 2023 median shift is near zero (<b>−0.017n</b>; only <code>2/199</code> cross <code>&plusmn;0.50n</code>)—proving the rewrite was not a uniform global crash. Yet <b>Europe &amp; Central Asia (+0.063n)</b> and <b>Latin America (+0.041n)</b> rose while <b>East Asia &amp; Pacific (−0.143n)</b> and <b>South Asia (−0.096n mean / −0.135n median)</b> dropped.
    </td>
    <td class="card crimson-top">
      <div class="ctitle">Surprising Authoritarian Tail Gains</div>
      Purely from methodological revisions on 2023, <b>5 of the top 10 global gainers</b> were heavily authoritarian or sanctioned regimes—Turkmenistan (<code>+0.37n</code>), North Korea (<code>+0.36n</code>), Belarus (<code>+0.35n</code>), Russia (<code>+0.34n</code>), and Azerbaijan (<code>+0.33n</code>)—while Gulf, South Asian, and Asia-Pacific states absorbed top losses.
    </td>
  </tr></table>

  <table class="footer"><tr>
    <td>Source: Phase 3C Vintage Audit (WGI 2024 wgidataset.dta vs. WGI 2026 on 2023 overlap, MAE = 0.0298 pp) &middot; White Paper Section 8</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 14: FINDING 6B — INDIA STRESS TEST ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Finding 6 (Part B) &middot; End-to-End India Stress Test</td>
    <td style="text-align:right;"><span class="badge">Page 14 of 18</span></td>
  </tr></table>

  <h2>India: The 2020 Sign Flip &amp; The +0.59-Notch NGO Cluster Drag</h2>
  <p class="lead">Although India’s single-year 2023 rewrite is modest (<code>−0.20n</code>), plotting 2000–2023 exposes a dramatic <b>2020 sign flip</b>: WGI 2026 nudged every benchmark from 2005–2019 <em>upward</em> and 2020–2023 <em>downward</em>—erasing 85% of a decade’s gain without a single real event changing.</p>

  <div class="chart-wrap">
    <img src="data:image/png;base64,{charts['f11']}" alt="India Sign Flip and Counterfactual Ladder">
    <div class="caption"><b>Figure 11:</b> Top: India’s 2000–2023 composite percentile rank across WGI 2024 vs. WGI 2026 showing the exact 2020 sign flip. Bottom: India 2025 Fitch SRM notch shifts under single-source removal (+0.08n), NGO-cluster removal (both Global GE +0.585n and Partial +0.613n), and 4-pillar balanced equal weights (+0.682n).</div>
  </div>

  <table class="data">
    <thead>
      <tr>
        <th class="c">Historical Window</th>
        <th class="c">WGI 2024 Trajectory</th>
        <th class="c">WGI 2026 Rewrite</th>
        <th>Pure Retroactive Swing (Zero Real Events Changed)</th>
      </tr>
    </thead>
    <tbody>
      <tr class="hi"><td class="c"><b>2014 &rarr; 2023</b></td><td class="c">+6.19 pp (+0.49n)</td><td class="c">+0.95 pp (+0.08n)</td><td><span class="red">−5.24 pp (−0.41n)</span> &mdash; erases <b>85%</b> of a decade’s gain</td></tr>
      <tr><td class="c"><b>2016 &rarr; 2023</b></td><td class="c">+2.64 pp (+0.21n)</td><td class="c">−2.97 pp (−0.23n)</td><td><span class="red">−5.61 pp (−0.44n)</span> &mdash; flips positive gain into decline</td></tr>
      <tr><td class="c"><b>2018 &rarr; 2023</b></td><td class="c">+0.76 pp (+0.06n)</td><td class="c">−4.34 pp (−0.34n)</td><td><span class="red">−5.10 pp (−0.40n)</span> &mdash; flips mild rise into sharp drop</td></tr>
      <tr><td class="c"><b>2019 &rarr; 2023</b></td><td class="c">+1.30 pp (+0.10n)</td><td class="c">−3.31 pp (−0.26n)</td><td><span class="red">−4.61 pp (−0.36n)</span> &mdash; flips post-2019 trend negative</td></tr>
    </tbody>
  </table>

  <div class="callout teal">
    <strong>Fair Attribution (No Single Villain):</strong> Removing <b>V-Dem alone</b> moves India only <code>+0.080n</code> (<code>+1.01 pp</code>). The rating-cliff impact operates at the <b>correlated cluster level</b>: removing NGOs globally across all 200 economies simultaneously still lifts India <b>+7.41 pp (+0.585n)</b>—clearing Fitch’s <code>0.50n</code> cliff (<code>BBB− &rarr; BBB</code>).
  </div>

  <table class="footer"><tr>
    <td>Source: Phase 3C Vintage Audit &amp; Phase 5 Check 4 Global General-Equilibrium Counterfactual (n = 200) &middot; White Paper Section 9</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 15: OPEN-SCIENCE RIGOR & DEFENSES TESTED ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Fact-Finding Rigor &middot; Ranking Distortions &amp; Testing Pushback</td>
    <td style="text-align:right;"><span class="badge">Page 15 of 18</span></td>
  </tr></table>

  <h2>Master Hierarchy &amp; Six Institutional Defenses Tested</h2>
  <p class="lead">Before releasing this audit publicly, we ran a five-part <b>Phase 5 econometric stress test</b> on our own initial <code>v2.0.0</code> draft—transparently retiring wider preliminary upper bounds while keeping <code>v2.0.0</code> permanently frozen on GitHub. Here is the verified hierarchy and how six standard institutional defenses hold up.</p>

  <div class="chart-wrap" style="padding:6px 8px;">
    <img src="data:image/png;base64,{charts['f12']}" alt="Master Distortion Hierarchy">
  </div>

  <table class="data">
    <thead>
      <tr>
        <th style="width:36%;">Common Institutional Defense</th>
        <th>Verified Evidence From Official Archives</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><b>1. “WGI prints 90% error bars and warns against over-reading small gaps.”</b></td>
        <td>Published bars remain <b>18%–29% too narrow</b> (off-diag + LOCF), <i>and</i> binding users ignore the warning: <b>72.0%</b> of MCC rejections happened inside WGI’s <i>own</i> published blur, while Fitch feeds point estimates linearly into its SRM.</td>
      </tr>
      <tr>
        <td><b>2. “Fitch’s human rating committee adjusts for WGI’s statistical noise.”</b></td>
        <td>Fitch’s April 27, 2026 criteria (p. 10) rely on WGI’s <i>understated</i> margins of error to guide Qualitative Overlay adjustments—while <b>38%</b> of final ratings match SRM exactly and <b>79%</b> stay within <code>&plusmn;1</code> notch.</td>
      </tr>
      <tr>
        <td><b>3. “WGI 2026 proved equal weighting correlates at 0.97+.”</b></td>
        <td>Correlating extreme tails on an expert-anchored baseline masks mid-table churn. Standardized equal weights shift global VA top-5% ranks by <b>63.2 pp</b> (<code>r_pct = 0.632</code>) and lift India across all 6 dimensions (<code>+0.64n–+0.68n</code>).</td>
      </tr>
      <tr>
        <td><b>4. “Excluding NGOs cherry-picks favorable sources for India.”</b></td>
        <td>We report both the minimal single-source effect (<code>No V-Dem = +0.080n</code>) and cluster effect (<code>+0.585n</code> Global GE) beside balanced equal weights (<code>+0.682n</code>). NGOs aren’t illegitimate—handing them <b>73.9%</b> vs. <b>0.6%</b> for surveys is.</td>
      </tr>
      <tr>
        <td><b>5. “WGI 2026’s 0–100 score is better for tracking absolute progress.”</b></td>
        <td>Reasonable on its own—which makes the Scale-Swap warning urgent. Until Fitch re-estimates its model on 0–100 scores, plugging WGI’s default column into <code>+0.079</code> distorts <b>64.6%</b> of sovereigns by <code>&ge; 0.50n</code>.</td>
      </tr>
      <tr>
        <td><b>6. “Pure 2023 vintage shifts are tiny on average (−0.017n).”</b></td>
        <td>Confirmed openly on Page 13! The substantive risk is <i>trajectory rewriting</i>: shifting 2005–19 upward and 2020–23 downward erases <b>85%</b> of India’s decade gain on paper without a single real event changing.</td>
      </tr>
    </tbody>
  </table>

  <table class="footer"><tr>
    <td>Source: WGI 2026 Sovereign Audit White Paper (Section 10 &amp; docs/ERRATUM_AND_ROBUSTNESS_v2.1.md)</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 16: SIX PRACTICAL REFORMS ==================== -->
<section class="page">
  <table class="topbar"><tr>
    <td class="eyebrow">Constructive Reform Blueprint &middot; Six Practical Fixes</td>
    <td style="text-align:right;"><span class="badge">Page 16 of 18</span></td>
  </tr></table>

  <h2>Six Practical Fixes: Repairing the Yardstick</h2>
  <p class="lead">This fact-finding mission is a constructive engineering blueprint—not a call to stop measuring governance. Six straightforward, technically feasible upgrades across the World Bank, U.S. MCC, and Fitch Ratings would immediately make global governance pipelines far more honest, stable, and fair.</p>

  <table class="reform-row"><tr>
    <td class="rnum">1</td>
    <td><b>Publish Correlated-Error &amp; Non-LOCF Margins + Cap Source Clusters</b> <span class="rtag">World Bank WGI</span><br>
    Replace WGI’s diagonal independence shortcut with a block-correlated residual covariance estimator, publish non-recycled (<code>non-LOCF</code>) margins of error beside imputed SEs, and cap any single institutional pillar so nationally representative citizen and business surveys can never be crushed below 1%.</td>
  </tr></table>

  <table class="reform-row"><tr>
    <td class="rnum">2</td>
    <td><b>Enforce a Statistical Buffer on Statutory Aid Cliffs</b> <span class="rtag">U.S. MCC</span><br>
    Retire razor-sharp <code>&gt; 0.00</code> binary vetoes on noisy perception composites. Require a country’s <em>upper</em> 90% correlated-error bound to sit clearly below the income-peer median before triggering disqualification, and codify MCC’s FY2026 multi-indicator escape hatch into permanent policy.</td>
  </tr></table>

  <table class="reform-row"><tr>
    <td class="rnum">3</td>
    <td><b>Disclose Credit-Model Governance Blur &amp; Separate State Capacity</b> <span class="rtag">Fitch Ratings</span><br>
    Clarify publicly whether Fitch’s active April 2026 SRM ingests recomputed WGI 2026 empirical percentile ranks or 0–100 absolute scores, publish correlated-error notch ranges in sovereign rating commentaries, and decouple objective state-capacity pillars (<code>GE</code>, <code>RQ</code>) from correlated political-advocacy indices (<code>VA</code>).</td>
  </tr></table>

  <table class="reform-row"><tr>
    <td class="rnum">4</td>
    <td><b>Restore Percentile-Rank Parity in Default Downloads</b> <span class="rtag">World Bank WGI</span><br>
    Ship empirical percentile ranks (<code>pctrank</code>) right beside <code>0–100</code> absolute governance scores inside the default <code>wgidataset_with_sourcedata-2026.xlsx</code> workbook—eliminating silent Scale-Swap errors across financial and ESG pipelines overnight.</td>
  </tr></table>

  <table class="reform-row"><tr>
    <td class="rnum">5</td>
    <td><b>Adopt 3-Year Historical Vintage Freezes &amp; Version-Diff Logs</b> <span class="rtag">World Bank WGI</span><br>
    Lock historical governance estimates outside a rolling 3-year lookback window and publish automated revision logs separating newly arriving source data from methodological rescaling—preventing decade-long national trajectories from silently inverting retroactively.</td>
  </tr></table>

  <table class="reform-row"><tr>
    <td class="rnum">6</td>
    <td><b>Print Equal-Weight Sensitivity Benchmarks Side-by-Side</b> <span class="rtag">World Bank &amp; Analysts</span><br>
    Display an equal-weighted source-pillar benchmark beside every UCM score so finance ministries, bondholders, rating committees, journalists, and citizens immediately spot high-divergence dimensions where outside panels and domestic surveys disagree sharply.</td>
  </tr></table>

  <div class="dark-banner">
    <span class="tag">Core Principle</span>
    Good governance measurement earns public trust when it shows its work honestly—publishing real margins of error, balancing every source pillar fairly, and keeping historical yardsticks stable.
  </div>

  <table class="footer"><tr>
    <td>Source: WGI 2026 Sovereign Audit White Paper (Section 11, Constructive Reform Agenda)</td>
    <td style="text-align:right;">mutursprache.de &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 17: READER PLAYBOOK, GLOSSARY & OPEN SCIENCE ==================== -->
<section class="page last-content">
  <table class="topbar"><tr>
    <td class="eyebrow">Reader Playbook &middot; Credible Sharing, Glossary &amp; Open Verification</td>
    <td style="text-align:right;"><span class="badge">Page 17 of 18</span></td>
  </tr></table>

  <h2>How to Share This Fairly—Plus Plain-English Glossary</h2>
  <p class="lead">Methodological criticism is strongest when it stays 100% inside what official public files prove. Use the 3-step test, verified sharing ledger, and everyday glossary below whenever reading governance scores, credit-rating headlines, or foreign-aid scorecards.</p>

  <div class="chart-wrap" style="padding:5px 7px; margin:6px 0 8px 0;">
    <img src="data:image/png;base64,{charts['f13']}" alt="3-Step Reader Litmus Test">
  </div>

  <table class="cols" style="margin:6px -9px;"><tr>
    <td class="card cobalt-top">
      <div class="ctitle" style="color:{COBALT};">You CAN Say This (100% Verified in Official Files)</div>
      <ul class="clean">
        <li><b>Fitch’s #1 input wobbles by over a full notch:</b> WGI carries <code>22.1%</code> weight (<code>2.40&times;</code> Gross Debt), yet empirical noise spans <code>1.00–1.35n</code> median globally (<code>1.31–1.81n</code> for India).</li>
        <li><b>72.0% of MCC corruption blocks fell inside WGI’s own blur:</b> <code>108/150</code> sat inside WGI’s published 90% CI (<code>76%–81%</code> calibrated), including <b>9 nations</b> blocked at exact <code>0.000</code>.</li>
        <li><b>Surveys muted to 0.6%:</b> In India VA, NGOs &amp; risk desks hold <code>99.4%</code>; equal weights shift global VA top-5% ranks by <code>63.2 pp</code> and lift India on all 6 dimensions.</li>
        <li><b>85% of a decade erased on paper:</b> WGI 2026’s 2020 sign flip cut India’s 2014–23 gain from <code>+6.19</code> to <code>+0.95 pp</code> despite a tiny <code>−0.017n</code> global 2023 median.</li>
      </ul>
    </td>
    <td class="card crimson-top">
      <div class="ctitle" style="color:{CRIMSON_DARK};">Do NOT Say This (Not Supported by the Files)</div>
      <ul class="clean">
        <li><b>Do not claim secret orders or hand-rigged scores:</b> Every distortion arises from documented mathematical choices (inverse-variance squaring, independence shortcuts, binary cliffs).</li>
        <li><b>Do not blame V-Dem alone:</b> Excluding V-Dem lifts India by only <code>+0.080n</code>; the leverage operates at the correlated NGO cluster level (<code>+0.585n</code> Global GE).</li>
        <li><b>Do not claim “governance doesn’t matter”:</b> Separating noisy global metrics from genuine domestic reform debates is what earns credibility with scholars, investors, and citizens.</li>
        <li><b>Do not cite retired v2.0 upper bounds:</b> Always cite Phase 5 calibrated <code>v2.1.0</code> numbers (<code>1.08&times;–1.29&times;</code> SEs; <code>1.00–1.35n</code> median Fitch noise)—never <code>1.44&times;–1.62&times;</code> or <code>1.80–2.18n</code>.</li>
      </ul>
    </td>
  </tr></table>

  <table class="data" style="margin-top:6px;">
    <thead>
      <tr>
        <th style="width:27%;">Plain-English Term</th>
        <th>What It Means in Everyday Language</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><b>UCM Precision Weighting</b></td><td>WGI’s formula that rewards sources for agreeing closely with each other—accidentally turning echoing expert panels into megaphones.</td></tr>
      <tr><td><b>Margin of Error (90% CI)</b></td><td>The “blur zone” around a score where a country’s true position likely sits (9 times out of 10).</td></tr>
      <tr><td><b>Carry-Forward (LOCF)</b></td><td>Reusing an older survey when a fresh poll is missing, shrinking published error bars artificially by 5.2%–11.5%.</td></tr>
      <tr><td><b>Rating Notch (<code>n</code>)</b></td><td>One step on Fitch’s sovereign credit ladder (e.g., <code>BBB−</code> to <code>BBB</code> or <code>BB+</code>). Half a notch (<code>0.50n</code>) flips the rounded rating.</td></tr>
      <tr><td><b>Scale-Swap Shock</b></td><td>Distortion caused by plugging WGI 2026’s tail-squeezed <code>0–100</code> score into Fitch’s equation calibrated for evenly spaced percentile ranks.</td></tr>
      <tr><td><b>Global General Equilibrium</b></td><td>Testing a rule change when all 200 economies re-rank simultaneously—rather than holding the rest of the world artificially frozen.</td></tr>
    </tbody>
  </table>

  <div class="callout" style="margin-top:7px; padding:7px 11px; font-size:10.1px;">
    <strong>100% Open Science &mdash; Verify Every Number Yourself:</strong> Full 23-page White Paper (v2.1), Phase 5 Erratum, 12 Python replication scripts, 34 CSV tables, and SHA-256 checksums are archived under <b>CC BY-SA 4.0</b> at <code>github.com/ruralhuman/wgi-sovereign-audit</code> &middot; <code>mutursprache.de</code> (ISSN 3056-6541).
  </div>

  <table class="footer"><tr>
    <td>Ajay Kumar (with Google Gemini Neon) &middot; WGI 2026 Sovereign Audit Visual Companion</td>
    <td style="text-align:right;">December 2026 &middot; CC BY-SA 4.0</td>
  </tr></table>
</section>

<!-- ==================== PAGE 18: FULL-BLEED CLOSING BACK COVER ==================== -->
<section class="backcover-page">
  <img class="full-bleed-bg" src="{back_cover_uri}" alt="Abstract Institutional Blue Back Cover — Toward Measured Equilibrium">
  <div class="back-content">
    <div class="back-eyebrow">WGI 2026 Sovereign Audit &middot; Closing Note</div>
    <div class="back-quote">“Governance is too important to be reduced to a wobbling score—and sovereign credit and global aid deserve honest error bars, balanced voices, and transparent math.”</div>
    <div class="back-rule"></div>
    <p class="back-summary">Every chart, table, and percentage in this guide is reproduced directly from official public archives of the World Bank (WGI 2024 &amp; WGI 2026), the U.S. Millennium Challenge Corporation (FY2012–FY2027), and Fitch Ratings (2020–2026). All Python replication scripts, white papers, Phase 5 robustness errata, and cryptographic SHA-256 verification hashes are openly archived for journalists, investors, policymakers, and citizens to inspect independently.</p>

    <table class="back-meta-table"><tr>
      <td class="back-meta-card">
        <div class="k">Author &amp; Publication</div>
        <div class="v"><b>Ajay Kumar</b><br>(with Google Gemini Neon)<br>mutursprache.de &middot; Münster<br>ISSN 3056-6541</div>
      </td>
      <td class="back-meta-card cobalt">
        <div class="k">Open-Science Archive</div>
        <div class="v"><b>GitHub (v2.1.0)</b><br><a href="{REPO_URL}">ruralhuman/wgi-sovereign-audit</a><br>SHA-256 Verified<br>Zero Proprietary Data</div>
      </td>
      <td class="back-meta-card cyan">
        <div class="k">Edition &amp; License</div>
        <div class="v"><b>Illustrated Guide (18 pp.)</b><br>December 2026<br>World Bank Blue Edition<br>Creative Commons <b>CC BY-SA 4.0</b></div>
      </td>
    </tr></table>
  </div>
</section>

</body>
</html>
"""


# ---------------------------------------------------------------------------
# PDF RENDERER + PRIVACY / PAGE-INTEGRITY VERIFICATION
# ---------------------------------------------------------------------------
FORBIDDEN_PATTERNS = [
    r"/Volumes/",
    r"/Users/",
    r"file://",
    r"4tbSuperDrive",
    r"r3dhuman",
    r"kaal-bhairav",
]


def render_pdf(html_str: str, html_path: Optional[Path], pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    if html_path is not None:
        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(html_str, encoding="utf-8")
        print(f"[OK] Saved HTML preview: {html_path.name}")

    try:
        import weasyprint  # type: ignore
        weasyprint.HTML(string=html_str).write_pdf(str(pdf_path))
        print(f"[OK] Generated {pdf_path.name} via WeasyPrint ({pdf_path.stat().st_size:,} bytes)")
        return
    except Exception as exc:
        print(f"[WARN] WeasyPrint unavailable ({exc}); trying headless Chrome/Brave...")

    tmp_html = html_path if html_path is not None else pdf_path.with_suffix(".tmp.html")
    tmp_html.write_text(html_str, encoding="utf-8")
    for browser in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
    ):
        if browser and Path(browser).exists():
            cmd = [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_path.resolve()}",
                tmp_html.resolve().as_uri(),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0 and pdf_path.exists():
                print(f"[OK] Generated {pdf_path.name} via {Path(browser).name} ({pdf_path.stat().st_size:,} bytes)")
                if html_path is None:
                    tmp_html.unlink(missing_ok=True)
                return

    raise RuntimeError("Neither WeasyPrint nor Chrome/Brave succeeded in generating the PDF.")


def verify_pdf(pdf_path: Path) -> None:
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    n_pages = len(reader.pages)
    min_chars = 10**9
    leaks: list[str] = []

    meta_str = str(reader.metadata or "")
    for pat in FORBIDDEN_PATTERNS:
        if re.search(pat, meta_str, flags=re.IGNORECASE):
            leaks.append(f"metadata matches {pat}")

    for idx, page in enumerate(reader.pages, start=1):
        txt = (page.extract_text() or "").strip()
        min_chars = min(min_chars, len(txt))
        for pat in FORBIDDEN_PATTERNS:
            if re.search(pat, txt, flags=re.IGNORECASE):
                leaks.append(f"page {idx} text matches {pat}")
        for ref in page.get("/Annots") or []:
            act = ref.get_object().get("/A")
            if act and "/URI" in act:
                uri = str(act["/URI"])
                for pat in FORBIDDEN_PATTERNS:
                    if re.search(pat, uri, flags=re.IGNORECASE):
                        leaks.append(f"page {idx} URI matches {pat}: {uri}")

    print(f"[PASS] Verified PDF: {pdf_path.name} ({n_pages} pages, min_page_chars={min_chars})")
    if n_pages != 18:
        print(f"[WARN] Expected 18 pages, rendered {n_pages} pages — please inspect page breaks.")
    if min_chars < 150:
        raise RuntimeError(f"Detected sparse/blank page (min_page_chars={min_chars}).")
    if leaks:
        raise RuntimeError("Privacy/URI leak check failed:\n  - " + "\n  - ".join(leaks))
    print("[PASS] Zero private filepaths, local usernames, or file:// URIs in PDF text, metadata & links.")


def main() -> int:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Build the 18-page Wobbling Yardstick WGI 2026 Visual Guide (World Bank Blue Edition)."
    )
    parser.add_argument("--repo-root", type=Path, default=default_root, help="Path to wgi-sovereign-audit repo root.")
    parser.add_argument("--front-cover", type=Path, default=None, help="Path to front cover artwork (JPG/PNG).")
    parser.add_argument("--back-cover", type=Path, default=None, help="Path to back cover artwork (JPG/PNG).")
    parser.add_argument("--output", type=Path, default=None, help="Output PDF path.")
    parser.add_argument("--save-html", action="store_true", help="Also save rendered HTML preview to docs/.")
    args = parser.parse_args()

    repo = args.repo_root.resolve()
    out_pdf = (
        args.output.resolve()
        if args.output
        else repo / "releases" / "The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide_mutursprache-v2.1.pdf"
    )
    out_html = (
        repo / "docs" / "The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide.html"
        if args.save_html
        else None
    )

    front_uri = load_cover_data_uri(
        args.front_cover,
        repo,
        [
            "figures/wgi_cover_front_wb_blue.jpg",
            "figures/wgi_cover_front_wb_blue.jpeg",
            "figures/wgi_cover_front_wb_blue.png",
            "figures/wgi_cover_front.jpg",
            "figures/wgi_cover_front.png",
        ],
        is_back=False,
    )
    back_uri = load_cover_data_uri(
        args.back_cover,
        repo,
        [
            "figures/wgi_cover_back_wb_blue.jpg",
            "figures/wgi_cover_back_wb_blue.jpeg",
            "figures/wgi_cover_back_wb_blue.png",
            "figures/wgi_cover_back.jpg",
            "figures/wgi_cover_back.png",
        ],
        is_back=True,
    )

    print("[INFO] Rendering 13 bespoke 220-DPI World Bank Blue visual charts...")
    charts = {
        "f01": fig01_invisible_pipeline(),
        "f02": fig02_india_va_microphones(),
        "f03": fig03_equal_weight_illusion(),
        "f04": fig04_se_inflation(),
        "f05": fig05_mcc_150_rejections(),
        "f06": fig06_mcc_16_cycles(),
        "f07": fig07_fitch_weights(),
        "f08": fig08_fitch_empirical_noise(),
        "f09": fig09_scale_swap_shock(),
        "f10": fig10_global_vintage_2023(),
        "f11": fig11_india_sign_flip_and_ladder(),
        "f12": fig12_distortion_hierarchy(),
        "f13": fig13_three_question_litmus(),
    }

    html_str = build_html(charts, front_uri, back_uri)
    render_pdf(html_str, out_html, out_pdf)
    verify_pdf(out_pdf)
    return 0


if __name__ == "__main__":
    sys.exit(main())
