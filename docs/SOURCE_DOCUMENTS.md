# Audited Primary Source Archives & Reference Documents

This catalog documents every third-party dataset, scorecard archive, and institutional methodology PDF audited locally in **`wgi-sovereign-audit`**. Raw third-party archives are kept outside Git tracking under `archive/` (excluded via `.gitignore`) to keep repository history lightweight and respect upstream redistribution boundaries.

---

## 1. World Bank Worldwide Governance Indicators (WGI)

| Artifact | Release / Date | Official Source | Role in Audit |
| :--- | :---: | :--- | :--- |
| `wgidataset_with_sourcedata-2026.xlsx` | WGI 2026 (Sep 2026; `2025` data) | [govindicators.org](https://www.govindicators.org) (CC BY 4.0) | Primary `2025` cross-section (`n = 206–215` economies, `35` sources); UCM weight decomposition, equal-weight rank audit, residual covariance (`Phase 1–2B`), and `0–100` Scale-Swap audit (`Phase 3B`). |
| `wgiparameterestimates-2026.xlsx` | WGI 2026 (Sep 2026) | [govindicators.org](https://www.govindicators.org) (CC BY 4.0) | Time-invariant PCA-estimated UCM parameters (`α_k`, `β_k`, `σ_k`) used for exact source-weight shares and India `2025` exact counterfactuals (`No VDM`, `No Trio`, `No NGO`). |
| `reproducibility-package/` | WGI 2026 (Sep 2026) | World Bank DECIG Policy Indicators Group | Official Stata/data reproducibility files used to cross-verify UCM equations, rescaling rules, and Section 5.2 equal-weight checks. |
| `wgidataset.dta` | WGI 2024 Legacy (`1996–2023`) | [govindicators.org](https://www.govindicators.org) (CC BY 4.0) | Legacy release containing published `pctrank` column; used to calibrate `mid_nm1` (`MAE = 0.0298 pp`), audit global `2023` vintage revisions (`n = 199`), and trace India’s `2000–2023` sign flip (`Phase 3C`). |
| *The Worldwide Governance Indicators: Methodology for Measuring Governance Using Perception Data* | Sep 2026 (C. N. Jiang, A. Jain, & T. Romano) | World Bank Group (DECIG) | Primary methodology specification audited for Section 5.2 (equal-weight claim), Section 5.3 (`5.2%–11.5%` LOCF SE compression), and Annex 4 (`Eq. 9–10` independence assumption). |
| *The Worldwide Governance Indicators: Revised Methodology for Measuring Governance Using Perception Data* | Dec 2025 (C. N. Jiang, A. Jain, T. Romano, & T. Boyce) | World Bank Group (DECIG) | Documents transition to time-invariant PCA parameters and linear `0–100` synthetic-bound rescaling (`Eq. 5`, p. 19). |

> **World Bank WGI 2026 Portal Usage Advisory:** Official WGI portal (`worldbank.org/en/publication/worldwide-governance-indicators`) explicitly notes: *"Consequently, the WGI are intended strictly for research, policy analysis, and government reflection. They should not serve as definitive criteria for credit ratings, investment risk, or other critical financial decisions."*

---

## 2. U.S. Millennium Challenge Corporation (MCC)

| Artifact | Release / Date | Official Source | Role in Audit |
| :--- | :---: | :--- | :--- |
| `mcc-scorecard-lab-site/cards/fy2012.json` – `fy2027.json` | 16 Fiscal Years (`FY2012–FY2027`) | [MCC Country Scorecards](https://www.mcc.gov/who-we-select/scorecards/) (U.S. Gov. Public Record) | Full 16-year longitudinal panel (`1,386` country-years; `1,377` with published WGI SEs; `625` decisive `ConCor` rulings; `150` `ConCor`-blocked rejections); includes `FY2026–FY2027` schema rewrite (`20 → 22` indicators, `ctrlofcorrandacct` escape hatch). |
| Millennium Challenge Act (`22 USC §7706`) | U.S. Statute | U.S. Code | Statutory legal basis for MCC’s Control of Corruption hard hurdle. |

---

## 3. Fitch Ratings Sovereign Credit Criteria

| Artifact | Effective Date | Official Source | Role in Audit |
| :--- | :---: | :--- | :--- |
| *Sovereign Rating Criteria — Master Criteria* | **27 April 2026** (active) | [Fitch Ratings](https://www.fitchratings.com/sovereigns) | Active 18-variable Sovereign Rating Model (SRM) weights (`WGI = 22.1%`, OLS coef `+0.079`, intercept `+4.877`, pp. 8, 27) and Qualitative Overlay (QO) reliance on WGI margins of error (p. 10). |
| *Sovereign Rating Criteria* (prior editions) | 15 Sep 2025 & 27 Apr 2020 | Fitch Ratings | Documents six-year WGI weight creep inside Fitch’s SRM (`20.4%` / `+0.075` in 2020 → `22.1%` / `+0.079` in 2026). |
| *Interactive Sovereign Rating Model: Analytical Tool for Third Parties — Latest Annual Presentation* | 6 Feb 2025 (R. Shearman) | Fitch Ratings | Empirical SRM-to-final-rating distribution (`38%` exact match, `79%` within `±1` notch, `100%` within `±3` notches as of end-Dec 2024, p. 3). |

---

## 4. Open-Science Verification

Verify all derived CSV tables (`outputs/`), figures (`figures/`), scripts (`scripts/`), and documentation against [`../SHA256SUMS.txt`](../SHA256SUMS.txt):

```bash
shasum -a 256 -c SHA256SUMS.txt
```

Verify compiled PDFs downloaded from [GitHub Release `v2.1.0`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.1.0) against [`RELEASE_SHA256SUMS.txt`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.1.0/RELEASE_SHA256SUMS.txt):

```bash
cd releases && shasum -a 256 -c RELEASE_SHA256SUMS.txt
```
