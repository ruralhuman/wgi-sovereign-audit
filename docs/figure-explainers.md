# WGI 2026 Sovereign Audit — Figure Explainers (Figures 1–6)

Non-expert, publication-ready walkthroughs for all six dual-panel quantitative figures in the **WGI 2026 Sovereign Audit White Paper (v2.0)** (`docs/WGI_2026_Sovereign_Audit_White_Paper.md`).

---

## Fig 1 — WGI 2026 Source Architecture & The Equal-Weight Illusion

![Fig 1](../figures/fig01_wgi_equal_weight_and_pillars.png)

This figure tests whether WGI behaves like a balanced blend of citizen surveys and expert panels—or whether its Unobserved Components Model (UCM) concentrates control in tightly agreeing expert clusters.

* **Panel A (India 2025 Mutually Exclusive UCM Weights):** In Voice & Accountability, NGOs (73.9%) and commercial risk desks (25.5%) control **99.4%** of total weight, leaving Gallup World Poll (+2.60 signal) and IMD Competitiveness (+2.45) at **0.6%** combined. Expert and commercial panels similarly dominate PV (94.3%), RL (86.4%), RQ (79.2%), and CC (77.0%).
* **Panel B (Global UCM vs. Equal-Weight Rank Shifts):** Replacing UCM precision weights with simple equal weights across available sources shifts global 95th-percentile ranks by **62.9 pp** in VA (where global rank correlation collapses to `r = 0.05`), 26.9 pp in RQ, and 24.3 pp in CC—while lifting India across all 6 dimensions simultaneously (+8.01 pp mean = +0.63 Fitch notches).

> **Caveats & Summary Explainer:** Equal weighting is a diagnostic benchmark rather than a claim that every survey is equally reliable. Its significance lies in refuting WGI 2026’s claim that scores are insensitive to weighting choices—and exposing how inverse-variance squaring silences representative citizen surveys.

---

## Fig 2 — Violation of Conditional Independence & Standard Error Understatement

![Fig 2](../figures/fig02_correlated_error_and_se_inflation.png)

This figure tests WGI’s foundational error assumption—that measurement mistakes across its 35 sources are mutually uncorrelated (<code>Cov(ε_k, ε_m) = 0</code>).

* **Panel A (Off-Diagonal Residual Correlations, CC 2025):** Masking the 1.00 diagonal exposes structured within-cluster positive error correlations (WCY–GCS +0.49, PIA–IFD +0.40, PIA–GII +0.37, GII–ADB +0.34) alongside systematic negative cross-cluster divergences between commercial risk desks and survey/multilateral sources (WMO–WCY −0.50, WJP–PIA −0.47, PIA–GWP −0.47).
* **Panel B (True SE Inflation Across All 6 Dimensions):** Plugging the empirical residual covariance matrix into the composite variance formula proves WGI’s published SEs understate true uncertainty by **+44.0% (PV) to +61.7% (VA)** (1.44×–1.62×; CC = 1.578×), compounding an extra 5.2%–11.5% LOCF carry-forward compression admitted in WGI 2026 Sec. 5.3.

> **Caveats & Summary Explainer:** Positive residual covariance does not mean underlying sources are fabricated; it reflects shared information ecosystems and analytical frames. Ignoring it, however, creates artificially tight 90% confidence intervals across every downstream policy application.

---

## Fig 3 — The 16-Year MCC Grant Cliff (FY2012–FY2027)

![Fig 3](../figures/fig03_mcc_16yr_grant_cliff.png)

This figure audits what happens when a noisy governance estimate is turned into a binary statutory cutoff gating $300M–$700M U.S. Millennium Challenge Corporation grant compacts.

* **Panel A (All 150 ConCor-Blocked Rejections):** **72.0% (108/150)** of countries disqualified solely on WGI Control of Corruption sat inside WGI’s own published 90% CI around 0.00 (54.7% within 1.0 SE), rising to **89.3% (134/150)** under true correlated-error SEs (1.578×). Nine countries—including El Salvador ’19 (15/20) and Kenya ’20 (15/20)—failed at an exact `0.000`.
* **Panel B (16-Cycle Persistence & FY2026 Overhaul):** Across all 625 decisive ConCor rulings, an average of **45.9%** fell inside the published 90% CI (63.7% true). In FY2026–27, MCC added a Government Accountability escape hatch (rescuing 11 & 12 nations)—yet 100% of remaining pure ConCor blocks (2/2 in FY26, 3/3 in FY27) still fell inside WGI’s noise band.

> **Caveats & Summary Explainer:** Falling inside a 90% confidence interval does not prove a country is corruption-free; it proves WGI’s data cannot statistically distinguish that country from passing peers on the opposite side of 0.00.

---

## Fig 4 — Fitch Sovereign Rating Model — Measurement Noise & Scale-Swap Shock (2025 WGI)

![Fig 4](../figures/fig04_fitch_srm_uncertainty_and_scaleswap.png)

This figure translates WGI 2026 into Fitch Ratings’ active April 27, 2026 Sovereign Rating Model, where WGI is the #1 single variable (22.1% weight, +0.079 notches per percentile point).

* **Panel A (Governance Noise Inside Fitch’s #1 Input):** Because WGI’s six dimensions correlate at `r = 0.819` in 2025, averaging them does not wash out error. True correlated-error 90% noise spans a global median of **1.80–2.18 notches** (90.8%–94.7% of all 206 sovereigns ≥ 1.00 full notch; India: **1.80–2.17n** around BBB−).
* **Panel B (WGI 2026 Scale-Swap Shock):** WGI 2026 dropped `pctrank` from its default workbook in favor of a tail-compressed `0–100` score while Fitch’s April 2026 criteria still specifies percentile ranks. Substituting scales shifts **64.6% (133/206)** of sovereigns ≥ 0.50n and **35.9% (74/206)** ≥ 1.00 full notch (LUX −0.65n, JPN −0.64n vs. ZWE +1.80n, RUS +1.67n, IND +0.67n).

> **Caveats & Summary Explainer:** Fitch committees apply a &plusmn;3-notch Qualitative Overlay (QO) on top of the SRM, yet 38% of ratings match SRM exactly (79% within &plusmn;1n), and Fitch’s QO criteria explicitly rely on WGI’s understated published margins of error.

---

## Fig 5 — Global WGI 2024 → WGI 2026 Pure Vintage Revision in Fitch SRM Notches (2023 Overlap)

![Fig 5](../figures/fig05_global_vintage_shock_2023.png)

This figure holds the calendar year strictly constant at 2023 (calibrated <code>mid_nm1</code> formula, MAE = 0.0298 pp) to isolate pure methodological revisions between WGI 2024 and WGI 2026.

* **Panel A (Regional Asymmetry):** While the global cross-sectional median shift is near zero (−0.017n; only 1.0% ≥ 0.50n), regional means diverge cleanly: **East Asia & Pacific (−0.143n, n=32)** and **South Asia (−0.096n mean / −0.135n median, n=8)** moved downward, whereas **Europe & Central Asia (+0.063n, n=51)** and **Latin America (+0.041n, n=36)** moved upward.
* **Panel B (Biggest Tail Revisions):** Five of the top-10 global pure vintage gainers are heavily authoritarian or sanctioned regimes (Turkmenistan +0.37n, North Korea +0.36n, Belarus +0.35n, Russia +0.34n, Azerbaijan +0.33n), whereas top losers cluster in Asia-Pacific, the Gulf, and South Asia (Marshall Islands −0.71n, Bahrain −0.40n, Brunei −0.39n, UAE −0.32n, Philippines −0.30n, India −0.20n).

> **Caveats & Summary Explainer:** Cross-sectional 2023 vintage shifts are modest for most countries (only 2/199 cross &plusmn;0.50n)—proving why candid audits rank vintage cross-sections below correlated-error noise (1.80–2.18n) while flagging systematic regional and longitudinal trend shifts.

---

## Fig 6 — India Case Study — Retroactive Vintage Reversal & The +0.61-Notch NGO Cluster Penalty

![Fig 6](../figures/fig06_india_deep_dive_vintage_and_counterfactuals.png)

This figure synthesizes how retroactive vintage rewrites and correlated NGO weighting compound for a major investment-grade borderline sovereign (India, Fitch BBB&minus; Stable).

* **Panel A (2000–2023 Retroactive Trend Reversal):** WGI 2026 revised India *upward* in every benchmark year from 2005–2019 (+1.06 to +3.65 pp) and *downward* in 2020–2023 (−1.08 to −2.53 pp). That **2020 sign flip** erases **85%** of India’s 2014–2023 gain (+6.19 pp → +0.95 pp; −0.41n swing) and flips 2016–2023 from +2.64 pp to −2.97 pp (−0.44n swing).
* **Panel B (2025 Exact Counterfactual Fitch Notch Ladder):** Removing V-Dem alone moves India only **+0.080n** (+1.01 pp) and removing the V-Dem/FRH/RSF trio moves India +0.130n (+1.65 pp). Removing the full correlated NGO cluster lifts India **+7.76 pp (+0.613 Fitch notches)**, clearing Fitch’s 0.50n cliff (VA +14.4, PV +13.0, RL +7.0, CC +7.0 pp).

> **Caveats & Summary Explainer:** Counterfactual source removal does not imply NGO sources should be ignored; it demonstrates that UCM’s independence assumption concentrates excessive correlated influence inside one institutional cluster.

---
