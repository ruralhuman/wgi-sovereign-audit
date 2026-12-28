# WGI 2026 Sovereign Audit — Figure Explainers (Figures 1–6, `v2.1`)

Non-expert, publication-ready walkthroughs for all six dual-panel quantitative figures in the **WGI 2026 Sovereign Audit White Paper (v2.1)** ([`docs/WGI_2026_Sovereign_Audit_White_Paper.md`](https://github.com/ruralhuman/wgi-sovereign-audit/blob/main/docs/WGI_2026_Sovereign_Audit_White_Paper.md)), incorporating all Phase 5 econometric robustness calibrations ([`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`](https://github.com/ruralhuman/wgi-sovereign-audit/blob/main/docs/ERRATUM_AND_ROBUSTNESS_v2.1.md)).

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

* **Panel A (All 150 ConCor-Blocked Rejections):** Using WGI’s *own published* SEs (zero modeling assumptions), **72.0% (108/150)** of countries disqualified solely on WGI Control of Corruption sat inside the published 90% CI around 0.00 (**54.7% / 82/150** within 1.0 SE), rising under Phase 5 calibrated CC bounds to **76.0% (114/150)** (`1.105×` pure off-diag) and **80.7% (121/150)** (`1.220×` off-diag + admitted `9.4%` LOCF). Nine countries—including El Salvador ’19 (15/20) and Kenya ’20 (15/20)—failed at an exact `0.000`.
* **Panel B (16-Cycle Persistence & FY2026 Overhaul):** Across all 625 decisive ConCor rulings, **46.1% (288/625)** fell inside the published 90% CI (`49.3% (308/625)` at `1.105×`; `53.4% (334/625)` at `1.220×`). In FY2026–27, MCC added a Government Accountability escape hatch (rescuing 11 & 12 nations)—yet 100% of remaining pure ConCor blocks (2/2 in FY26, 3/3 in FY27) still fell inside WGI’s noise band.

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
