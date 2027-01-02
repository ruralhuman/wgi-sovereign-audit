# WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![ISSN](https://img.shields.io/badge/ISSN-3056--6541-blue.svg)](https://mutursprache.de)
[![Release](https://img.shields.io/badge/Release-v2.1.0-18345c.svg)](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.1.0)

Open-science replication repository for the forensic methodological audit of the **World Bank Worldwide Governance Indicators (WGI 2026)** Unobserved Components Model (UCM), its correlated-error standard error understatement, and its downstream transmission into **U.S. Millennium Challenge Corporation (MCC)** grant eligibility (`FY2012–FY2027`) and **Fitch Ratings’ Sovereign Rating Model (SRM)** (`April 27, 2026` Master Criteria), accompanied by a full stress test on the **Republic of India (`IND`)**. Companion to the [V-Dem Forensic Methodological Audit Trilogy](https://github.com/ruralhuman/vdem-v16-audit-india).

---

<!-- QUICK_NAV_START -->
**Quick Navigation:** [Published White Paper & Companion Suite (`v2.1.0`)](#published-white-paper-companion-suite-v210) · [Robustness Erratum (`v2.1`)](#robustness-erratum-v21) · [Six Verified Headline Findings](#six-verified-headline-findings) · [Quick Start](#quick-start) · [Visual Gallery (Quantitative Figures & Public Explainers)](#visual-gallery-quantitative-figures-public-explainers) · [Repository Structure](#repository-structure) · [Cross-Study Synthesis (v2.1.1): The Mega-Country Credit Penalty, Upstream Coder Blur & the Wrong-Gauge Pair](#cross-study-synthesis-v211-the-mega-country-credit-penalty-upstream-coder-blur-the-wrong-gauge-pair) · [Germany WGI Ceiling & Band-Overlap Note](#germany-wgi-ceiling-band-overlap-note) · [AI Transparency & Citation](#ai-transparency-citation) · [License & Attribution](#license-attribution)
<!-- QUICK_NAV_END -->

## Published White Paper & Companion Suite (`v2.1.0`)
All four publication PDFs and their cryptographic checksum manifest (`RELEASE_SHA256SUMS.txt`) are bundled under GitHub Release **[`v2.1.0`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.1.0)** (PDF binaries are kept out of Git history via `.gitignore`):

| Document | Audience & Scope | Release PDF (`v2.1.0`) | Markdown / Source Companion |
| :--- | :--- | :--- | :--- |
| **Full White Paper (v2.1)** | Subject-matter experts, sovereign risk & aid analysts (20 pages, 6 figures, 14 tables) | [`WGI_2026_Sovereign_Audit_mutursprache-v2.1.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.1.0/WGI_2026_Sovereign_Audit_mutursprache-v2.1.pdf) | [`docs/WGI_2026_Sovereign_Audit_White_Paper.md`](./docs/WGI_2026_Sovereign_Audit_White_Paper.md) |
| **The Wobbling Yardstick** | General public, journalists, investors & policymakers (18 pages, 13 bespoke 220-DPI institutional-blue charts, Page ii Imprint & Cover Art Note, reforms & Reader Playbook) | [`The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide_mutursprache-v2.1.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.1.0/The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide_mutursprache-v2.1.pdf) | [`docs/The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide.html`](./docs/The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide.html) |
| **Visual Explainer Magazine** | Mobile & general readers (12 pages, analogies, Reader Playbook & glossary) | [`WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.1.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.1.0/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.1.pdf) | [`docs/WGI_2026_Visual_Explainer_Magazine.html`](./docs/WGI_2026_Visual_Explainer_Magazine.html) |
| **Figure Explainers Companion** | Non-expert chart-by-chart walkthrough for Figures 1–6 (6 pages, reading caveats) | [`WGI_2026_Figure_Explainers_mutursprache-v2.1.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.1.0/WGI_2026_Figure_Explainers_mutursprache-v2.1.pdf) | [`docs/figure-explainers.md`](./docs/figure-explainers.md) |
| **Public Explainers** | 6 standalone 300-DPI shareable public explainers (`wgi_card_01.png`–`06.png`) | [`figures/README.md`](./figures/README.md) | [`scripts/build_wgi_public_explainers.py`](./scripts/build_wgi_public_explainers.py) |

* **Release Checksums:** Download [`RELEASE_SHA256SUMS.txt`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.1.0/RELEASE_SHA256SUMS.txt) and verify locally with `shasum -a 256 -c RELEASE_SHA256SUMS.txt` (see [`RELEASE_NOTES.md`](./RELEASE_NOTES.md) for the full changelog and [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md) for primary archive provenance).

---

## Robustness Erratum (`v2.1`)
See [`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`](./docs/ERRATUM_AND_ROBUSTNESS_v2.1.md) and [`outputs/robustness_v21_summary.md`](./outputs/robustness_v21_summary.md) for Phase 5 checks that retire the `v2.0` `1.44×–1.62×` SE multipliers and `1.80–2.18n` global median band while confirming the `VA` equal-weight shift (`63.2 pp`) and general-equilibrium `No NGO` India gain (`+0.585n`).

## Six Verified Headline Findings
| # | Structural Flaw | Scope | Verified Quantitative Evidence |
| :---: | :--- | :--- | :--- |
| **1** | **Equal-Weight Illusion & Expert Concentration** | WGI 2026 (`2025`, `n = 208–215`) | In India `VA`, NGOs (`73.9%`) + Commercial (`25.5%`) hold **`99.4%`** of UCM weight vs. **`0.6%`** for Gallup & IMD surveys (`+2.52` signal). Standardized implied-signal EW shifts `VA` P95 by **`63.2 pp`** (`r_pct = 0.632`; pillar-balanced `r_pct = 0.611`, `60.0 pp`) and lifts India **`+8.05` to `+8.63 pp` (`+0.64n–+0.68n`)**. |
| **2** | **Correlated-Error SE Understatement** | UCM Residuals (`2025`, 6 dims) | Exact `2025` Bayesian MSE puts pure off-diag pos. SE inflation at **`+8.3%` (`RQ`) to `+20.6%` (`RL`)** (`1.083×–1.206×`; L2O `0.781×–1.010×`)—on top of `5.2%–11.5%` LOCF compression admitted by WGI 2026 (p. 20) (`1.18×–1.29×` combined). |
| **3** | **16-Year MCC Grant Cliff** | `FY2012–FY2027` (`n = 1,377`, `625` decisive) | **`72.0%` (`108/150`)** of `ConCor`-blocked rejections sat inside WGI’s published `90%` CI (`54.7%` `< 1.0 SE`); **`76.0% (114/150)`** (`1.105×` off-diag) and **`80.7% (121/150)`** (`1.220×` +LOCF); **9** failed at exact `0.000`. |
| **4** | **Fitch SRM Rating-Notch Noise** | `206` sovereigns (`27 Apr 2026` coef `+0.079`) | WGI is Fitch’s **`#1` variable (`22.1%` wt., `2.40×` Gross Debt)**. With direct empirical cross-dim error `r = 0.181–0.509`, `90%` noise spans **`1.00–1.35` notches** median (**`52.4%–77.2% ≥ 1.0n`**; `89.3%–95.6% ≥ 0.50n`; India: **`1.31–1.81n`** around `BBB−`). |
| **5** | **WGI 2026 Scale-Swap Shock** | `0–100` score vs. `pctrank` (`n = 206`) | WGI 2026 dropped `pctrank` from its default workbook while Fitch still specifies percentile ranks. Substituting scales shifts **`64.6%` (`133/206`)** by `≥ 0.50n` and **`35.9%` (`74/206`)** by `≥ 1.00n` (`-0.78n` to `+1.80n`). |
| **6** | **Vintage Reversal & NGO Cluster Drag** | `WGI 2024 → 2026` (`n = 199`) & India (`2000–2025`) | Pure `2023` median is `-0.017n`, but regional means diverge (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`). For India, a **2020 sign flip** erases **`85%`** of its `2014–2023` gain (`-0.41n`), while removing correlated NGOs in `2025` lifts India **`+7.76 pp` (`+0.613n` PE)** and **`+7.41 pp` (`+0.585n` Global GE, `n = 200`)**. |

---

## Quick Start
> **Full Developer Runbook:** See **[`REPLICATION.md`](./REPLICATION.md)** for the local `archive/` layout, exact verification checkpoints across Phases 1–5, and SHA-256 commands.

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

# 2. Publication Figures, White Paper v2.1, Magazine Guide, Figure Explainers & Public Explainers
python3 scripts/wgi_phase4_charts.py
python3 scripts/build_wgi_whitepaper_v2.py
python3 scripts/build_wgi_companion_suite.py

# 3. Phase 5 Econometric Robustness Suite & Full v2.1.0 Rebuild
python3 scripts/wgi_phase5_robustness_checks.py
python3 scripts/wgi_v21_full_rebuild.py

# 4. Flagship 18-Page Plain-English Illustrated Guide (World Bank Blue Edition)
python3 scripts/build_wgi_illustrated_guide.py \
  --front-cover figures/wgi_cover_front_wb_blue.jpg \
  --back-cover figures/wgi_cover_back_wb_blue.jpg \
  --save-html
```

---

### Cross-Study Tests 1–3 Sync Verification

```bash
python3 scripts/meta_audit_tests_1_to_3.py
```

## Visual Gallery (Quantitative Figures & Public Explainers)
All six dual-panel quantitative figures (`fig01`–`fig06`, 300-DPI PNG & vector SVG) and six standalone **Public Explainers** (`wgi_card_01`–`06`) are embedded below. For full chart-by-chart walkthroughs and reading caveats, see [`docs/figure-explainers.md`](./docs/figure-explainers.md) and [`figures/README.md`](./figures/README.md).

### Quantitative Figures (`fig01`–`fig06`, `v2.1.0`)

#### Figure 1 — WGI 2026 Source Architecture & Equal-Weight Sensitivity
![Figure 1 — WGI 2026 Source Architecture & Equal-Weight Sensitivity](./figures/fig01_wgi_equal_weight_and_pillars.png)
*India `2025` `VA` UCM weights: `99.4%` NGO/Commercial vs. `0.6%` surveys; standardized implied-signal equal weighting shifts `VA` P95 by `63.2 pp` (`r_pct = 0.632`; pillar-balanced `r_pct = 0.611`) and lifts India `+8.05`–`+8.63 pp` (`+0.64n`–`+0.68n`).* ([PNG](./figures/fig01_wgi_equal_weight_and_pillars.png) · [SVG](./figures/fig01_wgi_equal_weight_and_pillars.svg) · [Explainer](./docs/figure-explainers.md))

#### Figure 2 — Correlated Residuals & Exact `2025` Bayesian MSE SE Decomposition
![Figure 2 — Correlated Residuals & Exact Bayesian MSE SE Decomposition](./figures/fig02_correlated_error_and_se_inflation.png)
*Off-diagonal `CC` `2025` residuals refute conditional independence (`+0.49` to `−0.50`); exact Bayesian MSE puts pure off-diagonal positive SE inflation at `1.083×–1.206×` (`1.184×–1.287×` combined with WGI’s admitted `5.2%–11.5%` LOCF compression; L2O `0.781×–1.010×`).* ([PNG](./figures/fig02_correlated_error_and_se_inflation.png) · [SVG](./figures/fig02_correlated_error_and_se_inflation.svg) · [Explainer](./docs/figure-explainers.md))

#### Figure 3 — The 16-Year U.S. MCC Grant Cliff (`FY2012–FY2027`)
![Figure 3 — The 16-Year U.S. MCC Grant Cliff](./figures/fig03_mcc_16yr_grant_cliff.png)
*`72.0%` (`108/150`) of `ConCor`-blocked rejections sat inside WGI’s published `90%` CI (`54.7%` within `1.0 SE`), rising to `76.0%` (`114/150`) at `1.105×` and `80.7%` (`121/150`) at `1.220×` (`+LOCF`); `46.1%` (`288/625`) of all decisive rulings fell inside published `90%` CI.* ([PNG](./figures/fig03_mcc_16yr_grant_cliff.png) · [SVG](./figures/fig03_mcc_16yr_grant_cliff.svg) · [Explainer](./docs/figure-explainers.md))

#### Figure 4 — Fitch Sovereign Rating Model: Direct Empirical Noise & Scale-Swap Shock
![Figure 4 — Fitch SRM Direct Empirical Noise & Scale-Swap Shock](./figures/fig04_fitch_srm_uncertainty_and_scaleswap.png)
*Direct empirical cross-dimension error correlation (`r = 0.181–0.509`) yields `1.00n–1.35n` median `90%` noise (`52.4%–77.2% ≥ 1.00n`; India `1.31n–1.81n`); substituting WGI’s `0–100` score into Fitch’s percentile equation shifts `64.6%` (`133/206`) `≥ 0.50n`.* ([PNG](./figures/fig04_fitch_srm_uncertainty_and_scaleswap.png) · [SVG](./figures/fig04_fitch_srm_uncertainty_and_scaleswap.svg) · [Explainer](./docs/figure-explainers.md))

#### Figure 5 — Global `WGI 2024 → WGI 2026` Vintage Revision (`2023` Overlap, `n = 199`)
![Figure 5 — Global WGI 2024 to WGI 2026 Vintage Revision](./figures/fig05_global_vintage_shock_2023.png)
*Global `2023` median shift is near zero (`−0.017n`), but regional means split cleanly (`ECA +0.063n` vs. `EAP −0.143n` and `South Asia −0.096n`; calibrated `mid_nm1 MAE = 0.03 pp`).* ([PNG](./figures/fig05_global_vintage_shock_2023.png) · [SVG](./figures/fig05_global_vintage_shock_2023.svg) · [Explainer](./docs/figure-explainers.md))

#### Figure 6 — India Case Study: Retroactive `2020` Sign Flip & Global GE `No NGO` Ladder
![Figure 6 — India Case Study: Vintage Reversal & Global GE No-NGO Ladder](./figures/fig06_india_deep_dive_vintage_and_counterfactuals.png)
*WGI 2026’s `2020` sign flip erases `85%` of India’s `2014–2023` gain (`−0.41n` swing); excluding correlated NGOs clears Fitch’s `0.50n` cliff in both Partial Equilibrium (`+0.613n`) and Global General Equilibrium (`+0.585n`, `n = 200`).* ([PNG](./figures/fig06_india_deep_dive_vintage_and_counterfactuals.png) · [SVG](./figures/fig06_india_deep_dive_vintage_and_counterfactuals.svg) · [Explainer](./docs/figure-explainers.md))

### Six-Panel Overview Poster (`v2.1.0`)

![WGI 2026 Sovereign Audit — Six-Panel Visual Overview](./figures/wgi_2026_flaws_six_panel_v2.1.png)
*Single-sheet non-expert overview pairing all six structural flaws with everyday metaphors and Phase 5 calibrated data.* ([PNG](./figures/wgi_2026_flaws_six_panel_v2.1.png) · [Generator Script](./scripts/build_wgi_six_panel_poster.py))

### Public Explainers (`wgi_card_01`–`06`)

| Public Explainer | Flaw & Headline Takeaway |
| :--- | :--- |
| ![Public Explainer 01](./figures/wgi_card_01.png) | **Flaw #1 — The Echo-Chamber Microphone:** `99.4%` NGO/Commercial vs. `0.6%` Gallup/IMD in India `VA`; `63.2 pp` global P95 std-EW shift (`VA r_pct = 0.632`; pillar-EW `r_pct = 0.611`); `+0.64n–+0.68n` India gain. |
| ![Public Explainer 02](./figures/wgi_card_02.png) | **Flaw #2 — The Shrinking Margin of Error:** Exact `2025` Bayesian MSE puts pure off-diag pos. SEs at `+8.3%` to `+20.6%` (`1.08×–1.21×`; L2O `0.78×–1.01×`), compounding `5.2%–11.5%` LOCF (`1.18×–1.29×` combined). |
| ![Public Explainer 03](./figures/wgi_card_03.png) | **Flaw #3 — The Aid Grant Cliff (MCC `FY12–FY27`):** `72.0%` (`108/150`) of `ConCor`-blocked rejections sat inside published `90%` CI (`76.0% (114/150)` at `1.105×`; `80.7% (121/150)` +LOCF); `9` exact `0.000` failures. |
| ![Public Explainer 04](./figures/wgi_card_04.png) | **Flaw #4 — Over One Notch of Empirical Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.00–1.35` notches direct empirical median noise (`52.4%–77.2% ≥ 1.0n`; India `1.31–1.81n`). |
| ![Public Explainer 05](./figures/wgi_card_05.png) | **Flaw #5 — The `0–100` Scale-Swap Shock:** Swapping WGI 2026’s `0–100` score into Fitch’s percentile equation shifts `64.6%` of sovereigns `≥ 0.50n` (`-0.78n` to `+1.80n`). |
| ![Public Explainer 06](./figures/wgi_card_06.png) | **Flaw #6 — Rewriting History & The NGO Cluster Penalty:** India’s `2020` sign flip erased `85%` of its `2014–2023` gain; excluding correlated NGOs lifts India `+0.613n` PE / `+0.585n` Global GE (`n = 200`, `BBB− → BBB`). |

---

## Repository Structure
```text
wgi-sovereign-audit/
├── README.md                                                    # Overview, release links, findings & Visual Gallery
├── LICENSE                                                      # CC BY-SA 4.0 license notice
├── CITATION.cff                                                 # Machine-readable citation manifest (v2.1.0)
├── REPLICATION.md                                               # Sequential Phases 1–5 runbook & checkpoints
├── RELEASE_NOTES.md                                             # Versioned release changelog
├── SHA256SUMS.txt                                               # Tracked-artifact SHA-256 checksum manifest
├── requirements.txt                                             # Python dependencies
├── .gitignore                                                   # Excludes .venv/, archive/, downloads/, releases/
├── docs/
│   ├── ERRATUM_AND_ROBUSTNESS_v2.1.md                           # Phase 5 econometric robustness erratum (v2.1.0)
│   ├── WGI_2026_Sovereign_Audit_White_Paper.md                  # Complete White Paper v2.1 manuscript (23 pp PDF)
│   ├── The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide.html   # 18-page World Bank Blue Illustrated Guide HTML
│   ├── WGI_2026_Visual_Explainer_Magazine.html                  # 12-page Magazine Visual Guide HTML source
│   ├── figure-explainers.md                                     # Non-expert walkthroughs for Figures 1–6
│   └── SOURCE_DOCUMENTS.md                                      # Provenance catalog of audited WGI, MCC & Fitch files
├── scripts/
│   ├── wgi_phase1_source_decomposition.py                       # Phase 1: Exact UCM source-weight decomposition
│   ├── wgi_phase1b_echo_chamber_and_drift.py                    # Phase 1B: Echo-chamber & early drift diagnostics
│   ├── wgi_phase2_exact_ucm_and_flaws.py                        # Phase 2A: Equal-weight rank audit & counterfactuals
│   ├── wgi_phase2b_exact_fixes.py                               # Phase 2B: Off-diagonal residual covariance & true SEs
│   ├── wgi_phase3_mcc_fragility.py                              # Phase 3 (diagnostic): Initial MCC scorecard parser
│   ├── wgi_phase3b_fitch_srm_and_mcc26.py                       # Phase 3B (diagnostic): FY2026 MCC schema & Fitch SRM
│   ├── wgi_phase3_complete_audit.py                             # Phase 3A/3B: Consolidated FY12–FY27 MCC & Fitch SRM
│   ├── wgi_phase3c_global_vintage_shock.py                      # Phase 3C: Calibrated WGI 2024->2026 vintage & India
│   ├── wgi_phase4_charts.py                                     # Phase 4: 6 dual-panel figures (SVG + 300-DPI PNG)
│   ├── wgi_phase5_robustness_checks.py                          # Phase 5 econometric stress tests (Checks 1–4)
│   ├── wgi_v21_full_rebuild.py                                  # v2.1.0 full fact-check, chart, doc & PDF rebuild
│   ├── build_wgi_whitepaper_v2.py                               # White Paper v2.1 native WeasyPrint PDF builder
│   ├── build_wgi_companion_suite.py                             # Magazine Guide, Figure Explainers & Companion Docs
│   ├── build_wgi_illustrated_guide.py                           # 18-page World Bank Blue Illustrated Guide builder
│   ├── build_wgi_public_explainers.py                           # 6 standalone 300-DPI public explainer cards
│   └── build_wgi_six_panel_poster.py                            # Single-sheet 6-panel visual overview poster
├── outputs/                                                     # 34 verified CSV audit tables (Phases 1–5)
└── figures/
    ├── README.md                                                # Figure, cover & card provenance catalog
    ├── fig01_*.{svg,png} ... fig06_*.{svg,png}                  # 6 dual-panel quantitative figures
    ├── wgi_2026_flaws_six_panel_v2.1.png                        # Single-sheet 6-panel visual overview poster
    ├── wgi_card_01.png ... wgi_card_06.png                      # 6 shareable 300-DPI public explainers
    └── wgi_cover_{front,back}_wb_blue.jpg                       # Bespoke World Bank Blue front & back cover art
├── docs/PATCH_ERRATA_WGI_v2.1.1.md     # Cross-study v2.1.1 errata & n=171 Test 2 notes
├── scripts/meta_audit_tests_1_to_3.py  # Cross-study Tests 1-3 replication script
├── figures/cross_audit/                # 4 cross-study editorial plates (01-04)
├── outputs/meta_cross_audit/           # Synced cross-study Test 1-3 CSV/JSON outputs
└── outputs/germany_wgi_audit/          # Germany WGI ceiling & V-Dem v15 overlap audit (10 files)
```

> Raw third-party datasets (`archive/`) and compiled PDF binaries (`releases/`) are excluded from Git tracking via `.gitignore`; all four compiled PDFs are distributed directly via [GitHub Releases (`v2.1.0`)](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.1.0).

---

## Cross-Study Synthesis (v2.1.1): The Mega-Country Credit Penalty, Upstream Coder Blur & the Wrong-Gauge Pair
Integrating our **WGI 2026 Sovereign Audit (`v2.1`)** with our companion **V-Dem Audit Trilogy** ([`ruralhuman/vdem-v16-audit-india`](https://github.com/ruralhuman/vdem-v16-audit-india)) and **Grier & Grier (2026) Re-Audit** ([`ruralhuman/grier-2026-india-audit`](https://github.com/ruralhuman/grier-2026-india-audit)) via [`scripts/meta_audit_tests_1_to_3.py`](./scripts/meta_audit_tests_1_to_3.py) (outputs in [`outputs/meta_cross_audit/`](./outputs/meta_cross_audit/); full errata and World Bank Usage Advisory in [`docs/PATCH_ERRATA_WGI_v2.1.1.md`](./docs/PATCH_ERRATA_WGI_v2.1.1.md)) adds four visual explainers and verified econometric checkpoints.

> **Official World Bank WGI 2026 Usage Advisory:** *"Consequently, the WGI are intended strictly for research, policy analysis, and government reflection. They should not serve as definitive criteria for credit ratings, investment risk, or other critical financial decisions."* — directly contrasting with Fitch Ratings' active April 27, 2026 SRM assigning WGI **22.1%** (#1 weight, `2.40×` Gross Debt).

### 1. The Measurement Cascade — Upstream V-Dem Fragility Widens Downstream Fitch Credit Noise

![The Measurement Cascade](./figures/cross_audit/01_measurement_cascade.jpg)

* **Plain-English Explainer:** Sovereign credit blur does not appear out of thin air. When upstream expert panels (like V-Dem) are deeply polarized and concentrated in a few voices, WGI's Unobserved Components Model rewards tightly agreeing NGO panels (`73.9%` in India VA) over citizen/firm surveys (`0.59%`), transmitting upstream measurement instability directly into MCC's `0.000` aid cliff and Fitch's `BBB− / BB+` credit scale.
* **Verified Cross-Study Checksum (`Test 2` & `Test 3`):**
  * **Mega-Federation Credit Penalty (`n = 171`):** Controlling for GDP per capita and 6-region fixed effects, a 100× population jump imposes an automatic **-12.10 percentage-point** WGI composite drop (`p = 0.000070`, `partial r = -0.297`) — equal to **-0.956 full Fitch credit rating notches** (`-0.862` notches among competitive regimes, `n = 107`, `p = 0.00058`). Removing NGO sources globally (`Global GE No-NGO`, `n = 171`) trims this drag by **20.2%** (`-0.193` notches) to `-0.763` notches (`p = 0.0013`).
  * **Coder Fragility → Credit Blur (`n = 171`):** Direct empirical 90% Fitch governance noise (`ci90_emp_full_pos`) scales strongly with V-Dem posterior SD (`rho = +0.4608`, `p < 0.0001`), raw inter-coder SD (`rho = +0.2617`, `p = 0.0005`), IRT weight ratio (`rho = +0.2552`, `p = 0.0008`), and lower Kish effective sample retention (`neff_ratio`, `rho = -0.1823`, `p = 0.017`, HC3 OLS `p = 0.0020`).

### 2. The Wrong-Gauge Pair — WGI's Scale-Swap Shock & PWT's Expenditure-vs.-Growth Error

![The Wrong-Gauge Pair](./figures/cross_audit/02_wrong_gauge_pair.jpg)

* **Plain-English Explainer:** Two separate audits uncovered the exact same engineering mistake in two different fields. **Plate I (Sovereign Credit):** Plugging WGI 2026's tail-compressed `0–100` absolute score into Fitch's `+0.079` percentile-rank formula is like forcing a Celsius thermometer into a Fahrenheit socket — shifting **64.6%** of sovereigns (`133/206`) past Fitch's `0.50`-notch cliff. **Plate II (Macroeconomics):** Reading Penn World Table 11.0's expenditure level dial (`rgdpe`) as a growth speedometer (`rgdpna`) manufactured Grier & Grier's `-$1,070` income loss, which flips to `+$431` on `rgdpna`.

### 3. The Self-Erasing Ledger — Cross-Institution Vintage Drift & The 3-Year Freeze Reform

![The Self-Erasing Ledger](./figures/cross_audit/03_self_erasing_ledger.jpg)

* **Plain-English Explainer:** Both V-Dem and WGI retroactively rewrite already-completed historical years whenever formulas or panels update — erasing **85%** of India's 2014–2023 WGI composite gain (`+6.19 pp → +0.95 pp`) via a 2020 sign flip and flipping V-Dem synthetic-control significance from `#3/19` (`v10`) to `#1/19` (`v16`). Across `168` matched nations, V-Dem `v16 − v10` drift and WGI's 2023 vintage shift move significantly in the same direction (`rho = +0.1697`, `p = 0.0273`). A rolling **3-year vintage freeze** stops hindsight edits from rewriting policy history. *(Editorial note: Exact CSV-verified figures for India are V-Dem 2016 `v7.0 → v16` `0.6484 → 0.5240`, 2025 EDI `0.377`, WGI 2023 vintage shifts RL `-0.255` / VA `-0.189`.)*

### 4. One Country, Four Witnesses — Dissecting WJP Inside WGI

![One Country, Four Witnesses](./figures/cross_audit/04_one_country_four_witnesses.jpg)

* **Plain-English Explainer:** Inside WGI 2026, the **World Justice Project (WJP)** — not V-Dem — is the #1 single weighted source for India across Voice (`18.03%`), Rule of Law (`28.6%`), and Corruption (`19.4%`). Opening WJP 2026's own sub-factors across Grier's 18 emerging-market peers (`2015–2026`) shows India *outperforming* peers on Audit/Review (`+0.0739`), Executive Corruption (`+0.0676`), Absence of Corruption (`+0.0335`), and Civil Justice (`+0.0296`) while trailing on Criminal Justice (`-0.0558`) and Judicial Checks (`-0.0596`) — proving how WGI's single composite compresses a split-screen reality into a blunt `-0.49` RL / `-0.60` CC drag. *(Editorial note: India's verified V-Dem v16 LDI is `0.260`; WGI 2023 VA vintage shift is `-0.189` and demeaned SCM VA is `-0.515`.)*
<!-- CROSS_AUDIT_SYNTHESIS_END -->

* **Sibling Rule of Law Audit:** [`ruralhuman/wjp-2026-audit`](https://github.com/ruralhuman/wjp-2026-audit) (World Justice Project 2026 split-factor calibration and peer-group audit).

## Germany WGI Ceiling & Band-Overlap Note
* **High-ceiling stability:** Across 1996–2025, Germany `GOV_WGI_RL.EST` stays tightly compressed (~93rd–95th percentile globally; `2014` `1.719` → `2025` `1.604`, `Δ = -0.115`), with recent standard errors (`~0.15`) larger than most annual swings.
* **Overlapping bands & cohort DiD:** Adjacent `GOV_WGI_RL.SC_LB`–`SC_UB` bands overlap across 2015–2025, and `did_vs_median_prev` sign flips depend heavily on whether the benchmark is global, EU ex-DEU, or high-income ex-DEU.

* **V-Dem v15 Overlap (`2014–2024`, `n = 11`):** Germany's WGI Voice & Accountability and V-Dem v15 Electoral Democracy levels correlate strongly (`Spearman ρ = +0.841, p = 0.0012`), with no statistically significant synchronous first-difference co-movement.
* **Full Technical Brief:** [`outputs/germany_wgi_audit/ceiling_vs_drift_brief.md`](outputs/germany_wgi_audit/ceiling_vs_drift_brief.md)
* **Chart (Germany Wgi Rl Audit):** [`outputs/germany_wgi_audit/germany_wgi_rl_audit.png`](outputs/germany_wgi_audit/germany_wgi_rl_audit.png)
* **Chart (Germany Wgi Rl Bands And Cohorts):** [`outputs/germany_wgi_audit/germany_wgi_rl_bands_and_cohorts.png`](outputs/germany_wgi_audit/germany_wgi_rl_bands_and_cohorts.png)

## AI Transparency & Citation
This audit pipeline, white paper, and visual explainers were directed, executed locally against official primary archives, and verified by **Ajay Kumar** using **Google Gemini** (2026).

```bibtex
@report{Kumar2026WGISovereignAudit,
  author      = {Kumar, Ajay},
  title       = {From Perception Noise to Sovereign Credit \& Aid Cliffs?
                 A Forensic Methodological Audit of the World Bank Worldwide
                 Governance Indicators (WGI 2026)},
  type        = {Open-Science Audit White Paper (v2.1)},
  institution = {mutursprache},
  issn        = {3056-6541},
  date        = {2026-12-28},
  url         = {https://mutursprache.de/2026/when-perception-noise-moves-sovereign-credit-aid-cliffs-launching-the-wgi-2026-sovereign-audit-v2-1-0/},
  note        = {Audits WGI 2026 UCM, correlated-error SEs, 16-year MCC grant
                 cliffs (FY2012--FY2027), and Fitch Ratings April 2026 SRM;
                 licensed under CC BY-SA 4.0}
}
```

---

## License & Attribution
Licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** (see [`LICENSE`](./LICENSE)). When adapting or redistributing derivative works, attribute the World Bank WGI team (Jiang, Jain, Romano, et al., 2025, 2026; Kaufmann, Kraay, & Mastruzzi, 2011; CC BY 4.0), U.S. MCC public scorecards, Fitch Ratings (2025, 2026), and Ajay Kumar (2026d, *mutursprache*, ISSN 3056-6541), note modifications, and retain the CC BY-SA 4.0 license.

<!-- CROSS_AUDIT_SYNTHESIS_START -->
---
