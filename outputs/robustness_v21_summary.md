# WGI 2026 Sovereign Audit — Phase 5 Robustness Checks Summary (v2.1 Technical Appendix)

Generated directly from `archive/wgidataset_with_sourcedata-2026.xlsx` and `archive/wgiparameterestimates-2026.xlsx`.

## Check 1: Equal-Weight Sensitivity (Eliminating Raw 0–1 Scale-Offset Bias)

| Weighting Scheme | VA Pearson `r` (Pct) | VA P95 Shift (pp) | 6-Dim Mean P95 (pp) | India 6-Dim Shift (pp) | India Fitch Notches |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Raw_0_1_EW` | `0.961` | `14.6` | `12.3` | `+2.52` | `+0.199n` |
| `Std_Implied_Signal_EW` | `0.632` | `63.2` | `28.6` | `+8.05` | `+0.636n` |
| `Winsorized_Implied_EW` | `0.899` | `26.6` | `19.9` | `+8.31` | `+0.656n` |
| `Pillar_Balanced_EW` | `0.611` | `60.0` | `32.4` | `+8.63` | `+0.682n` |

## Check 2: Exact Bayesian MSE Decomposition of SE Inflation (2025)

| Dimension | 2025 Diag-Only (`r=0`) | Within-Pillar Pos. (`σ` pooled) | Pure Off-Diag Pos. (`σ` pooled) | L2O Debiased PSD | L2O Shrunk 20% |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **VA** | `0.844×` | `1.028×` | `1.122×` | `0.781×` | `0.825×` |
| **PV** | `0.860×` | `1.096×` | `1.139×` | `0.829×` | `0.854×` |
| **GE** | `0.892×` | `1.045×` | `1.105×` | `0.918×` | `0.929×` |
| **RQ** | `0.922×` | `1.020×` | `1.083×` | `0.999×` | `1.004×` |
| **RL** | `0.895×` | `1.150×` | `1.206×` | `1.010×` | `1.021×` |
| **CC** | `0.886×` | `1.057×` | `1.105×` | `0.953×` | `0.962×` |

## Check 3: Direct Empirical Cross-Dimension Error Correlation & Fitch SRM Noise Bands

* Empirical mean cross-dimension error correlation (15 pairs): **Same-Provider-Only = `0.181`**, **Full-Signed = `0.022`**, **Full-Positive = `0.509`** (vs. score-level `r = 0.819`).

| Fitch SRM Uncertainty Specification | Global Median 90% CI | Sovereigns `≥ 1.00n` | India 90% CI |
| :--- | :---: | :---: | :---: |
| Published WGI SE (independent dims `r=0.00`) | `0.69n` | `12.6%` | `0.77n` |
| Published WGI SE (conservative `r=0.50`) | `1.27n` | `71.8%` | `1.54n` |
| **Direct Empirical (Same-Provider Only)** | `1.00n` | `52.4%` | `1.31n` |
| **Direct Empirical (Full Signed PSD)** | `0.73n` | `23.8%` | `0.77n` |
| **Direct Empirical (Full Positive)** | `1.35n` | `77.2%` | `1.81n` |
| Correlated-Error SE (`r=0.50` benchmark) | `1.39n` | `76.2%` | `1.77n` |

## Check 4: General-Equilibrium Global `No NGO` Counterfactual

* **Partial Equilibrium (India only):** `+8.27 pp` (`+0.654` Fitch notches).
* **General Equilibrium (All `200` economies re-ranked simultaneously without NGOs):** `+7.41 pp` (`+0.585` Fitch notches; `45.44 → 52.86` pct).
