#!/usr/bin/env python3
"""
WGI 2026 Sovereign Audit — Complete Companion Publication & Repo Suite Builder (v2.0)

Brings `wgi-sovereign-audit` to full publication parity with the V-Dem Audit Trilogy (v1.3.3)
in a single reproducible run:
  1. Six WhatsApp-ready / Appendix A Infographic Cards (300-DPI PNG + PDF):
       figures/wgi_card_01.png ... figures/wgi_card_06.png
  2. Twelve-Page Magazine-Style Visual Explainer Guide (WhatsApp & General Readers):
       releases/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf
       docs/WGI_2026_Visual_Explainer_Magazine.html
  3. Seven-Page Standalone Figure Explainers Companion (Non-Expert Chart Walkthroughs):
       releases/WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf
       docs/figure-explainers.md
  4. Full Open-Science Repository Markup & Governance Docs:
       REPLICATION.md, CITATION.cff, requirements.txt, figures/README.md,
       README.md (upgraded with badges, release table & Visual Gallery), RELEASE_NOTES.md

Strict DejaVu font stack guarantees zero Adobe Acrobat font-extraction errors.

Usage:
    cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
    pip install pypdfium2 markdown weasyprint
    python3 scripts/build_wgi_companion_suite.py
"""
from __future__ import annotations

import base64
import shutil
import subprocess
from pathlib import Path
import markdown
import weasyprint

ROOT = Path(".")
FIG_DIR = ROOT / "figures"
DOCS_DIR = ROOT / "docs"
REL_DIR = ROOT / "releases"

FIG_DIR.mkdir(exist_ok=True)
DOCS_DIR.mkdir(exist_ok=True)
REL_DIR.mkdir(exist_ok=True)


# ---------------------------------------------------------------------------
# Helpers: Base64 Image Embedding & PDF -> 300-DPI PNG Rasterizer
# ---------------------------------------------------------------------------
def b64_img(path: Path) -> str:
    if not path.exists():
        return ""
    return f"../figures/{path.name}"


def render_pdf_page_to_png(pdf_path: Path, png_path: Path, dpi: int = 300) -> bool:
    """Convert a 1-page PDF to crisp 300-DPI PNG using pypdfium2, pdftoppm, or macOS sips."""
    try:
        import pypdfium2 as pdfium
        doc = pdfium.PdfDocument(str(pdf_path))
        page = doc[0]
        pil_img = page.render(scale=dpi / 72.0).to_pil()
        pil_img.save(str(png_path), format="PNG", dpi=(dpi, dpi))
        doc.close()
        return True
    except Exception:
        pass

    if shutil.which("pdftoppm"):
        stem = str(png_path.with_suffix(""))
        r = subprocess.run(
            ["pdftoppm", "-png", "-r", str(dpi), "-singlefile", str(pdf_path), stem],
            capture_output=True, text=True
        )
        if r.returncode == 0 and png_path.exists():
            return True

    if shutil.which("sips"):
        r = subprocess.run(
            ["sips", "-s", "format", "png", str(pdf_path), "--out", str(png_path)],
            capture_output=True, text=True
        )
        if r.returncode == 0 and png_path.exists():
            return True

    return False


# ---------------------------------------------------------------------------
# PART 1: SIX WHATSAPP / APPENDIX A INFOGRAPHIC CARDS (V-Dem WP3 Card Style)
# ---------------------------------------------------------------------------
CARD_CSS = r"""
@page { size: 1080px 1020px; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1080px;
  height: 1020px;
  background: #F8FAFC;
  font-family: "DejaVu Sans", Arial, sans-serif;
  color: #1E293B;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.hero {
  background: #102848;
  color: #FFFFFF;
  padding: 28px 38px 24px 38px;
  border-bottom: 6px solid #B83A2D;
}
.hero-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.kicker {
  font-size: 13px;
  font-weight: bold;
  letter-spacing: 0.08em;
  color: #CBD5E1;
  text-transform: uppercase;
}
.brand-pill {
  background: #1E3A5F;
  border: 1px solid #3B5B84;
  color: #E2E8F0;
  font-size: 13px;
  font-weight: bold;
  padding: 5px 14px;
  border-radius: 999px;
}
.hero h1 {
  font-size: 36px;
  line-height: 1.15;
  font-weight: 700;
  margin-bottom: 10px;
}
.hl { color: #F87171; }
.hero-sub {
  font-size: 15.5px;
  line-height: 1.38;
  color: #CBD5E1;
}
.content {
  padding: 22px 38px 16px 38px;
  flex: 1;
}
.step-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 10px;
  margin-top: 14px;
}
.step-row:first-child { margin-top: 0; }
.step-badge {
  background: #18345C;
  color: #FFFFFF;
  font-size: 11.5px;
  font-weight: bold;
  padding: 3px 10px;
  border-radius: 4px;
  letter-spacing: 0.05em;
}
.step-title {
  font-size: 13px;
  font-weight: bold;
  color: #18345C;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.two-col {
  display: flex;
  gap: 16px;
  margin-bottom: 6px;
}
.cmp-card {
  flex: 1;
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-top: 4px solid #15803D;
  border-radius: 8px;
  padding: 14px 16px;
}
.cmp-card.red { border-top-color: #B83A2D; }
.cmp-card.amber { border-top-color: #D97706; }
.cmp-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}
.tag {
  font-size: 11px;
  font-weight: bold;
  padding: 3px 8px;
  border-radius: 4px;
  text-transform: uppercase;
  background: #DCFCE7;
  color: #166534;
}
.cmp-card.red .tag { background: #FEE2E2; color: #991B1B; }
.cmp-card.amber .tag { background: #FEF3C7; color: #92400E; }
.cmp-stat {
  font-size: 13px;
  font-weight: bold;
  color: #15803D;
}
.cmp-card.red .cmp-stat { color: #B83A2D; }
.cmp-card.amber .cmp-stat { color: #B45309; }
.cmp-body {
  font-size: 13.5px;
  line-height: 1.44;
  color: #334155;
}
.bars-box {
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 8px;
  padding: 14px 18px;
  margin-bottom: 6px;
}
.bar-item { margin-bottom: 11px; }
.bar-item:last-child { margin-bottom: 0; }
.bar-labels {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  font-weight: bold;
  margin-bottom: 5px;
}
.bar-left { color: #1E293B; }
.bar-right { color: #B83A2D; }
.bar-right.teal { color: #0F766E; }
.bar-right.amber { color: #B45309; }
.bar-right.navy { color: #18345C; }
.bar-track {
  width: 100%;
  height: 16px;
  background: #E2E8F0;
  border-radius: 5px;
  overflow: hidden;
}
.bar-fill {
  height: 100%;
  border-radius: 5px;
  background: #B83A2D;
}
.bar-fill.teal { background: #0F766E; }
.bar-fill.amber { background: #D97706; }
.bar-fill.navy { background: #18345C; }
.three-col {
  display: flex;
  gap: 14px;
  margin-bottom: 14px;
}
.kpi-card {
  flex: 1;
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-top: 4px solid #18345C;
  border-radius: 8px;
  padding: 12px 14px;
}
.kpi-card.red { border-top-color: #B83A2D; }
.kpi-card.amber { border-top-color: #D97706; }
.kpi-card.teal { border-top-color: #0F766E; }
.kpi-kicker {
  font-size: 10.5px;
  font-weight: bold;
  letter-spacing: 0.05em;
  color: #64748B;
  text-transform: uppercase;
}
.kpi-sub {
  font-size: 12.5px;
  font-weight: bold;
  color: #1E293B;
  margin: 2px 0 4px 0;
}
.kpi-val {
  font-size: 26px;
  font-weight: 700;
  color: #18345C;
  margin-bottom: 5px;
}
.kpi-card.red .kpi-val { color: #B83A2D; }
.kpi-card.amber .kpi-val { color: #B45309; }
.kpi-card.teal .kpi-val { color: #0F766E; }
.kpi-desc {
  font-size: 12.2px;
  line-height: 1.38;
  color: #475569;
}
.takeaway {
  background: #102848;
  color: #FFFFFF;
  border-radius: 8px;
  padding: 13px 18px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.takeaway-pill {
  background: #B83A2D;
  color: #FFFFFF;
  font-size: 11.5px;
  font-weight: bold;
  padding: 6px 12px;
  border-radius: 5px;
  text-transform: uppercase;
  white-space: nowrap;
}
.takeaway-pill.amber { background: #D97706; }
.takeaway-text {
  font-size: 13.5px;
  line-height: 1.38;
  color: #F1F5F9;
}
.footer {
  padding: 10px 38px 14px 38px;
  border-top: 1px solid #CBD5E1;
  display: flex;
  justify-content: space-between;
  font-size: 11.5px;
  color: #475569;
  background: #FFFFFF;
}
"""

CARDS_DATA = [
    {
        "num": "01",
        "title_html": 'The <span class="hl">Echo-Chamber</span> Microphone',
        "subtitle": "WGI’s math rewards tightly agreeing Western NGOs and risk desks—muting nationally representative citizen surveys to 0.6%.",
        "step1_title": "HOW WGI ASSIGNS WEIGHTS VS. WHAT ACTUALLY HAPPENED IN INDIA (2025)",
        "left_cls": "",
        "left_tag": "CITIZEN & FIRM SURVEYS",
        "left_stat": "0.6% Weight (+2.52 Signal)",
        "left_body": "Gallup World Poll (+2.60) and IMD Competitiveness (+2.45) capture lived citizen and business experience in India—yet WGI’s UCM math crushes their combined Voice &amp; Accountability weight to <strong>0.59%</strong>.",
        "right_cls": "red",
        "right_tag": "NGO & COMMERCIAL EXPERTS",
        "right_stat": "99.4% Weight (Echo Cluster)",
        "right_body": "Because Western NGOs (73.9%) and commercial risk desks (25.5%) correlate tightly with one another, UCM mistakes mutual agreement for accuracy—handing WJP <strong>63.8×</strong> the weight of Gallup.",
        "step2_title": "SHARE OF EFFECTIVE UCM WEIGHT HELD BY EXPERT & COMMERCIAL PANELS (INDIA 2025)",
        "bars": [
            ("Voice & Accountability (73.9% NGO + 25.5% Commercial)", "99.4% Expert / 0.6% Survey", 99.4, ""),
            ("Political Stability (34.0% NGO + 60.3% Commercial)", "94.3% Expert / 5.7% Survey", 94.3, ""),
            ("Rule of Law (43.6% NGO + 42.9% Commercial)", "86.4% Expert / 12.6% Survey", 86.4, "amber"),
            ("Control of Corruption (39.5% NGO + 37.5% Commercial)", "77.0% Expert / 19.0% Survey", 77.0, "navy"),
        ],
        "step3_title": "VERIFIED CHECKSUMS WHEN REPLACING UCM WEIGHTS WITH EQUAL WEIGHTS (2025)",
        "kpis": [
            ("red", "GLOBAL P95 SHIFT", "Voice & Accountability", "62.9 pp", "Global rank correlation between UCM and equal weights collapses to r = 0.05."),
            ("teal", "INDIA EQUAL-WEIGHT GAIN", "All 6 Dimensions Rise", "+8.01 pp", "Equivalent to +0.63 Fitch SRM notches (RQ +15.5, VA +12.0, PV +9.8 pp)."),
            ("amber", "SINGLE-SOURCE DOMINANCE", "Rule of Law (WJP)", "28.6% Wt.", "One NGO (WJP, −0.49) outweighs commercial (+0.26) &amp; survey (+0.11) averages."),
        ],
        "pill_cls": "",
        "pill": "PRECISION ILLUSION",
        "takeaway": "UCM cannot see true governance—it measures consensus among sources. Tightly correlated NGOs win the megaphone while citizen surveys get muted.",
        "source": "World Bank WGI 2026 Reproducibility Package (2025 cross-section, n = 208–215)",
    },
    {
        "num": "02",
        "title_html": 'The <span class="hl">Shrinking</span> Margin of Error',
        "subtitle": "WGI assumes its 35 sources make completely independent mistakes. Auditing real residuals proves true error bars are 44%–62% wider.",
        "step1_title": "WHAT WGI’S FORMULA ASSUMES VS. WHAT THE 2025 RESIDUALS PROVE",
        "left_cls": "",
        "left_tag": "WGI PUBLISHED FORMULA",
        "left_stat": "Assumes Zero Error Correlation",
        "left_body": "WGI Annex 4 assumes <strong>Cov(ε<sub>k</sub>, ε<sub>m</sub>) = 0</strong> across every source pair—treating 12 overlapping expert assessments like 12 independent lab thermometers and shrinking error bars automatically.",
        "right_cls": "red",
        "right_tag": "EMPIRICAL RESIDUAL AUDIT",
        "right_stat": "+44% to +62% Understated",
        "right_body": "Real UCM residuals correlate strongly within clusters (WCY–GCS +0.49, PIA–IFD +0.40) and split across clusters (WMO–WCY −0.50, WJP–PIA −0.47)—inflating true SEs by <strong>1.44× to 1.62×</strong>.",
        "step2_title": "TRUE CORRELATED-ERROR SE INFLATION OVER WGI PUBLISHED SE BY DIMENSION (2025)",
        "bars": [
            ("Voice & Accountability (VA) — Plus 10.8% LOCF Compression", "+61.7% (1.62× Published SE)", 92, ""),
            ("Rule of Law (RL) — Plus 5.2% LOCF Compression", "+60.8% (1.61× Published SE)", 90, ""),
            ("Government Effectiveness (GE) & Regulatory Quality (RQ)", "+59.4% / +59.2% (1.59×)", 88, "amber"),
            ("Control of Corruption (CC) & Political Stability (PV)", "+57.8% (1.58×) / +44.0% (1.44×)", 84, "navy"),
        ],
        "step3_title": "THREE COMPOUNDING SOURCES OF FALSE PRECISION IN WGI 2026",
        "kpis": [
            ("red", "CORRELATED ERRORS", "Quadratic Covariance", "1.44×–1.62×", "True SEs are ~50%–62% wider across 5 of 6 dimensions once covariance is included."),
            ("amber", "STALE CARRY-FORWARD", "Admitted by World Bank", "+5% to +12%", "WGI 2026 Sec. 5.3 admits LOCF imputation shrinks 2025 SEs by 5.2%–11.5%."),
            ("navy", "CROSS-DIM CORRELATION", "2025 Global Panel", "r = 0.819", "Averaging all 6 dimensions inside Fitch’s SRM does NOT cancel out shared noise."),
        ],
        "pill_cls": "",
        "pill": "BROKEN ERROR BARS",
        "takeaway": "Counting ten copies of the same newspaper does not create ten independent facts. WGI’s published 90% intervals materially understate real governance uncertainty.",
        "source": "Author UCM Residual Covariance Audit on WGI 2026 Source Panel & WGI 2026 Methodology (p. 20)",
    },
    {
        "num": "03",
        "title_html": 'The <span class="hl">Aid Grant</span> Cliff (MCC FY12–FY27)',
        "subtitle": "For 16 years, U.S. MCC disqualified nations on WGI Control of Corruption—yet 72% of rejections (89% true) fell inside WGI’s own noise band.",
        "step1_title": "HOW A STATUTORY HARD HURDLE TURNS NOISE INTO A $500M VETO",
        "left_cls": "amber",
        "left_tag": "THE HARD HURDLE RULE",
        "left_stat": "Pass Strictly > 0.00",
        "left_body": "Under 22 USC §7706, passing WGI Control of Corruption above the peer median (> 0.00) was an unappealable pass/fail gate—even if a country passed Democratic Rights and 15 of 20 other indicators.",
        "right_cls": "red",
        "right_tag": "16-YEAR FORENSIC VERDICT",
        "right_stat": "108 / 150 Inside Noise Band",
        "right_body": "Across 1,377 country-years (FY2012–FY2027), <strong>72.0%</strong> of ConCor-blocked countries were NOT statistically below 0.00 at 90% confidence—rising to <strong>89.3% (134/150)</strong> under true correlated-error SEs.",
        "step2_title": "SHARE OF ALL 150 CONCOR-BLOCKED MCC REJECTIONS FALLING INSIDE NOISE ZONES",
        "bars": [
            ("Inside True Correlated-Error 90% CI (< 2.59 Published SE)", "134 of 150 Rejections (89.3%)", 89.3, ""),
            ("Inside WGI’s Own Published 90% CI (< 1.64 SE)", "108 of 150 Rejections (72.0%)", 72.0, "amber"),
            ("Inside a Single Published Standard Error (< 1.00 SE)", "82 of 150 Rejections (54.7%)", 54.7, "navy"),
            ("All Decisive ConCor Rulings Inside Published 90% CI (n = 625)", "287 of 625 Rulings (45.9%)", 45.9, "teal"),
        ],
        "step3_title": "EXACT-ZERO REJECTIONS & MCC’S QUIET FY2026 REFORM",
        "kpis": [
            ("red", "EXACT-ZERO FAILURES", "0.00 SE Below Cutoff", "9 Countries", "El Salvador ’19 (15/20), Kenya ’20 (15/20), Philippines ’18/’24, Mongolia ’22, Guatemala."),
            ("amber", "INDIA FY2025 CLOSE CALL", "MISC Peer Group", "+0.030", "India survived ConCor by just 0.197 SE on the exact 10/20 minimum before FY26–27 rebound."),
            ("teal", "FY2026 ESCAPE HATCH", "Gov. Accountability Alt.", "11 & 12 Rescues", "MCC broke ConCor’s veto in FY26–27—yet 100% of remaining ConCor blocks (5/5) stayed in noise."),
        ],
        "pill_cls": "",
        "pill": "STATUTORY COIN FLIP",
        "takeaway": "Converting a noisy perception index into an unbuffered binary > 0.00 cutoff turned multi-hundred-million-dollar aid eligibility into statistical roulette.",
        "source": "U.S. MCC Scorecard Lab Archives (FY2012–FY2027, n = 1,377 country-years) & Phase 2B CC SE (1.578×)",
    },
    {
        "num": "04",
        "title_html": 'Two Notches of <span class="hl">Noise</span> in Fitch’s #1 Input',
        "subtitle": "WGI carries a 22.1% weight in Fitch’s Sovereign Rating Model—yet carries 1.80 to 2.18 full rating notches of statistical noise across 206 nations.",
        "step1_title": "WHY WGI DOMINATES FITCH’S ACTIVE APRIL 27, 2026 SOVEREIGN RATING MODEL",
        "left_cls": "amber",
        "left_tag": "FITCH SRM WEIGHT (APR 2026)",
        "left_stat": "22.1% (#1 Single Variable)",
        "left_body": "WGI (+0.079 notches/pct pt) outweighs all of Public Finances (19.1%), External Finances (17.3%), and <strong>2.40× Gross Debt/GDP</strong> (9.2%)—spanning 7.90 notches across Fitch’s 16-notch scale.",
        "right_cls": "red",
        "right_tag": "TRUE 90% GOVERNANCE NOISE",
        "right_stat": "1.80–2.18 Notches Median",
        "right_body": "Because WGI’s 6 dimensions correlate at r = 0.819, averaging them does not cancel error. Over <strong>90% of sovereigns</strong> carry ≥ 1.00 full notch of governance noise—straddling the IG/junk cliff.",
        "step2_title": "SHARE OF 206 SOVEREIGNS WITH GOVERNANCE NOISE ≥ 1.00 FULL RATING NOTCH",
        "bars": [
            ("Correlated-Error SE (Empirical Cross-Dim r = 0.82; Median 2.18n)", "195 of 206 Sovereigns (94.7%)", 94.7, ""),
            ("Correlated-Error SE (Conservative Cross-Dim r = 0.50; Median 1.80n)", "187 of 206 Sovereigns (90.8%)", 90.8, ""),
            ("WGI Published SE Alone (Conservative r = 0.50; Median 1.17n)", "145 of 206 Sovereigns (70.4%)", 70.4, "amber"),
            ("Economies Exceeding Fitch’s 0.50n Rounding Cliff (True SE)", "206 of 206 Sovereigns (100%)", 100.0, "navy"),
        ],
        "step3_title": "SOVEREIGN CREDIT IMPACT ON KEY EMERGING MARKETS (APRIL 2026 SRM)",
        "kpis": [
            ("red", "INDIA (BBB− STABLE)", "1 Notch Above Junk", "1.80–2.17n", "Published 90% CI is 1.19n; true correlated-error noise spans ~2 full notches around BBB−."),
            ("amber", "MAJOR EM PEERS", "Brazil, S. Africa, Mexico", "1.76–2.47n", "Brazil (2.05–2.47n), S. Africa (1.91–2.30n), Vietnam (1.89–2.29n), Indonesia (1.76–2.13n)."),
            ("navy", "FITCH QO BLIND SPOT", "Criteria p. 10 Reliance", "38% Exact Fit", "38% of ratings match SRM exactly (79% within ±1n), while QO trusts WGI’s understated SEs."),
        ],
        "pill_cls": "",
        "pill": "CREDIT CLIFF RISK",
        "takeaway": "Fitch’s single biggest quantitative input injects nearly two full rating notches of perception noise into sovereign baselines—wide enough to separate investment grade from junk.",
        "source": "Fitch Ratings Sovereign Rating Criteria (27 Apr 2026, pp. 8, 10, 27), Interactive SRM (Feb 2025) & WGI 2026",
    },
    {
        "num": "05",
        "title_html": 'The <span class="hl">0–100</span> Scale-Swap Shock',
        "subtitle": "WGI 2026 dropped percentile ranks from its default file while Fitch’s April 2026 criteria still specifies percentile ranks—shifting 65% of sovereigns.",
        "step1_title": "THE SILENT PIPELINE MISMATCH CREATED BY WGI 2026’S NEW SCALE",
        "left_cls": "amber",
        "left_tag": "WGI 2026 DEFAULT COLUMN",
        "left_stat": "0–100 Absolute Score",
        "left_body": "WGI 2026 removed legacy <code>pctrank</code> from its default workbook in favor of a linear 0–100 score anchored to synthetic best/worst extremes that no real country hits—compressing both tails.",
        "right_cls": "red",
        "right_tag": "FITCH APRIL 2026 FORMULA",
        "right_stat": "+0.079 × Percentile Rank",
        "right_body": "Feeding WGI 2026’s new 0–100 column directly into Fitch’s active +0.079 percentile equation creates artificial shifts from <strong>−0.78 to +1.80 rating notches</strong> with zero real governance change.",
        "step2_title": "MAGNITUDE OF ARTIFICIAL NOTCH SHIFTS ACROSS ALL 206 ECONOMIES",
        "bars": [
            ("Sovereigns Crossing Fitch’s ±0.50-Notch Rounding Cliff", "133 of 206 Sovereigns (64.6%)", 64.6, ""),
            ("Sovereigns Shifting by ≥ 1.00 Full Credit Rating Notch", "74 of 206 Sovereigns (35.9%)", 35.9, "amber"),
            ("Max Artificial Boost: Zimbabwe (+1.80n) & Russia (+1.67n)", "Up to +1.80 Full Notches", 90.0, "teal"),
            ("Max Artificial Penalty: Jersey (−0.78n), LUX (−0.65n), JPN (−0.64n)", "Down to −0.78 Notches", 42.0, "navy"),
        ],
        "step3_title": "WHO GETS MECHANICALLY PENALIZED VS. INFLATED BY SCALE-SWAPPING",
        "kpis": [
            ("navy", "AAA / AA TAIL PENALTY", "Advanced Economies", "−0.46 to −0.65n", "Luxembourg (−0.65n), Japan (−0.64n), UK (−0.47n), and Germany (−0.46n) lose half a notch."),
            ("red", "EM & LOWER-TIER BOOST", "Mid & Lower Tail", "+0.67 to +1.80n", "Zimbabwe (+1.80n), Russia (+1.67n), Mexico (+1.25n), Türkiye (+1.14n), Brazil (+0.89n)."),
            ("teal", "INDIA & CHINA", "Identical +0.67n Jump", "+0.67 Notches", "Both India (45.5 pct → 53.9 score) and China jump past Fitch’s 0.50n cliff on scale swap alone."),
        ],
        "pill_cls": "amber",
        "pill": "PIPELINE HAZARD",
        "takeaway": "Until Fitch re-estimates its OLS coefficients on WGI 2026’s 0–100 scale—or World Bank restores pctrank—automated sovereign risk models face up to 1.80 notches of pure unit error.",
        "source": "Author comparison of WGI 2026 Governance Score (0–100) vs. Empirical Percentile Rank (n = 206)",
    },
    {
        "num": "06",
        "title_html": 'Rewriting History &amp; The <span class="hl">NGO</span> Cluster Penalty',
        "subtitle": "WGI 2026’s 2020 sign flip erased 85% of India’s 2014–2023 gain—while removing the correlated NGO cluster lifts India +0.613 Fitch notches.",
        "step1_title": "TWO COMPOUNDING DISTORTIONS REVEALED IN THE INDIA STRESS TEST",
        "left_cls": "amber",
        "left_tag": "RETROACTIVE 2020 SIGN FLIP",
        "left_stat": "85% of 2014–23 Gain Erased",
        "left_body": "WGI 2026 revised India <strong>upward</strong> in every benchmark year from 2005–2019 (+1.06 to +3.65 pp) and <strong>downward</strong> in 2020–2023 (−1.08 to −2.53 pp)—turning a +6.19 pp decade gain into +0.95 pp.",
        "right_cls": "red",
        "right_tag": "2025 NGO CLUSTER PENALTY",
        "right_stat": "+0.613 Notches (BBB− → BBB)",
        "right_body": "Excluding V-Dem alone moves India only <strong>+0.080n</strong> (+1.01 pp). Excluding the full correlated NGO cluster lifts India <strong>+7.76 pp (+0.613 Fitch notches)</strong>, clearing Fitch’s 0.50n cliff.",
        "step2_title": "INDIA 2025 COUNTERFACTUAL FITCH NOTCH LADDER (EXACT UCM RE-ESTIMATION)",
        "bars": [
            ("Exclude All Correlated NGO / Advocacy Sources (52.99 pct)", "+0.613 Notches (Clears 0.50n Cliff!)", 82.0, "teal"),
            ("Exclude V-Dem + Freedom House + RSF Trio (46.88 pct)", "+0.130 Notches (+1.65 pp)", 22.0, "navy"),
            ("Exclude V-Dem Alone (46.24 pct)", "+0.080 Notches (+1.01 pp)", 14.0, "amber"),
            ("Pure 2023 Vintage Revision: ECA (+0.063n) vs. EAP (−0.143n) & India (−0.20n)", "Regional Gap +0.21n", 36.0, ""),
        ],
        "step3_title": "VERIFIED GLOBAL VINTAGE & INDIA COUNTERFACTUAL CHECKSUMS",
        "kpis": [
            ("amber", "2023 GLOBAL MEDIAN", "n = 199 (MAE 0.03 pp)", "−0.017n", "Cross-section looks tiny, yet ECA (+0.063n) &amp; authoritarian tails rose while Asia-Pacific fell."),
            ("red", "INDIA 2016→2023 SWING", "Pure Vintage Rewrite", "−0.44 Notches", "Flips India’s 2016–2023 trajectory from +2.64 pp (+0.21n) to −2.97 pp (−0.23n)."),
            ("teal", "NGO PENALTY BY PILLAR", "India 2025 Exact UCM", "+14.4 / +13.0", "Biggest NGO drags hit VA (+14.4 pp), PV (+13.0 pp), RL (+7.0 pp), and CC (+7.0 pp)."),
        ],
        "pill_cls": "",
        "pill": "CLUSTER NOT SINGLE NGO",
        "takeaway": "No single NGO drives India’s score—it is the correlated NGO cluster plus retroactive vintage flips that reshape sovereign narratives without real-world changes.",
        "source": "Calibrated WGI 2024 vs. WGI 2026 (n = 199) & India 2025 Exact UCM Counterfactuals (Fitch +0.079)",
    },
]


def build_infographic_cards() -> list[Path]:
    print("=== PART 1: BUILDING 6 WHATSAPP / APPENDIX A INFOGRAPHIC CARDS ===")
    png_paths = []
    for c in CARDS_DATA:
        bars_html = ""
        for lbl, rlbl, pct, cls in c["bars"]:
            bars_html += (
                f'<div class="bar-item">'
                f'<div class="bar-labels"><span class="bar-left">{lbl}</span>'
                f'<span class="bar-right {cls}">{rlbl}</span></div>'
                f'<div class="bar-track"><div class="bar-fill {cls}" style="width:{min(100, pct):.1f}%"></div></div>'
                f'</div>'
            )
        kpis_html = ""
        for cls, kk, ks, kv, kd in c["kpis"]:
            kpis_html += (
                f'<div class="kpi-card {cls}">'
                f'<div class="kpi-kicker">{kk}</div>'
                f'<div class="kpi-sub">{ks}</div>'
                f'<div class="kpi-val">{kv}</div>'
                f'<div class="kpi-desc">{kd}</div>'
                f'</div>'
            )
        html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><style>{CARD_CSS}</style></head>
<body>
  <div class="hero">
    <div class="hero-top">
      <div class="kicker">WGI 2026 SOVEREIGN AUDIT &middot; FLAW {c["num"]} OF 06</div>
      <div class="brand-pill">mutursprache.de</div>
    </div>
    <h1>{c["title_html"]}</h1>
    <div class="hero-sub">{c["subtitle"]}</div>
  </div>
  <div class="content">
    <div class="step-row"><span class="step-badge">STEP 1</span><span class="step-title">{c["step1_title"]}</span></div>
    <div class="two-col">
      <div class="cmp-card {c["left_cls"]}">
        <div class="cmp-head"><span class="tag">{c["left_tag"]}</span><span class="cmp-stat">{c["left_stat"]}</span></div>
        <div class="cmp-body">{c["left_body"]}</div>
      </div>
      <div class="cmp-card {c["right_cls"]}">
        <div class="cmp-head"><span class="tag">{c["right_tag"]}</span><span class="cmp-stat">{c["right_stat"]}</span></div>
        <div class="cmp-body">{c["right_body"]}</div>
      </div>
    </div>
    <div class="step-row"><span class="step-badge">STEP 2</span><span class="step-title">{c["step2_title"]}</span></div>
    <div class="bars-box">{bars_html}</div>
    <div class="step-row"><span class="step-badge">STEP 3</span><span class="step-title">{c["step3_title"]}</span></div>
    <div class="three-col">{kpis_html}</div>
    <div class="takeaway">
      <div class="takeaway-pill {c["pill_cls"]}">{c["pill"]}</div>
      <div class="takeaway-text">{c["takeaway"]}</div>
    </div>
  </div>
  <div class="footer">
    <div><strong>Ajay Kumar</strong> (mutursprache.de) &middot; Source: {c["source"]}</div>
    <div><strong>Card {c["num"]} / 06 &middot; CC BY-SA 4.0</strong></div>
  </div>
</body></html>"""

        tmp_pdf = FIG_DIR / f"_tmp_wgi_card_{c['num']}.pdf"
        out_png = FIG_DIR / f"wgi_card_{c['num']}.png"
        weasyprint.HTML(string=html).write_pdf(str(tmp_pdf))
        ok = render_pdf_page_to_png(tmp_pdf, out_png, dpi=300)
        if ok:
            tmp_pdf.unlink(missing_ok=True)
            print(f"  [OK] Saved WhatsApp Card PNG: {out_png} ({out_png.stat().st_size / 1024:.1f} KB)")
            png_paths.append(out_png)
        else:
            fallback_pdf = FIG_DIR / f"wgi_card_{c['num']}.pdf"
            tmp_pdf.rename(fallback_pdf)
            print(f"  [WARN] PNG rasterizer unavailable (install pypdfium2); kept {fallback_pdf}")
    return png_paths


# ---------------------------------------------------------------------------
# PART 2: 12-PAGE MAGAZINE-STYLE VISUAL EXPLAINER GUIDE (WhatsApp / Mobile PDF)
# ---------------------------------------------------------------------------
MAG_CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "DejaVu Sans", Arial, sans-serif; color: #1E293B; background: #FFFFFF; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.2pt; background: #EFECE2; padding: 0.8pt 3pt; border-radius: 2pt; color: #18345C; }
.page { width: 210mm; height: 296.5mm; padding: 13mm 14mm 17mm 14mm; background: #FAF8F2; position: relative; page-break-after: always; break-after: page; overflow: hidden; }
.page:last-child { page-break-after: auto; break-after: auto; }
.cover-page { background: #F8F4E8; padding: 14mm; }
.cover-frame { height: 268mm; background: #12284A; color: #FFFFFF; border-radius: 10px; padding: 18mm 15mm 14mm 15mm; display: flex; flex-direction: column; justify-content: space-between; border-top: 8px solid #B83A2D; border-bottom: 6px solid #2C5C44; }
.cover-top-row { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #2B4870; padding-bottom: 10px; }
.cover-kicker { font-size: 9pt; font-weight: bold; letter-spacing: 0.09em; color: #FCD34D; text-transform: uppercase; }
.cover-rel { font-size: 8.5pt; color: #CBD5E1; font-weight: bold; letter-spacing: 0.06em; }
.cover-mid { margin: auto 0; }
.cover-eyebrow { display: inline-block; background: #B83A2D; color: #FFFFFF; font-size: 8.6pt; font-weight: bold; padding: 4.5px 13px; border-radius: 4px; letter-spacing: 0.07em; text-transform: uppercase; margin-bottom: 14px; }
.cover-title { font-family: "DejaVu Serif", Georgia, serif; font-size: 31pt; line-height: 1.14; font-weight: bold; color: #FFFFFF; margin-bottom: 15px; }
.cover-sub { font-size: 13pt; line-height: 1.44; color: #E2E8F0; margin-bottom: 18px; }
.cover-lead { font-size: 10pt; line-height: 1.54; color: #CBD5E1; border-left: 3.5px solid #F59E0B; padding-left: 13px; margin-bottom: 22px; }
.cover-pills { display: flex; gap: 10px; }
.cover-pill { flex: 1; background: #1B365D; border: 1px solid #355885; border-radius: 6px; padding: 11px 10px; text-align: center; }
.cover-pill strong { display: block; font-size: 13.5pt; color: #FCD34D; margin-bottom: 3px; }
.cover-pill span { font-size: 8.1pt; color: #CBD5E1; line-height: 1.38; }
.cover-foot { border-top: 1px solid #2B4870; padding-top: 10px; display: flex; justify-content: space-between; font-size: 8.4pt; color: #CBD5E1; }
.top-bar { display: flex; justify-content: space-between; align-items: center; border-bottom: 1.8pt solid #18345C; padding-bottom: 5pt; margin-bottom: 11pt; }
.top-kicker { font-size: 8.2pt; font-weight: bold; letter-spacing: 0.08em; color: #9C2828; text-transform: uppercase; }
.top-pg { font-size: 8.2pt; font-weight: bold; color: #18345C; }
.mag-h1 { font-family: "DejaVu Serif", Georgia, serif; font-size: 18.8pt; line-height: 1.2; color: #18345C; font-weight: bold; margin-bottom: 9pt; }
.mag-intro { font-size: 9.8pt; line-height: 1.5; color: #334155; margin-bottom: 12pt; }
.analogy-box { background: #F8F0DC; border: 0.8pt solid #E5D5B0; border-left: 4pt solid #B45028; border-radius: 6px; padding: 9pt 11.5pt; font-size: 9.2pt; line-height: 1.46; color: #3B2814; margin-bottom: 12pt; }
.analogy-box strong { color: #8A3310; }
.chart-wrap { background: #FFFFFF; border: 0.9pt solid #CBD5E1; border-radius: 7px; padding: 7pt; margin-bottom: 12pt; text-align: center; }
.chart-wrap img { width: 100%; max-height: 104mm; object-fit: contain; display: block; margin: 0 auto; }
.chart-cap { font-size: 8.1pt; line-height: 1.4; color: #475569; text-align: left; padding-top: 6pt; border-top: 0.6pt solid #E2E8F0; margin-top: 6pt; }
.kpi-grid-4, .kpi-grid-3, .kpi-grid-2 { display: flex; gap: 9pt; margin-bottom: 13pt; }
.card { flex: 1; background: #FFFFFF; border: 0.8pt solid #D5D0C3; border-top: 3.5pt solid #18345C; border-radius: 6px; padding: 10pt 10.5pt; }
.card.crimson { border-top-color: #9C2828; }
.card.teal { border-top-color: #2C5C44; }
.card.amber { border-top-color: #B45028; }
.card-big { font-size: 19.5pt; font-weight: bold; color: #18345C; margin-bottom: 4pt; }
.card.crimson .card-big { color: #9C2828; }
.card.teal .card-big { color: #2C5C44; }
.card.amber .card-big { color: #B45028; }
.card-title { font-size: 8.7pt; font-weight: bold; letter-spacing: 0.01em; color: #18345C; margin-bottom: 5pt; }
.card.crimson .card-title { color: #9C2828; }
.card.teal .card-title { color: #2C5C44; }
.card.amber .card-title { color: #B45028; }
.card p, .card li { font-size: 8.8pt; line-height: 1.48; color: #334155; }
.card ul { padding-left: 12pt; margin-top: 3pt; }
.card li { margin-bottom: 4pt; }
.belt { background: #FFFFFF; border: 0.9pt solid #D5D0C3; border-radius: 7px; padding: 12pt 12pt; margin-bottom: 14pt; }
.belt-title { font-size: 8.6pt; font-weight: bold; color: #18345C; letter-spacing: 0.05em; text-transform: uppercase; margin-bottom: 9pt; }
.belt-flow { display: flex; align-items: center; gap: 6pt; }
.belt-node { flex: 1; background: #F8F4E8; border: 0.8pt solid #CBD5E1; border-radius: 6px; padding: 9pt 7pt; text-align: center; }
.belt-node.alert { background: #FDF2F2; border-color: #E2A3A3; }
.belt-node strong { display: block; font-size: 8.9pt; color: #18345C; margin-bottom: 4pt; }
.belt-node.alert strong { color: #9C2828; }
.belt-node span { font-size: 8pt; color: #475569; line-height: 1.38; display: block; }
.belt-arrow { font-size: 15pt; font-weight: bold; color: #9C2828; }
.ask-box { position: absolute; left: 14mm; right: 14mm; bottom: 17mm; background: #18345C; color: #FFFFFF; border-radius: 6px; padding: 9.5pt 12pt; font-size: 9pt; line-height: 1.44; }
.ask-label { display: inline-block; background: #B83A2D; color: #FFFFFF; font-size: 7.4pt; font-weight: bold; letter-spacing: 0.06em; padding: 2.5pt 7pt; border-radius: 3px; margin-right: 7pt; text-transform: uppercase; }
.fair-box { background: #EEF6F1; border: 0.9pt solid #B7D6C4; border-left: 4pt solid #2C5C44; border-radius: 6px; padding: 10pt 12pt; font-size: 8.9pt; line-height: 1.48; color: #1F3B2C; }
.fair-box strong { color: #1E4D36; }
.mag-table { width: 100%; border-collapse: collapse; font-size: 8.4pt; line-height: 1.38; background: #FFFFFF; margin-bottom: 12pt; }
.mag-table th { background: #18345C; color: #FFFFFF; padding: 5.5pt 7pt; text-align: left; font-weight: bold; }
.mag-table td { padding: 4.8pt 7pt; border: 0.5pt solid #D5D0C3; vertical-align: top; }
.mag-table tr:nth-child(even) td { background: #FAF8F2; }
.play-cols { display: flex; gap: 10pt; margin-bottom: 10pt; }
.play-box { flex: 1; background: #FFFFFF; border: 0.9pt solid #D5D0C3; border-top: 4.5pt solid #2C5C44; border-radius: 7px; padding: 12pt 12pt; }
.play-box.dont { border-top-color: #9C2828; background: #FFFBFB; }
.play-head { font-size: 9.1pt; font-weight: bold; letter-spacing: 0.04em; color: #2C5C44; text-transform: uppercase; margin-bottom: 8pt; }
.play-box.dont .play-head { color: #9C2828; }
.play-box ul { padding-left: 13pt; }
.play-box li { font-size: 8.8pt; line-height: 1.48; margin-bottom: 7pt; color: #1E293B; }
.page-foot { position: absolute; left: 14mm; right: 14mm; bottom: 7.5mm; border-top: 0.7pt solid #CBD5E1; padding-top: 4.5pt; display: flex; justify-content: space-between; font-size: 7.5pt; color: #64748B; }
"""


def build_magazine_explainer() -> Path:
    print("\n=== PART 2: BUILDING 12-PAGE MAGAZINE-STYLE VISUAL EXPLAINER GUIDE ===")
    f1 = b64_img(FIG_DIR / "fig01_wgi_equal_weight_and_pillars.png")
    f2 = b64_img(FIG_DIR / "fig02_correlated_error_and_se_inflation.png")
    f3 = b64_img(FIG_DIR / "fig03_mcc_16yr_grant_cliff.png")
    f4 = b64_img(FIG_DIR / "fig04_fitch_srm_uncertainty_and_scaleswap.png")
    f5 = b64_img(FIG_DIR / "fig05_global_vintage_shock_2023.png")
    f6 = b64_img(FIG_DIR / "fig06_india_deep_dive_vintage_and_counterfactuals.png")

    def img_tag(src: str, alt: str) -> str:
        if src:
            return f'<img src="{src}" alt="{alt}" />'
        return f'<div style="padding:24px;background:#FEF2F2;color:#9C2828;font-size:9pt;">[Run inside repo root to embed {alt}]</div>'

    pages = []

    # PAGE 1: MAGAZINE COVER
    pages.append("""
    <section class="page cover-page">
      <div class="cover-frame">
        <div class="cover-top-row">
          <div class="cover-kicker">WGI 2026 SOVEREIGN AUDIT &middot; PLAIN-ENGLISH VISUAL GUIDE</div>
          <div class="cover-rel">RELEASE V2.0 &middot; DECEMBER 2026</div>
        </div>
        <div class="cover-mid">
          <div class="cover-eyebrow">OPEN-SCIENCE VISUAL BRIEFING</div>
          <div class="cover-title">Can Perception Noise Move a Country’s Credit Rating?</div>
          <div class="cover-sub">A Visual, Plain-English Guide to the World Bank’s Worldwide Governance Indicators (WGI 2026)—and How Hidden Model Math Gates Sovereign Debt &amp; U.S. Aid</div>
          <div class="cover-lead">An independent audit of 35 World Bank perception sources across 206 economies, 16 years of U.S. MCC aid scorecards (1,377 country-years), and Fitch Ratings’ active April 2026 Sovereign Rating Model—translated into 6 clear visual chapters for everyday readers, journalists, and policymakers.</div>
          <div class="cover-pills">
            <div class="cover-pill"><strong>206 Economies</strong><span>Audited in Fitch’s SRM</span></div>
            <div class="cover-pill"><strong>16 Years (MCC)</strong><span>1,377 Aid Scorecards</span></div>
            <div class="cover-pill"><strong>100% Open</strong><span>Reproducible Python Code</span></div>
          </div>
        </div>
        <div class="cover-foot">
          <div><strong>Ajay Kumar</strong> &middot; Münster, Germany &middot; mutursprache.de (ISSN 3056-6541)</div>
          <div>github.com/ruralhuman/wgi-sovereign-audit &middot; <strong>CC BY-SA 4.0</strong></div>
        </div>
      </div>
    </section>
    """)

    # PAGE 2: EXECUTIVE OVERVIEW
    pages.append("""
    <section class="page">
      <div>
        <div class="top-bar"><span class="top-kicker">WGI 2026 SOVEREIGN AUDIT &middot; FULL ILLUSTRATED GUIDE</span><span class="top-pg">PAGE 2 OF 12</span></div>
        <div class="mag-h1">Why the World Bank’s Governance Math Matters to Every Citizen &amp; Investor</div>
        <div class="mag-intro">Most governance rankings only make headlines. The World Bank’s <strong>Worldwide Governance Indicators (WGI)</strong> do something far more consequential: they feed directly into <strong>Fitch Ratings’ sovereign credit formula</strong> and <strong>U.S. foreign aid eligibility</strong>. Auditing WGI 2026’s actual files shows six major cracks hiding inside the math.</div>

        <div class="kpi-grid-4">
          <div class="card crimson"><div class="card-big">22.1%</div><div class="card-title">Fitch’s #1 Input</div><p>WGI outweighs Public Finances (19.1%), External Finances (17.3%), and 2.4&times; Gross Debt.</p></div>
          <div class="card amber"><div class="card-big">99.4%</div><div class="card-title">Expert Mic Share</div><p>NGOs &amp; risk desks hold 99.4% of India’s Voice &amp; Acc. weight; citizen surveys get 0.6%.</p></div>
          <div class="card"><div class="card-big">72% / 89%</div><div class="card-title">MCC Noise Cliff</div><p>72% of U.S. MCC corruption rejections (89% true) fell inside WGI’s own noise band.</p></div>
          <div class="card teal"><div class="card-big">1.8–2.2n</div><div class="card-title">Rating-Notch Noise</div><p>Median true 90% WGI error band inside Fitch’s SRM across 206 sovereigns.</p></div>
        </div>

        <div class="belt">
          <div class="belt-title">The Sovereign Transmission Belt: How Expert Opinions Become Borrowing Costs &amp; Aid Vetoes</div>
          <div class="belt-flow">
            <div class="belt-node"><strong>1. 35 Perception Sources</strong><span>NGOs (V-Dem, FRH, WJP, RSF), risk desks &amp; citizen surveys.</span></div>
            <div class="belt-arrow">&rarr;</div>
            <div class="belt-node alert"><strong>2. WGI UCM Black Box</strong><span>Precision weights mute surveys; SEs ignore correlated errors.</span></div>
            <div class="belt-arrow">&rarr;</div>
            <div class="belt-node alert"><strong>3. MCC Aid Cliff</strong><span>Binary &gt; 0.00 cutoff blocks $300M–$700M U.S. grants.</span></div>
            <div class="belt-arrow">&rarr;</div>
            <div class="belt-node alert"><strong>4. Fitch SRM Credit</strong><span>+0.079 notches/pct pt spans 7.90 notches (BBB&minus; vs. BB+).</span></div>
          </div>
        </div>

        <div class="kpi-grid-3">
          <div class="card"><div class="card-title">Pillar 1 &middot; The UCM Black Box</div><p>Precision weighting rewards tightly agreeing NGOs and risk desks while suppressing Gallup &amp; IMD surveys—and understates true error bars by <strong>44%–62%</strong> (plus 5%–12% stale carry-forward compression).</p></div>
          <div class="card crimson"><div class="card-title">Pillar 2 &middot; Aid &amp; Credit Cliffs</div><p>108 of 150 MCC rejections (134 true) occurred inside WGI’s noise band. Inside Fitch’s April 2026 SRM, over <strong>90%</strong> of sovereigns carry &ge; 1 full notch of governance noise—plus a 0–100 Scale-Swap hazard.</p></div>
          <div class="card teal"><div class="card-title">Pillar 3 &middot; The India Stress Test</div><p>WGI 2026’s 2020 sign flip erased <strong>85%</strong> of India’s 2014–2023 gain without real-world change, while removing the correlated NGO cluster lifts India <strong>+0.613 Fitch notches</strong> (clearing the 0.50n BBB&minus;&rarr;BBB cliff).</p></div>
        </div>

        <div class="fair-box"><strong>FAIR BOUNDARY:</strong> Questioning flawed statistical machinery does <em>not</em> mean governance, press freedom, or corruption don’t matter—or that India’s institutions are beyond scrutiny. It insists on honest error bars and balanced evidence before turning perception noise into multi-billion-dollar credit and aid verdicts.</div>
      </div>
      <div class="page-foot"><span>Ajay Kumar &middot; mutursprache.de (ISSN 3056-6541) &middot; CC BY-SA 4.0</span><span>WGI 2026 Sovereign Audit Visual Guide</span></div>
    </section>
    """)

    # PAGES 3–8: THE 6 FINDINGS (1 Magazine Page per Finding)
    findings = [
        {
            "pg": 3, "badge": "FINDING 1 &middot; SOURCE WEIGHTING & THE EQUAL-WEIGHT ILLUSION",
            "h1": "Who Holds the Microphone—Citizens or a Correlated NGO Cluster?",
            "intro": "WGI advertises a balanced blend of 35 global sources—including citizen polls and business surveys. Inside the math, however, WGI gives massive weight to sources that agree tightly with one another and silences independent public surveys.",
            "analogy": "<strong>PLAIN-ENGLISH ANALOGY — THE ECHO-CHAMBER CHORUS:</strong> Imagine judging a restaurant by polling 7 food bloggers who all read each other’s tweets and 20,000 actual diners. Because the 7 bloggers agree tightly, the algorithm calls them ‘accurate’ and gives them 99.4% of the vote—leaving the 20,000 diners with 0.6%.",
            "img": f1, "alt": "Figure 1",
            "cap": "<strong>Figure 1:</strong> Left: Mutually exclusive UCM weight shares for India (2025), showing 99.4% expert/commercial dominance in Voice &amp; Accountability. Right: Global 95th-percentile rank shifts under equal weighting alongside India’s uniform +8.01 pp (+0.63 Fitch notch) gain.",
            "cards": [
                ("crimson", "99.4% vs. 0.6% in India VA", "NGOs (73.9%) and commercial risk desks (25.5%) control India’s Voice &amp; Accountability score. Gallup World Poll (+2.60 signal) and IMD (+2.45) get 0.28% and 0.31% weight."),
                ("amber", "Global r Collapses to 0.05", "Switching from UCM weights to equal weights shifts global 95th-percentile ranks by 62.9 pp in VA (26.9 pp in RQ, 24.3 pp in CC)—contradicting WGI’s ‘robustness’ comfort."),
                ("teal", "India Rises Across All 6 Pillars", "Equal weighting lifts India in every dimension simultaneously (+8.01 pp average = +0.63 Fitch notches, enough to cross a rating midpoint)."),
            ],
            "ask": "If Gallup’s citizen poll and IMD’s executive survey both rate India strongly positive—yet get muted to 0.6% weight combined—is WGI measuring citizen voice or NGO consensus?",
            "src": "World Bank WGI 2026 Reproducibility Package (2025 cross-section, n = 208–215)",
        },
        {
            "pg": 4, "badge": "FINDING 2 &middot; CORRELATED ERRORS & HIDDEN UNCERTAINTY",
            "h1": "Ten Copies of the Same Newspaper Aren’t Ten Independent Witnesses",
            "intro": "WGI’s published margins of error assume every underlying data source makes completely independent mistakes. Auditing the actual 2025 residual correlations proves that assumption fails across all six governance dimensions.",
            "analogy": "<strong>PLAIN-ENGLISH ANALOGY — BUYING TEN COPIES OF ONE PAPER:</strong> If you buy ten copies of the same morning newspaper to ‘double-check’ a story, your margin of error doesn’t shrink—you just counted the same error ten times. WGI’s error formula makes that exact mistake.",
            "img": f2, "alt": "Figure 2",
            "cap": "<strong>Figure 2:</strong> Left: Off-diagonal UCM residual correlations in Control of Corruption (2025, diagonal masked), showing strong positive within-cluster correlations and negative cross-cluster splits. Right: True correlated-error SE inflation across all six dimensions (+44.0% to +61.7%).",
            "cards": [
                ("crimson", "+44% to +62% Wider True SEs", "Propagating real residual covariance inflates true SEs by 1.62&times; (VA), 1.61&times; (RL), 1.59&times; (GE/RQ), 1.58&times; (CC), and 1.44&times; (PV)."),
                ("amber", "Plus Stale Data Compression", "WGI 2026 (Sec. 5.3, p. 20) itself admits that carrying forward old survey scores (LOCF) artificially shrinks 2025 SEs by another 5.2% to 11.5%."),
                ("", "Structured Cluster Splits", "In CC, peer risk/survey clusters correlate positively (WCY–GCS +0.49, PIA–IFD +0.40) while commercial desks clash with public/survey data (WMO–WCY &minus;0.50)."),
            ],
            "ask": "When WGI’s published confidence intervals understate true measurement uncertainty by ~50%–60%, how reliable are aid vetoes and credit overlays built on those error bars?",
            "src": "Author UCM Residual Covariance Audit on WGI 2026 Underlying Source Panel (2025)",
        },
        {
            "pg": 5, "badge": "FINDING 3 &middot; THE 16-YEAR U.S. MCC GRANT CLIFF (FY2012–FY2027)",
            "h1": "Denied $500 Million in Aid—By a Score of Literally 0.000",
            "intro": "Every year, the U.S. Millennium Challenge Corporation awards massive development compacts using an annual scorecard. For over a decade, failing WGI Control of Corruption by even &minus;0.001 was an automatic, unappealable disqualification.",
            "analogy": "<strong>PLAIN-ENGLISH ANALOGY — A BLURRY FINISH-LINE TRAP:</strong> Imagine disqualifying an Olympic runner for stepping 1 millimeter over a line when the camera itself is blurry by 30 centimeters. Nine MCC countries were disqualified at an exact 0.000 score.",
            "img": f3, "alt": "Figure 3",
            "cap": "<strong>Figure 3:</strong> Left: All 150 MCC rejections blocked solely by WGI ConCor (FY2012–FY2027) ranked by distance below 0.00 in published SEs (72.0% inside published 90% CI; 89.3% under true SEs). Right: Persistence of the noise trap across 16 fiscal cycles.",
            "cards": [
                ("crimson", "72% (89% True) Inside Noise", "Out of 150 countries blocked solely on ConCor, 108 (72.0%) sat inside WGI’s published 90% CI—rising to 134 (89.3%) under true correlated-error SEs."),
                ("amber", "9 Exact-Zero Rejections", "El Salvador ’19 (15/20 passed), Kenya ’20 (15/20), Mongolia ’22 (14/20), Philippines ’18/’24, Madagascar &amp; Guatemala all failed at exact 0.000."),
                ("teal", "MCC’s Quiet FY2026 Escape Hatch", "In FY2026–27, MCC broke ConCor’s veto via Government Accountability (rescuing 11 &amp; 12 nations)—yet 100% of remaining ConCor blocks (5/5) still fell in noise."),
            ],
            "ask": "If nearly 9 out of 10 MCC corruption rejections could not be statistically separated from the pass/fail cutoff, why wait 14 years to build an escape hatch?",
            "src": "U.S. MCC Scorecard Lab Archives (FY2012–FY2027, n = 1,377 country-years) & Phase 2B CC SE",
        },
        {
            "pg": 6, "badge": "FINDING 4 &middot; FITCH RATINGS’ SOVEREIGN RATING MODEL (APRIL 2026)",
            "h1": "Two Full Rating Notches of Noise Inside Fitch’s #1 Credit Input",
            "intro": "In Fitch Ratings’ active April 27, 2026 Sovereign Rating Model, WGI carries a 22.1% weight—larger than Public Finances (19.1%) and 2.4&times; Gross Government Debt (9.2%). Every 12.66 WGI percentile points equals one full sovereign credit rating notch.",
            "analogy": "<strong>PLAIN-ENGLISH ANALOGY — A TWO-NOTCH WOBBLE ON A TIGHTROPE:</strong> Sitting at BBB&minus; (one step above junk) with a &plusmn;1-notch noise band is like walking a tightrope with a bathroom scale that randomly wobbles &plusmn;10 kilos every time you step on it.",
            "img": f4, "alt": "Figure 4",
            "cap": "<strong>Figure 4:</strong> Left: Full 90% WGI noise bands in Fitch SRM notches for 16 major sovereigns (India: 1.19 &rarr; 2.17 notches). Right: The WGI 2026 Scale-Swap Shock across all 206 sovereigns if WGI’s new 0–100 score is substituted for percentile ranks.",
            "cards": [
                ("crimson", "91%–95% Exceed 1 Full Notch", "Because WGI’s 6 pillars correlate at r = 0.819, averaging them doesn’t cancel noise: true 90% noise spans 1.80–2.18 notches median across 206 sovereigns."),
                ("amber", "India’s BBB&minus; Cliff Exposure", "Affirmed at BBB&minus; Stable (1 notch above junk), India carries a 1.80–2.17-notch governance noise band—straddling both BB+ (junk) and BBB."),
                ("", "Fitch’s Qualitative Blind Spot", "Fitch Criteria (p. 10) says analysts inspect WGI’s published margins of error—unaware that true SEs are ~1.6&times; wider while 38% of ratings match SRM exactly."),
            ],
            "ask": "Why does a perception composite with ~2 full notches of statistical noise carry 2.4&times; more weight in sovereign credit ratings than a country’s actual public debt?",
            "src": "Fitch Sovereign Rating Criteria (27 Apr 2026, pp. 8, 10, 27) & WGI 2026 (n = 206)",
        },
        {
            "pg": 7, "badge": "FINDING 5 &middot; THE WGI 2026 SCALE-SWAP SHOCK & GLOBAL VINTAGE DRIFT",
            "h1": "Changing the Thermometer Scale Mid-Exam Shifts 65% of Nations",
            "intro": "WGI 2026 replaced legacy percentile ranks with a rescaled 0–100 absolute score—while Fitch’s April 2026 criteria still specifies percentile ranks. Meanwhile, comparing WGI 2024 vs. WGI 2026 on identical 2023 data reveals sharp regional asymmetry.",
            "analogy": "<strong>PLAIN-ENGLISH ANALOGY — SWAPPING FAHRENHEIT FOR CELSIUS WITHOUT UPDATING THE FORMULA:</strong> Both scales are valid on their own—but plugging one into an equation built for the other scrambles 65% of countries past Fitch’s rounding cliff.",
            "img": f5, "alt": "Figure 5",
            "cap": "<strong>Figure 5:</strong> Left: Pure 2023 vintage revision by World Bank region (ECA +0.063n vs. East Asia &amp; Pacific &minus;0.143n and South Asia &minus;0.096n). Right: Largest single-country tail revisions on identical 2023 data (n = 199).",
            "cards": [
                ("crimson", "Scale-Swap: 64.6% &ge; 0.50n", "Substituting WGI 2026’s 0–100 score into Fitch’s +0.079 formula shifts 133/206 nations &ge; 0.50n (74 &ge; 1.00n): LUX &minus;0.65n, JPN &minus;0.64n vs. ZWE +1.80n, RUS +1.67n, IND +0.67n."),
                ("amber", "Regional Vintage Asymmetry", "Pure 2023 median shift is tiny (&minus;0.017n), yet Europe &amp; Central Asia rose (+0.063n) while East Asia &amp; Pacific (&minus;0.143n) and South Asia (&minus;0.096n) fell."),
                ("", "Authoritarian Tail Gains", "Five of the top-10 global pure vintage gainers are heavily authoritarian or sanctioned regimes (Turkmenistan +0.37n, North Korea +0.36n, Belarus +0.35n, Russia +0.34n)."),
            ],
            "ask": "If two World Bank editions give Asia-Pacific and South Asia systematic downgrades while lifting sanctioned autocracies on the exact same 2023 year, shouldn’t historical vintages be frozen?",
            "src": "Calibrated WGI 2024 vs. WGI 2026 (2023 overlap, n = 199, mid_nm1 MAE = 0.03 pp)",
        },
        {
            "pg": 8, "badge": "FINDING 6 &middot; INDIA CASE STUDY (2000–2025)",
            "h1": "How a 2020 Sign Flip Erased 85% of India’s Decade Gain—Plus a +0.61n NGO Drag",
            "intro": "Zooming in on India (BBB&minus; Stable) shows how WGI’s distortions stack up: a retroactive rewrite inverted India’s 10-year trajectory without any real-world event changing, while correlated NGOs hold back +0.613 Fitch rating notches.",
            "analogy": "<strong>PLAIN-ENGLISH ANALOGY — REWRITING YESTERDAY’S WEATHER REPORT:</strong> Imagine a weather office quietly revising 2005–2019 temperatures upward and 2020–2023 downward—making a decade of warming vanish overnight on paper.",
            "img": f6, "alt": "Figure 6",
            "cap": "<strong>Figure 6:</strong> Left: India’s 2000–2023 composite percentile rank across WGI 2024 and WGI 2026, showing the 2020 sign flip. Right: Exact 2025 counterfactual Fitch SRM notch ladder (No V-Dem +0.080n vs. No NGO +0.613n).",
            "cards": [
                ("crimson", "85% of 2014–23 Gain Erased", "WGI 2024 showed India rising +6.19 pp (+0.49n) from 2014 to 2023; WGI 2026’s 2020 sign flip cut that to +0.95 pp (+0.08n)—and flipped 2016–23 from +2.64 pp to &minus;2.97 pp."),
                ("amber", "Not Just V-Dem (+0.080n)", "Removing V-Dem alone moves India just +0.080 Fitch notches (+1.01 pp), and removing the V-Dem/FRH/RSF trio moves India +0.130n—proving no single NGO drives the score."),
                ("teal", "Full NGO Cluster = +0.613n", "Removing the full correlated NGO cluster lifts India +7.76 pp = +0.613 Fitch notches, single-handedly clearing Fitch’s 0.50n rounding cliff (BBB&minus; &rarr; BBB)."),
            ],
            "ask": "When a methodological rewrite erases 85% of a decade’s gain—and correlated NGOs impose a 0.61-notch drag—should sovereign bond ratings rely blindly on one composite number?",
            "src": "India 2000–2023 Vintage Comparison & 2025 Exact UCM Counterfactuals (Fitch +0.079)",
        },
    ]

    for fd in findings:
        cards_html = ""
        for cls, title, text in fd["cards"]:
            cards_html += f'<div class="card {cls}"><div class="card-title">{title}</div><p>{text}</p></div>'
        pages.append(f"""
        <section class="page">
          <div>
            <div class="top-bar"><span class="top-kicker">{fd["badge"]}</span><span class="top-pg">PAGE {fd["pg"]} OF 12</span></div>
            <div class="mag-h1">{fd["h1"]}</div>
            <div class="mag-intro">{fd["intro"]}</div>
            <div class="analogy-box">{fd["analogy"]}</div>
            <div class="chart-wrap">
              {img_tag(fd["img"], fd["alt"])}
              <div class="chart-cap">{fd["cap"]}</div>
            </div>
            <div class="kpi-grid-3">{cards_html}</div>
          </div>
          <div>
            <div class="ask-box"><span class="ask-label">ASK THIS QUESTION</span>“{fd["ask"]}”</div>
            <div class="page-foot"><span>Source: {fd["src"]}</span><span>mutursprache.de &middot; CC BY-SA 4.0</span></div>
          </div>
        </section>
        """)

    # PAGE 9: INDIA DEEP-DIVE SPOTLIGHT TABLE
    pages.append("""
    <section class="page">
      <div>
        <div class="top-bar"><span class="top-kicker">SPOTLIGHT &middot; INSIDE INDIA’S 2025 VOICE &amp; ACCOUNTABILITY SCORE</span><span class="top-pg">PAGE 9 OF 12</span></div>
        <div class="mag-h1">Why V-Dem Alone Isn’t the Story—It’s the Correlated Cluster</div>
        <div class="mag-intro">Public debates often blame a single index like V-Dem or Reporters Without Borders. Opening WGI 2026’s exact parameter file for India’s 2025 Voice &amp; Accountability panel reveals something far deeper: <strong>both commercial risk agencies (+0.42) and citizen/firm surveys (+2.52) rate India positively</strong>—yet seven tightly correlated NGOs hold <strong>73.9%</strong> of the weight and pull the headline score negative (&minus;0.152).</div>

        <table class="mag-table">
          <thead>
            <tr><th>Source in India’s 2025 VA Panel</th><th>Category</th><th>Raw (0–1)</th><th>Error SD (&sigma;)</th><th>Implied Signal</th><th>UCM Weight</th><th>Net Push</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>WJP</strong> (World Justice Project)</td><td>NGO Expert</td><td>0.529</td><td>0.350</td><td>&minus;0.184</td><td><strong>18.03%</strong></td><td>&minus;0.0325</td></tr>
            <tr><td><strong>BTI</strong> (Bertelsmann Index)</td><td>NGO Expert</td><td>0.592</td><td>0.354</td><td>&minus;0.022</td><td><strong>17.66%</strong></td><td>&minus;0.0039</td></tr>
            <tr><td><strong>EIU</strong> (Economist Intelligence Unit)</td><td>Commercial</td><td>0.591</td><td>0.359</td><td><strong>+0.321</strong></td><td><strong>17.11%</strong></td><td>+0.0537</td></tr>
            <tr><td><strong>VDM</strong> (Varieties of Democracy)</td><td>NGO Expert</td><td>0.502</td><td>0.403</td><td>&minus;0.388</td><td><strong>13.59%</strong></td><td>&minus;0.0515</td></tr>
            <tr><td><strong>FRH</strong> (Freedom House)</td><td>NGO Expert</td><td>0.605</td><td>0.414</td><td>+0.026</td><td><strong>12.89%</strong></td><td>+0.0033</td></tr>
            <tr><td><strong>PRS</strong> (PRS Group ICRG)</td><td>Commercial</td><td>0.792</td><td>0.513</td><td><strong>+0.632</strong></td><td><strong>8.39%</strong></td><td>+0.0519</td></tr>
            <tr><td><strong>HRM</strong> (Human Rights Meas. Init.)</td><td>NGO Expert</td><td>0.412</td><td>0.599</td><td>&minus;0.814</td><td>6.15%</td><td>&minus;0.0489</td></tr>
            <tr><td><strong>RSF</strong> (Reporters Without Borders)</td><td>NGO Expert</td><td>0.320</td><td>0.776</td><td><strong>&minus;2.106</strong></td><td>3.67%</td><td><strong>&minus;0.0755</strong></td></tr>
            <tr><td><strong>OBI</strong> (Open Budget Survey)</td><td>NGO Expert</td><td>0.440</td><td>1.071</td><td>&minus;0.001</td><td>1.93%</td><td>&minus;0.0000</td></tr>
            <tr><td><strong>WCY</strong> (IMD World Competitiveness)</td><td>Firm Survey</td><td>0.580</td><td>2.662</td><td><strong>+2.450</strong></td><td><strong>0.31%</strong></td><td>+0.0075</td></tr>
            <tr><td><strong>GWP</strong> (Gallup World Poll)</td><td>Citizen Poll</td><td>0.644</td><td>2.796</td><td><strong>+2.598</strong></td><td><strong>0.28%</strong></td><td>+0.0072</td></tr>
          </tbody>
        </table>

        <div class="kpi-grid-2">
          <div class="card crimson">
            <div class="card-title">How Inverse-Variance Squaring Mutes Surveys</div>
            <p>Because WGI weights by <strong>1 / &sigma;&sup2;</strong>, WJP (&sigma; = 0.350) gets <strong>63.8&times;</strong> the weight of the Gallup World Poll (&sigma; = 2.796). Meanwhile, RSF’s extreme &minus;2.11 signal on just 3.7% weight pulls India down <strong>4&times; more</strong> than Gallup, IMD, and Freedom House lift it combined.</p>
          </div>
          <div class="card teal">
            <div class="card-title">What Happens Across All 6 Pillars</div>
            <p>The exact same split appears in <strong>Rule of Law</strong> (WJP alone holds 28.6% at &minus;0.49 while commercial risk averages +0.26 and surveys +0.11) and <strong>Political Stability</strong> (NGOs &minus;1.28 vs. surveys +1.00). Removing the correlated NGO cluster lifts India <strong>+0.613 Fitch notches</strong>.</p>
          </div>
        </div>

        <div class="fair-box"><strong>WHY THIS MATTERS FOR BBB&minus;:</strong> Fitch affirmed India at BBB&minus; Stable (one notch above speculative grade) while explicitly citing WGI governance as a structural constraint. When a sovereign sits one notch above junk, a +0.61-notch cluster penalty and a 2.17-notch noise band are not rounding errors—they are market-moving structural distortions.</div>
      </div>
      <div class="page-foot"><span>Source: outputs/india_2025_source_weights_detail.csv &amp; WGI 2026 Parameter Estimates</span><span>mutursprache.de &middot; CC BY-SA 4.0</span></div>
    </section>
    """)

    # PAGE 10: READER PLAYBOOK (YOU CAN SAY THIS / DO NOT SAY THIS)
    pages.append("""
    <section class="page">
      <div>
        <div class="top-bar"><span class="top-kicker">READER PLAYBOOK &middot; CREDIBLE SHARING &amp; GUARDRAILS</span><span class="top-pg">PAGE 10 OF 12</span></div>
        <div class="mag-h1">How to Talk About This Fairly—Without Overstating the Case</div>
        <div class="mag-intro">Methodological criticism earns respect with economists, rating analysts, and journalists when it stays <strong>100% inside what the public data prove</strong>. Use the 3-step verification test and verified sharing ledger below before forwarding or quoting this audit.</div>

        <div class="kpi-grid-3">
          <div class="card"><div class="card-title">Step 1 &middot; Check the Noise Band</div><p>Never treat a WGI rank or credit notch as razor-sharp without checking the correlated-error 90% band (1.80–2.18 notches median).</p></div>
          <div class="card amber"><div class="card-title">Step 2 &middot; Check Who Holds the Mic</div><p>Ask how much weight goes to correlated NGOs vs. commercial risk desks and citizen/firm surveys (99.4% vs. 0.6% in India VA).</p></div>
          <div class="card teal"><div class="card-title">Step 3 &middot; Check Scale &amp; Vintage</div><p>Verify whether a model uses percentile ranks or WGI 2026’s new 0–100 score, and check if past years were retroactively revised.</p></div>
        </div>

        <div class="play-cols">
          <div class="play-box">
            <div class="play-head">&#10003; You Can Say This (100% Verified in Public Files)</div>
            <ul>
              <li><strong>Surveys get muted:</strong> In India’s 2025 VA score, NGOs (73.9%) and commercial desks (25.5%) hold 99.4% weight; Gallup and IMD get 0.6%.</li>
              <li><strong>Error bars are 44%–62% too narrow:</strong> Real UCM residual correlations violate conditional independence (1.44&times;–1.62&times;), on top of 5%–12% LOCF compression.</li>
              <li><strong>MCC ran a 16-year noise cliff:</strong> 72.0% of ConCor-blocked countries (89.3% true) sat inside the 90% CI; 9 failed at exact 0.000.</li>
              <li><strong>Fitch’s #1 input carries ~2 notches of noise:</strong> WGI (22.1% wt.) injects 1.80–2.18 notches of median 90% noise (India: 1.80–2.17n around BBB&minus;).</li>
              <li><strong>Scale-swap hazard is massive:</strong> Feeding WGI 2026’s default 0–100 score into Fitch’s +0.079 formula shifts 64.6% of nations &ge; 0.50n.</li>
              <li><strong>India’s 2020 vintage flip &amp; NGO cluster:</strong> WGI 2026 erased 85% of India’s 2014–23 gain via a 2020 sign flip; excluding all NGOs lifts India +0.613n.</li>
            </ul>
          </div>
          <div class="play-box dont">
            <div class="play-head">&#10007; Do Not Say This (Not Supported by the Files)</div>
            <ul>
              <li><strong>Do not blame V-Dem alone:</strong> Removing V-Dem moves India by only +0.080 Fitch notches (+1.01 pp). The real driver is the correlated NGO cluster (+0.613n) and 2-notch error bands.</li>
              <li><strong>Do not claim WGI 2026 crushed every country:</strong> Globally, the pure 2023 vintage median shift is tiny (&minus;0.017n; only 1.0% &ge; 0.50n). The real issue is regional asymmetry and India’s retroactive trend flip.</li>
              <li><strong>Do not allege a secret World Bank conspiracy:</strong> Every distortion stems from documented mathematical choices (PCA inverse-variance weights, independence SE shortcut, 0–100 rescaling)—not hidden orders.</li>
              <li><strong>Do not claim Fitch ignores fiscal debt:</strong> Debt, growth, and external buffers still represent 77.9% of Fitch’s SRM—the flaw is letting one noisy perception index outweigh every fiscal pillar.</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="page-foot"><span>Ajay Kumar &middot; WGI 2026 Sovereign Audit Reader Playbook &middot; mutursprache.de</span><span>December 2026 &middot; CC BY-SA 4.0</span></div>
    </section>
    """)

    # PAGE 11: PLAIN-ENGLISH GLOSSARY & OPEN VERIFICATION
    pages.append("""
    <section class="page">
      <div>
        <div class="top-bar"><span class="top-kicker">REFERENCE &middot; PLAIN-ENGLISH GLOSSARY &amp; OPEN VERIFICATION</span><span class="top-pg">PAGE 11 OF 12</span></div>
        <div class="mag-h1">Plain-English Glossary &amp; 100% Open-Science Verification</div>
        <div class="mag-intro">Every technical term used in this guide translated into everyday English—paired with the exact primary archives so any citizen, student, or rating analyst can verify every number independently.</div>

        <table class="mag-table">
          <thead><tr><th style="width:28%;">Term / Metric</th><th>What It Means in Plain English</th></tr></thead>
          <tbody>
            <tr><td><strong>UCM (Unobserved Components Model)</strong></td><td>The World Bank’s statistical blender that combines 35 perception sources into 6 governance scores, weighting each source by how closely it agrees with the rest of the pool.</td></tr>
            <tr><td><strong>Conditional Independence</strong></td><td>WGI’s assumption that mistakes across sources are completely unrelated. When NGOs and risk desks react to the same headlines, this assumption breaks and error bars become 44%–62% too narrow.</td></tr>
            <tr><td><strong>LOCF (Carry-Forward)</strong></td><td>Repeating a country’s older survey score in years when no new poll ran. WGI 2026 admits this shrinks published 2025 standard errors by another 5.2%–11.5%.</td></tr>
            <tr><td><strong>MCC Hard Hurdle (ConCor)</strong></td><td>U.S. statutory pass/fail gate requiring a country’s WGI Control of Corruption score to sit strictly above its income-peer median (&gt; 0.00) to qualify for multi-hundred-million-dollar aid compacts.</td></tr>
            <tr><td><strong>Fitch SRM &amp; QO</strong></td><td>Fitch Ratings’ 18-variable Sovereign Rating Model (quantitative starting point, where WGI is #1 at 22.1% weight) plus its Qualitative Overlay (&plusmn;3-notch committee adjustment).</td></tr>
            <tr><td><strong>0.50-Notch Rounding Cliff</strong></td><td>Because Fitch rounds continuous SRM scores at .50 midpoints (e.g., 6.50 = BBB&minus;, 7.50 = BBB), a 6.33-point WGI shift can move a sovereign’s baseline credit rating by a full notch.</td></tr>
            <tr><td><strong>Scale-Swap Shock</strong></td><td>The artificial rating shift (&minus;0.78n to +1.80n) triggered if WGI 2026’s new default 0–100 score is plugged into Fitch’s +0.079 formula built for 0–100 percentile ranks.</td></tr>
            <tr><td><strong>Vintage Revision / Sign Flip</strong></td><td>When a new release retroactively re-estimates past years—for India, revising 2005–2019 upward and 2020–2023 downward to erase 85% of a decade’s reported gain.</td></tr>
          </tbody>
        </table>

        <table class="mag-table">
          <thead><tr><th style="width:22%;">Audit Pillar</th><th style="width:36%;">Primary Public Archive Audited</th><th>Verified Headline Checksum</th></tr></thead>
          <tbody>
            <tr><td><strong>Phases 1 &amp; 2</strong><br/>WGI UCM &amp; SEs</td><td>WGI 2026 Reproducibility Package (35 sources, n = 208–215) &amp; Dec 2025 / Sep 2026 Methodology PDFs</td><td>India VA: 99.4% Expert / 0.6% Survey; Global equal-wt P95 = 62.9 pp; Correlated-error SE inflation = 1.44&times;–1.62&times;.</td></tr>
            <tr><td><strong>Phase 3A</strong><br/>MCC Aid Cliff</td><td>U.S. MCC Scorecard Lab JSON Archives (FY2012–FY2027, 1,377 country-years with WGI SE)</td><td>72.0% (108/150) ConCor rejections in pub 90% CI (89.3% true); 9 exact 0.000 failures; FY26 Gov. Acct. escape hatch.</td></tr>
            <tr><td><strong>Phases 3B &amp; 3C</strong><br/>Fitch SRM &amp; Vintage</td><td>Fitch Master Criteria (2020–2026), Interactive SRM (2025), &amp; WGI 2024 Legacy (wgidataset.dta)</td><td>Median 90% noise = 1.80–2.18n (91%–95% &ge; 1n); Scale-Swap 64.6% &ge; 0.50n; India 2014–23 swing &minus;0.41n; No NGO +0.613n.</td></tr>
          </tbody>
        </table>

        <div class="fair-box"><strong>100% OPEN SCIENCE — VERIFY EVERY NUMBER YOURSELF:</strong> Full 19-page White Paper v2.0, Standalone Figure Explainers, 6 WhatsApp Infographic Cards, verified CSV outputs, and Python replication scripts are archived under <strong>CC BY-SA 4.0</strong> at <strong>mutursprache.de (ISSN 3056-6541)</strong> and <code>github.com/ruralhuman/wgi-sovereign-audit</code> (companion to <code>vdem-v16-audit-india</code>).</div>
      </div>
      <div class="page-foot"><span>Ajay Kumar (Münster, Germany) &middot; WGI 2026 Visual Guide</span><span>December 2026 &middot; CC BY-SA 4.0</span></div>
    </section>
    """)

    # PAGE 12: MAGAZINE CLOSING NOTE
    pages.append("""
    <section class="page cover-page">
      <div class="cover-frame" style="justify-content: space-between; text-align: center;">
        <div class="cover-top-row">
          <div class="cover-kicker">WGI 2026 SOVEREIGN AUDIT &middot; CLOSING NOTE</div>
          <div class="cover-rel">MUTURSPRACHE.DE</div>
        </div>
        <div style="margin: auto 8mm;">
          <div style="font-family:'DejaVu Serif', Georgia, serif; font-size: 22pt; line-height: 1.32; color: #FFFFFF; font-style: italic; margin-bottom: 18px;">
            “Sovereign credit and development aid are too consequential to rest on unexamined perception noise—and honest policy begins with honest measurement.”
          </div>
          <div style="font-size: 10pt; line-height: 1.55; color: #CBD5E1; max-width: 148mm; margin: 0 auto 24px auto;">
            Every chart, percentage, rating-notch band, and aid-cutoff count in this guide is reproduced directly from the World Bank’s public WGI 2024 &amp; 2026 releases, U.S. MCC Scorecard Lab archives (FY2012–FY2027), and Fitch Ratings’ published Sovereign Rating Criteria (2020–2026). All Python replication scripts, CSV tables, and White Paper manuscripts are open for independent verification.
          </div>
          <div class="cover-pills">
            <div class="cover-pill"><strong>Author &amp; Publication</strong><span>Ajay Kumar &middot; Münster, Germany<br/>mutursprache.de &middot; ISSN 3056-6541</span></div>
            <div class="cover-pill"><strong>Open-Science Archive</strong><span>github.com/ruralhuman/<br/>wgi-sovereign-audit (v2.0.0)</span></div>
            <div class="cover-pill"><strong>Edition &amp; License</strong><span>Magazine Visual Guide<br/>December 2026 &middot; CC BY-SA 4.0</span></div>
          </div>
        </div>
        <div class="cover-foot">
          <div>Companion to the V-Dem Forensic Methodological Audit Trilogy (White Papers I–III)</div>
          <div><strong>CC BY-SA 4.0</strong></div>
        </div>
      </div>
    </section>
    """)

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>WGI 2026 Sovereign Audit — Plain-English Visual Explainer Magazine (v2.0)</title>
  <style>{MAG_CSS}</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""

    html_out = DOCS_DIR / "WGI_2026_Visual_Explainer_Magazine.html"
    pdf_out = REL_DIR / "WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    weasyprint.HTML(string=full_html, base_url=str(DOCS_DIR.resolve())).write_pdf(str(pdf_out))
    print(f"  [OK] Saved Magazine HTML: {html_out}")
    print(f"  [OK] Saved Magazine PDF:  {pdf_out} ({pdf_out.stat().st_size / 1e6:.2f} MB)")
    return pdf_out


# ---------------------------------------------------------------------------
# PART 3: 7-PAGE STANDALONE FIGURE EXPLAINERS (Markdown + PDF, V-Dem WP3 Style)
# ---------------------------------------------------------------------------
FIGEXP_CSS = r"""
@page {
  size: A4;
  margin: 16mm 15mm 17mm 15mm;
  @bottom-left {
    content: "mutursprache.de (ISSN 3056-6541)  |  WGI 2026 Sovereign Audit — Figure Explainers";
    font-family: "DejaVu Sans", Arial, sans-serif;
    font-size: 7.3pt;
    color: #64748B;
    border-top: 0.6pt solid #CBD5E0;
    padding-top: 4pt;
  }
  @bottom-right {
    content: "Page " counter(page) " of " counter(pages);
    font-family: "DejaVu Sans", Arial, sans-serif;
    font-size: 7.3pt;
    font-weight: bold;
    color: #18345C;
    border-top: 0.6pt solid #CBD5E0;
    padding-top: 4pt;
  }
}
* { box-sizing: border-box; }
body { font-family: "DejaVu Serif", Georgia, serif; font-size: 9pt; line-height: 1.44; color: #1E293B; margin: 0; }
.kicker { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 7.6pt; font-weight: bold; letter-spacing: 0.08em; color: #9C2828; text-transform: uppercase; margin-bottom: 4pt; }
h1 { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 16.5pt; color: #18345C; margin: 0 0 6pt 0; }
.sub { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 9pt; color: #475569; margin-bottom: 8pt; }
h2 { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 11.5pt; color: #18345C; border-bottom: 1.2pt solid #CBD5E0; padding-bottom: 3pt; margin: 0 0 7pt 0; }
.fig-page { page-break-before: always; break-before: page; }
table { width: 100%; border-collapse: collapse; margin: 8pt 0 10pt 0; font-family: "DejaVu Sans", Arial, sans-serif; font-size: 7.8pt; }
th { background: #18345C; color: #FFFFFF; padding: 4.5pt 6pt; text-align: left; }
td { padding: 4pt 6pt; border: 0.5pt solid #CBD5E0; vertical-align: top; }
tr:nth-child(even) td { background: #F8FAFC; }
.notice { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 8pt; background: #F8FAFC; border-left: 3pt solid #18345C; border: 0.5pt solid #CBD5E0; border-left-width: 3pt; padding: 7pt 9pt; margin: 8pt 0 10pt 0; }
.caveat { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 8.1pt; background: #F8F4E8; border: 0.6pt solid #D9CBB0; border-left: 3pt solid #9C2828; padding: 7pt 9pt; margin-top: 8pt; }
.caveat-title { font-weight: bold; font-size: 7.6pt; letter-spacing: 0.05em; color: #9C2828; text-transform: uppercase; margin-bottom: 3pt; }
.fig-box { border: 0.6pt solid #CBD5E0; padding: 5pt; background: #FFFFFF; margin: 6pt 0 8pt 0; text-align: center; }
.fig-box img { width: 100%; max-height: 112mm; object-fit: contain; display: block; margin: 0 auto 4pt auto; }
.fig-cap { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 7.5pt; color: #475569; text-align: left; }
ul { margin: 4pt 0 6pt 0; padding-left: 16pt; }
li { margin-bottom: 4pt; text-align: justify; }
p { margin: 0 0 6pt 0; text-align: justify; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 7.6pt; background: #F1F5F9; padding: 0.8pt 2.5pt; border-radius: 2pt; }
"""

FIG_EXPLAINERS = [
    (
        "Fig 1", "fig01_wgi_equal_weight_and_pillars",
        "WGI 2026 Source Architecture & The Equal-Weight Illusion",
        "Panel A shows India’s 2025 mutually exclusive UCM weight shares across 4 source pillars (100% total). Panel B contrasts global 95th-percentile absolute rank shifts under equal weighting against India’s uniform upward shift (+8.01 pp = +0.63 Fitch notches).",
        "This figure tests whether WGI behaves like a balanced blend of citizen surveys and expert panels—or whether its Unobserved Components Model (UCM) concentrates control in tightly agreeing expert clusters.",
        [
            "<strong>Panel A (India 2025 Mutually Exclusive UCM Weights):</strong> In Voice &amp; Accountability, NGOs (73.9%) and commercial risk desks (25.5%) control <strong>99.4%</strong> of total weight, leaving Gallup World Poll (+2.60 signal) and IMD Competitiveness (+2.45) at <strong>0.6%</strong> combined. Expert and commercial panels similarly dominate PV (94.3%), RL (86.4%), RQ (79.2%), and CC (77.0%).",
            "<strong>Panel B (Global UCM vs. Equal-Weight Rank Shifts):</strong> Replacing UCM precision weights with simple equal weights across available sources shifts global 95th-percentile ranks by <strong>62.9 pp</strong> in VA (where global rank correlation collapses to <code>r = 0.05</code>), 26.9 pp in RQ, and 24.3 pp in CC—while lifting India across all 6 dimensions simultaneously (+8.01 pp mean = +0.63 Fitch notches).",
        ],
        "Equal weighting is a diagnostic benchmark rather than a claim that every survey is equally reliable. Its significance lies in refuting WGI 2026’s claim that scores are insensitive to weighting choices—and exposing how inverse-variance squaring silences representative citizen surveys.",
    ),
    (
        "Fig 2", "fig02_correlated_error_and_se_inflation",
        "Violation of Conditional Independence & Standard Error Understatement",
        "Panel A maps lower-triangle off-diagonal UCM residual correlations in Control of Corruption (2025, diagonal masked). Panel B shows the resulting true standard error inflation over WGI’s published SEs (+44.0% to +61.7%).",
        "This figure tests WGI’s foundational error assumption—that measurement mistakes across its 35 sources are mutually uncorrelated (<code>Cov(ε_k, ε_m) = 0</code>).",
        [
            "<strong>Panel A (Off-Diagonal Residual Correlations, CC 2025):</strong> Masking the 1.00 diagonal exposes structured within-cluster positive error correlations (WCY–GCS +0.49, PIA–IFD +0.40, PIA–GII +0.37, GII–ADB +0.34) alongside systematic negative cross-cluster divergences between commercial risk desks and survey/multilateral sources (WMO–WCY &minus;0.50, WJP–PIA &minus;0.47, PIA–GWP &minus;0.47).",
            "<strong>Panel B (True SE Inflation Across All 6 Dimensions):</strong> Plugging the empirical residual covariance matrix into the composite variance formula proves WGI’s published SEs understate true uncertainty by <strong>+44.0% (PV) to +61.7% (VA)</strong> (1.44&times;–1.62&times;; CC = 1.578&times;), compounding an extra 5.2%–11.5% LOCF carry-forward compression admitted in WGI 2026 Sec. 5.3.",
        ],
        "Positive residual covariance does not mean underlying sources are fabricated; it reflects shared information ecosystems and analytical frames. Ignoring it, however, creates artificially tight 90% confidence intervals across every downstream policy application.",
    ),
    (
        "Fig 3", "fig03_mcc_16yr_grant_cliff",
        "The 16-Year MCC Grant Cliff (FY2012–FY2027)",
        "Panel A ranks all 150 MCC rejections blocked solely by WGI Control of Corruption by distance below 0.00 in published WGI SEs. Panel B tracks annual decisive noise rates across 16 fiscal cycles alongside MCC’s FY2026 overhaul.",
        "This figure audits what happens when a noisy governance estimate is turned into a binary statutory cutoff gating $300M–$700M U.S. Millennium Challenge Corporation grant compacts.",
        [
            "<strong>Panel A (All 150 ConCor-Blocked Rejections):</strong> <strong>72.0% (108/150)</strong> of countries disqualified solely on WGI Control of Corruption sat inside WGI’s own published 90% CI around 0.00 (54.7% within 1.0 SE), rising to <strong>89.3% (134/150)</strong> under true correlated-error SEs (1.578&times;). Nine countries—including El Salvador ’19 (15/20) and Kenya ’20 (15/20)—failed at an exact <code>0.000</code>.",
            "<strong>Panel B (16-Cycle Persistence &amp; FY2026 Overhaul):</strong> Across all 625 decisive ConCor rulings, an average of <strong>45.9%</strong> fell inside the published 90% CI (63.7% true). In FY2026–27, MCC added a Government Accountability escape hatch (rescuing 11 &amp; 12 nations)—yet 100% of remaining pure ConCor blocks (2/2 in FY26, 3/3 in FY27) still fell inside WGI’s noise band.",
        ],
        "Falling inside a 90% confidence interval does not prove a country is corruption-free; it proves WGI’s data cannot statistically distinguish that country from passing peers on the opposite side of 0.00.",
    ),
    (
        "Fig 4", "fig04_fitch_srm_uncertainty_and_scaleswap",
        "Fitch Sovereign Rating Model — Measurement Noise & Scale-Swap Shock (2025 WGI)",
        "Panel A plots full 90% governance noise bands in Fitch SRM notches for 16 focus sovereigns (highlighting India’s 1.19 &rarr; 2.17n band). Panel B maps the WGI 2026 Scale-Swap Shock across all 206 economies.",
        "This figure translates WGI 2026 into Fitch Ratings’ active April 27, 2026 Sovereign Rating Model, where WGI is the #1 single variable (22.1% weight, +0.079 notches per percentile point).",
        [
            "<strong>Panel A (Governance Noise Inside Fitch’s #1 Input):</strong> Because WGI’s six dimensions correlate at <code>r = 0.819</code> in 2025, averaging them does not wash out error. True correlated-error 90% noise spans a global median of <strong>1.80–2.18 notches</strong> (90.8%–94.7% of all 206 sovereigns &ge; 1.00 full notch; India: <strong>1.80–2.17n</strong> around BBB&minus;).",
            "<strong>Panel B (WGI 2026 Scale-Swap Shock):</strong> WGI 2026 dropped <code>pctrank</code> from its default workbook in favor of a tail-compressed <code>0–100</code> score while Fitch’s April 2026 criteria still specifies percentile ranks. Substituting scales shifts <strong>64.6% (133/206)</strong> of sovereigns &ge; 0.50n and <strong>35.9% (74/206)</strong> &ge; 1.00 full notch (LUX &minus;0.65n, JPN &minus;0.64n vs. ZWE +1.80n, RUS +1.67n, IND +0.67n).",
        ],
        "Fitch committees apply a &plusmn;3-notch Qualitative Overlay (QO) on top of the SRM, yet 38% of ratings match SRM exactly (79% within &plusmn;1n), and Fitch’s QO criteria explicitly rely on WGI’s understated published margins of error.",
    ),
    (
        "Fig 5", "fig05_global_vintage_shock_2023",
        "Global WGI 2024 → WGI 2026 Pure Vintage Revision in Fitch SRM Notches (2023 Overlap)",
        "Panel A compares mean and median pure 2023 vintage shifts across World Bank regions. Panel B displays the 8 largest losers, 8 largest gainers, and India/Philippines benchmarks (n = 199).",
        "This figure holds the calendar year strictly constant at 2023 (calibrated <code>mid_nm1</code> formula, MAE = 0.0298 pp) to isolate pure methodological revisions between WGI 2024 and WGI 2026.",
        [
            "<strong>Panel A (Regional Asymmetry):</strong> While the global cross-sectional median shift is near zero (&minus;0.017n; only 1.0% &ge; 0.50n), regional means diverge cleanly: <strong>East Asia &amp; Pacific (&minus;0.143n, n=32)</strong> and <strong>South Asia (&minus;0.096n mean / &minus;0.135n median, n=8)</strong> moved downward, whereas <strong>Europe &amp; Central Asia (+0.063n, n=51)</strong> and <strong>Latin America (+0.041n, n=36)</strong> moved upward.",
            "<strong>Panel B (Biggest Tail Revisions):</strong> Five of the top-10 global pure vintage gainers are heavily authoritarian or sanctioned regimes (Turkmenistan +0.37n, North Korea +0.36n, Belarus +0.35n, Russia +0.34n, Azerbaijan +0.33n), whereas top losers cluster in Asia-Pacific, the Gulf, and South Asia (Marshall Islands &minus;0.71n, Bahrain &minus;0.40n, Brunei &minus;0.39n, UAE &minus;0.32n, Philippines &minus;0.30n, India &minus;0.20n).",
        ],
        "Cross-sectional 2023 vintage shifts are modest for most countries (only 2/199 cross &plusmn;0.50n)—proving why candid audits rank vintage cross-sections below correlated-error noise (1.80–2.18n) while flagging systematic regional and longitudinal trend shifts.",
    ),
    (
        "Fig 6", "fig06_india_deep_dive_vintage_and_counterfactuals",
        "India Case Study — Retroactive Vintage Reversal & The +0.61-Notch NGO Cluster Penalty",
        "Panel A tracks India’s 2000–2023 composite percentile rank across WGI 2024 and WGI 2026. Panel B maps India’s 2025 exact UCM counterfactuals onto Fitch’s 0.50-notch rounding cliff (BBB&minus; &rarr; BBB).",
        "This figure synthesizes how retroactive vintage rewrites and correlated NGO weighting compound for a major investment-grade borderline sovereign (India, Fitch BBB&minus; Stable).",
        [
            "<strong>Panel A (2000–2023 Retroactive Trend Reversal):</strong> WGI 2026 revised India <em>upward</em> in every benchmark year from 2005–2019 (+1.06 to +3.65 pp) and <em>downward</em> in 2020–2023 (&minus;1.08 to &minus;2.53 pp). That <strong>2020 sign flip</strong> erases <strong>85%</strong> of India’s 2014–2023 gain (+6.19 pp &rarr; +0.95 pp; &minus;0.41n swing) and flips 2016–2023 from +2.64 pp to &minus;2.97 pp (&minus;0.44n swing).",
            "<strong>Panel B (2025 Exact Counterfactual Fitch Notch Ladder):</strong> Removing V-Dem alone moves India only <strong>+0.080n</strong> (+1.01 pp) and removing the V-Dem/FRH/RSF trio moves India +0.130n (+1.65 pp). Removing the full correlated NGO cluster lifts India <strong>+7.76 pp (+0.613 Fitch notches)</strong>, clearing Fitch’s 0.50n cliff (VA +14.4, PV +13.0, RL +7.0, CC +7.0 pp).",
        ],
        "Counterfactual source removal does not imply NGO sources should be ignored; it demonstrates that UCM’s independence assumption concentrates excessive correlated influence inside one institutional cluster.",
    ),
]


def build_figure_explainers() -> Path:
    print("\n=== PART 3: BUILDING 7-PAGE FIGURE EXPLAINERS (MD + PDF) ===")
    # 1. Write docs/figure-explainers.md
    md_lines = [
        "# WGI 2026 Sovereign Audit — Figure Explainers (Figures 1–6)",
        "",
        "Non-expert, publication-ready walkthroughs for all six dual-panel quantitative figures in the **WGI 2026 Sovereign Audit White Paper (v2.0)** (`docs/WGI_2026_Sovereign_Audit_White_Paper.md`).",
        "",
        "---",
        "",
    ]
    index_rows = ""
    fig_pages_html = ""
    for tag, stem, title, cap, lead, bullets, caveat in FIG_EXPLAINERS:
        index_rows += f"<tr><td><strong>{tag}</strong></td><td>White Paper v2.0</td><td>{title}</td></tr>"
        img_src = b64_img(FIG_DIR / f"{stem}.png")
        img_el = f'<img src="{img_src}" alt="{stem}" />' if img_src else f'<div style="padding:18px;color:#9C2828;">[{stem}.png]</div>'
        bul_html = "".join(f"<li>{b}</li>" for b in bullets)
        fig_pages_html += f"""
        <div class="fig-page">
          <h2>{tag} &mdash; {title}</h2>
          <div class="fig-box">{img_el}<div class="fig-cap"><strong>{tag} (White Paper v2.0).</strong> {cap}</div></div>
          <p>{lead}</p>
          <ul>{bul_html}</ul>
          <div class="caveat"><div class="caveat-title">CAVEATS &amp; SUMMARY EXPLAINER</div>{caveat}</div>
        </div>
        """
        def clean_md(txt: str) -> str:
            return (txt.replace('<strong>', '**').replace('</strong>', '**')
                .replace('<code>', '`').replace('</code>', '`')
                .replace('<em>', '*').replace('</em>', '*')
                .replace('&amp;', '&').replace('&minus;', '−')
                .replace('&times;', '×').replace('&ge;', '≥')
                .replace('&rarr;', '→').replace('&plusmn;', '±'))
        md_lines.extend([f'## {tag} — {title}', '', f'![{tag}](../figures/{stem}.png)', '', clean_md(lead), ''])
        for b in bullets:
            md_lines.append(f'* {clean_md(b)}')
        md_lines.extend(['', f'> **Caveats & Summary Explainer:** {clean_md(caveat)}', '', '---', ''])

    md_out = DOCS_DIR / "figure-explainers.md"
    md_out.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"  [OK] Saved Markdown Figure Explainers: {md_out}")

    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>WGI 2026 Figure Explainers</title><style>{FIGEXP_CSS}</style></head>
<body>
  <div class="kicker">COMPARATIVE POLITICAL ECONOMY &middot; OPEN-SCIENCE AUDIT COMPANION</div>
  <h1>WGI 2026 Figure Explainers (White Paper v2.0)</h1>
  <div class="sub">Non-expert, publication-ready walkthroughs for all six quantitative figures in the WGI 2026 Sovereign Audit (<em>From Perception Noise to Sovereign Credit &amp; Aid Cliffs?</em>, December 27, 2026).</div>
  <table>
    <tbody>
      <tr><td style="width:26%;"><strong>Author &amp; Series:</strong></td><td>Ajay Kumar (mutursprache.de, ISSN 3056-6541) &mdash; Companion Guide to WGI 2026 White Paper v2.0</td></tr>
      <tr><td><strong>Scope &amp; Figures:</strong></td><td>6 dual-panel quantitative figures (Figs 1&ndash;6; 300 DPI PNG + vector SVG)</td></tr>
      <tr><td><strong>Audited Archives:</strong></td><td>World Bank WGI 2026 &amp; 2024, U.S. MCC Scorecards (FY2012&ndash;FY2027, n=1,377), Fitch Sovereign Criteria (27 Apr 2026, n=206)</td></tr>
      <tr><td><strong>Replication Repo:</strong></td><td><code>https://github.com/ruralhuman/wgi-sovereign-audit</code> &middot; CC BY-SA 4.0</td></tr>
    </tbody>
  </table>
  <div class="notice"><strong>NOTATION &amp; SCOPE NOTICE:</strong> Each explainer distinguishes raw rescaled source inputs from UCM-weighted composites, flags exact sample denominators (<code>n = 206&ndash;215</code> WGI economies; <code>n = 1,377</code> MCC country-years; <code>n = 199</code> 2023 vintage overlap), and explicitly states what each chart can—and cannot—prove on its own.</div>
  <h2>Quick Index of Quantitative Figures</h2>
  <table>
    <thead><tr><th style="width:14%;">Figure</th><th style="width:20%;">Document</th><th>Title &amp; Core Question</th></tr></thead>
    <tbody>{index_rows}</tbody>
  </table>
  {fig_pages_html}
</body></html>"""

    pdf_out = REL_DIR / "WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf"
    weasyprint.HTML(string=html, base_url=str(DOCS_DIR.resolve())).write_pdf(str(pdf_out))
    print(f"  [OK] Saved Figure Explainers PDF: {pdf_out} ({pdf_out.stat().st_size / 1e6:.2f} MB)")
    return pdf_out


# ---------------------------------------------------------------------------
# PART 4: OPEN-SCIENCE REPOSITORY MARKUP & GOVERNANCE FILES (V-Dem Parity)
# ---------------------------------------------------------------------------
def build_repo_docs():
    print("\n=== PART 4: WRITING OPEN-SCIENCE REPOSITORY MARKUP & GOVERNANCE DOCS ===")

    # 1. requirements.txt
    req = "\n".join([
        "numpy>=1.26",
        "pandas>=2.1",
        "openpyxl>=3.1",
        "matplotlib>=3.8",
        "markdown>=3.5",
        "weasyprint>=60.0",
        "pypdfium2>=4.25",
        "pypdf>=4.0",
    ]) + "\n"
    (ROOT / "requirements.txt").write_text(req, encoding="utf-8")
    print("  [OK] Wrote requirements.txt")

    # 2. CITATION.cff
    cff = """cff-version: 1.2.0
message: "If you use this audit repository, scripts, white paper, or visual explainers, please cite it as below."
type: software
title: "WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs"
version: "2.0.0"
date-released: "2026-12-27"
license: "CC-BY-SA-4.0"
repository-code: "https://github.com/ruralhuman/wgi-sovereign-audit"
url: "https://mutursprache.de"
keywords:
  - "world-bank"
  - "wgi"
  - "governance-indicators"
  - "sovereign-credit"
  - "fitch-ratings"
  - "mcc"
  - "econometrics"
  - "india"
  - "open-science"
abstract: "Open-science forensic methodological audit of the World Bank Worldwide Governance Indicators (WGI 2026) Unobserved Components Model (UCM), correlated-error standard error understatement, 16-year U.S. MCC grant-eligibility fragility (FY2012-FY2027), Fitch Ratings Sovereign Rating Model transmission (April 27, 2026 Master Criteria), WGI 0-100 scale-swap distortion, and retroactive vintage drift across 206 economies."
authors:
  - family-names: "Kumar"
    given-names: "Ajay"
    address: "Münster"
    country: "DE"
identifiers:
  - type: other
    value: "ISSN 3056-6541"
    description: "mutursprache publication ISSN"
references:
  - type: report
    title: "From Perception Noise to Sovereign Credit & Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)"
    authors:
      - family-names: "Kumar"
        given-names: "Ajay"
    year: 2026
    url: "https://github.com/ruralhuman/wgi-sovereign-audit"
    license: "CC-BY-SA-4.0"
  - type: dataset
    title: "Worldwide Governance Indicators (WGI) 2026 Release & Reproducibility Package"
    authors:
      - name: "World Bank Group (DECIG)"
    year: 2026
    url: "https://www.govindicators.org"
"""
    (ROOT / "CITATION.cff").write_text(cff, encoding="utf-8")
    print("  [OK] Wrote CITATION.cff")

    # 3. figures/README.md (mirroring V-Dem images/README.md)
    fig_readme = """# Audit Figures & WhatsApp Infographic Cards

**License:** All figures and infographic cards in this directory are released under **CC BY-SA 4.0** (attribute Ajay Kumar / `mutursprache.de`, World Bank WGI 2026, U.S. MCC, and Fitch Ratings 2026).

Visual assets for the **WGI 2026 Sovereign Audit White Paper (v2.0)**, **Figure Explainers**, and **Plain-English Visual Explainer Magazine**. For non-expert walkthroughs of all six quantitative charts, see [`../docs/figure-explainers.md`](../docs/figure-explainers.md).

## Quantitative Dual-Panel Figures (`fig01`–`fig06`, SVG + 300-DPI PNG)

| File Stem | Generator Script | Description |
| :--- | :--- | :--- |
| `fig01_wgi_equal_weight_and_pillars.{svg,png}` | `scripts/wgi_phase4_charts.py` | India 2025 mutually exclusive UCM weight shares (`99.4%` NGO/Commercial vs. `0.6%` Surveys in `VA`) & global 2025 UCM vs. equal-weight rank shifts (`62.9 pp` P95 in `VA`; India `+8.01 pp` / `+0.63n`). |
| `fig02_correlated_error_and_se_inflation.{svg,png}` | `scripts/wgi_phase4_charts.py` | Lower-triangle off-diagonal UCM residual correlation heatmap (`CC`, `2025`, diagonal masked) & true correlated-error SE inflation across all six dimensions (`+44.0%` to `+61.7%`). |
| `fig03_mcc_16yr_grant_cliff.{svg,png}` | `scripts/wgi_phase4_charts.py` | Ranked noise-band audit of all `150` MCC `ConCor`-blocked rejections (`72.0%` inside published `90%` CI; `89.3%` true; `9` exact `0.000` failures) & 16-year decisive noise rate (`FY2012–FY2027`). |
| `fig04_fitch_srm_uncertainty_and_scaleswap.{svg,png}` | `scripts/wgi_phase4_charts.py` | Focus-16 sovereigns’ `90%` governance noise bands in Fitch SRM notches (`India: 1.19 → 2.17n`) & WGI 2026 `0–100` Scale-Swap Shock across `206` sovereigns (`64.6% ≥ 0.50n`). |
| `fig05_global_vintage_shock_2023.{svg,png}` | `scripts/wgi_phase4_charts.py` | Global `WGI 2024 → WGI 2026` pure `2023` vintage revision by World Bank region (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`) & top tail gainers/losers (`n = 199`). |
| `fig06_india_deep_dive_vintage_and_counterfactuals.{svg,png}` | `scripts/wgi_phase4_charts.py` | India `2000–2023` retroactive trend reversal (`2020` sign flip erasing `85%` of `2014–2023` gain) & `2025` exact counterfactual Fitch SRM notch ladder (`No VDM +0.080n` vs. `No NGO +0.613n`). |

## Programmatic Public-Explainer / WhatsApp Cards (`wgi_card_01`–`wgi_card_06`, 300-DPI PNG)

| File | Generator Script | Flaw Summarized |
| :--- | :--- | :--- |
| `wgi_card_01.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #1 — The Echo-Chamber Microphone:** `99.4%` NGO/Commercial weight vs. `0.6%` Gallup/IMD in India `VA`; `62.9 pp` global P95 shift; `+0.63n` India equal-weight gain. |
| `wgi_card_02.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #2 — The Shrinking Margin of Error:** `+44%` to `+62%` correlated-error SE understatement across all 6 dimensions + `5.2%–11.5%` World Bank admitted LOCF compression. |
| `wgi_card_03.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #3 — The Aid Grant Cliff (MCC `FY12–FY27`):** `72.0%` (`89.3%` true) of `ConCor`-blocked rejections inside WGI’s `90%` noise band; `9` exact `0.000` failures; `FY26` escape hatch. |
| `wgi_card_04.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #4 — Two Notches of Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.80–2.18` notches median noise (`91%–95% ≥ 1.0n`; India `1.80–2.17n` around `BBB−`). |
| `wgi_card_05.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #5 — The `0–100` Scale-Swap Shock:** WGI 2026 dropped `pctrank`; `64.6%` of sovereigns shift `≥ 0.50n` (`35.9% ≥ 1.00n`) if substituted into Fitch’s `+0.079` formula. |
| `wgi_card_06.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #6 — Rewriting History & The NGO Cluster Penalty:** India’s `2020` sign flip erased `85%` of its `2014–2023` gain; excluding correlated NGOs lifts India `+0.613n` (`BBB− → BBB`). |
"""
    (FIG_DIR / "README.md").write_text(fig_readme, encoding="utf-8")
    print("  [OK] Wrote figures/README.md")

    # 4. REPLICATION.md (mirroring V-Dem Step 0-6 developer runbook)
    repl_md = """# End-to-End Replication & Verification Guide (WGI 2026 Sovereign Audit `v2.0.0`)

This runbook provides sequential, copy-paste instructions for developers, methodologists, and sovereign risk analysts to reproduce every CSV table, statistical test, dual-panel figure, WhatsApp infographic card, and publication PDF in **`wgi-sovereign-audit`** (`v2.0.0`).

> **Source Provenance:** For exact editions, official URLs, and scope of all audited World Bank WGI, U.S. MCC, and Fitch Ratings primary files, see [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md).

---

## Step 0 — Prerequisites & Environment Setup

* **Software:** Python `3.11+`, Git, `shasum` (macOS/Linux).
* **System libraries (macOS WeasyPrint):** If WeasyPrint reports missing shared libraries on macOS, install Cairo/Pango via Homebrew (`brew install pango cairo gdk-pixbuf libffi`). All pure data-audit and Matplotlib scripts run without WeasyPrint.
* **Runtime expectations:** Complete Phases 1–4 audit pipeline, all 6 charts, all 6 WhatsApp PNG cards, and all 3 publication PDFs execute in under **90 seconds** on Apple Silicon.

```bash
git clone https://github.com/ruralhuman/wgi-sovereign-audit.git
cd wgi-sovereign-audit

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Step 1 — Assemble the Local Source Archive (`archive/`, Gitignored)

Raw third-party datasets and reference PDFs are kept out of Git history via `.gitignore` (see [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md) for download URLs):

```text
archive/
├── wgidataset_with_sourcedata-2026.xlsx        # World Bank WGI 2026 Release
├── wgiparameterestimates-2026.xlsx             # WGI 2026 UCM Parameters
├── wgidataset.dta                              # World Bank WGI 2024 Legacy Release
├── reproducibility-package/                    # WGI 2026 Official Reproducibility Package
├── mcc/
│   └── mcc-scorecard-lab-site/cards/
│       └── fy2012.json ... fy2027.json         # 16 U.S. MCC Country Scorecard Archives
└── reference-pdfs/
    ├── The Worldwide Governance Indicators 2025 Methodology Revision.pdf
    ├── The Worldwide Governance Indicators 2026 Methodology.pdf
    ├── Sovereign_Rating_Criteria_27April2026.pdf
    └── Interactive_SRM_Annual_Presentation_20250206.pdf
```

---

## Step 2 — Execute the Quantitative Audit Pipeline (Phases 1–3)

```bash
# Phase 1 & 2: Exact UCM Source-Weight Decomposition, Equal-Weight Illusion & Residual Covariance SEs
python3 scripts/wgi_phase1_source_decomposition.py
python3 scripts/wgi_phase1b_echo_chamber_and_drift.py
python3 scripts/wgi_phase2_exact_ucm_and_flaws.py
python3 scripts/wgi_phase2b_exact_fixes.py

# Phase 3A & 3B: Verified 16-Year MCC Grant Cliff (FY2012–FY2027) & Global Fitch SRM Audit (2025)
python3 scripts/wgi_phase3_complete_audit.py

# Phase 3C: Calibrated WGI 2024 -> WGI 2026 Vintage Shock (n=199) & India 2000–2025 Notches
python3 scripts/wgi_phase3c_global_vintage_shock.py
```

*(Note: `wgi_phase3_mcc_fragility.py` and `wgi_phase3b_fitch_srm_and_mcc26.py` are preserved in `scripts/` as intermediate diagnostic steps consolidated into `wgi_phase3_complete_audit.py`.)*

### Expected Quantitative Checkpoints

| Script | Primary Outputs (`outputs/`) | Verified Checksum |
| :--- | :--- | :--- |
| `wgi_phase1*.py` &amp; `wgi_phase2*.py` | `india_2025_source_weights_detail.csv`, `global_2025_ucm_vs_equal_weight_illusion.csv`, `india_2025_exact_counterfactuals.csv`, `residual_corr_*_2025.csv`, `india_2025_correlated_se_audit.csv` | India `2025` VA UCM weights: `73.91%` NGO, `25.50%` Commercial, `0.59%` Survey (`GWP 0.28% / +2.598`, `WCY 0.31% / +2.450`); global equal-weight P95 shift `62.91 pp` (`VA`, `r = 0.048`); India 6-dim equal-weight gain `+8.01 pp` (`+0.63n`); correlated-error SE multipliers `VA 1.617×`, `RL 1.608×`, `GE 1.594×`, `RQ 1.592×`, `CC 1.578×`, `PV 1.440×`. |
| `wgi_phase3_complete_audit.py` | `mcc_fy2012_fy2027_verified_panel.csv`, `mcc_yearly_verified_summary.csv`, `fitch_srm_global_2025_audit.csv` | MCC: `1,377` CYs with SE; `625` decisive (`45.9%` pub 90% CI / `63.7%` true); `150` rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` `<1 SE`; `134/150 = 89.3%` true); `9` exact `0.000` failures; `FY26–27` rescues `11` &amp; `12`. Fitch (`n=206`, cross-dim `r=0.819`): true 90% CI median `1.80n` (`r=0.50`, `90.8% ≥ 1n`) to `2.18n` (`r=0.82`, `94.7% ≥ 1n`); Scale-Swap `-0.78n` to `+1.80n` (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`). |
| `wgi_phase3c_global_vintage_shock.py` | `india_2025_fitch_counterfactual_notches.csv`, `fitch_srm_global_vintage_shock_2023.csv`, `fitch_srm_vintage_shock_by_region.csv`, `india_2000_2023_vintage_fitch_notches.csv` | Legacy pctrank calibration (`mid_nm1`): `MAE = 0.0298 pp`. Pure `2023` vintage (`n=199`): median `-0.017n`, `ECA +0.063n` vs. `EAP -0.143n` &amp; `South Asia -0.096n`. India `2014→2023` swing `-5.24 pp` (`-0.41n`); `2025` `No VDM +0.080n`, `No Trio +0.130n`, `No NGO +0.613n`. |

---

## Step 3 — Regenerate Publication Charts, White Paper v2.0, Magazine Guide, &amp; Cards

```bash
# 1. Regenerate all 6 dual-panel publication figures (Vector SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py

# 2. Rebuild Full White Paper v2.0 (Markdown + 19-page Print-Ready PDF)
python3 scripts/build_wgi_whitepaper_v2.py

# 3. Rebuild 6 WhatsApp Cards (300-DPI PNG), 12-page Magazine Guide, 7-page Figure Explainers & Repo Docs
python3 scripts/build_wgi_companion_suite.py
```

---

## Step 4 — Cryptographic Checksum Verification

Verify all tracked scripts, CSV outputs, figures, WhatsApp cards, and documentation against `SHA256SUMS.txt`:

```bash
shasum -a 256 -c SHA256SUMS.txt
```

If you downloaded the compiled PDF bundle from [GitHub Release `v2.0.0`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0) into `./releases/`, verify all three PDFs with:

```bash
cd releases && shasum -a 256 -c RELEASE_SHA256SUMS.txt
```

---

## Known Edge Cases &amp; Troubleshooting

1. **MCC `FY2026–FY2027` Schema Overhaul:** MCC expanded scorecards from `20 → 22` indicators and renamed `concor_pass → ctrlofcorrandacct` and `democratic_rights → personal_freedom`. `wgi_phase3_complete_audit.py` explicitly maps both schemas so `FY2012–FY2027` stays seamless.
2. **Legacy WGI Percentile Formula (`mid_nm1`):** WGI 2026 dropped `pctrank`. Recomputing empirical ranks via `100 * (below + 0.5*(equal - 1)) / (n - 1)` reproduces WGI 2024’s published `pctrank` to `MAE = 0.0298 pp` (`~0.002` Fitch notches).
3. **Acrobat Font Extraction Safety:** Both `build_wgi_whitepaper_v2.py` and `build_wgi_companion_suite.py` enforce a strict `DejaVu Sans` / `DejaVu Serif` / `DejaVu Sans Mono` CSS stack with HTML `<sub>`/`<sup>` instead of combining Unicode subscripts, preventing macOS/Acrobat embedded-font fallback errors.
"""
    (ROOT / "REPLICATION.md").write_text(repl_md, encoding="utf-8")
    print("  [OK] Wrote REPLICATION.md")

    # 5. Upgraded root README.md (V-Dem Parity: Badges, Release Table, Quick Start, Visual Gallery, BibTeX)
    root_readme = """# WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![ISSN](https://img.shields.io/badge/ISSN-3056--6541-blue.svg)](https://mutursprache.de)
[![Release](https://img.shields.io/badge/Release-v2.0.0-18345c.svg)](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0)

Open-science replication repository for the forensic methodological audit of the **World Bank Worldwide Governance Indicators (WGI 2026)** Unobserved Components Model (UCM), its correlated-error standard error understatement, and its downstream transmission into **U.S. Millennium Challenge Corporation (MCC)** grant eligibility (`FY2012–FY2027`) and **Fitch Ratings’ Sovereign Rating Model (SRM)** (`April 27, 2026` Master Criteria), accompanied by a full stress test on the **Republic of India (`IND`)**. Companion to the [V-Dem Forensic Methodological Audit Trilogy](https://github.com/ruralhuman/vdem-v16-audit-india).

---

## Published White Paper & Companion Suite (`v2.0.0`)

All three publication PDFs and their cryptographic checksum manifest (`RELEASE_SHA256SUMS.txt`) are bundled under GitHub Release **[`v2.0.0`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0)** (PDF binaries are kept out of Git history via `.gitignore`):

| Document | Audience &amp; Scope | Release PDF (`v2.0.0`) | Markdown / Source Companion |
| :--- | :--- | :--- | :--- |
| **Full White Paper (v2.0)** | Subject-matter experts, sovereign risk &amp; aid analysts (19 pages, 6 figures, 11 tables) | [`WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf) | [`docs/WGI_2026_Sovereign_Audit_White_Paper.md`](./docs/WGI_2026_Sovereign_Audit_White_Paper.md) |
| **Visual Explainer Magazine** | WhatsApp, mobile &amp; general readers (12 pages, analogies, Reader Playbook &amp; glossary) | [`WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf) | [`docs/WGI_2026_Visual_Explainer_Magazine.html`](./docs/WGI_2026_Visual_Explainer_Magazine.html) |
| **Figure Explainers Companion** | Non-expert chart-by-chart walkthrough for Figures 1–6 (7 pages, reading caveats) | [`WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf) | [`docs/figure-explainers.md`](./docs/figure-explainers.md) |
| **WhatsApp Infographic Cards** | 6 standalone 300-DPI shareable summary cards (`wgi_card_01.png`–`06.png`) | [`figures/README.md`](./figures/README.md) | [`scripts/build_wgi_companion_suite.py`](./scripts/build_wgi_companion_suite.py) |

* **Release Checksums:** Download [`RELEASE_SHA256SUMS.txt`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/RELEASE_SHA256SUMS.txt) and verify locally with `shasum -a 256 -c RELEASE_SHA256SUMS.txt` (see [`RELEASE_NOTES.md`](./RELEASE_NOTES.md) for the full changelog and [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md) for primary archive provenance).

---

## Six Verified Headline Findings

| # | Structural Flaw | Scope | Verified Quantitative Evidence |
| :---: | :--- | :--- | :--- |
| **1** | **Equal-Weight Illusion &amp; Expert Concentration** | WGI 2026 (`2025`, `n = 208–215`) | In India `VA`, NGOs (`73.9%`) + Commercial (`25.5%`) hold **`99.4%`** of UCM weight vs. **`0.6%`** for Gallup &amp; IMD surveys (`+2.52` signal). Equal weights shift global P95 ranks up to **`62.9 pp`** (`VA`, `r = 0.05`) and lift India **`+8.01 pp` (`+0.63n`)**. |
| **2** | **Correlated-Error SE Understatement** | UCM Residuals (`2025`, 6 dims) | Positive residual covariance inflates true SEs by **`+44.0%` (`PV`) to `+61.7%` (`VA`)** (`1.44×–1.62×`; `CC = 1.578×`)—on top of `5.2%–11.5%` LOCF compression admitted by WGI 2026 (p. 20). |
| **3** | **16-Year MCC Grant Cliff** | `FY2012–FY2027` (`n = 1,377`, `625` decisive) | **`72.0%` (`108/150`)** of `ConCor`-blocked rejections sat inside WGI’s published `90%` CI (`54.7%` `< 1.0 SE`); **`89.3%` (`134/150`)** inside true correlated-error `90%` CI; **9** failed at exact `0.000`. |
| **4** | **Fitch SRM Rating-Notch Noise** | `206` sovereigns (`27 Apr 2026` coef `+0.079`) | WGI is Fitch’s **`#1` variable (`22.1%` wt., `2.40×` Gross Debt)**. With cross-dim `r = 0.819`, true `90%` noise spans **`1.80–2.18` notches** median (**`90.8%–94.7% ≥ 1.0n`**; India: **`1.80–2.17n`** around `BBB−`). |
| **5** | **WGI 2026 Scale-Swap Shock** | `0–100` score vs. `pctrank` (`n = 206`) | WGI 2026 dropped `pctrank` from its default workbook while Fitch still specifies percentile ranks. Substituting scales shifts **`64.6%` (`133/206`)** by `≥ 0.50n` and **`35.9%` (`74/206`)** by `≥ 1.00n` (`-0.78n` to `+1.80n`). |
| **6** | **Vintage Reversal &amp; NGO Cluster Drag** | `WGI 2024 → 2026` (`n = 199`) &amp; India (`2000–2025`) | Pure `2023` median is `-0.017n`, but regional means diverge (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`). For India, a **2020 sign flip** erases **`85%`** of its `2014–2023` gain (`-0.41n`), while removing correlated NGOs in `2025` lifts India **`+7.76 pp` (`+0.613n`)**. |

---

## Quick Start

> **Full Developer Runbook:** See **[`REPLICATION.md`](./REPLICATION.md)** for the local `archive/` layout, exact verification checkpoints across Phases 1–4, and SHA-256 commands.

```bash
git clone https://github.com/ruralhuman/wgi-sovereign-audit.git
cd wgi-sovereign-audit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Phases 1–3 Quantitative Audits (requires primary archives under archive/)
python3 scripts/wgi_phase1_source_decomposition.py
python3 scripts/wgi_phase1b_echo_chamber_and_drift.py
python3 scripts/wgi_phase2_exact_ucm_and_flaws.py
python3 scripts/wgi_phase2b_exact_fixes.py
python3 scripts/wgi_phase3_complete_audit.py
python3 scripts/wgi_phase3c_global_vintage_shock.py

# 2. Publication Figures, White Paper v2.0, Magazine Guide, Figure Explainers & WhatsApp Cards
python3 scripts/wgi_phase4_charts.py
python3 scripts/build_wgi_whitepaper_v2.py
python3 scripts/build_wgi_companion_suite.py
```

---

## Visual Gallery (Six Shareable Public-Explainer Cards)

For chart-by-chart walkthroughs of the six dual-panel quantitative figures (`fig01`–`fig06`), see [`docs/figure-explainers.md`](./docs/figure-explainers.md) and [`figures/README.md`](./figures/README.md).

| Infographic Card | Flaw &amp; Headline Takeaway |
| :--- | :--- |
| ![Flaw 01](figures/wgi_card_01.png) | **Flaw #1 — The Echo-Chamber Microphone:** `99.4%` NGO/Commercial vs. `0.6%` Gallup/IMD in India `VA`; `62.9 pp` global P95 equal-weight shift (`r = 0.05`); `+0.63n` India gain. |
| ![Flaw 02](figures/wgi_card_02.png) | **Flaw #2 — The Shrinking Margin of Error:** Off-diagonal residual correlations inflate true SEs by `+44.0%` to `+61.7%` (`1.44×–1.62×`), compounding `5.2%–11.5%` LOCF compression. |
| ![Flaw 03](figures/wgi_card_03.png) | **Flaw #3 — The Aid Grant Cliff (MCC `FY12–FY27`):** `72.0%` (`108/150`) of `ConCor`-blocked rejections sat inside published `90%` CI (`89.3%` true); `9` exact `0.000` failures. |
| ![Flaw 04](figures/wgi_card_04.png) | **Flaw #4 — Two Notches of Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.80–2.18` notches median noise (`90.8%–94.7% ≥ 1.0n`; India `1.80–2.17n`). |
| ![Flaw 05](figures/wgi_card_05.png) | **Flaw #5 — The `0–100` Scale-Swap Shock:** Swapping WGI 2026’s `0–100` score into Fitch’s percentile equation shifts `64.6%` of sovereigns `≥ 0.50n` (`-0.78n` to `+1.80n`). |
| ![Flaw 06](figures/wgi_card_06.png) | **Flaw #6 — Rewriting History &amp; The NGO Cluster Penalty:** India’s `2020` sign flip erased `85%` of its `2014–2023` gain; excluding correlated NGOs lifts India `+0.613n` (`BBB− → BBB`). |

---

## Repository Structure

```text
wgi-sovereign-audit/
├── README.md                                        # Overview, release links, findings & Visual Gallery
├── LICENSE                                          # CC BY-SA 4.0 license notice
├── CITATION.cff                                     # Machine-readable citation manifest (v2.0.0)
├── REPLICATION.md                                   # Sequential Phases 1–4 runbook & checkpoints
├── RELEASE_NOTES.md                                 # Versioned release changelog
├── SHA256SUMS.txt                                   # Tracked-artifact SHA-256 checksum manifest
├── requirements.txt                                 # Python dependencies
├── .gitignore                                       # Excludes .venv/, archive/, downloads/, releases/
├── docs/
│   ├── WGI_2026_Sovereign_Audit_White_Paper.md      # Complete White Paper v2.0 manuscript (19 pp PDF)
│   ├── WGI_2026_Visual_Explainer_Magazine.html      # 12-page Magazine Visual Guide HTML source
│   ├── figure-explainers.md                         # Non-expert walkthroughs for Figures 1–6
│   └── SOURCE_DOCUMENTS.md                          # Provenance catalog of audited WGI, MCC & Fitch files
├── scripts/
│   ├── wgi_phase1_source_decomposition.py           # Phase 1: Exact UCM source-weight decomposition
│   ├── wgi_phase1b_echo_chamber_and_drift.py        # Phase 1B: Echo-chamber & early drift diagnostics
│   ├── wgi_phase2_exact_ucm_and_flaws.py            # Phase 2A: Equal-weight rank audit & counterfactuals
│   ├── wgi_phase2b_exact_fixes.py                   # Phase 2B: Off-diagonal residual covariance & true SEs
│   ├── wgi_phase3_mcc_fragility.py                  # Phase 3 (diagnostic): Initial MCC scorecard parser
│   ├── wgi_phase3b_fitch_srm_and_mcc26.py           # Phase 3B (diagnostic): FY2026 MCC schema & Fitch SRM
│   ├── wgi_phase3_complete_audit.py                 # Phase 3A/3B: Consolidated FY12–FY27 MCC & Fitch SRM
│   ├── wgi_phase3c_global_vintage_shock.py          # Phase 3C: Calibrated WGI 2024->2026 vintage & India
│   ├── wgi_phase4_charts.py                         # Phase 4: 6 dual-panel figures (SVG + 300-DPI PNG)
│   ├── build_wgi_whitepaper_v2.py                   # White Paper v2.0 Markdown + 19-page PDF builder
│   └── build_wgi_companion_suite.py                 # 6 WhatsApp cards, Magazine Guide, Explainers & Docs
├── outputs/                                         # 27 verified CSV audit tables (Phases 1–3)
└── figures/
    ├── README.md                                    # Figure & card provenance catalog
    ├── fig01_*.{svg,png} ... fig06_*.{svg,png}  # 6 dual-panel quantitative figures
    └── wgi_card_01.png ... wgi_card_06.png          # 6 shareable 300-DPI WhatsApp infographic cards
```

> Raw third-party datasets (`archive/`) and compiled PDF binaries (`releases/`) are excluded from Git tracking via `.gitignore`; all compiled PDFs are distributed directly via [GitHub Releases (`v2.0.0`)](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0).

---

## AI Transparency &amp; Citation

This audit pipeline, white paper, and visual explainers were directed, executed locally against official primary archives, and verified by **Ajay Kumar** using **Google Gemini** (2026).

```bibtex
@report{Kumar2026WGISovereignAudit,
  author      = {Kumar, Ajay},
  title       = {From Perception Noise to Sovereign Credit \& Aid Cliffs?
                 A Forensic Methodological Audit of the World Bank Worldwide
                 Governance Indicators (WGI 2026)},
  type        = {Open-Science Audit White Paper (v2.0)},
  institution = {mutursprache},
  issn        = {3056-6541},
  date        = {2026-12-27},
  url         = {https://github.com/ruralhuman/wgi-sovereign-audit},
  note        = {Audits WGI 2026 UCM, correlated-error SEs, 16-year MCC grant
                 cliffs (FY2012--FY2027), and Fitch Ratings April 2026 SRM;
                 licensed under CC BY-SA 4.0}
}
```

---

## License &amp; Attribution

Licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** (see [`LICENSE`](./LICENSE)). When adapting or redistributing derivative works, attribute the World Bank WGI team (Jiang, Jain, Romano, et al., 2025, 2026; Kaufmann, Kraay, &amp; Mastruzzi, 2011; CC BY 4.0), U.S. MCC public scorecards, Fitch Ratings (2025, 2026), and Ajay Kumar (2026d, *mutursprache*, ISSN 3056-6541), note modifications, and retain the CC BY-SA 4.0 license.
"""
    (ROOT / "README.md").write_text(root_readme, encoding="utf-8")
    print("  [OK] Wrote upgraded root README.md")

    # 6. Updated RELEASE_NOTES.md (v2.0.0)
    rel_notes = """# Release Notes — `v2.0.0` (WGI 2026 Sovereign Audit Complete Publication Suite)

**Date:** December 27, 2026  
**Scope:** Complete publication parity with the V-Dem Audit Trilogy (`v1.3.3`) — White Paper v2.0, Magazine-Style Visual Explainer Guide, Standalone Figure Explainers, 6 WhatsApp Infographic Cards, and full open-science replication governance.

## What’s New in `v2.0.0`
* **White Paper v2.0 (`docs/WGI_2026_Sovereign_Audit_White_Paper.md` &amp; `releases/WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf`):**
  * Expanded to 19 pages (~10,283 words) with direct engagement of World Bank’s December 2025 / September 2026 Methodology papers (PCA UCM, Section 5.2 equal-weight critique, Section 5.3 LOCF SE compression) and Fitch’s April 27, 2026 Master Criteria (`2020 → 2026` weight creep, Focus-16 sovereign table).
  * Fixed Acrobat font-extraction errors via strict `DejaVu` stack and HTML `<sub>`/`<sup>`, resolved v1.0 rating-scale typo (`7.50 = BBB`), and restored AI Transparency, CC BY-SA 4.0, and Replication Checksums.
* **12-Page Magazine Visual Explainer (`releases/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf`):**
  * Warm ivory/navy/terracotta editorial magazine designed for WhatsApp and mobile sharing, with Plain-English Analogies, “Ask This Question” prompts, India VA micro-spotlight, “You Can Say This / Do Not Say This” Reader Playbook, and Plain-English Glossary.
* **7-Page Standalone Figure Explainers (`docs/figure-explainers.md` &amp; `releases/WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf`):**
  * Non-expert chart-by-chart walkthroughs for Figures 1–6 with explicit denominators and caveats.
* **6 Programmatic WhatsApp Infographic Cards (`figures/wgi_card_01.png`–`06.png`):**
  * Crisp 300-DPI `STEP 1 / STEP 2 / STEP 3` summary plates matching V-Dem WP3 Appendix A cards.
* **Open-Science Governance Parity:** Added `LICENSE`, `REPLICATION.md`, `CITATION.cff`, `requirements.txt`, `SHA256SUMS.txt`, `docs/SOURCE_DOCUMENTS.md`, `figures/README.md`, and upgraded root `README.md` with badges, direct release links, and inline Visual Gallery.
"""
    (ROOT / "RELEASE_NOTES.md").write_text(rel_notes, encoding="utf-8")
    print("  [OK] Wrote updated RELEASE_NOTES.md")


def main():
    build_infographic_cards()
    build_magazine_explainer()
    build_figure_explainers()
    build_repo_docs()
    print("\n=== ALL WGI 2026 COMPANION SUITE ARTIFACTS BUILT SUCCESSFULLY ===")


if __name__ == "__main__":
    main()
