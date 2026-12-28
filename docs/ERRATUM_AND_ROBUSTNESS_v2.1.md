# Erratum & Econometric Robustness Note (`v2.1`) — WGI 2026 Sovereign Audit

**Date:** December 28, 2026  
**Repository:** `https://github.com/ruralhuman/wgi-sovereign-audit`  
**Publication:** *mutursprache* (ISSN 3056-6541) · **License:** CC BY-SA 4.0

Following an internal referee stress test (`scripts/wgi_phase5_robustness_checks.py`) against the official World Bank WGI 2026 Excel archives (`wgidataset_with_sourcedata-2026.xlsx` and `wgiparameterestimates-2026.xlsx`), this note documents which findings from **White Paper v2.0** are strengthened under stricter econometric controls and which uncertainty bounds are retired or recalibrated.

---

## 1. Retired & Recalibrated Uncertainty Bounds (v2.0 → v2.1)

1. **Correlated-Error SE Inflation Multipliers (`1.44×–1.62×` Retired):** Exact Bayesian MSE decomposition ($\text{MSE} = (1 - \sum w_k)^2 + w^T \Sigma w$) on the 2025 cross-section shows that prior `1.44×–1.62×` multipliers overstate residual-covariance inflation. Under exact 2025 checks:
   * **Diagonal-only (`r = 0`):** `0.844×` (`VA`) to `0.922×` (`RQ`).
   * **Within-pillar positive correlation (pooled $\sigma$):** `1.020×` (`RQ`) to `1.150×` (`RL`).
   * **Pure off-diagonal positive correlation (pooled $\sigma$):** `1.083×` (`RQ`) to `1.206×` (`RL`).
   * **Leave-Two-Out (L2O) debiased PSD / 20% shrinkage:** `0.781×–1.010×` / `0.825×–1.021×`.
   * *Action:* Retire `1.44×–1.62×` in future editions; anchor uncertainty commentary on the World Bank’s admitted `5.2%–11.5%` LOCF compression and the `1.08×–1.21×` positive off-diagonal bound.
2. **Fitch SRM Global Governance Noise Band (`1.80–2.18n` Recalibrated to `1.00–1.35n`):** Direct cross-dimension residual correlations (15 pairs) are lower than score-level correlations (`r = 0.819` score-level vs. `0.181` same-provider-only, `0.022` full-signed, `0.509` full-positive). Under direct empirical cross-dimension error covariance, the global median 90% CI is **`1.00n` (same-provider)** to **`1.35n` (full-positive)** (`52.4%–77.2%` of sovereigns $\ge 1.00\text{n}$; India: **`1.31n–1.81n`**).

---

## 2. Core Findings Strengthened Under Robustness Controls

* **Equal-Weight Sensitivity (Check 1):** Switching from raw `0–1` averages (`r = 0.961`, `P95 = 14.6 pp`, India `+2.52 pp`) to apples-to-apples standardized implied signals preserves a large divergence in **Voice & Accountability** (`r = 0.632`, `P95 = 63.2 pp`; **pillar-balanced EW** `r = 0.611`, `P95 = 60.0 pp`) and lifts India by **`+8.05` to `+8.63 pp`** (`+0.636n` to `+0.682n`).
* **General-Equilibrium Global `No NGO` Counterfactual (Check 4):** Re-ranking all `200` economies simultaneously without `NGO_Expert` sources shifts India by **`+7.41 pp` (`+0.585n`, `45.44 → 52.86` pct)**—confirming the partial-equilibrium result (`+8.27 pp`, `+0.654n`) remains above Fitch’s `0.50n` rounding threshold.
* **Unmodeled Audit Pillars:** The 16-year MCC `ConCor` cliff (published-SE basis), the WGI `0–100` Scale-Swap Shock, and India’s 2020 vintage sign flip remain direct empirical comparisons of published records.

---

## 3. Verification Artifacts (`outputs/`)

* `robustness_check1_standardized_equal_weight.csv` & `robustness_check1_india_detail.csv`
* `robustness_check2_se_decomposition.csv`
* `robustness_check3_cross_dim_error_corr.csv` & `robustness_check3_fitch_srm_empirical_noise.csv`
* `robustness_check4_global_no_ngo_ge.csv`
* `robustness_v21_summary.md`