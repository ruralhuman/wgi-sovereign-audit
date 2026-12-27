# WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs

Independent quantitative audit of the **World Bank Worldwide Governance Indicators (WGI 2026)** Unobserved Components Model (UCM), its correlated-error standard error understatement, and its downstream transmission into **U.S. Millennium Challenge Corporation (MCC)** grant eligibility (`FY2012–FY2027`) and **Fitch Ratings' Sovereign Rating Model (SRM)** (`April 27, 2026` Master Criteria).

---

## Key Quantitative Findings

| Audit Pillar | Scope | Headline Result |
| :--- | :--- | :--- |
| **1. Source Architecture & Equal-Weight Illusion** | WGI 2026 (`2025` cross-section, `n = 208–215`) | UCM precision weighting gives NGO & commercial experts **99.4%** of India's Voice & Accountability weight (**0.6%** citizen/firm surveys). Switching to equal weights shifts global 95th-percentile ranks by up to **62.9 pp** (`VA`, `r = 0.05`) and lifts India by **+8.01 pp** (**+0.63** Fitch notches). |
| **2. Correlated-Error SE Inflation** | UCM residual covariance across 6 dimensions (`2025`) | Positive residual correlations across expert/NGO sources violate WGI's conditional independence assumption, inflating true standard errors by **+44.0% (`PV`) to +61.7% (`VA`)** (`1.44×–1.62×`). |
| **3. MCC 16-Year Grant Cliff** | `1,377` country-years (`FY2012–FY2027`), `625` decisive `ConCor` rulings | **72.0% (`108/150`)** of countries blocked on WGI Control of Corruption sat inside WGI's published 90% CI (**54.7%** within `1.0 SE`); under correlated-error SEs (`1.578×`), **89.3% (`134/150`)** fall inside the true 90% noise band. |
| **4. Fitch SRM Rating-Notch Noise** | `206` full-6-dim sovereigns (`2025` WGI; Fitch `27 Apr 2026` coef `+0.079`) | WGI is Fitch's **#1 single SRM variable (`22.1%` weight)**. True correlated-error 90% CI width spans a median of **1.80–2.18 rating notches** (`90.8%–94.7%` of sovereigns `≥ 1.00` full notch; India: **1.80–2.17 notches** around `BBB−`). |
| **5. WGI 2026 Scale-Swap Shock** | `206` economies (`0–100` score vs. empirical percentile rank) | WGI 2026 replaced `pctrank` with `governance score (0-100)` while Fitch's active April 2026 criteria still specifies percentile ranks. Substituting the `0–100` score shifts **64.6% (`133/206`)** of sovereigns by `≥ 0.50` notches and **35.9% (`74/206`)** by `≥ 1.00` full notch (`-0.78n` to `+1.80n`). |
| **6. Vintage Revision & India Case Study** | `WGI 2024 → WGI 2026` (`2023` overlap, `n = 199`; India `2000–2025`) | Pure `2023` cross-sectional median shift is modest (`-0.017n`), but masks regional asymmetry (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`). For India, a **2020 sign flip** erases **85%** of its `2014–2023` gain (`+6.19 pp → +0.95 pp`, `-0.41n` swing), while removing the correlated NGO cluster in `2025` lifts India by **+7.76 pp (+0.613 Fitch notches)**. |

---

## Repository Structure

```text
wgi-sovereign-audit/
├── README.md
├── RELEASE_NOTES.md
├── .gitignore
├── scripts/
│   ├── wgi_phase3_mcc_fragility.py          # 16-year MCC ConCor hurdle fragility (initial pass)
│   ├── wgi_phase3_complete_audit.py         # Verified FY2012-FY2027 MCC + Global Fitch SRM audit
│   ├── wgi_phase3c_global_vintage_shock.py  # Calibrated WGI 2024->2026 vintage shock & India 2000-2023
│   └── wgi_phase4_charts.py                 # Publication-grade 6-figure suite (SVG + 300-DPI PNG)
├── outputs/
│   ├── global_2025_ucm_vs_equal_weight_illusion.csv
│   ├── india_2025_pillar_summary.csv
│   ├── india_2025_source_weights_detail.csv
│   ├── india_2025_exact_counterfactuals.csv
│   ├── india_2025_fitch_counterfactual_notches.csv
│   ├── india_2000_2023_vintage_fitch_notches.csv
│   ├── residual_corr_*_2025.csv
│   ├── mcc_fy2012_fy2027_verified_panel.csv
│   ├── mcc_yearly_verified_summary.csv
│   ├── fitch_srm_global_2025_audit.csv
│   ├── fitch_srm_global_vintage_shock_2023.csv
│   └── fitch_srm_vintage_shock_by_region.csv
└── figures/
    ├── fig01_wgi_equal_weight_and_pillars.{svg,png}
    ├── fig02_correlated_error_and_se_inflation.{svg,png}
    ├── fig03_mcc_16yr_grant_cliff.{svg,png}
    ├── fig04_fitch_srm_uncertainty_and_scaleswap.{svg,png}
    ├── fig05_global_vintage_shock_2023.{svg,png}
    └── fig06_india_deep_dive_vintage_and_counterfactuals.{svg,png}
```

---

## Reproducibility Guide

### 1. Environment Setup
```zsh
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas openpyxl matplotlib
```

### 2. Required Third-Party Primary Archives (`archive/` — not tracked in Git)
Place the following primary public datasets inside `archive/` before re-running the full pipeline:
1. **World Bank WGI 2026 Release & Reproducibility Package:** `archive/wgidataset_with_sourcedata-2026.xlsx` and `archive/reproducibility-package/`.
2. **World Bank WGI 2024 Legacy Release:** `archive/wgidataset.dta`.
3. **MCC Scorecard Lab Archives (`FY2012–FY2027`):** `archive/mcc/mcc-scorecard-lab-site/cards/fy2012.json` through `fy2027.json`.
4. **Fitch Ratings Master Criteria (Reference PDFs):** *Sovereign Rating Criteria* (`27 April 2026`, `15 September 2025`, `27 April 2020`) and *Interactive SRM Annual Presentation* (`February 2025`).

### 3. Execution Order
```zsh
# Phase 3A & 3B: Verified 16-year MCC Grant Cliff + Global Fitch SRM Uncertainty & Scale-Swap
python3 scripts/wgi_phase3_complete_audit.py

# Phase 3C: Calibrated WGI 2024 -> 2026 Vintage Shock & India Longitudinal Trajectory
python3 scripts/wgi_phase3c_global_vintage_shock.py

# Phase 4: Regenerate all 6 dual-panel publication figures (SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py
```

---

## Primary Citations
* **World Bank (2026).** *Worldwide Governance Indicators (WGI) 2026 Release & Reproducibility Package*.
* **Fitch Ratings (27 April 2026).** *Sovereign Rating Criteria — Master Criteria* (pp. 8, 10, 27; Governance Indicators weight `22.1%`, coefficient `+0.079`, intercept `+4.877`).
* **Fitch Ratings (February 2025).** *Interactive Sovereign Rating Model: Latest Annual Presentation* (model fit: `38%` exact match, `79%` within `±1` notch as of end-Dec 2024).
* **Millennium Challenge Corporation (FY2012–FY2027).** *Country Scorecards Archive* (`mcc-scorecard-lab-site`).
