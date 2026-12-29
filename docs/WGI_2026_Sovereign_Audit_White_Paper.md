<div class="kicker">COMPARATIVE POLITICAL ECONOMY &amp; SOVEREIGN CREDIT RISK &middot; OPEN-SCIENCE AUDIT WHITE PAPER</div>

# From Perception Noise to Sovereign Credit &amp; Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)

<div class="subtitle">Decomposing the Unobserved Components Model (UCM), Correlated-Error Standard Error Understatement, 16-Year U.S. MCC Grant-Eligibility Fragility (FY2012–FY2027), Fitch Sovereign Rating Model Transmission (April 27, 2026 Criteria), and Retroactive Vintage Drift Across 206 Economies</div>

<div class="byline"><strong>By Ajay Kumar</strong> &middot; Independent Researcher, Münster, Germany &middot; <strong>mutursprache.de</strong> (ISSN 3056-6541) &middot; December 28, 2026 &middot; Version 2.1 (Phase 5 Calibrated) &middot; CC BY-SA 4.0</div>

| Audit Metadata | Specification |
| :--- | :--- |
| **Author &amp; Series** | Ajay Kumar (Independent Researcher, Münster, Germany — *mutursprache*, ISSN 3056-6541); companion to the Open-Science V-Dem Audit Trilogy (Kumar, 2026a–c) |
| **Release Version &amp; Date** | Version 2.1 (Phase 5 Econometric Robustness Edition) — December 28, 2026 |
| **Audited Primary Archives** | World Bank WGI 2026 Release &amp; Reproducibility Package (`2025` cross-section, n = 206–215 economies, 35 sources) + *WGI 2025 Revision* (Dec 2025) &amp; *WGI 2026 Methodology* (Sep 2026); WGI 2024 Legacy Release (`wgidataset.dta`, 2000–2023 overlap, n = 199); 16 U.S. MCC Country Scorecard Archives (`FY2012–FY2027`, 1,377 country-years); Fitch Ratings *Master Sovereign Rating Criteria* (27 Apr 2026, 15 Sep 2025, 27 Apr 2020) &amp; *Interactive SRM Presentation* (Feb 2025) |
| **Analytical Scope** | Exact UCM weight decomposition, empirical residual covariance &amp; SE inflation, 16-year MCC binary hurdle fragility, Fitch SRM rating-notch transmission, WGI `0–100` scale-swap distortion, global `2024 → 2026` vintage audit, and an end-to-end stress test on the Republic of India (`IND`) |
| **Replication Repository** | [https://github.com/ruralhuman/wgi-sovereign-audit](https://github.com/ruralhuman/wgi-sovereign-audit) (`v2.1.0`; `12` open Python scripts under `scripts/`, `34` verified CSV tables under `outputs/`, vector/raster figures &amp; cards under `figures/`) |
| **Open License** | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) |

<div class="notice-box">
<div class="notice-title">METHODOLOGICAL TRANSPARENCY &amp; AI ASSISTANCE DISCLAIMER</div>
This White Paper—including local Python ingestion of the World Bank WGI 2026 Reproducibility Package and WGI 2024 legacy archive, UCM residual covariance auditing, 16-year MCC scorecard JSON parsing, Fitch SRM notch-transmission modeling, publication figure generation, and manuscript drafting—was directed, executed locally against official primary archives, and verified by Ajay Kumar using Google Gemini Neon. Every weight share, correlated-error multiplier, MCC noise rate, Fitch notch band, vintage revision delta, and figure is directly reproducible from public primary files using the archived scripts in <code>scripts/</code>.
</div>

<div class="license-box">
<div class="notice-title">LICENSE COMPLIANCE &amp; OPEN-SCIENCE ATTRIBUTION NOTICE (CC BY-SA 4.0)</div>
The World Bank Worldwide Governance Indicators (WGI) are published under Creative Commons Attribution 4.0 (CC BY 4.0), and MCC Scorecard archives are public U.S. government records. This independent audit, together with its derivative CSV tables, vector figures, and Python replication scripts, is licensed under <strong>CC BY-SA 4.0</strong>. Attribute the World Bank WGI team (Jiang, Jain, Romano, et al., 2025, 2026; Kaufmann, Kraay, &amp; Mastruzzi, 2011), Fitch Ratings (2025, 2026), MCC (2012–2027), and the author (Kumar, 2026d).
</div>

---

## Abstract

Whereas academic democracy indices primarily shape media commentary and political science debates, the World Bank’s **Worldwide Governance Indicators (WGI)** carry direct, legally and financially binding consequences for sovereign states. Under U.S. statute (`22 USC §7706`), WGI’s Control of Corruption (`CC`) indicator serves as a binary pass/fail gate governing hundreds of millions of dollars in **Millennium Challenge Corporation (MCC)** grant compacts. Simultaneously, in global sovereign debt markets, the six-indicator WGI composite carries the **single largest weight (`22.1%`, OLS coefficient `+0.079` rating notches per percentile point)** inside **Fitch Ratings’ Sovereign Rating Model (SRM)** under Fitch’s active April 27, 2026 Master Criteria—outweighing the entire Public Finances (`19.1%`), External Finances (`17.3%`), and Macroeconomic Performance (`9.8%`) pillars and spanning `7.90` rating notches (`49.4%` of Fitch’s `CCC+` to `AAA` scale).

This White Paper executes a full-stack forensic audit of the newly overhauled **WGI 2026** release (`2025` data; `35` underlying sources across `206–215` economies), testing both its internal Unobserved Components Model (UCM) against the World Bank’s own December 2025 and September 2026 methodology papers and its downstream transmission into MCC aid eligibility (`FY2012–FY2027`) and Fitch sovereign credit ratings. Six interlocking structural flaws emerge. **First**, decomposing WGI’s precision-weighting equation exposes an **Equal-Weight Illusion**: because UCM cannot observe true governance, it infers precision from inter-source correlation, rewarding tightly agreeing Western NGOs and commercial risk agencies while silencing representative citizen and firm surveys. In India’s `2025` Voice &amp; Accountability (`VA`) score, NGOs (`73.9%`) and commercial agencies (`25.5%`) control **`99.4%`** of effective weight, crushing Gallup World Poll (`+2.598` implied signal) and IMD World Competitiveness (`+2.450`) to **`0.59%`** combined. Replacing UCM precision weights with standardized implied-signal equal weights (`z_ck`) shifts global 95th-percentile ranks by **`63.2` percentage points** (`VA` rank correlation `r_pct = 0.632`; pillar-balanced `r_pct = 0.611`, `60.0 pp` P95) and lifts India across all six dimensions by **`+8.05` to `+8.63` percentage points (`+0.64` to `+0.68` Fitch SRM notches)**. **Second**, auditing off-diagonal UCM residual correlations refutes WGI’s conditional independence assumption (`Cov(ε_jk, ε_jm) = 0`), proving via exact `2025` Bayesian MSE decomposition that pure positive off-diagonal residual correlation inflates SEs by **`+8.3%` (`RQ`) to `+20.6%` (`RL`)** (`1.083×–1.206×`; `1.105×` on `CC`; L2O-debiased `0.781×–1.010×`), compounding an additional `5.2%–11.5%` SE compression that the World Bank itself admits arises from Last-Observation-Carried-Forward (LOCF) imputation (`1.18×–1.29×` combined; `1.220×` on `CC`, retiring the preliminary `v2.0` `1.44×–1.62×` bounds). **Third**, across `1,377` MCC country-years (`FY2012–FY2027`), **`72.0%` (`108/150`)** of countries disqualified on WGI Control of Corruption sat inside WGI’s own published 90% confidence interval (`54.7%` within `1.0 SE`)—rising to **`76.0% (114/150)`** (`1.105×` pure off-diag) and **`80.7% (121/150)`** (`1.220×` off-diag + admitted `9.4%` LOCF), including nine countries that failed at an exact `0.000` score. **Fourth**, direct empirical cross-dimension error correlation (`r = 0.181` same-provider only to `0.509` full positive, vs. `r = 0.819` score-level) confirms that averaging six dimensions does not cancel noise: direct empirical `90%` governance noise spans a global median of **`1.00` to `1.35` full rating notches** (`52.4%–77.2%` of all `206` sovereigns `≥ 1.00` full notch; `89.3%–95.6% ≥ 0.50n`; India: **`1.31–1.81` notches** around its `BBB−` investment-grade cliff, retiring the preliminary `v2.0` `1.80–2.18n` proxy band). **Fifth**, WGI 2026’s replacement of legacy percentile ranks with a rescaled `0–100` governance score creates a **Scale-Swap Shock** of **`-0.78` to `+1.80` notches** (`64.6%` of sovereigns `≥ 0.50` notches; `35.9% ≥ 1.00` full notch) if fed into Fitch’s percentile-rank SRM equation. **Sixth**, comparing WGI 2024 against WGI 2026 on the identical `2023` calendar year (`n = 199`, calibrated `MAE = 0.0298 pp`) reveals modest cross-sectional median drift (`-0.017n`) alongside systematic regional asymmetry (`Europe & Central Asia +0.063n` vs. `East Asia & Pacific -0.143n` and `South Asia -0.096n`)—and for India, a **2020 vintage sign flip** that erases **`85%`** of its `2014–2023` governance gain (`+6.19 pp → +0.95 pp`, `-0.41n` swing), while removing the correlated NGO cluster in `2025` lifts India by **`+7.76 pp` (`+0.613` Fitch notches)** in partial equilibrium and **`+7.41 pp` (`+0.585` Fitch notches)** in a global general-equilibrium counterfactual re-ranking all `200` economies simultaneously—still clearing Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`).

---

## 1. Introduction: When Perception Surveys Become Sovereign Financial Cliffs

<!-- WGI_USAGE_ADVISORY_PATCH -->
> **Official World Bank WGI 2026 Usage Advisory:** The World Bank's official WGI 2026 portal explicitly cautions users: *"Consequently, the WGI are intended strictly for research, policy analysis, and government reflection. They should not serve as definitive criteria for credit ratings, investment risk, or other critical financial decisions."* Yet inside Fitch Ratings' active April 27, 2026 Sovereign Rating Model, WGI carries the single heaviest weight (`22.1%`, `+0.079` notches per percentile point — `2.40×` Gross Government Debt).

In comparative political economy, cross-national governance indices are routinely presented as neutral diagnostic thermometers—rough summaries intended to spark policy conversations rather than dictate binding decisions. The World Bank’s own *WGI 2026 Methodology* (World Bank, 2026, pp. 5, 21) explicitly repeats this caveat, describing the indicators as *"an entry point—an early signal that highlights where further, country-specific analysis may be warranted—rather than a tool for detailed, problem-specific diagnostics."*

Yet in the real world of sovereign finance and development policy, that caveat is routinely ignored. Unlike academic democracy indices such as Varieties of Democracy (V-Dem)—which we audited across 179 polities and ten Annual Democracy Reports in our companion trilogy (Kumar, 2026a, 2026b, 2026c)—the World Bank’s **Worldwide Governance Indicators (WGI)** are mathematically hard-wired into binding capital-allocation and credit-rating pipelines. When an upstream perception index carries a `22.1%` weight in a sovereign credit rating regression or operates as an unappealable statutory veto over a `$500` million development compact, its internal statistical assumptions are no longer academic technicalities. They directly influence sovereign borrowing spreads, institutional bond-fund eligibility, domestic banking ceilings, and bilateral grant flows.

Published annually across six dimensions—**Voice &amp; Accountability (`VA`)**, **Political Stability &amp; Absence of Violence (`PV`)**, **Government Effectiveness (`GE`)**, **Regulatory Quality (`RQ`)**, **Rule of Law (`RL`)**, and **Control of Corruption (`CC`)**—WGI does not collect original administrative data on court backlogs, tax compliance, or prosecutorial convictions. Instead, it synthesizes `35` perception-based data sources (`21` expert assessments from NGOs, commercial country-risk providers, and multilateral banks, plus `14` household and firm surveys) using a parametric **Unobserved Components Model (UCM)**. Crucially, WGI ingests many of the exact advocacy and expert indices whose methodological vulnerabilities we previously documented—including **V-Dem (`VDM`)**, **Freedom House (`FRH`)**, **Reporters Without Borders (`RSF`)**, **Bertelsmann Transformation Index (`BTI`)**, and the **World Justice Project (`WJP`)**—laundering their correlated expert perceptions through a World Bank seal of statistical precision.

Two concrete institutional transmission belts motivate this forensic audit:

1. **The U.S. Millennium Challenge Corporation (MCC) Grant Cliff:** Created by the U.S. Congress under `22 USC §7706`, MCC awards multi-year, multi-hundred-million-dollar grant compacts strictly to low- and lower-middle-income countries that pass an annual 20-to-22-indicator scorecard. From `FY2012` through `FY2025`, scoring strictly above the income-peer median (`> 0.00`) on WGI **Control of Corruption** served as an unappealable hard hurdle. A reformist government passing Democratic Rights and `15` or `16` of `20` economic and human-capital indicators could still be disqualified outright if its WGI `ConCor` point estimate landed at `0.000` or `-0.001`—even when WGI’s own `90%` margin of error stretched from `-0.22` to `+0.22`.
2. **Fitch Ratings’ Sovereign Rating Model (SRM):** Under Fitch’s active *Sovereign Rating Criteria* effective **April 27, 2026** (Fitch Ratings, 2026, pp. 8, 27), sovereign credit analysis begins with an 18-variable Ordinary Least Squares (OLS) regression generating a predicted Long-Term Foreign Currency Issuer Default Rating (`AAA = 16` down to `CCC+ = 0`). The simple average percentile rank of all six WGI dimensions is the **single highest-weighted variable in the entire model (`22.1%` weight, coefficient `+0.079` notches per percentile point, intercept `+4.877`)**. WGI’s weight has actually *increased* over the past six years—rising from `20.4%` (`+0.075`) in April 2020 to `22.0%` (`+0.079`) in October 2024 and `22.1%` (`+0.079`) in September 2025 and April 2026.

Most revealingly, Fitch’s April 27, 2026 criteria (p. 10) explicitly invoke WGI’s published uncertainty bands as a governance safeguard under the **Qualitative Overlay (QO)**: analysts evaluate *"the margin of error of the individual governance indicators, the number and quality of data sources used by the World Bank to determine each individual indicator."* This creates a direct empirical test: **if WGI’s precision-weighting formula concentrates power in correlated NGOs, if its published margins of error understate true uncertainty via correlated errors and admitted LOCF carry-forward, and if WGI 2026’s new `0–100` score conflicts with Fitch’s percentile-rank specification, then both MCC’s statutory gate and Fitch’s sovereign credit baseline rest on systematically miscalibrated statistical foundations.**

---

## 2. The 2025/2026 WGI Methodological Overhaul &amp; Primary Audit Architecture

In December 2025, stewardship of WGI transitioned inside the World Bank’s Development Economics Vice-Presidency (DECVP) to the Policy Indicators Group (DECIG), triggering the most extensive methodological rewrite in WGI’s 30-year history (*Revised Methodology*, Dec 2025; *WGI 2026 Methodology*, Sep 2026). Understanding four technical changes in that overhaul is essential before auditing the data:

* **Time-Invariant Source Parameters (`α(k), β(k), σ²(k)`):** Legacy WGI (`1996–2024`) re-estimated source parameters separately every year and forced the global mean of governance to zero in every period (`μ(t) = 0`). WGI 2025/2026 pools all years (`1996–2025`) via Principal Components Analysis (PCA) on globally representative sources (`Annex 4`, pp. 67–69) to fix `α(k), β(k), σ²(k)` across time, while allowing a time-varying global mean `μ(t)`.
* **Source Screening, Remapping, &amp; Carry-Forward (LOCF):** WGI 2026 draws on `35` sources (`21` expert assessments + `14` household/firm surveys), removed `27` political indicators deemed weakly linked to economic outcomes, permitted dual mappings across dimensions, and retained **Last-Observation-Carried-Forward (LOCF)** imputation for multi-year surveys. Critically, the World Bank’s own sensitivity check (*WGI 2026 Methodology*, Section 5.3, p. 20) admits that carrying forward stale survey values mechanically shrinks published `2025` standard errors by **`5.2%` (`RL`) to `11.5%` (`PV`)**—an artificial precision boost even before accounting for correlated errors.
* **Replacement of Percentile Ranks With Absolute `0–100` Scores:** WGI 2026 maps statistical estimates (`approx. -2.5 to +2.5`) linearly onto a `0–100` absolute scale anchored between synthetic worst-case (`0`) and best-case (`100`) benchmarks (`Eq. 5`, Dec 2025 Revision, p. 19), dropping the legacy `pctrank` column from its primary Excel workbook (`wgidataset_with_sourcedata-2026.xlsx`).
* **Retention of the Conditional Independence Assumption:** Despite overhauling parameters and scales, `Annex 4` (p. 67) explicitly preserves the legacy assumption that source errors are uncorrelated across all pairs and time periods: `E[ε(c, k, s) ε(c, k', t)] = 0` for all `k ≠ k'`.

Table 2.1 documents the four primary public archives audited locally in Python across Phases 1–3. No synthetic data, web-scraped approximations, or proprietary adjustments were used.

### Table 2.1: Primary Archives &amp; Empirical Scope of the WGI 2026 Sovereign Audit

| Audit Phase | Primary Public Archive | Coverage &amp; Granularity | Core Forensic Output |
| :--- | :--- | :--- | :--- |
| **Phase 1 &amp; 2A** | World Bank WGI 2026 Reproducibility Package (`wgidataset_with_sourcedata-2026.xlsx`, `wgiparameterestimates-2026.xlsx`) &amp; Dec 2025 / Sep 2026 Methodology PDFs | `2025` cross-section (`n = 208–215` economies, `6` dimensions, `35` sources) | Exact UCM weight decomposition by mutually exclusive source pillar; global UCM vs. equal-weight rank shifts; India exact source-by-source counterfactuals (`No VDM`, `No Trio`, `No NGO`). |
| **Phase 2B** | WGI 2026 Underlying Source Panel (`2025` cross-section) | Full off-diagonal UCM residual correlation matrices across all `6` dimensions | Direct empirical falsification of conditional independence; exact `2025` Bayesian MSE SE decomposition (`1.083×–1.206×` pure off-diag pos., `0.781×–1.010×` L2O-debiased) + Phase 5 robustness suite (`scripts/wgi_phase5_robustness_checks.py`). |
| **Phase 3A** | U.S. MCC Scorecard Lab Archives (`fy2012.json`–`fy2027.json`) | `16` fiscal years, `1,386` country-years (`1,377` with published WGI SEs), `625` decisive `ConCor` rulings | Share of statutory `ConCor` passes &amp; rejections inside `1.0 SE`, published `90%` CI, and correlated-error `90%` CI; audit of `FY2026` schema rewrite. |
| **Phase 3B &amp; 3C** | Fitch *Sovereign Rating Criteria* (`27 Apr 2026`, `15 Sep 2025`, `27 Apr 2020`), *Interactive SRM* (`Feb 2025`), &amp; WGI 2024 Legacy (`wgidataset.dta`) | `206` full-6-dim sovereigns (`2025`); `199` matched economies (`2023` overlap); India `2000–2023` | Global Fitch SRM `90%` governance noise bands; `0–100` Scale-Swap Shock; calibrated `WGI 2024 → 2026` vintage revision (`mid_nm1`, `MAE = 0.0298 pp`). |

---

## 3. Master Inventory of Six Verified Structural Flaws

Before walking through each statistical mechanism and country table in detail, Table 3.1 synthesizes all six structural flaws uncovered by this audit alongside their verified magnitudes and downstream sovereign consequences.

### Table 3.1: Master Inventory of Verified Flaws Across WGI 2026, MCC (`FY2012–FY2027`), &amp; Fitch SRM (`2026`)

| # | Structural Flaw | Audit Layer | Verified Quantitative Evidence | Downstream Sovereign / Policy Consequence |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **The Equal-Weight Illusion &amp; Expert/NGO Concentration** | WGI 2026 UCM (`2025`, `n = 208–215`) | In India `VA`, NGOs (`73.9%`) + Commercial (`25.5%`) hold **`99.4%`** of UCM weight vs. **`0.6%`** for Gallup &amp; IMD surveys (`+2.52` avg. signal). Standardized implied-signal EW shifts global `VA` P95 by **`63.2 pp`** (`r_pct = 0.632`; pillar-balanced `r_pct = 0.611`, `60.0 pp`) and lifts India **`+8.05` to `+8.63 pp` (`+0.64n–+0.68n`)**. | Precision weighting rewards tightly agreeing expert/NGO echo chambers while effectively muting nationally representative citizen and firm surveys. |
| **2** | **Violation of Conditional Independence &amp; SE Understatement** | WGI 2026 Residual Covariance (`2025`) | Off-diagonal residuals correlate strongly (`+0.49` to `-0.50` in `CC`); exact `2025` Bayesian MSE puts pure off-diag pos. inflation at **`+8.3%` (`RQ`) to `+20.6%` (`RL`)** (`1.083×–1.206×`; `CC = 1.105×`; L2O `0.781×–1.010×`), compounding `5.2%–11.5%` LOCF compression (`1.18×–1.29×` combined). | WGI’s published `90%` confidence intervals systematically understate true governance uncertainty by ~18%–29% when combining off-diagonal correlation and LOCF compression, creating false precision across all downstream users. |
| **3** | **The 16-Year MCC Grant Cliff** | MCC `FY2012–FY2027` (`n = 1,377`; `625` decisive) | **`72.0%` (`108/150`)** of `ConCor`-blocked rejections sat inside published `90%` CI (`54.7%` within `1.0 SE`); **`76.0% (114/150)`** (`1.105×` pure off-diag) and **`80.7% (121/150)`** (`1.220×` +LOCF). **9** countries failed at exact `0.000`. | Hundreds of millions of dollars in U.S. grant compacts were denied on point estimates statistically indistinguishable from the pass/fail cutoff. |
| **4** | **Multi-Notch Noise Inside Fitch’s `#1` SRM Input** | Fitch `27 Apr 2026` SRM (`n = 206`, coef `+0.079`) | WGI carries **`22.1%`** weight (`2.40×` Gross Debt). With direct empirical cross-dim error `r = 0.181–0.509`, `90%` noise spans **`1.00–1.35` notches** median (**`52.4%–77.2%` `≥ 1.00` full notch**; `89.3%–95.6% ≥ 0.50n`; India: **`1.31–1.81n`** around `BBB−`). | Fitch’s Qualitative Overlay relies on WGI’s understated margins of error while its `#1` quantitative input carries 1.00–1.35 full notches (median; India 1.31–1.81n) of statistical noise across the IG/junk cliff. |
| **5** | **The WGI 2026 "Scale-Swap Shock"** | WGI `0–100` Score vs. Fitch `pctrank` (`n = 206`) | WGI 2026 dropped `pctrank` from its default workbook while Fitch’s April 2026 criteria still specifies percentile ranks. Swapping scales shifts **`64.6%` (`133/206`)** by `≥ 0.50n` and **`35.9%` (`74/206`)** by `≥ 1.00n` (`-0.78n` to `+1.80n`). | Tail compression mechanically penalizes AAA/AA sovereigns (`LUX -0.65n`, `JPN -0.64n`) while artificially boosting lower/mid-tier scores (`ZWE +1.80n`, `RUS +1.67n`, `IND +0.67n`). |
| **6** | **Asymmetric Vintage Drift, Retroactive Trend Reversal, &amp; NGO Cluster Drag** | `WGI 2024 → 2026` (`n = 199`) &amp; India (`2000–2025`) | Pure `2023` median shift is `-0.017n`, but regional means diverge (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`). For India, a **2020 sign flip** erases **`85%`** of its `2014–2023` gain (`-0.41n` swing), while removing NGOs in `2025` lifts India **`+7.76 pp` (`+0.613n`)** partial-eq and **`+7.41 pp` (`+0.585n`)** global general-eq (`n = 200`). | Methodological rewrites reverse decade-long national trajectories without real-world events changing; correlated NGOs single-handedly push India across Fitch’s `0.50n` cliff (`BBB− → BBB`). |

---

## 4. Inside WGI’s Black Box: The Equal-Weight Illusion &amp; Source Concentration

### 4.1 Why UCM Precision Weighting Creates an Echo-Chamber Bias

To understand why WGI produces surprising country scores, one must examine the exact mathematics of its Unobserved Components Model (`WGI 2026 Methodology`, Annex 4, pp. 67–69). WGI models each observed score `y`<sub>`ck`</sub> from source `k` for country `c` as a linear function of unobserved true governance `g`<sub>`c`</sub> plus a source-specific noise term:

<div class="eq-box">
y<sub>ck</sub> = &alpha;<sub>k</sub> + &beta;<sub>k</sub> &middot; (g<sub>c</sub> + &epsilon;<sub>ck</sub>), &nbsp;&nbsp;&nbsp; where &nbsp; Var(&epsilon;<sub>ck</sub>) = &sigma;<sub>k</sub><sup>2</sup> &nbsp;&nbsp; and &nbsp;&nbsp; w<sub>k</sub> = &sigma;<sub>k</sub><sup>&minus;2</sup> / (1 + &Sigma;<sub>m</sub> &sigma;<sub>m</sub><sup>&minus;2</sup>)
</div>

On paper, this formula looks textbook-optimal: sources with lower error variance (`σ`<sub>`k`</sub><sup>`2`</sup>) receive higher precision weight (`w`<sub>`k`</sub>). **Here is the hidden catch that every sovereign analyst must grasp:** because true governance `g`<sub>`c`</sub> is never directly observed, UCM cannot measure whether a source is *factually accurate*. Instead, WGI estimates `σ`<sub>`k`</sub><sup>`2`</sup> via Principal Components Analysis purely from **how tightly source `k` correlates with the common factor shared by the other sources in the pool** (`Eq. 10`, p. 69).

When a large cluster of Western NGOs (such as World Justice Project, Bertelsmann Stiftung, V-Dem, Freedom House, and Reporters Without Borders) and commercial country-risk desks (Economist Intelligence Unit, S&amp;P Global, PRS Group) draw from overlapping international media coverage, English-language academic networks, and each other’s published briefs, their scores correlate tightly across countries. UCM mistakes that **correlated consensus** for **low measurement error**, assigning those sources small `σ`<sub>`k`</sub> values (`0.28–0.45`) and massive effective weights. Conversely, nationally representative household and enterprise surveys—such as the **Gallup World Poll (`GWP`)**, **World Bank Enterprise Surveys (`WBS`)**, and **IMD World Competitiveness Yearbook (`WCY`)**—reflect domestic lived experience and genuine survey sampling variance. Because citizens and business managers frequently diverge from Western elite commentary, UCM assigns them huge error variances (`σ`<sub>`k`</sub> `= 1.5` to `4.0`) and crushes their weights toward zero.

### 4.2 Empirical Proof: India’s 2025 Source Architecture Across All Six Dimensions

Decomposing WGI 2026’s exact parameter estimates (`wgiparameterestimates-2026.xlsx`) for India in `2025` exposes this mechanism in sharp relief. Table 4.1 groups all underlying sources for India into four mutually exclusive institutional pillars summing to `100.0%` of effective UCM weight, paired with each pillar’s weighted-average implied governance signal (in standard WGI units).

### Table 4.1: India 2025 — Mutually Exclusive UCM Weight Shares &amp; Weighted-Average Signals by Source Pillar

| WGI Dimension (India, 2025) | NGO / Advocacy Wt. (Avg. Signal) | Commercial Risk Wt. (Avg. Signal) | Citizen & Firm Surveys Wt. (Avg. Signal) | Multilateral / IO Wt. (Avg. Signal) | Single Largest Source |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Voice & Accountability (VA)** | 73.9% (-0.29) | 25.5% (+0.42) | 0.6% (+2.52) | 0.0% (—) | `WJP` 18.0% (-0.18) |
| **Political Stability (PV)** | 34.0% (-1.28) | 60.3% (-0.31) | 5.7% (+1.00) | 0.0% (—) | `WMO` 24.4% (-0.73) |
| **Government Effectiveness (GE)** | 11.6% (+0.14) | 57.8% (+0.49) | 22.9% (+0.66) | 7.6% (+0.15) | `EIU` 19.0% (+0.87) |
| **Regulatory Quality (RQ)** | 37.1% (-0.33) | 42.1% (-0.30) | 14.4% (+0.31) | 6.3% (+0.13) | `EIU` 23.8% (-0.50) |
| **Rule of Law (RL)** | 43.6% (-0.44) | 42.9% (+0.26) | 12.6% (+0.11) | 1.0% (-0.66) | `WJP` 28.6% (-0.49) |
| **Control of Corruption (CC)** | 39.5% (-0.47) | 37.5% (-0.12) | 19.0% (-0.04) | 4.1% (-0.12) | `WJP` 19.4% (-0.60) |

The divergence across source types is systematic, not anecdotal:

* **In Voice &amp; Accountability (`VA`),** NGO/advocacy experts (`73.9%`) and commercial risk agencies (`25.5%`) capture **`99.4%`** of India’s score, leaving citizen and firm surveys at **`0.6%`**. Crucially, both commercial risk agencies (`+0.42` weighted average) and citizen/firm surveys (`+2.52` weighted average) score India *positively*; only the NGO cluster is negative (`-0.29`), yet its `73.9%` weight drags India’s official `VA` estimate down to `-0.152`.
* **In Rule of Law (`RL`),** a single NGO—the World Justice Project (`WJP`)—holds **`28.6%`** of total UCM weight (`-0.49` signal, contributing `-0.136`, more than India’s entire `-0.129` `RL` estimate), while commercial risk agencies (`42.9%` wt., `+0.26` avg. signal) and citizen/firm surveys (`12.6%` wt., `+0.11` avg. signal) both evaluate India’s rule of law positively.
* **In Political Stability (`PV`),** NGOs average `-1.28` (`34.0%` wt.) while surveys average `+1.00` (`5.7%` wt.). In **Control of Corruption (`CC`)**, NGOs (`39.5%` wt.) average `-0.47`—led by `WJP` (`19.4%`, `-0.60`) and `VDM` (`8.4%`, `-0.67`)—whereas World Bank Enterprise Surveys (`WBS`, raw `0.905`, `+0.66` signal) receive just `1.7%` weight.

Table 4.2 zooms into all 11 sources inside India’s `2025` Voice &amp; Accountability panel so readers can see the exact mechanics of precision-weight suppression line by line.

### Table 4.2: Line-by-Line Forensic Decomposition of India’s 2025 Voice &amp; Accountability (`VA`) Panel

| Source Code & Provider | Source Pillar | Raw Score (0–1) | UCM Error SD (σ<sub>k</sub>) | Implied Signal | Effective UCM Weight | Net Contribution |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`WJP`** (World Justice Project (Rule of Law Index)) | NGO Expert | 0.529 | 0.350 | -0.184 | **18.03%** | -0.0325 |
| **`BTI`** (Bertelsmann Transformation Index) | NGO Expert | 0.592 | 0.354 | -0.022 | **17.66%** | -0.0039 |
| **`EIU`** (Economist Intelligence Unit) | Commercial | 0.591 | 0.359 | +0.321 | **17.11%** | +0.0537 |
| **`VDM`** (Varieties of Democracy (V-Dem)) | NGO Expert | 0.502 | 0.403 | -0.388 | **13.59%** | -0.0515 |
| **`FRH`** (Freedom House (FRW / FOTN)) | NGO Expert | 0.605 | 0.414 | +0.026 | **12.89%** | +0.0033 |
| **`PRS`** (PRS Group (ICRG)) | Commercial | 0.792 | 0.513 | +0.632 | **8.39%** | +0.0519 |
| **`HRM`** (Human Rights Measurement Initiative) | NGO Expert | 0.412 | 0.599 | -0.814 | **6.15%** | -0.0489 |
| **`RSF`** (Reporters Without Borders (Press Freedom)) | NGO Expert | 0.320 | 0.776 | -2.106 | **3.67%** | -0.0755 |
| **`OBI`** (Open Budget Survey (IBP)) | NGO Expert | 0.440 | 1.071 | -0.001 | **1.93%** | -0.0000 |
| **`WCY`** (IMD World Competitiveness Yearbook) | Citizen/Firm Survey | 0.580 | 2.662 | +2.450 | **0.31%** | +0.0075 |
| **`GWP`** (Gallup World Poll) | Citizen/Firm Survey | 0.644 | 2.796 | +2.598 | **0.28%** | +0.0072 |

Notice the extreme leverage created by inverse-variance squaring (`1 / σ`<sub>`k`</sub><sup>`2`</sup>): `WJP` (`σ = 0.350`) receives **`63.8×`** the weight of the Gallup World Poll (`σ = 2.796`, `0.28%` weight) and **`57.9×`** the weight of IMD’s World Competitiveness survey (`σ = 2.662`, `0.31%` weight). Meanwhile, Reporters Without Borders (`RSF`, implied signal `-2.106`—more than two standard deviations below the global mean) contributes `-0.0755` on just `3.67%` weight, single-handedly outweighing the combined positive contributions of Gallup (`+0.0072`), IMD (`+0.0075`), and Freedom House (`+0.0033`) by more than four-to-one.

### 4.3 Why the World Bank’s Section 5.2 "Equal-Weight Robustness" Claim Fails Scrutiny

In Section 5.2 of the *WGI 2026 Methodology* (p. 19), the World Bank argues that *"for 2025, the correlations between the equally weighted estimates and those produced by the UCM are 0.97 or higher across all six governance dimensions... WGI estimates are not highly sensitive to the choice of weighting scheme."* Our global replication (`outputs/global_2025_ucm_vs_equal_weight_illusion.csv`, Figure 1 Panel B) explains why that reassurance is deeply misleading for real-world sovereign comparisons:

1. **Baking the Expert Baseline Back In:** Before averaging equally, the World Bank’s Section 5.2 procedure rescales non-representative sources to match the mean and standard deviation of the globally representative baseline (which is dominated by global NGO and commercial panels), and then reports global Pearson `r` across extreme tails (e.g., Norway vs. Somalia). High global correlation across extreme tails routinely coexists with massive rank reshuffling across the middle of the distribution where investment-grade sovereigns and MCC candidates actually compete.
2. **Massive Percentile-Rank Shifts Under Standardized &amp; Pillar-Balanced Equal Weighting (Phase 5 Check 1):** Equal-weighting raw `0–1` scores across unbalanced panels masks sensitivity (`VA r_pct = 0.961`, `P95 = 14.6 pp`, India `+2.52 pp`). Eliminating scale-offset bias by equal-weighting UCM-standardized implied signals `z_ck = (y_ck − α_k)/β_k` (`outputs/robustness_check1_standardized_equal_weight.csv`, Figure 1 Panel B) exposes severe rank sensitivity: the 95th-percentile shift reaches **`63.2 pp`** in Voice &amp; Accountability (percentile-rank correlation **`r_pct = 0.632`**, `72.6% ≥ 5 pp`, `42.3% ≥ 10 pp`; note `r = 0.048` is the unwinsorized estimate correlation driven by extreme `z` tails), **`27.1 pp`** in `RQ`, **`24.4 pp`** in `CC`, **`22.4 pp`** in `GE`, **`21.5 pp`** in `RL`, and **`13.2 pp`** in `PV`. Under **4-Pillar-Balanced Equal Weighting**, `VA` drops further to **`r_pct = 0.611`** (`60.0 pp` P95; `32.4 pp` 6-dim mean P95), and even under **Winsorized Implied EW (`|z| ≤ 3.0`)** `VA` P95 remains **`26.6 pp`** (`35.1% ≥ 10 pp`).
3. **India’s `+8.05` to `+8.63 pp` (`+0.64n–+0.68n`) Equal-Weight Gain:** Under standardized implied-signal equal weighting, India rises across all six dimensions simultaneously—`RQ` (`+15.57 pp`), `VA` (`+12.08 pp`), `PV` (`+9.81 pp`), `GE` (`+7.08 pp`), `CC` (`+3.27 pp`), and `RL` (`+0.47 pp`)—generating a mean gain of **`+8.05 pp` (`+0.636n`)**, increasing to **`+8.31 pp` (`+0.656n`)** when Winsorized and **`+8.63 pp` (`+0.682n`)** when pillar-balanced.

<figure class="fig-box"><img src="../figures/fig01_wgi_equal_weight_and_pillars.png" alt="fig01_wgi_equal_weight_and_pillars" /><figcaption class="fig-cap"><strong>Figure 1: WGI 2026 Source Architecture &amp; The Equal-Weight Illusion.</strong> Panel A decomposes India’s 2025 effective UCM weights into four mutually exclusive source pillars summing to 100%, showing 99.4% expert/commercial concentration and 0.6% survey share in Voice &amp; Accountability. Panel B contrasts global 95th-percentile absolute rank shifts under equal weighting using Phase 5 standardized and pillar-balanced implied signals (VA P95 = 63.2 pp, r_pct = 0.632; India +8.05 to +8.63 pp = +0.64–+0.68 Fitch notches).</figcaption></figure>

---

## 5. Violation of Conditional Independence &amp; Standard Error Understatement

### 5.1 The Econometric Mechanism: Why Correlated Sources Break WGI’s Error Formula

Under WGI’s UCM derivation (*WGI 2026 Methodology*, Annex 4, Eq. 9, p. 68), the published conditional standard error for country `c` is computed strictly as:

<div class="eq-box">
SE<sub>published</sub>(g&#770;<sub>c</sub>) = ( 1 + &Sigma;<sub>k=1..K</sub> &sigma;<sub>k</sub><sup>&minus;2</sup> )<sup>&minus;1/2</sup>
</div>

This closed-form shortcut is mathematically valid **only if** the off-diagonal covariances between source errors are identically zero (`Cov(ε_ck, ε_cm) = 0` for all `k ≠ m`). Whenever errors across sources are positively correlated—for instance, because multiple risk desks or NGOs react simultaneously to the same international headlines, share expert networks, or apply correlated ideological frameworks—the true variance of the weighted composite is governed by the full quadratic form:

<div class="eq-box">
Var<sub>true</sub>(g&#770;<sub>c</sub>) = w<sub>c</sub><sup>T</sup> &middot; &Sigma;&#770;<sub>c</sub> &middot; w<sub>c</sub> = &Sigma;<sub>k</sub> w<sub>k</sub><sup>2</sup> &sigma;<sub>k</sub><sup>2</sup> + 2 &Sigma;<sub>k &lt; m</sub> w<sub>k</sub> w<sub>m</sub> Cov(&epsilon;<sub>ck</sub>, &epsilon;<sub>cm</sub>)
</div>

Ignoring that second summation (`2 Σ w_k w_m Cov(ε_ck, ε_cm)`) causes WGI to treat `12` overlapping perception scores as `12` statistically independent laboratory measurements—mechanically understating true margins of error.

### 5.2 Empirical Falsification Across All Six Dimensions (`2025`)

Extracting exact UCM residuals `ε̂_ck = (y_ck − α̂_k)/β̂_k − ĝ_c` across the `2025` WGI underlying source panel refutes conditional independence decisively (Figure 2):

* **Structured Off-Diagonal Residual Correlations (Figure 2, Panel A):** Masking the `1.00` diagonal in Control of Corruption (`CC`, `2025`) exposes large, statistically coherent off-diagonal error correlations—both strong positive within-cluster correlations among peer providers (`WCY–GCS: +0.49`, `PIA–IFD: +0.40`, `PIA–GII: +0.37`, `GII–ADB: +0.34`, `GCS–AFR: +0.32`, `WCY–GWP: +0.31`, `PRS–PIA: +0.30`, `WJP–WBS: +0.26`) and systematic negative cross-cluster divergences separating commercial/expert panels from survey and multilateral assessments (`WMO–WCY: -0.50`, `WJP–PIA: -0.47`, `PIA–GWP: -0.47`, `WJP–EIU: -0.43`, `WCY–BTI: -0.43`, `IFD–GWP: -0.40`).
* **Exact `2025` Bayesian MSE Decomposition (Phase 5 Check 2, Figure 2 Panel B):** Applying the exact UCM Bayesian MSE identity `MSE(ĝ_c) = (1 − Σw_k)² + w_cᵀ Σ w_c` (`outputs/robustness_check2_se_decomposition.csv`) separates `2025` diagonal variance drift, pure off-diagonal positive correlation, within-pillar positive correlation, and Leave-Two-Out (L2O) generated-regressor debiasing—retiring the preliminary `v2.0` `1.44×–1.62×` multipliers (Table 5.1).

### Table 5.1: WGI 2026 Exact `2025` Bayesian MSE SE Decomposition Plus Admitted LOCF Compression (`v2.1`)

| WGI Dimension | `2025` Diag-Only (`r=0`) | Within-Pillar Pos. (`σ` pooled) | **Pure Off-Diag Pos. (`σ` pooled)** | L2O-Debiased PSD (`Shrunk 20%`) | Admitted LOCF Compression (Sec. 5.3) | **Combined Off-Diag + LOCF** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Voice &amp; Accountability (`VA`)** | `0.844×` | `1.028×` | **`1.122×` (`+12.2%`)** | `0.781×` (`0.825×`) | `10.8%` | **`1.258×`** |
| **Political Stability (`PV`)** | `0.860×` | `1.096×` | **`1.139×` (`+13.9%`)** | `0.829×` (`0.854×`) | `11.5%` | **`1.287×`** |
| **Government Effectiveness (`GE`)** | `0.892×` | `1.045×` | **`1.105×` (`+10.5%`)** | `0.918×` (`0.929×`) | `10.2%` | **`1.231×`** |
| **Regulatory Quality (`RQ`)** | `0.922×` | `1.020×` | **`1.083×` (`+8.3%`)** | `0.999×` (`1.004×`) | `8.5%` | **`1.184×`** |
| **Rule of Law (`RL`)** | `0.895×` | `1.150×` | **`1.206×` (`+20.6%`)** | `1.010×` (`1.021×`) | `5.2%` | **`1.272×`** |
| **Control of Corruption (`CC`)** | `0.886×` | `1.057×` | **`1.105×` (`+10.5%`)** | `0.953×` (`0.962×`) | `9.4%` | **`1.220×`** |

Notice the methodological rigor of Table 5.1: because `2025` single-year diagonal variance is narrower than WGI’s 30-year pooled `σ_k` (`0.844×–0.922×`) and mechanical negative cross-cluster correlations pull L2O-debiased estimates down (`0.781×–1.010×`), locking pooled `σ_k` on the diagonal isolates **pure positive off-diagonal correlation** cleanly at **`1.083×–1.206×`** (`+8.3%` to `+20.6%`). Compounded with the World Bank’s admitted `5.2%–11.5%` LOCF carry-forward compression, conservative combined SE inflation sits at **`1.184×–1.287×`** (`1.220×` on `CC`).

<figure class="fig-box"><img src="../figures/fig02_correlated_error_and_se_inflation.png" alt="fig02_correlated_error_and_se_inflation" /><figcaption class="fig-cap"><strong>Figure 2: Correlated Residuals &amp; Exact Bayesian MSE Decomposition of SEs (v2.1).</strong> Panel A maps lower-triangle off-diagonal UCM residual correlations in Control of Corruption (2025). Panel B reports the exact 2025 Bayesian MSE SE decomposition across all six dimensions (pure off-diagonal positive 1.08×–1.21×; combined with admitted LOCF 1.18×–1.29×; L2O-debiased 0.78×–1.01×).</figcaption></figure>

---

## 6. Downstream Impact I: The 16-Year U.S. MCC Grant Cliff (`FY2012–FY2027`)

### 6.1 Statutory Architecture &amp; The Binary Cutoff Trap

Under the Millennium Challenge Act (`22 USC §7706`), the U.S. Millennium Challenge Corporation selects partner countries for five-year grant compacts—frequently worth `$300` million to `$700` million per country—using an annual quantitative scorecard. Throughout `FY2012–FY2025`, eligibility required passing four simultaneous tests: (1) at least half of all `20` indicators (`≥ 10/20`), (2) at least one indicator in each of three policy categories (*Ruling Justly*, *Investing in People*, *Economic Freedom*), (3) the **Democratic Rights** hurdle (Freedom House), and (4) the **Control of Corruption (`ConCor`) hard hurdle**—defined strictly as scoring above the income-peer median (`> 0.00`) on WGI Control of Corruption.

Converting a continuous latent estimate with a `±0.22` to `±0.35` margin of error into a razor-sharp `> 0.00` binary cliff turns random perception noise into a binding aid veto. Auditing all `16` MCC scorecard archives (`fy2012.json` through `fy2027.json`, `1,386` country-years; `1,377` with published WGI SEs; `495` overall MCC passes)—explicitly accounting for MCC’s `FY2026` schema rewrite (`20 → 22` indicators; `concor_pass → ctrlofcorrandacct`; `democratic_rights → personal_freedom`)—exposes a pervasive 16-year statistical failure (Table 6.1 and Figure 3).

### Table 6.1: 16-Year MCC Control of Corruption Hard-Hurdle Fragility Audit (`FY2012–FY2027`, `n = 1,377`)

| MCC Eligibility Subset (`FY2012–FY2027`) | Total (`n`) | Within `1.00 × SE` (68% Noise) | Within Published `90%` CI (`1.64 × SE`) | Calibrated `90%` CI (`1.105×` Off-Diag / `1.220×` +LOCF) |
| :--- | :---: | :---: | :---: | :---: |
| **All Country-Years with Published WGI SE** | `1,377` | `366` (`26.6%`) | `587` (`42.6%`) | — |
| **All Decisive `ConCor` Rulings (Pass or Reject)** | `625` | — | **`288` (`46.1%`)** | **`49.3% (308/625)` / `53.4% (334/625)`** |
| **MCC Rejections Blocked Solely by `ConCor`** | `150` | **`82` (`54.7%`)** | **`108` (`72.0%`)** | **`76.0% (114/150)` / `80.7% (121/150)`** |
| **MCC Overall Passes Clearing `ConCor`** | `475` | — | `179` (`37.7%`) | — |

### 6.2 Concrete Empirical Proof: Nine Exact-Zero Disqualifications &amp; MCC’s Quiet `FY2026` Reform

* **72.0% of Blocked Countries Were Not Statistically Below the Cutoff (Published SEs Alone):** Out of `150` country-years where a nation satisfied Democratic Rights and passed at least half of all indicators yet was disqualified solely on WGI Control of Corruption, **`108` (`72.0%`)** fell inside WGI’s *own published* `90%` confidence interval around `0.00` (zero modeling assumptions), and **`82` (`54.7%`)** failed within a single published standard error. Under Phase 5’s calibrated `CC` bounds, this rises to **`76.0% (114/150)`** (`1.105×` pure off-diag) and **`80.7% (121/150)`** (`1.220×` off-diag + admitted `9.4%` LOCF).
* **Nine Exact-Zero Failures (`0.00 SE`):** Table 6.2 lists the 12 closest MCC disqualifications across `FY2012–FY2027`. Nine countries were blocked despite scoring an exact **`0.000`**—literally sitting on the peer median—including **El Salvador (`FY2019`, `15/20` indicators passed)**, **Kenya (`FY2020`, `15/20`)**, **Mongolia (`FY2022`, `14/20`)**, **Philippines (`FY2018`, `12/20` &amp; `FY2024`, `11/20`)**, **Madagascar (`FY2022`, `12/20`)**, and **Guatemala (`FY2013`, `10/20` &amp; `FY2015`, `11/20`)**, followed immediately by **Nicaragua (`FY2012`, `16/20`, `-0.001 = 0.01 SE`)** and **Armenia (`FY2017`, `14/20`, `-0.002 = 0.02 SE`)**.
* **India’s 16-Year MCC Trajectory:** Classified as Low Income (`LIC`, `GNI/cap $1,340–$1,820`) from `FY2012–FY2019`, India passed MCC every year (`11–16/20`, `ConCor` rising `+0.265 → +0.570`). Upon graduating to Lower-Middle Income (`LMIC`, `$2,020`) in `FY2020`, India failed overall MCC eligibility (`10/20`, `pub_pass = 0`) even with `ConCor = +0.330`. In `FY2025` (`MISC`, `$2,540`), India barely survived the `ConCor` cliff at **`+0.030` (`SE = 0.1524`, `0.197 SE` above zero)** on the exact minimum `10/20` indicators before rebounding to `+0.210` (`FY2026`, `15/22`) and `+0.460` (`FY2027`, `14/22`).
* **MCC’s Quiet `FY2026` Institutional Admission:** In `FY2026–FY2027`, MCC’s scorecard overhaul quietly broke WGI `Control of Corruption`’s single-point veto by allowing countries to clear the renamed `ctrlofcorrandacct` hurdle via a new **Government Accountability** indicator—producing `11` rescues in `FY2026` and `12` in `FY2027` where WGI `ConCor` failed yet the hurdle passed. Even after adding that escape hatch, **`100%`** of remaining pure `ConCor` rejections (`2/2` in `FY2026`; `3/3` in `FY2027`, all `3/3` within `1.0 SE`) still occurred inside WGI’s published `90%` noise band.

### Table 6.2: Twelve Razor-Thin MCC Compact Disqualifications Blocked by WGI `ConCor` (`FY2012–FY2027`)

| Fiscal Year | Economy | Income Group | Indicators Passed | WGI ConCor Score | Published WGI SE | Distance to Cutoff |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| FY2019 | El Salvador (`SV`) | LMIC | 15 / 20 | +0.000 | 0.1302 | **0.00 SE** |
| FY2020 | Kenya (`KE`) | LIC | 15 / 20 | +0.000 | 0.1273 | **0.00 SE** |
| FY2022 | Mongolia (`MN`) | HISP | 14 / 20 | +0.000 | 0.1392 | **0.00 SE** |
| FY2018 | Philippines (`PH`) | LMIC | 12 / 20 | +0.000 | 0.1327 | **0.00 SE** |
| FY2022 | Madagascar (`MG`) | LISP | 12 / 20 | +0.000 | 0.1406 | **0.00 SE** |
| FY2015 | Guatemala (`GT`) | LMIC | 11 / 20 | +0.000 | 0.1487 | **0.00 SE** |
| FY2024 | Philippines (`PH`) | MISC | 11 / 20 | +0.000 | 0.1471 | **0.00 SE** |
| FY2013 | Guatemala (`GT`) | LMIC | 10 / 20 | +0.000 | 0.1667 | **0.00 SE** |
| FY2027 | Madagascar (`MG`) | LISC | 10 / 22 | +0.000 | 0.1599 | **0.00 SE** |
| FY2012 | Nicaragua (`NI`) | LIC | 16 / 20 | -0.001 | 0.1726 | **0.01 SE** |
| FY2017 | Armenia (`AM`) | LMIC | 14 / 20 | -0.002 | 0.1417 | **0.02 SE** |
| FY2014 | Benin (`BJ`) | LIC | 10 / 20 | -0.005 | 0.1804 | **0.02 SE** |

<figure class="fig-box"><img src="../figures/fig03_mcc_16yr_grant_cliff.png" alt="fig03_mcc_16yr_grant_cliff" /><figcaption class="fig-cap"><strong>Figure 3: The MCC Grant Cliff — 72% of Control of Corruption Rejections Fall Inside WGI’s Own Noise Band.</strong> Panel A ranks all 150 MCC rejections blocked solely by WGI Control of Corruption (FY2012–FY2027) by distance below 0.00 in published WGI SEs (72.0% inside published 90% CI; 76.0% (114/150) at 1.105×; 80.7% (121/150) at 1.220× +LOCF). Panel B tracks annual decisive noise rates across all 16 scorecard cycles alongside the FY2026 overhaul.</figcaption></figure>

---

## 7. Downstream Impact II: Fitch Ratings’ Sovereign Rating Model (April 27, 2026 Criteria)

### 7.1 Anatomy of Fitch’s 18-Variable SRM &amp; Why WGI Dominates Sovereign Credit

While MCC governs bilateral grant aid, **Fitch Ratings** shapes global capital markets. Under Fitch’s active *Sovereign Rating Criteria* effective **April 27, 2026** (replacing September 15, 2025 and April 27, 2020), the agency assigns Long-Term Foreign Currency Issuer Default Ratings (`LT FC IDR`) in two stages: (1) an 18-variable Ordinary Least Squares **Sovereign Rating Model (SRM)** outputting a continuous score calibrated to Fitch’s 16-notch scale (`AAA = 16`, `BBB = 8`, `BBB− = 7`, `BB+ = 6`, ..., `CCC+ = 0`), rounded at exact `.50` midpoints (`≥ 6.50 = BBB−`, `≥ 7.50 = BBB`); and (2) a **Qualitative Overlay (QO)** capped at `±2` notches per pillar and `±3` notches overall.

Fitch’s *Interactive SRM Annual Presentation* (February 2025, p. 3) proves that the SRM is not merely advisory: as of end-December 2024, **`38%`** of final sovereign ratings matched the SRM output exactly, **`79%`** fell within `±1` notch, and **`100%`** fell within `±3` notches. Table 7.1 displays the exact pillar weights and top individual variables in Fitch’s active April 27, 2026 SRM alongside their six-year evolution since April 2020.

### Table 7.1: Fitch Sovereign Rating Model (SRM) Pillar Weights, Top Variables, &amp; Six-Year WGI Weight Creep (`2020 → 2026`)

| Analytical Pillar / Key Variable | Apr 2020 Criteria Wt. (Coef.) | Oct 2024 SRM Wt. (Coef.) | **Active Apr 27, 2026 Wt. (Coef.)** | Ratio of WGI Weight to Variable |
| :--- | :---: | :---: | :---: | :---: |
| **1. Structural Features Pillar (Total)** | `53.7%` | `53.7%` | **`53.7%`** | — |
| &nbsp;&nbsp;&bull; **WGI Composite Governance (Percentile Rank)** | `20.4%` (`+0.075`) | `22.0%` (`+0.079`) | **`22.1%` (`+0.079`)** | **`1.00×` (#1 Single Variable)** |
| &nbsp;&nbsp;&bull; Share in World GDP (ln %) | `13.2%` (`+0.607`) | `14.3%` (`+0.640`) | `14.5%` (`+0.645`) | `1.52×` |
| &nbsp;&nbsp;&bull; GDP per Capita (Percentile Rank) | `12.3%` (`+0.040`) | `11.8%` (`+0.037`) | `11.7%` (`+0.037`) | `1.89×` |
| &nbsp;&nbsp;&bull; Years Since Default / Restructuring | `6.4%` (`-2.481`) | `4.5%` (`-1.791`) | `4.3%` (`-1.744`) | `5.14×` |
| &nbsp;&nbsp;&bull; Broad Money Supply (% of GDP, ln) | `1.4%` (`+0.185`) | `1.1%` (`+0.145`) | `1.1%` (`+0.148`) | `20.09×` |
| **2. Public Finances Pillar (Total — 4 vars)** | `18.0%` | `18.8%` | **`19.1%`** | **`1.16×` (WGI > Entire Pillar)** |
| &nbsp;&nbsp;&bull; Gross General Govt. Debt / GDP | `8.0%` (`-0.021`) | `9.0%` (`-0.023`) | `9.2%` (`-0.023`) | **`2.40×`** |
| **3. External Finances Pillar (Total — 6 vars)** | `17.4%` | `17.6%` | **`17.3%`** | **`1.28×` (WGI > Entire Pillar)** |
| &nbsp;&nbsp;&bull; Sovereign Net Foreign Assets / GDP | `6.7%` (`+0.011`) | `7.5%` (`+0.011`) | `7.5%` (`+0.010`) | `2.95×` |
| &nbsp;&nbsp;&bull; Reserve Currency Flexibility | `7.8%` (`+0.551`) | `7.2%` (`+0.494`) | `7.1%` (`+0.484`) | `3.11×` |
| **4. Macroeconomic Performance Pillar (Total — 3 vars)** | `10.9%` | `9.9%` | **`9.8%`** | **`2.26×` (WGI > 2× Pillar)** |
| &nbsp;&nbsp;&bull; Real GDP Growth (%) | `2.9%` (`+0.093`) | `1.8%` (`+0.057`) | `1.7%` (`+0.054`) | **`13.00×`** |
| **OLS Intercept Term** | `+4.495` | `+4.874` | **`+4.877`** | — |

The sovereign credit implications of Table 7.1 are extraordinary:

* **Exact Notch Translation:** At `+0.079` notches per composite WGI percentile point, every **`12.66` percentile points = `1.00` full rating notch**, and **`6.33` percentile points = `0.50` notches**—enough to push any sovereign sitting near a midpoint across a rounding cliff. Across `0–100`, WGI spans **`7.90` rating notches** (`49.4%` of Fitch’s `16`-notch scale).
* **Why One Notch Matters Financially:** At the investment-grade threshold (`BBB−` vs. `BB+` speculative grade), a single-notch downgrade triggers mandatory liquidation by investment-grade-constrained pension funds, insurers, and benchmark bond indices, widens sovereign borrowing spreads, and automatically lowers private-sector corporate and bank borrowing ceilings via Fitch’s Country Ceiling framework.

### 7.2 Over One Full Notch of Direct Empirical Governance Noise Across `206` Sovereigns (`v2.1`)

A frequent defense of Fitch’s composite WGI variable is that averaging six indicators cancels out individual measurement errors. That intuition holds **only** if errors across dimensions are independent (`r = 0`). Rather than using cross-dimension score correlation (`r = 0.819`) as a proxy—which overstated composite error variance in `v2.0` (`1.80–2.18n`)—Phase 5 Check 3 estimates **actual cross-dimension composite error correlation directly from `2025` source residuals** across all `15` dimension pairs (`outputs/robustness_check3_cross_dim_error_corr.csv`): **`r = 0.181`** (same-provider only, e.g., `EIU` or `WJP` scoring multiple pillars for the same country), **`0.022`** (full signed), and **`0.509`** (full positive). Propagating these direct empirical covariance matrices into Fitch’s `+0.079` SRM yields Table 7.2 and Figure 4 (Panel A).

### Table 7.2: Global Fitch SRM Governance Noise Band Width (`2025` WGI, `n = 206` Sovereigns, Coef `= +0.079`, `v2.1`)

| Uncertainty Specification (Phase 5 Check 3) | Median `90%` CI Width | 75th Pctile | Max Width | Sovereigns `≥ 0.50n` (Cliff) | Sovereigns `≥ 1.00n` (Full Notch) | India `90%` CI |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Published WGI SE (independent dims `r = 0.00`) | `0.69n` | `0.89n` | `3.20n` | `160 / 206` (`77.7%`) | `26 / 206` (`12.6%`) | `0.77n` |
| Published WGI SE (conservative `r = 0.50`) | `1.27n` | `1.46n` | `5.93n` | `193 / 206` (`93.7%`) | `148 / 206` (`71.8%`) | `1.54n` |
| **Direct Empirical (Same-Provider Only, `r = 0.181`)** | **`1.00n`** | **`1.20n`** | **`3.66n`** | **`184 / 206` (`89.3%`)** | **`108 / 206` (`52.4%`)** | **`1.31n`** |
| Direct Empirical (Full Signed PSD, `r = 0.022`) | `0.73n` | `0.96n` | `3.51n` | `169 / 206` (`82.0%`) | `49 / 206` (`23.8%`) | `0.77n` |
| **Direct Empirical (Full Positive, `r = 0.509`)** | **`1.35n`** | **`1.54n`** | **`3.66n`** | **`197 / 206` (`95.6%`)** | **`159 / 206` (`77.2%`)** | **`1.81n`** |
| Correlated-Error SE (`r = 0.50` benchmark) | `1.39n` | `1.58n` | `5.78n` | `196 / 206` (`95.1%`) | `157 / 206` (`76.2%`) | `1.77n` |

Even under the ultra-conservative **Same-Provider-Only** specification (`r = 0.181`, zero cross-provider covariance assumed), **`52.4%` (`108/206`)** of sovereigns carry `≥ 1.00` full rating notch of governance noise (`1.00n` median; **`89.3% ≥ 0.50n`**; India **`1.31n`**). Under **Direct Empirical Full Positive** (`r = 0.509`), **`77.2%` (`159/206`)** carry `≥ 1.00` full notch (`1.35n` median; India **`1.81n`** around its `BBB−` investment-grade cliff)—before adding WGI’s admitted `5.2%–11.5%` LOCF compression.

### 7.3 The WGI 2026 "Scale-Swap Shock" (`0–100` Score vs. Percentile Rank)

The WGI 2026 overhaul introduced an immediate operational hazard for credit rating agencies and ESG pipelines. While WGI 2026 dropped `pctrank` from its default download workbook in favor of `governance score (0-100)`, Fitch’s active April 27, 2026 criteria (pp. 8, 27) still specifies **percentile ranks** for its `+0.079` coefficient. Because WGI’s `0–100` absolute score anchors `0` and `100` to synthetic worst- and best-case bounds that no actual country reaches (*WGI 2026 Methodology*, p. 18), its distribution is heavily compressed away from the tails relative to a uniform `0–100` empirical percentile rank.

Substituting WGI 2026’s default `0–100` column into Fitch’s `+0.079` equation without re-estimating the OLS model produces a severe **Scale-Swap Shock** (Figure 4, Panel B): across `206` economies, rating shifts span **`-0.78n` to `+1.80n`**, pushing **`64.6%` (`133/206`)** across Fitch’s `0.50`-notch rounding cliff and **`35.9%` (`74/206`)** by **`≥ 1.00` full notch**. Top-tier economies lose up to two-thirds of a notch (`Jersey -0.78n`, `Liechtenstein -0.76n`, `Iceland -0.69n`, `Luxembourg -0.65n`, `Japan -0.64n`, `UK -0.47n`, `Germany -0.46n`), while lower- and mid-tier sovereigns receive artificial mechanical boosts (`Zimbabwe +1.80n`, `Congo Rep. +1.75n`, `Burundi +1.75n`, `Russia +1.67n`, `Mexico +1.25n`, `Türkiye +1.14n`, `Brazil +0.89n`, `India +0.67n`, `China +0.67n`). Table 7.3 compiles the complete sovereign audit dashboard across 16 major developed and emerging-market economies.

### Table 7.3: Focus-16 Sovereign Fitch SRM Governance Audit (`2025` WGI, Direct Empirical Noise Bands, Scale-Swap, &amp; Vintage Shifts, `v2.1`)

| Sovereign Economy | 2025 WGI Comp. Pct | Fitch Gov. Contrib. | Pub. 90% CI (`r=0.00`) | **Direct Empirical 90% CI (Same-Prov – Full Pos.)** | Scale-Swap Shock | Total 2023 Vintage | Total 23→25 Shift |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Japan (`JPN`) | 91.06 | 7.19n | 0.39n | 0.58–0.85n | -0.64n | +0.13n | +0.12n |
| Germany (`DEU`) | 86.07 | 6.80n | 0.42n | 0.69–0.93n | -0.46n | +0.07n | -0.11n |
| United Kingdom (`GBR`) | 84.03 | 6.64n | 0.50n | 0.69–0.93n | -0.47n | -0.04n | -0.06n |
| Poland (`POL`) | 72.96 | 5.76n | 0.69n | 1.16–1.43n | -0.22n | -0.03n | +0.39n |
| United States (`USA`) | 71.03 | 5.61n | 0.96n | 1.23–1.58n | -0.13n | -0.08n | -0.61n |
| Hungary (`HUN`) | 58.06 | 4.59n | 0.54n | 0.81–1.39n | +0.20n | -0.16n | -0.34n |
| South Africa (`ZAF`) | 50.46 | 3.99n | 0.89n | 1.08–1.50n | +0.49n | +0.15n | +0.35n |
| **India (`IND`)** | 45.47 | 3.59n | 0.77n | **1.31–1.81n** | +0.67n | -0.20n | -0.17n |
| Viet Nam (`VNM`) | 43.74 | 3.46n | 0.81n | 1.20–1.70n | +0.66n | -0.15n | +0.24n |
| China (`CHN`) | 43.48 | 3.43n | 0.96n | 1.23–1.62n | +0.67n | +0.05n | +0.12n |
| Indonesia (`IDN`) | 42.91 | 3.39n | 0.85n | 1.20–1.66n | +0.75n | -0.15n | -0.50n |
| Brazil (`BRA`) | 41.16 | 3.25n | 0.85n | 1.20–1.70n | +0.89n | -0.01n | +0.13n |
| Philippines (`PHL`) | 40.10 | 3.17n | 0.93n | 1.16–1.54n | +0.86n | -0.30n | -0.20n |
| Türkiye (`TUR`) | 31.51 | 2.49n | 0.62n | 0.89–1.54n | +1.14n | +0.03n | -0.04n |
| Mexico (`MEX`) | 30.12 | 2.38n | 0.66n | 0.93–1.50n | +1.25n | -0.03n | -0.21n |
| Russian Federation (`RUS`) | 16.03 | 1.27n | 0.66n | 0.73–1.00n | +1.67n | +0.34n | +0.02n |

<figure class="fig-box"><img src="../figures/fig04_fitch_srm_uncertainty_and_scaleswap.png" alt="fig04_fitch_srm_uncertainty_and_scaleswap" /><figcaption class="fig-cap"><strong>Figure 4: Fitch Sovereign Rating Model — Direct Empirical Noise &amp; Scale-Swap Distortion (v2.1).</strong> Panel A plots direct empirical 90% confidence interval widths in Fitch SRM rating notches for 16 focus sovereigns (highlighting India’s 1.31–1.81-notch band). Panel B maps the WGI 2026 Scale-Swap Shock across all 206 economies.</figcaption></figure>

---

## 8. Global Vintage Revision (`WGI 2024 → WGI 2026`, `n = 199`)

To isolate total vintage revisions (combining WGI’s PCA overhaul, source screening, and any upstream provider back-revisions) while holding the calendar year fixed, we calibrated WGI’s legacy percentile-rank formula directly against WGI 2024’s published `pctrank` column on `2023` data (`mid_nm1` achieves a mean absolute error of just **`0.0298` percentile points**, or `~0.002` Fitch notches) and compared **WGI 2024** against **WGI 2026** on the identical **`2023` calendar year** across all `199` matched full-6-dimension economies (Figure 5).

* **Modest Cross-Sectional Median, Clear Regional Asymmetry:** Globally, the pure `2023` methodological rewrite centers near zero (`Mean = -0.017n`, `Median = -0.017n`, `SD = 0.178n`, `Range = -0.71n` to `+0.62n`), with only **`1.0%` (`2/199`)** crossing `±0.50n` (`Marshall Islands -0.71n`, `Cook Islands +0.62n`) and **`16.6%` (`33/199`)** moving `≥ 0.25n`. Yet regional averages split systematically: **East Asia &amp; Pacific (`-0.143n`, `n = 32`)** and **South Asia (`-0.096n` mean / `-0.135n` median, `n = 8`)** shifted downward, while **Europe &amp; Central Asia (`+0.063n`, `n = 51`)** and **Latin America &amp; Caribbean (`+0.041n`, `n = 36`)** shifted upward—opening a `+0.21`-notch regional swing between ECA and EAP (`+0.16n` vs. South Asia).
* **Authoritarian Tail Gains vs. Asia-Pacific, Gulf, &amp; South Asian Losses:** Five of the top-10 global pure vintage gainers are heavily authoritarian or sanctioned states—**Turkmenistan (`+0.37n`)**, **North Korea (`+0.36n`)**, **Belarus (`+0.35n`)**, **Russia (`+0.34n`)**, and **Azerbaijan (`+0.33n`)**—whereas major losers cluster across Asia-Pacific, the Gulf, and South Asia (**Bahrain `-0.40n`**, **Brunei `-0.39n`**, **UAE `-0.32n`**, **Bangladesh `-0.32n`**, **Philippines `-0.30n`**, **India `-0.20n`**).
* **Total Pipeline Shift (`WGI 2024 [2023]` → `WGI 2026 [2025]`):** When Fitch committees update from WGI 2024 (`2023` data) to WGI 2026 (`2025` data), combining the vintage rewrite with two years of underlying data updates moves **`9/199` (`4.5%`)** sovereigns by `≥ 0.50n` (`Range = -0.79n` to `+0.95n`), led among major sovereigns by the **United States (`-0.61n`: `-0.08n` vintage + `-0.52n` 2023→2025 drop)** and **Indonesia (`-0.50n`: `-0.15n` vintage + `-0.35n` 2023→2025 drop)**.

<figure class="fig-box"><img src="../figures/fig05_global_vintage_shock_2023.png" alt="fig05_global_vintage_shock_2023" /><figcaption class="fig-cap"><strong>Figure 5: Global WGI 2024 → WGI 2026 Pure Vintage Revision in Fitch SRM Notches (2023 Overlap, n = 199).</strong> Panel A documents regional asymmetry in pure 2023 vintage revisions (mean bars and navy median dots). Panel B displays the 8 largest losers, 8 largest gainers, and India/Philippines benchmarks.</figcaption></figure>

---

## 9. India Case Study: Retroactive Trend Reversal (`2000–2023`) &amp; The `+0.61`-Notch NGO Penalty

Affirmed by Fitch Ratings at **`BBB−` Stable**—just one notch above speculative grade (`BB+`), with Fitch explicitly citing India’s governance percentile rank as a structural rating constraint—India provides a high-stakes stress test of how WGI’s internal distortions compound in sovereign credit analysis (Figure 6).

### 9.1 The 2020 Sign Flip: How a Methodological Rewrite Erased 85% of a Decade’s Gain

Although India’s single-year `2023` vintage revision is `-2.53` percentage points (`-0.20` Fitch notches), plotting the full `2000–2023` overlap uncovers a dramatic **2020 sign flip**: WGI 2026 retroactively revised India **upward** in every benchmark year from `2005` through `2019` (`+1.06` to `+3.65 pp`), then **downward** in every year from `2020` through `2023` (`-1.08` to `-2.53 pp`). Without a single real-world institutional event changing, that mirror-image rewrite transforms India’s decade-long trajectory (Table 9.1).

### Table 9.1: India Retroactive Trend Reversal Across WGI Vintages (`WGI 2024` vs. `WGI 2026`)

| Historical Window | WGI 2024 Trajectory | WGI 2026 Trajectory | Pure Retroactive Trend Swing | Analytical / Narrative Effect |
| :--- | :---: | :---: | :---: | :--- |
| **`2014 → 2023`** | `+6.19 pp` (`+0.49n`) | `+0.95 pp` (`+0.08n`) | **`-5.24 pp` (`-0.41n`)** | **Erases 85% of a decade’s gain** |
| **`2016 → 2023`** | `+2.64 pp` (`+0.21n`) | `-2.97 pp` (`-0.23n`) | **`-5.61 pp` (`-0.44n`)** | **Flips positive gain into decline** |
| **`2018 → 2023`** | `+0.76 pp` (`+0.06n`) | `-4.34 pp` (`-0.34n`) | **`-5.10 pp` (`-0.40n`)** | **Flips mild rise into sharp drop** |
| **`2019 → 2023`** | `+1.30 pp` (`+0.10n`) | `-3.31 pp` (`-0.26n`) | **`-4.61 pp` (`-0.36n`)** | **Flips post-2019 trend negative** |

Table 9.2 decomposes that `2020` sign flip across all six dimensions in raw WGI estimate units (`estimate_2026 − estimate_2024`), showing that the reversal was driven jointly by a sharp pull-back in upward `GE` revisions (`+0.381 → +0.073`, swing `-0.307`), a full sign flip in `PV` (`+0.229 → -0.036`, `-0.186` in `2023`), and steep `2023` downward revisions in `RL` (`-0.255`) and `VA` (`-0.189`).

### Table 9.2: Dimension-Level Anatomy of India’s 2020 Sign Flip (`WGI 2026 − WGI 2024` in WGI Estimate Units)

| WGI Dimension (India) | Mean Revision 2014–2019 (WGI Units) | Mean Revision 2020–2023 (WGI Units) | Net Era Swing (Post − Pre) | Exact 2023 Revision |
| :--- | :---: | :---: | :---: | :---: |
| **Government Effectiveness (GE)** | +0.381 | +0.073 | **-0.307** | +0.033 |
| **Political Stability (PV)** | +0.229 | -0.036 | **-0.265** | -0.186 |
| **Rule of Law (RL)** | -0.022 | -0.126 | **-0.104** | -0.255 |
| **Voice & Accountability (VA)** | -0.006 | -0.105 | **-0.099** | -0.189 |
| **Regulatory Quality (RQ)** | +0.045 | -0.042 | **-0.087** | +0.007 |
| **Control of Corruption (CC)** | +0.054 | +0.019 | **-0.034** | +0.031 |

### 9.2 Exact `2025` Counterfactual Fitch SRM Notch Ladder

Using exact UCM re-estimation on India’s `2025` source panel (`outputs/india_2025_fitch_counterfactual_notches.csv`), Table 9.3 isolates the exact Fitch SRM rating-notch effect of removing individual advocacy sources versus the entire correlated NGO cluster.

### Table 9.3: India 2025 Exact Counterfactuals Translated Into Fitch SRM Notches (`Coef = +0.079`)

| India 2025 Counterfactual Scenario | Composite WGI Pct Rank | &Delta; vs. Official | Fitch SRM Gov. Notches | &Delta; Fitch SRM Notches |
| :--- | :---: | :---: | :---: | :---: |
| **Official WGI 2026 (`est_off`)** | `45.23` | `0.00 pp` | `3.573` | **`0.000`** |
| **Exclude V-Dem (`No VDM`)** | `46.24` | `+1.01 pp` | `3.653` | **`+0.080`** |
| **Exclude V-Dem + Freedom House + RSF (`No Trio`)** | `46.88` | `+1.65 pp` | `3.703` | **`+0.130`** |
| **Exclude All NGO / Advocacy Sources — Partial Eq. (`No NGO`)** | **`52.99`** | **`+7.76 pp`** | **`4.186`** | **`+0.613`** |
| **Exclude All NGOs Globally — General Eq. (`n = 200` move)** | **`52.86`** | **`+7.41 pp`** | **`4.176`** | **`+0.585`** |

The precision of this result is critical for fair, non-polemical analysis: **V-Dem alone is not the culprit.** Removing V-Dem lifts India by just `+0.080` Fitch notches (`+1.01 pp`), and removing the V-Dem/Freedom House/RSF trio lifts India by `+0.130n` (`+1.65 pp`). Rather, the distortion operates at the **correlated cluster level**: because `WJP`, `BTI`, `HRM`, `HUM`, `HER`, `VDM`, `FRH`, and `RSF` reinforce one another inside UCM’s inverse-variance weights, removing the correlated NGO/advocacy cluster lifts India by **`+7.76` percentage points = `+0.613` Fitch SRM notches**—and in Phase 5’s **Global General-Equilibrium test** (removing NGOs across all `200` economies simultaneously) still lifts India by **`+7.41 pp` = `+0.585` Fitch notches** (global median `|shift| = 0.151n`; `17/200 = 8.5% ≥ 0.50n`)—confirming India clears Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`) within Fitch’s fixed April 2026 SRM coefficients, driven by NGO penalties in `VA` (`+14.4 pp`), `PV` (`+13.0 pp`), `RL` (`+7.0 pp`), `CC` (`+7.0 pp`), `RQ` (`+3.8 pp`), and `GE` (`+1.4 pp`).

<figure class="fig-box"><img src="../figures/fig06_india_deep_dive_vintage_and_counterfactuals.png" alt="fig06_india_deep_dive_vintage_and_counterfactuals" /><figcaption class="fig-cap"><strong>Figure 6: India Case Study — Retroactive Vintage Reversal &amp; The +0.61-Notch NGO Cluster Penalty.</strong> Panel A tracks India’s 2000–2023 composite percentile rank across WGI 2024 and WGI 2026, showing the 2020 sign flip that erases 85% of India’s 2014–2023 gain. Panel B maps India’s 2025 partial- and global general-equilibrium counterfactuals (+0.613n / +0.585n) onto Fitch’s 0.50-notch rounding cliff (BBB− → BBB).</figcaption></figure>

---

## 10. Master Hierarchy of Distortions &amp; Preemptive Counterargument Matrix

Ranked strictly by empirical magnitude inside Fitch’s sovereign credit pipeline, our audit establishes a clear hierarchy of distortions:

1. **Direct Empirical Governance Noise (`1.00–1.35` notches median globally; `1.31–1.81n` for India)** — the single largest distortion, affecting `52.4%–77.2%` of all sovereigns by `≥ 1.00` full rating notch (`89.3%–95.6% ≥ 0.50n`).
2. **WGI 2026 Scale-Swap Hazard (`-0.78n` to `+1.80n` globally; `+0.67n` for India)** — an acute operational mismatch affecting `64.6%` of sovereigns by `≥ 0.50n` if WGI’s new default `0–100` score is fed into Fitch’s percentile-rank equation.
3. **Correlated NGO / Equal-Weight Divergence (`+0.585n` GE to `+0.682n` pillar-EW for India; up to `63.2 pp` global P95 shift in `VA`)** — driven by UCM’s inverse-variance amplification of correlated expert clusters over representative surveys.
4. **Longitudinal Vintage Trend Rewriting (`-0.41n` to `-0.44n` swing on India’s `2014–2023`/`2016–2023` trends)** — despite a small `-0.017n` global cross-sectional median revision on `2023`.

Table 10.1 addresses the six strongest institutional defenses likely to be offered by the World Bank WGI team, MCC, or Fitch Ratings.

### Table 10.1: Preemptive Counterargument Inoculation Matrix

| Likely Institutional / Methodological Defense | Verified Empirical Rebuttal From This Audit |
| :--- | :--- |
| **1. "WGI explicitly publishes 90% CIs and warns users against over-interpreting small differences."** | Two failures break this defense: (a) WGI’s published SEs understate uncertainty by `8.3%–20.6%` from pure off-diagonal correlation plus `5.2%–11.5%` admitted LOCF compression (`1.18×–1.29×` combined); and (b) binding institutional users ignore those warnings—`72.0%` of MCC rejections (`76.0% (114/150)` at `1.105×`, `80.7% (121/150)` at `1.220×`) occurred inside the `90%` CI, and Fitch’s SRM ingests point estimates linearly. |
| **2. "Fitch’s Qualitative Overlay (QO) already accounts for WGI’s margin of error and source quality."** | Fitch’s April 27, 2026 criteria (p. 10) explicitly rely on WGI’s *published* margins of error to guide QO adjustments—unaware that combined off-diagonal + LOCF SEs are `1.18×–1.29×` wider and cross-dimension error correlation (`r = 0.181–0.509`) yields `1.00–1.35` notches of direct empirical median noise (India `1.31–1.81n`), while `38%` of final ratings match SRM exactly and `79%` sit within `±1` notch. |
| **3. "WGI 2026 Section 5.2 already proved equal weighting correlates at `r ≥ 0.97` with UCM."** | Rescaling non-representative sources onto the expert-dominated baseline before computing global Pearson `r` across extreme tails masks mid-table rank churn. Standardized implied-signal equal-weight rank audits show P95 shifts of `13.2–63.2 pp` (`VA r_pct = 0.632`; pillar-balanced `r_pct = 0.611`) and lift India by `+8.05` to `+8.63 pp` (`+0.64n–+0.68n`). |
| **4. "Excluding NGOs cherry-picks favorable sources for India."** | We report both the minimal single-source effect (`No V-Dem = +0.08n`) and the cluster effect (`No NGO = +0.613n` PE / `+0.585n` Global GE across `n = 200`) alongside the standardized equal-weight check (`+0.64n–+0.68n`). The flaw is not that NGOs are illegitimate, but that UCM hands correlated NGOs `73.9%` weight in `VA` while muting Gallup and IMD surveys to `0.6%`. |
| **5. "WGI 2026’s `0–100` score is superior to percentile ranks for tracking absolute progress."** | Valid as a standalone statistical objective—which is precisely why the Scale-Swap Shock (`64.6% ≥ 0.50n`) is urgent. Until Fitch re-estimates its SRM coefficients on WGI 2026’s `0–100` scale, any automated pipeline substituting the new default column into Fitch’s `+0.079` formula corrupts sovereign scores by up to `1.80` notches. |
| **6. "Pure `WGI 2024 → 2026` vintage revisions are tiny on average (`-0.017n`)."** | Confirmed transparently in Section 8. The substantive vintage risk is *longitudinal trend rewriting*: upward `2005–2019` revisions paired with downward `2020–2023` revisions erase `85%` of India’s decade-long gain (`-0.41n` swing) without any real-world event changing. |

---

## 11. Constructive Governance &amp; Methodological Reform Agenda (Six Proposals)

1. **Publish Correlated-Error Standard Errors &amp; Cap Source-Cluster Weights (World Bank WGI):** Replace WGI’s diagonal independence SE shortcut (`Eq. 9`) with a block-correlated residual covariance estimator (<code>w<sub>c</sub><sup>T</sup> &Sigma;<sub>c</sub> w<sub>c</sub></code>), report non-LOCF standard errors alongside imputed SEs, and impose explicit weight caps per institutional pillar (NGO, commercial, survey, multilateral) so representative citizen and firm surveys cannot be suppressed below `1%`.
2. **Enforce a Statistical Significance Buffer on Statutory Aid Cliffs (U.S. MCC):** Retire unbuffered `> 0.00` binary cutoffs on perception composites. Require a country’s upper `90%` correlated-error confidence bound to sit below the peer median before triggering statutory disqualification, and codify MCC’s `FY2026` multi-indicator escape-hatch architecture into permanent policy.
3. **Audit &amp; Re-Calibrate Fitch’s Sovereign Rating Model (Fitch Ratings):** Explicitly clarify whether the April 2026 SRM ingests recomputed WGI 2026 empirical percentile ranks or `0–100` absolute scores; propagate true correlated-error WGI uncertainty into SRM sensitivity ranges disclosed in Rating Action Commentaries (RACs); and disaggregate objective state-capacity metrics (`GE`, `RQ`) from correlated political-advocacy indices (`VA`) rather than assigning all six equal `1/6` weight inside a `22.1%` composite.
4. **Restore Percentile-Rank Parity in Default WGI 2026 Workbooks (World Bank WGI):** Ship empirical percentile ranks (`pctrank`) alongside `governance score (0-100)` inside `wgidataset_with_sourcedata-2026.xlsx` to eliminate silent Scale-Swap errors across downstream financial, sovereign-risk, and ESG pipelines.
5. **Adopt 3-Year Historical Vintage Freezes &amp; Automated Version-Diff Logs (World Bank WGI):** Lock historical governance estimates beyond a rolling 3-year lookback window and publish machine-readable revision tables separating source additions/deletions from methodological rescaling so decade-long national trajectories cannot invert retroactively.
6. **Mandate Equal-Weight Sensitivity Benchmarks (World Bank &amp; Sovereign Analysts):** Publish an equal-weighted source-pillar benchmark beside every UCM composite score so ministries, bondholders, and rating committees can immediately flag high-divergence dimensions (such as Voice &amp; Accountability, where UCM and equal-weight rankings diverge sharply).

---

## 12. Open-Science Replication Protocol &amp; Verified Checksums

Every table, weight share, correlated-error multiplier, MCC noise rate, Fitch SRM notch band, vintage revision delta, and dual-panel figure in this White Paper is 100% locally reproducible on macOS or Linux using Python `3.11+` (`numpy`, `pandas`, `openpyxl`, `matplotlib`, `markdown`, `weasyprint`) inside `wgi-sovereign-audit`:

```bash
# 1. Verified 16-Year MCC Grant Cliff (FY2012-FY2027) & Global Fitch SRM Audit (2025)
python3 scripts/wgi_phase3_complete_audit.py

# 2. Calibrated WGI 2024 -> 2026 Vintage Shock (n=199) & India 2000-2025 Notches
python3 scripts/wgi_phase3c_global_vintage_shock.py

# 3. Regenerate All 6 Dual-Panel Publication Figures (Vector SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py

# 4. Run Phase 5 Econometric Robustness Suite & Full v2.1.0 Rebuild
python3 scripts/wgi_phase5_robustness_checks.py
python3 scripts/wgi_v21_full_rebuild.py
```

* **Phase 1 &amp; 2 Checksums:** India `2025` VA UCM weights = `73.91%` NGO, `25.50%` Commercial, `0.59%` Survey (`GWP 0.28% / +2.598`, `WCY 0.31% / +2.450`); Phase 5 Check 1 standardized implied-signal EW P95 shift = `63.21 pp` (`VA r_pct = 0.632`, `r_est = 0.048`; pillar-balanced `r_pct = 0.611`, `60.05 pp`); India 6-dim gain = `+8.05 pp` (`+0.636n` std EW) to `+8.63 pp` (`+0.682n` pillar EW); Phase 5 Check 2 pure off-diag pos. SE multipliers = `VA 1.122×`, `PV 1.139×`, `GE 1.105×`, `RQ 1.083×`, `RL 1.206×`, `CC 1.105×` (L2O-debiased `0.781×–1.010×`; combined with admitted LOCF `1.184×–1.287×`).
* **Phase 3A Checksums (MCC `FY2012–FY2027`):** `1,377` country-years with SE; `625` decisive `ConCor` rulings (`46.1%` / `288/625` in pub `90%` CI; `49.3%` / `308/625` at `1.105×`; `53.4%` / `334/625` at `1.220×` +LOCF); `150` `ConCor`-blocked rejections (`108/150 = 72.0%` pub `90%` CI; `82/150 = 54.7%` within `1.0 SE`; `114/150 = 76.0%` at `1.105×`; `121/150 = 80.7%` at `1.220×` +LOCF); `9` exact `0.000` failures; `FY2026–2027` mismatches = `11` (`FY26`) &amp; `12` (`FY27`).
* **Phase 3B &amp; 3C Checksums (Fitch SRM &amp; Vintage):** `n = 206` economies (`2025` cross-dim `r = 0.819`); Phase 5 Check 3 direct empirical cross-dim error `r = 0.181` (same-prov) to `0.509` (full pos); median `90%` CI width = `1.00n` (`52.4% ≥ 1.0n`) to `1.35n` (`77.2% ≥ 1.0n`; India `1.31n–1.81n`); Scale-Swap Shock = `-0.78n` to `+1.80n` (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`); `2023` vintage (`n = 199`, `mid_nm1 MAE = 0.0298 pp`): median `-0.017n`, `ECA +0.063n` vs. `EAP -0.143n` &amp; `South Asia -0.096n`; India `2014 → 2023` swing = `-5.24 pp` (`-0.41n`); India `2025` `No NGO` = `+7.76 pp` (`+0.613n` PE) and `+7.41 pp` (`+0.585n` Global GE, `n = 200`).

---

## 13. Complete Academic References &amp; Recommended Citation

1. **Kumar, A. (2026d, December 28).** *From Perception Noise to Sovereign Credit &amp; Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)* (Open-Science Audit White Paper, v2.1). Münster: *mutursprache* (ISSN 3056-6541). CC BY-SA 4.0.
2. **Kumar, A. (2026a, 2026b, 2026c).** *V-Dem Forensic Methodological Audit Trilogy (White Papers I–III: v5–v16 &amp; 2017–2026 Democracy Reports).* Münster: *mutursprache* (ISSN 3056-6541). Repository: `https://github.com/ruralhuman/vdem-v16-audit-india`.
3. **World Bank (2026, September).** *The Worldwide Governance Indicators: Methodology for Measuring Governance Using Perception Data* (C. N. Jiang, A. Jain, &amp; T. Romano, DECIG) &amp; *WGI 2026 Reproducibility Package* (`wgidataset_with_sourcedata-2026.xlsx`, `wgiparameterestimates-2026.xlsx`). Washington, DC: World Bank Group.
4. **World Bank (2025, December).** *The Worldwide Governance Indicators: Revised Methodology for Measuring Governance Using Perception Data* (C. N. Jiang, A. Jain, T. Romano, &amp; T. Boyce, DECIG). Washington, DC: World Bank Group.
5. **Kaufmann, D., Kraay, A., &amp; Mastruzzi, M. (2011).** The Worldwide Governance Indicators: Methodology and Analytical Issues. *Hague Journal on the Rule of Law*, 3(2), 220–246.
6. **Fitch Ratings (2026, April 27).** *Sovereign Rating Criteria — Master Criteria* (pp. 8, 10, 27; replacing 15 September 2025 and 27 April 2020 criteria). London &amp; New York: Fitch Ratings.
7. **Fitch Ratings (2025, February).** *Interactive Sovereign Rating Model: Analytical Tool for Third Parties — Latest Annual Presentation* (R. Shearman). London: Fitch Ratings.
8. **Millennium Challenge Corporation (2012–2027).** *Country Scorecards Archive (FY2012–FY2027)* (`mcc-scorecard-lab-site`). Washington, DC: U.S. Government.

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
  url         = {https://github.com/ruralhuman/wgi-sovereign-audit},
  note        = {Audits WGI 2026 UCM, correlated-error SEs, 16-year MCC grant
                 cliffs (FY2012--FY2027), and Fitch Ratings April 2026 SRM;
                 licensed under CC BY-SA 4.0}
}
```
