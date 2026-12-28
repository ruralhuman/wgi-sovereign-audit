# Erratum & Phase 5 Robustness Note (`v2.1`)

This note records the Phase 5 econometric robustness checks executed against the official World Bank WGI 2026 archives (`wgidataset_with_sourcedata-2026.xlsx` and `wgiparameterestimates-2026.xlsx`).

## Retired Bounds From `v2.0`
* **Standard Error Multipliers:** Retire the `1.44×–1.62×` SE inflation multipliers; exact `2025` Bayesian MSE decomposition shows `2025` diagonal-only variance at `0.84×–0.92×`, within-pillar positive correlation at `1.02×–1.15×`, pure off-diagonal positive correlation at `1.08×–1.21×`, and L2O debiasing at `0.78×–1.01×`.
* **Fitch SRM Noise Band:** Retire the `1.80–2.18n` global median band; direct empirical cross-dimension error covariance yields a global median 90% CI of `1.00n–1.35n` (`52.4%–77.2%` `≥ 1.00n`; India `1.31n–1.81n`).

## Findings That Held Under Robustness
* **Equal-Weight Sensitivity (Check 1):** Standardized implied-signal equal weighting drops Voice & Accountability to `r = 0.632` (`P95 = 63.2 pp`), pillar-balanced equal weighting hits `r = 0.611` (`P95 = 60.0 pp`), and India shifts by `+8.05` to `+8.63 pp` (`+0.64` to `+0.68` Fitch notches).
* **Global `No NGO` General Equilibrium (Check 4):** Re-ranking all `200` economies simultaneously without NGOs shifts India by `+7.41 pp` (`+0.585` Fitch notches), closely matching partial equilibrium (`+8.27 pp` / `+0.654n`).
