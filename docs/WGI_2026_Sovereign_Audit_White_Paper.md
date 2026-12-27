<div class="eyebrow">COMPARATIVE POLITICAL ECONOMY &middot; OPEN-SCIENCE AUDIT WHITE PAPER</div>

# From Perception Noise to Sovereign Credit & Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)

<div class="subtitle">Auditing the Unobserved Components Model (UCM), Correlated-Error Standard Error Understatement, 16-Year U.S. MCC Grant-Eligibility Fragility (FY2012–FY2027), Fitch Sovereign Rating Model Transmission (April 2026 Criteria), and Retroactive Vintage Drift Across 206 Economies</div>

<div class="byline"><strong>By Ajay Kumar</strong> &middot; Independent Researcher &middot; Münster, Germany &middot; <em>mutursprache.de</em> (ISSN 3056-6541) &middot; CC BY-SA 4.0</div>

| Field | Specification |
| :--- | :--- |
| **Author:** | Ajay Kumar (Independent Researcher, Münster, Germany — *mutursprache*, ISSN 3056-6541) |
| **Release Date:** | December 27, 2026 (Version 1.0 — Companion to the Open-Science V-Dem Audit Trilogy) |
| **Audited Corpus & Archive Scope:** | World Bank WGI 2026 Release & Reproducibility Package (`2025` cross-section, `n = 206–215` economies); WGI 2024 Legacy Release (`wgidataset.dta`, `2000–2023` overlap, `n = 199`); 16 U.S. MCC Country Scorecard Archives (`FY2012–FY2027`, `1,377` country-years); Fitch Ratings Master *Sovereign Rating Criteria* (`27 April 2026`, `15 September 2025`, `27 April 2020`) & *Interactive SRM Presentation* (`February 2025`) |
| **Analytical Scope:** | End-to-end replication of WGI 2026 UCM weights, residual covariance matrices, correlated-error standard errors, binary MCC grant-cliff fragility, Fitch SRM rating-notch transmission, WGI `0–100` scale-swap distortion, and a deep-dive counterfactual & longitudinal stress test on the Republic of India (`IND`) |
| **Replication Repository:** | Local Git repository `wgi-sovereign-audit` (`v1.0.0`, open Python scripts under `scripts/`, verified tables under `outputs/`, vector figures under `figures/`) |
| **Open License:** | Creative Commons Attribution-ShareAlike 4.0 International (**CC BY-SA 4.0**) |

<div class="callout callout-navy">
<div class="callout-title">METHODOLOGICAL TRANSPARENCY &amp; AI ASSISTANCE DISCLAIMER</div>
This White Paper—including local Python ingestion of the World Bank WGI 2026 Reproducibility Package and WGI 2024 legacy archive, UCM residual covariance auditing, 16-year MCC scorecard JSON parsing, Fitch SRM notch-transmission modeling, publication figure generation, and manuscript drafting—was directed, executed locally against official primary archives, and verified by Ajay Kumar using Google Gemini. Every weight share, correlated-error multiplier, MCC noise rate, Fitch notch band, vintage revision delta, and figure is directly reproducible from public primary files using the archived scripts in <code>scripts/</code>.
</div>

<div class="callout callout-slate">
<div class="callout-title">LICENSE COMPLIANCE &amp; OPEN-SCIENCE ATTRIBUTION NOTICE (CC BY-SA 4.0)</div>
The World Bank Worldwide Governance Indicators (WGI) are published under Creative Commons Attribution 4.0 (CC BY 4.0), and MCC Scorecard archives are public U.S. government records. This independent audit, together with its derivative CSV tables, vector figures, and Python replication scripts, is licensed under **CC BY-SA 4.0**. Attribute the World Bank WGI team (Kaufmann, Kraay, et al., 2026), Fitch Ratings (2026), MCC (2012–2027), and the author (Kumar, 2026d).
</div>

---

## Abstract

Whereas academic democracy indices shape media narratives and scholarly debates, the **World Bank’s Worldwide Governance Indicators (WGI)** carry direct, legally and financially binding consequences for sovereign states. WGI’s *Control of Corruption* indicator serves as a statutory pass/fail gate for hundreds of millions of dollars in U.S. Millennium Challenge Corporation (MCC) compact grants, while the six-indicator WGI composite carries the **single largest weight (`22.1%`, coefficient `+0.079` notches per percentile point)** inside **Fitch Ratings’ Sovereign Rating Model (SRM)** under Fitch’s active April 27, 2026 Master Criteria—outweighing the entire Public Finances (`19.1%`), External Finances (`17.3%`), and Macroeconomic Performance (`9.8%`) pillars.

This White Paper executes an end-to-end forensic audit of the **WGI 2026 release** (`2025` data) and its downstream institutional transmission across six empirical pillars. **First**, decomposing WGI’s Unobserved Components Model (UCM) exposes an *Equal-Weight Illusion*: precision weighting concentrates **99.4%** of India’s *Voice & Accountability* weight in NGO advocacy and commercial risk agencies—leaving just **0.6%** to citizen and firm surveys—while switching to equal weights shifts global 95th-percentile ranks by up to **62.9 percentage points** (`VA`, global $r = 0.05$) and lifts India by **+8.01 pp (+0.63 Fitch notches)**. **Second**, auditing off-diagonal UCM residual correlations across underlying sources proves systematic violation of WGI’s conditional independence assumption, inflating true standard errors by **+44.0% (`PV`) to +61.7% (`VA`)** (`1.44×–1.62×`). **Third**, auditing **1,377 country-years** across 16 MCC scorecard cycles (`FY2012–FY2027`) proves that **72.0% (`108/150`)** of countries disqualified on WGI *Control of Corruption* sat inside WGI’s own published 90% confidence interval (**54.7%** within `1.0 SE`)—rising to **89.3% (`134/150`)** under true correlated-error SEs. **Fourth**, mapping WGI 2026 into Fitch’s active April 2026 SRM across **206 economies** demonstrates that true 90% governance measurement noise spans a median of **1.80–2.18 full rating notches** (`90.8%–94.7%` of sovereigns $\ge 1.00$ full notch; India: **1.80–2.17 notches** around `BBB−`). **Fifth**, WGI 2026’s replacement of percentile ranks with a `0–100` governance score creates a **Scale-Swap Shock** ranging from **−0.78 to +1.80 notches** (`64.6%` of sovereigns $\ge 0.50$ notches) if substituted into Fitch’s percentile-rank SRM equation. **Sixth**, comparing WGI 2024 against WGI 2026 on the `2023` overlap (`n = 199`) reveals modest cross-sectional median drift (`-0.017n`) but clear regional asymmetry (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`)—and for **India**, a retroactive **2020 sign flip** that erases **85%** of its `2014–2023` governance gain (`+6.19 pp → +0.95 pp`, `-0.41n` swing), while removing the correlated NGO cluster in `2025` lifts India by **+7.76 pp (+0.613 Fitch notches)**, clearing Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`).

---

## 1. Introduction: From Perception Surveys to Sovereign Credit & Aid Cliffs

In our companion V-Dem Forensic Audit Trilogy (Kumar, 2026a, 2026b, 2026c), we demonstrated how subjective expert surveys, shrinking panels, and non-linear aggregation formulas generate fragile democracy league tables. Yet an even more consequential institutional question remained: **What happens when perception-based governance indices are hard-wired into sovereign credit ratings and bilateral aid allocation?**

Nowhere is this transmission belt more direct than in the **World Bank Worldwide Governance Indicators (WGI)**. Published annually across six dimensions—*Voice & Accountability (`VA`)*, *Political Stability & Absence of Violence (`PV`)*, *Government Effectiveness (`GE`)*, *Regulatory Quality (`RQ`)*, *Rule of Law (`RL`)*, and *Control of Corruption (`CC`)*—WGI aggregates roughly 30 underlying commercial risk agencies, NGO advocacy indices (including V-Dem, Freedom House, and Reporters Without Borders), multilateral assessments, and household/firm surveys via an Unobserved Components Model (UCM).

Two global institutions translate WGI point estimates directly into sovereign financial outcomes:
1. **The U.S. Millennium Challenge Corporation (MCC):** Under U.S. statute (`22 USC §7706`), MCC allocates multi-hundred-million-dollar compact grants using annual country scorecards. For over a decade (`FY2012–FY2025`), passing WGI *Control of Corruption* strictly above the income-peer median (`> 0.00`) operated as an unappealable hard hurdle—meaning a country passing Democratic Rights and more than half of all economic and social indicators could be disqualified by a `-0.001` score.
2. **Fitch Ratings’ Sovereign Rating Model (SRM):** Under Fitch’s active *Sovereign Rating Criteria* (effective **April 27, 2026**, pp. 8 & 27), the simple average percentile rank of all six WGI indicators carries a **22.1% weight** and a regression coefficient of **`+0.079` notches per percentile point** (intercept `+4.877`). Across the `0–100` percentile range, WGI alone spans **7.90 full rating notches**—nearly half (`49.4%`) of Fitch’s entire 16-notch `CCC+` to `AAA` SRM scale, and **2.40×** the weight of Gross General Government Debt/GDP (`9.2%`). Moreover, WGI’s weight in Fitch’s SRM has *increased* over time, climbing from `20.4%` (`+0.075`) in April 2020 to `22.1%` (`+0.079`) in September 2025 and April 2026.

Crucially, Fitch’s April 27, 2026 criteria (p. 10) explicitly state under *Qualitative Overlay — Political Stability and Capacity* that analysts evaluate *"the margin of error of the individual governance indicators, the number and quality of data sources used by the World Bank to determine each individual indicator."* This audit tests whether WGI 2026’s published standard errors, weighting architecture, and `0–100` methodological overhaul can bear that institutional load.

---

## 2. Audit Architecture & Primary Data Provenance

All empirical results in this White Paper are computed locally in Python against four primary public archives (Table 2.1). No proprietary data, synthetic approximations, or manual adjustments are used.

**Table 2.1: Primary Archives & Scope Audited in the WGI 2026 Sovereign Audit**

| Audit Layer | Primary Source Archive | Coverage & Granularity | Analytical Output |
| :--- | :--- | :--- | :--- |
| **Phase 1 & 2A** | World Bank WGI 2026 Reproducibility Package (`wgidataset_with_sourcedata-2026.xlsx`, `wgiparameterestimates-2026.xlsx`) | `2025` cross-section (`n = 208–215` economies, 6 dimensions, 30+ sources) | Exact UCM weight shares by source pillar; `UCM vs. Equal-Weight` global rank shifts; India exact counterfactuals (`No VDM`, `No Trio`, `No NGO`). |
| **Phase 2B** | WGI 2026 Underlying Source Panel (`2025` cross-section) | Off-diagonal UCM residual correlation matrices across all 6 dimensions | Empirical correlated-error variance & SE inflation multipliers (`1.440×` to `1.617×`). |
| **Phase 3A** | MCC Scorecard Lab Archives (`fy2012.json` – `fy2027.json`) | 16 fiscal years, `1,386` country-years (`1,377` with published WGI SEs), `625` decisive `ConCor` rulings | Hard-hurdle noise rate inside `1.0 SE`, published `90% CI`, and correlated-error `90% CI`; `FY2026` schema overhaul audit. |
| **Phase 3B & 3C** | Fitch *Sovereign Rating Criteria* (`27 Apr 2026`, `15 Sep 2025`, `27 Apr 2020`), *Interactive SRM Presentation* (`Feb 2025`), & WGI 2024 Legacy (`wgidataset.dta`) | `206` full-6-dim sovereigns (`2025`); `199` matched economies (`2023` vintage overlap); India `2000–2023` longitudinal panel | Global Fitch SRM 90% noise bands; `0–100` Scale-Swap Shock; calibrated `WGI 2024 → 2026` vintage revision (`mid_nm1`, `MAE = 0.0298 pp`). |

---

## 3. Master Inventory of Six Verified Structural Findings

Table 3.1 consolidates the six core empirical findings across WGI’s internal model, MCC’s aid allocation cliff, and Fitch’s sovereign credit rating pipeline.

**Table 3.1: Master Inventory of Verified Quantitative Findings (WGI 2026, MCC FY2012–2027 & Fitch SRM 2026)**

| # | Structural Finding | Scope | Verified Quantitative Evidence | Downstream Sovereign / Policy Impact |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **The Equal-Weight Illusion & Expert Concentration** | WGI 2026 (`2025`, `n = 208–215`) | In India `VA`, UCM assigns **74%** weight to NGOs + **26%** to commercial risk agencies (**99.4%** experts) vs. **0.6%** citizen/firm surveys. Equal weights shift global P95 ranks up to **62.9 pp** (`VA`, $r = 0.05$) and lift India **+8.01 pp** (**+0.63** Fitch notches). | Precision weighting rewards tightly agreeing expert/NGO clusters and silences representative citizen/firm surveys. |
| **2** | **Violation of Conditional Independence & SE Understatement** | WGI 2026 UCM Residuals (`2025`) | Strong off-diagonal residual correlations across expert/NGO sources inflate true SEs by **+44.0% (`PV`) to +61.7% (`VA`)** (`1.44×–1.62×`; `CC = 1.578×`). | WGI’s published 90% confidence intervals systematically understate true governance uncertainty by ~50–60%. |
| **3** | **The 16-Year MCC Grant Cliff** | MCC `FY2012–FY2027` (`n = 1,377`; `625` decisive) | **72.0% (`108/150`)** of `ConCor`-blocked rejections sat inside WGI’s published 90% CI (**54.7%** within `1.0 SE`); **89.3% (`134/150`)** under true correlated-error SEs. `9` countries failed at exact `0.000`. | Hundreds of millions in U.S. grant aid were gated on point estimates statistically indistinguishable from the pass/fail cutoff. |
| **4** | **Fitch SRM Rating-Notch Noise** | `206` sovereigns (`2025`; Fitch coef `+0.079`) | True 90% WGI noise spans a median of **1.80–2.18 full notches** (`90.8%–94.7%` of sovereigns $\ge 1.00n$; `100%` $\ge 0.50n$). India (`BBB−`): **1.80–2.17 notches**. | Fitch’s `#1` SRM input (`22.1%` wt.) injects ~2 full rating notches of noise—straddling the investment-grade / junk cliff. |
| **5** | **WGI 2026 Scale-Swap Shock** | `206` sovereigns (`0–100` score vs. `pctrank`) | WGI 2026 replaced `pctrank` with `governance score (0–100)` while Fitch’s April 2026 criteria still specifies `pctrank`. Swapping scales shifts **64.6% (`133/206`)** by $\ge 0.50n$ and **35.9% (`74/206`)** by $\ge 1.00n$ (`-0.78n` to `+1.80n`). | Tail compression penalizes top sovereigns (`LUX -0.65n`, `JPN -0.64n`) while inflating lower/mid-tier scores (`ZWE +1.80n`, `RUS +1.67n`, `IND +0.67n`). |
| **6** | **Vintage Revision Asymmetry & India’s NGO Penalty** | `WGI 2024 → 2026` (`n = 199`) & India `2000–2025` | Pure `2023` median shift is `-0.017n`, but regional means diverge (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`). For India, a **2020 sign flip** erases **85%** of its `2014–2023` gain (`-0.41n` swing), while excluding NGOs in `2025` lifts India **+7.76 pp (+0.613n)**. | Historical trajectories flip purely from methodological rewrites; removing correlated NGOs pushes India past Fitch’s `0.50n` rounding cliff. |

---

## 4. Source Architecture & The Equal-Weight Illusion (WGI 2026 UCM)

WGI’s Unobserved Components Model assumes that each underlying data source $k$ observes true latent governance $g_j$ with additive linear scaling and independent noise: $y_{jk} = \alpha_k + \beta_k (g_j + \varepsilon_{jk})$, where $\text{Var}(\varepsilon_{jk}) = \sigma_k^2$. Under this specification, each source’s effective weight in a country’s score is proportional to its inverse error variance ($\sigma_k^{-2}$).

In theory, precision weighting rewards accuracy. In practice, because UCM cannot observe true governance $g_j$, it infers $\sigma_k^2$ purely from **how closely source $k$ correlates with other sources in the pool**. When a cluster of Western NGO and commercial risk-rating agencies consult the same international press coverage and each other’s reports, they exhibit tight mutual correlation—causing UCM to assign them tiny estimated error variances and massive effective weights, while relegating independent, nationally representative citizen and firm surveys (whose sampling variance and domestic framing differ from elite consensus) to rounding error.

Figure 1 documents this architecture across all six WGI dimensions in 2025:
* **Panel A (Mutually Exclusive UCM Weight Shares for India, 2025):** In *Voice & Accountability*, NGO/advocacy experts (`74%`) and commercial risk agencies (`26%`) capture **99.4%** of total effective UCM weight, leaving citizen and firm surveys with just **0.6%**. Across *Political Stability* (`94%`), *Rule of Law* (`87%`), *Regulatory Quality* (`79%`), and *Control of Corruption* (`76%`), expert and commercial panels overwhelmingly dominate.
* **Panel B (Global UCM vs. Equal-Weight Rank Shifts, 2025):** Replacing UCM precision weights with simple equal weights across each country’s available sources produces massive rank dispersion—reaching a 95th-percentile absolute shift of **62.9 percentage points** in *Voice & Accountability* (where global rank correlation between UCM and equal weighting collapses to $r = 0.05$), **26.9 pp** in *Regulatory Quality*, and **24.3 pp** in *Control of Corruption*. For **India**, switching to equal weights lifts all six dimensions simultaneously (`VA +12.0 pp`, `PV +9.8 pp`, `GE +7.0 pp`, `RQ +15.5 pp`, `RL +0.5 pp`, `CC +3.3 pp`), generating a 6-dimension mean gain of **+8.01 percentage points**—equivalent to **+0.63 Fitch SRM rating notches**.

![Figure 1: WGI 2026 Source Architecture & The Equal-Weight Illusion](../figures/fig01_wgi_equal_weight_and_pillars.png)
*Figure 1: Panel A decomposes India’s 2025 effective UCM weights into four mutually exclusive source pillars summing to 100%. Panel B contrasts global 95th-percentile absolute rank shifts (`|UCM − Equal Weight|`) against India’s positive shift across all six dimensions (`+8.01 pp` mean = `+0.63` Fitch notches).*

---

## 5. Violation of Conditional Independence & Correlated-Error SE Inflation

WGI’s published standard errors rely strictly on the assumption that measurement errors across underlying sources are mutually independent: $\text{Cov}(\varepsilon_{jk}, \varepsilon_{jm}) = 0$ for all $k \neq m$. Under conditional independence, adding more sources monotonically shrinks the published standard error toward zero.

To test this assumption empirically on the WGI 2026 underlying source panel (`2025` cross-section), we extracted UCM residuals $\hat{\varepsilon}_{jk} = (y_{jk} - \hat{\alpha}_k)/\hat{\beta}_k - \hat{g}_j$ for every source pair and computed the full empirical off-diagonal residual covariance matrix $\hat{\Sigma}$ across all six dimensions.

As Figure 2 illustrates, conditional independence fails decisively:
* **Panel A (Off-Diagonal Residual Correlations, *Control of Corruption*, 2025):** Masking the `1.00` diagonal reveals strong, statistically structured off-diagonal residual correlations—both positive within-cluster correlations (e.g., `WCY–GCS: +0.49`, `PIA–IFD: +0.40`, `PIA–GII: +0.37`, `GII–ADB: +0.34`, `GCS–AFR: +0.32`, `WCY–GWP: +0.31`, `PRS–PIA: +0.30`) and systematic negative cross-cluster divergences between commercial/expert panels and survey/public sources (`WMO–WCY: -0.50`, `WJP–PIA: -0.47`, `PIA–GWP: -0.47`, `WJP–EIU: -0.43`, `WCY–BTI: -0.43`).
* **Panel B (True Correlated-Error SE Inflation Across All 6 Dimensions):** Substituting the empirical residual covariance matrix into the quadratic form $\text{Var}_{\text{true}}(\hat{g}_j) = \mathbf{w}_j^\top \hat{\Sigma}_j \mathbf{w}_j$ proves that WGI’s published standard errors understate true measurement uncertainty by **+44.0% to +61.7%** across every single governance dimension: **Voice & Accountability `+61.7%` (`1.617×`)**, **Rule of Law `+60.8%` (`1.608×`)**, **Government Effectiveness `+59.4%` (`1.594×`)**, **Regulatory Quality `+59.2%` (`1.592×`)**, **Control of Corruption `+57.8%` (`1.578×`)**, and **Political Stability `+44.0%` (`1.440×`)**.

![Figure 2: Violation of Conditional Independence & Standard Error Understatement](../figures/fig02_correlated_error_and_se_inflation.png)
*Figure 2: Panel A maps lower-triangle off-diagonal UCM residual correlations in Control of Corruption (2025, diagonal masked). Panel B reports the resulting true standard error inflation over WGI’s published SEs across all six dimensions (`1.44×` to `1.62×`).*

---

## 6. Downstream Impact I: The 16-Year MCC Grant Cliff (`FY2012–FY2027`)

The Millennium Challenge Corporation’s country scorecards provide a stark real-world test of what happens when a noisy composite indicator is converted into a binary statutory cliff. Across **16 fiscal years (`FY2012–FY2027`)**, we audited all **1,386 country-years** (`1,377` with published WGI standard errors; `495` overall MCC passes), explicitly accounting for MCC’s `FY2026` schema overhaul (which expanded the scorecard from `20` to `22` indicators and renamed `concor_pass` $\to$ `ctrlofcorrandacct` and `democratic_rights` $\to$ `personal_freedom`).

Across all `1,377` country-years, **42.6% (`587/1,377`)** sit within WGI’s published 90% confidence interval of the `0.00` peer-group median (`|ConCor| < 1.64 × SE`), and **26.6% (`366/1,377`)** sit within `1.00 × SE`. Narrowing strictly to the **625 decisive `ConCor` rulings** (where flipping *Control of Corruption* alone flips a country’s overall MCC eligibility) exposes a severe statistical failure (Table 6.1 and Figure 3):

**Table 6.1: 16-Year MCC `Control of Corruption` Hard-Hurdle Fragility Audit (`FY2012–FY2027`, `n = 1,377`)**

| MCC Eligibility Subset (`FY2012–FY2027`) | Total (`n`) | Within `1.00 × SE` | Within Published `90% CI` (`1.64 × SE`) | Within True Correlated-Error `90% CI` (`2.59 × SE`) |
| :--- | :---: | :---: | :---: | :---: |
| **All Country-Years with Published WGI SE** | `1,377` | `366` (`26.6%`) | `587` (`42.6%`) | — |
| **All Decisive `ConCor` Rulings (Pass or Reject)** | `625` | — | **`287` (`45.9%`)** | **`398` (`63.7%`)** |
| **MCC Rejections Blocked Solely by `ConCor`** | `150` | **`82` (`54.7%`)** | **`108` (`72.0%`)** | **`134` (`89.3%`)** |
| **MCC Overall Passes Clearing `ConCor`** | `475` | — | `179` (`37.7%`) | `264` (`55.6%`) |

* **Nearly Three-Quarters of Rejections Are Statistically Indistinguishable From Zero:** Out of `150` country-years blocked from MCC eligibility on *Control of Corruption* despite satisfying Democratic Rights and passing at least half of all indicators, **108 (`72.0%`)** were **not** statistically below the peer median at 90% confidence—and **82 (`54.7%`)** failed within a single standard error. Under Phase 2B’s correlated-error SE multiplier (`1.578×` on `CC`), **134 of 150 (`89.3%`)** rejections sit inside the true 90% noise band.
* **Nine Exact-Zero Failures:** Nine countries failed the hard hurdle at an exact **`0.000`** score (`0.00 SE` below the cutoff)—including **El Salvador (`FY2019`, `15/20` indicators passed)**, **Kenya (`FY2020`, `15/20`)**, **Mongolia (`FY2022`, `14/20`)**, **Philippines (`FY2018`, `12/20`; `FY2024`, `11/20`)**, **Madagascar (`FY2022`, `12/20`)**, and **Guatemala (`FY2013`, `10/20`; `FY2015`, `11/20`)**—alongside **Nicaragua (`FY2012`, `16/20`, `-0.001` = `0.01 SE`)** and **Armenia (`FY2017`, `14/20`, `-0.002` = `0.02 SE`)**.
* **MCC’s Quiet `FY2026` Institutional Admission:** In `FY2026–FY2027`, MCC’s scorecard overhaul broke WGI `ConCor`’s single-point veto by allowing countries to clear the corruption hurdle via a new *Government Accountability* indicator (`11` mismatches in `FY2026` and `12` in `FY2027` where `ConCor` failed yet `ctrlofcorrandacct` passed). Even after this escape hatch, **100%** of remaining pure `ConCor` rejections in `FY2026` (`2/2`) and `FY2027` (`3/3`, all within `1.0 SE`) fell inside WGI’s published 90% CI.

![Figure 3: The MCC Grant Cliff — 72% of Control of Corruption Rejections Fall Inside WGI's Own Noise Band](../figures/fig03_mcc_16yr_grant_cliff.png)
*Figure 3: Panel A ranks all 150 MCC rejections blocked by WGI Control of Corruption (FY2012–FY2027) by distance below 0.00 in published WGI SEs, showing 72.0% inside published 90% CI and 89.3% under correlated-error SEs. Panel B tracks the persistence of decisive noise across all 16 scorecard cycles.*

---

## 7. Downstream Impact II: Fitch Sovereign Rating Model (`27 April 2026` Criteria)

Fitch Ratings’ *Sovereign Rating Criteria* (effective **27 April 2026**, replacing 15 September 2025 and 27 April 2020) uses an 18-variable Ordinary Least Squares (OLS) **Sovereign Rating Model (SRM)** as the quantitative starting point for Long-Term Foreign Currency Issuer Default Ratings (`AAA` = 16 down to `CCC+` = 0). According to Fitch’s *Interactive SRM Annual Presentation* (February 2025, p. 3), **38%** of final sovereign ratings match the SRM output exactly, **79%** fall within `±1` notch, and **100%** fall within `±3` notches.

Inside this model, the simple average percentile rank of all six WGI dimensions is the **#1 single variable (`22.1%` weight, coefficient `+0.079` notches/percentile point)**—exceeding the entire Public Finances pillar (`19.1%`), the entire External Finances pillar (`17.3%`), and more than double Macroeconomic Performance (`9.8%`). Every **`12.66` WGI percentile points** equals **`1.00` full rating notch**, and **`6.33` percentile points** equals Fitch’s **`0.50`-notch rounding cliff** (e.g., `6.50 = BBB−` vs. `7.50 = BBB`).

### 7.1 Measurement Noise Inside Fitch’s `#1` Model Input (`n = 206` Economies)

Because WGI’s six dimensions exhibit a **`0.819`** empirical mean off-diagonal correlation across economies in 2025, averaging all six dimensions does **not** wash out measurement error. Table 7.1 and Figure 4 (Panel A) translate WGI 2026’s published and correlated-error 90% confidence intervals directly into Fitch SRM rating notches across all `206` full-6-dimension economies.

**Table 7.1: Global Fitch SRM Governance Noise Band Width (`2025` WGI, `n = 206`, Active Coef = `+0.079`)**

| Uncertainty Specification | Median 90% CI Width | 75th Pctile | Max Width | Sovereigns $\ge 0.50n$ (Rounding Cliff) | Sovereigns $\ge 1.00n$ (Full Rating Notch) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Published WGI SE (independent dims, lower bound) | `0.62n` | `0.70n` | `2.51n` | `156 / 206` (`75.7%`) | `12 / 206` (`5.8%`) |
| Published WGI SE (conservative cross-dim $r = 0.50$) | `1.17n` | `1.31n` | `4.70n` | `197 / 206` (`95.6%`) | `145 / 206` (`70.4%`) |
| **Correlated-Source SE (Phase 2B, cross-dim $r = 0.50$)** | **`1.80n`** | **`2.04n`** | **`5.64n`** | **`206 / 206` (`100.0%`)** | **`187 / 206` (`90.8%`)** |
| **Correlated-Source SE (Phase 2B, full empirical $r = 0.82$)** | **`2.18n`** | **`2.46n`** | **`6.80n`** | **`206 / 206` (`100.0%`)** | **`195 / 206` (`94.7%`)** |

Even under WGI’s *own understated published SEs* at conservative cross-dimension correlation ($r = 0.50$), **70.4%** of all sovereigns carry a governance noise band exceeding one full rating notch (`1.17n` median). Once correlated source errors are accounted for, **90.8% to 94.7%** of all sovereigns carry a 90% noise band of **1.80 to 2.18 full rating notches**—including major emerging markets straddling the investment-grade / speculative-grade boundary: **Brazil (`2.05–2.47n`)**, **South Africa (`1.91–2.30n`)**, **Vietnam (`1.89–2.29n`)**, **Türkiye (`1.82–2.20n`)**, **India (`1.80–2.17n`)**, **China (`1.80–2.17n`)**, **Mexico (`1.80–2.17n`)**, and **Indonesia (`1.76–2.13n`)**.

### 7.2 The WGI 2026 "Scale-Swap Shock" (`0–100` Score vs. Percentile Rank)

In its 2025/2026 methodological overhaul, the World Bank dropped the legacy `pctrank` column from its default workbook in favor of a rescaled `governance score (0–100)`. Yet Fitch’s active April 27, 2026 Master Criteria (pp. 8 & 27) continues to specify **percentile ranks** for its `+0.079` coefficient. Because the `0–100` linear score compresses the upper and lower tails relative to a uniform `0–100` empirical percentile rank, substituting WGI 2026’s new score into Fitch’s SRM equation generates a massive **Scale-Swap Shock** (Figure 4, Panel B):
* Across `206` economies, notch shifts span **`-0.78n` to `+1.80n`**, pushing **64.6% (`133/206`)** across Fitch’s `0.50`-notch rounding cliff and **35.9% (`74/206`)** by **`≥ 1.00` full rating notch**.
* Top-tail advanced economies are mechanically penalized (**Luxembourg `-0.65n`**, **Japan `-0.64n`**, **UK `-0.47n`**, **Germany `-0.46n`**), while lower- and mid-tier sovereigns receive artificial mechanical boosts (**Zimbabwe `+1.80n`**, **Russia `+1.67n`**, **Mexico `+1.25n`**, **Türkiye `+1.14n`**, **Brazil `+0.89n`**, **India `+0.67n`**, **China `+0.67n`**).

![Figure 4: Fitch Sovereign Rating Model — Measurement Noise & Scale-Swap Distortion (2025 WGI)](../figures/fig04_fitch_srm_uncertainty_and_scaleswap.png)
*Figure 4: Panel A plots 90% governance noise bands in Fitch SRM notches for 16 focus sovereigns (highlighting India’s 1.19 → 2.17-notch band). Panel B maps the WGI 2026 Scale-Swap Shock across all 206 economies if the new 0–100 score is substituted for empirical percentile ranks.*

---

## 8. Global Vintage Revision (`WGI 2024 → WGI 2026`, `n = 199`)

To isolate pure methodological drift from real-world governance changes, we calibrated WGI’s legacy percentile-rank formula against WGI 2024’s published `pctrank` column (`mid_nm1`, achieving `MAE = 0.0298` percentile points / `~0.002` Fitch notches) and compared **WGI 2024 vs. WGI 2026 on the identical `2023` calendar year** across all `199` matched full-6-dimension economies (Figure 5).

* **Modest Cross-Sectional Median, Clear Regional Asymmetry:** Across all `199` economies, the pure `2023` methodological revision has a near-zero global mean and median (`-0.017n`, `SD = 0.178n`, range `-0.71n` to `+0.62n`), with only **`1.0%` (`2/199`)** crossing `±0.50n` (`Marshall Islands -0.71n`, `Cook Islands +0.62n`) and **`16.6%` (`33/199`)** shifting by `≥ 0.25n`. Yet regional averages diverge systematically: **East Asia & Pacific (`-0.143n`, `n = 32`)** and **South Asia (`-0.096n`, median `-0.135n`, `n = 8`)** were revised downward, while **Europe & Central Asia (`+0.063n`, `n = 51`)** and **Latin America & Caribbean (`+0.041n`, `n = 36`)** were revised upward.
* **Authoritarian Tail Gains vs. Asia-Pacific / Gulf / South Asia Losses:** Five of the top-10 global pure vintage gainers are heavily authoritarian or sanctioned regimes (**Turkmenistan `+0.37n`**, **North Korea `+0.36n`**, **Belarus `+0.35n`**, **Russia `+0.34n`**, **Azerbaijan `+0.33n`**), whereas major losers cluster in Asia-Pacific, the Gulf, and South Asia (**Bahrain `-0.40n`**, **Brunei `-0.39n`**, **UAE `-0.32n`**, **Bangladesh `-0.32n`**, **Philippines `-0.30n`**, **India `-0.20n`**).
* **Total Pipeline Shift (`WGI 2024 [2023]` $\to$ `WGI 2026 [2025]`):** Combining the vintage rewrite with two years of underlying data updates pushes **`9/199` (`4.5%`)** sovereigns across `±0.50n`, led among major economies by the **United States (`-0.61n`)** and **Indonesia (`-0.50n`)**.

![Figure 5: Global WGI 2024 → WGI 2026 Pure Vintage Revision in Fitch SRM Notches (2023 Overlap, n = 199)](../figures/fig05_global_vintage_shock_2023.png)
*Figure 5: Panel A documents regional asymmetry in pure 2023 vintage revisions (mean bars & navy median dots). Panel B displays the 8 largest losers, 8 largest gainers, and India/Philippines benchmarks.*

---

## 9. India Case Study: Retroactive Trend Reversal (`2000–2023`) & The `+0.61`-Notch NGO Cluster Penalty

Affirmed by Fitch Ratings at **`BBB−` Stable** (one notch above speculative grade), India provides a high-stakes stress test of how WGI’s internal distortions compound in sovereign credit analysis (Figure 6).

### 9.1 Retroactive Trend Reversal (`2000–2023`): The 2020 Sign Flip

While India’s single-year `2023` vintage drop is `-2.53` percentile points (`-0.20` Fitch notches), plotting the complete `2000–2023` overlap reveals a sharp **2020 sign flip**: WGI 2026 retroactively revised India **upward** in every benchmark year from `2005` through `2019` (`+1.06` to `+3.65 pp`), then **downward** in every year from `2020` through `2023` (`-1.08` to `-2.53 pp`). That mirror-image revision rewrites India’s decade-long governance trajectory without a single real-world institutional event changing (Table 9.1):

**Table 9.1: India Retroactive Trend Reversal Across WGI Vintages (`WGI 2024` vs. `WGI 2026`)**

| Historical Window | WGI 2024 Trajectory | WGI 2026 Trajectory | Pure Retroactive Trend Swing | Narrative Effect |
| :--- | :---: | :---: | :---: | :--- |
| **`2014 → 2023`** | **`+6.19 pp`** (`+0.49n`) | **`+0.95 pp`** (`+0.08n`) | **`-5.24 pp` (`-0.41n`)** | Erases **85%** of a decade’s gain |
| **`2016 → 2023`** | **`+2.64 pp`** (`+0.21n`) | **`-2.97 pp`** (`-0.23n`) | **`-5.61 pp` (`-0.44n`)** | Flips positive trend into decline |
| **`2018 → 2023`** | **`+0.76 pp`** (`+0.06n`) | **`-4.34 pp`** (`-0.34n`) | **`-5.10 pp` (`-0.40n`)** | Flips mild rise into sharp drop |
| **`2019 → 2023`** | **`+1.30 pp`** (`+0.10n`) | **`-3.31 pp`** (`-0.26n`) | **`-4.61 pp` (`-0.36n`)** | Flips post-2019 trend negative |

### 9.2 Exact 2025 Counterfactual Fitch SRM Notch Ladder

Using exact UCM re-estimation on India’s `2025` source panel (`outputs/india_2025_fitch_counterfactual_notches.csv`), Table 9.2 isolates the exact Fitch SRM rating-notch impact of removing individual advocacy sources versus the full correlated NGO cluster:

**Table 9.2: India `2025` Exact Counterfactuals Translated Into Fitch SRM Notches (`coef = +0.079`)**

| India `2025` Counterfactual Scenario | Composite WGI Pct Rank | $\Delta$ vs. Official | Fitch SRM Gov. Notches | **$\Delta$ Fitch SRM Notches** |
| :--- | :---: | :---: | :---: | :---: |
| **Official WGI 2026 (`est_off`)** | `45.23` | `0.00 pp` | `3.573` | **`0.000`** |
| **Exclude V-Dem (`No VDM`)** | `46.24` | `+1.01 pp` | `3.653` | **`+0.080`** |
| **Exclude V-Dem + Freedom House + RSF (`No Trio`)** | `46.88` | `+1.65 pp` | `3.703` | **`+0.130`** |
| **Exclude All NGO / Advocacy Sources (`No NGO`)** | **`52.99`** | **`+7.76 pp`** | **`4.186`** | **`+0.613`** |

The analytical distinction is sharp: removing V-Dem alone moves India by just **`+0.080` Fitch notches** (and removing the V-Dem/Freedom House/RSF trio moves India by `+0.130n`). However, removing the **entire correlated NGO/advocacy cluster** lifts India by **`+7.76` percentile points = `+0.613` Fitch SRM notches**—single-handedly clearing Fitch’s `0.50`-notch rounding cliff (`BBB− → BBB`), driven by large NGO penalties in *Voice & Accountability* (`+14.4 pp`), *Political Stability* (`+13.0 pp`), *Rule of Law* (`+7.0 pp`), and *Control of Corruption* (`+7.0 pp`).

![Figure 6: India Case Study — Retroactive Vintage Reversal & The +0.61-Notch NGO Cluster Penalty](../figures/fig06_india_deep_dive_vintage_and_counterfactuals.png)
*Figure 6: Panel A tracks India’s 2000–2023 composite percentile rank across WGI 2024 and WGI 2026, showing the 2020 sign flip that erases 85% of India’s 2014–2023 gain. Panel B maps India’s 2025 exact counterfactuals onto Fitch’s 0.50-notch rounding cliff.*

---

## 10. Addressing Likely Methodological Defenses (Inoculation Matrix)

**Table 10.1: Preemptive Counterargument Inoculation Matrix**

| Likely Institutional / Methodological Defense | Verified Empirical Rebuttal From This Audit |
| :--- | :--- |
| **1. "WGI explicitly publishes 90% confidence intervals and warns users not to over-interpret small differences."** | Two failures break this defense: (a) WGI’s published SEs understate true uncertainty by **44%–62%** due to correlated errors; and (b) downstream users ignore those warnings—**72.0%** of MCC rejections (`89.3%` true) occurred inside the 90% CI, and Fitch’s SRM ingests point estimates linearly without propagating WGI error bars. |
| **2. "Fitch’s Qualitative Overlay (QO) already adjusts for WGI’s margin of error and source quality."** | Fitch’s April 27, 2026 criteria (p. 10) explicitly rely on WGI’s *published* margins of error to guide QO adjustments—unaware that true SEs are ~1.6× wider. Moreover, `38%` of final ratings match SRM exactly and `79%` sit within `±1` notch, while true WGI noise spans `1.80–2.18` notches. |
| **3. "Excluding NGOs cherry-picks favorable sources for India."** | We report *both* the minimal single-source effect (`No V-Dem = +0.08n`) and the cluster effect (`No NGO = +0.61n`) alongside the **global** equal-weight test (`+0.63n` for India; `62.9 pp` global P95 shift in `VA`). The critique is not that NGOs are illegitimate, but that UCM’s independence assumption hands correlated NGOs `74%` weight in `VA` while muting citizen/firm surveys to `0.6%`. |
| **4. "WGI 2026’s `0–100` score is superior to percentile ranks because it tracks absolute progress over time."** | Valid as a standalone statistical goal—which is precisely why the **Scale-Swap Shock** (`64.6%` of sovereigns $\ge 0.50n$) is urgent. Until Fitch re-estimates its SRM OLS coefficients on WGI 2026’s `0–100` scale, any automated pipeline substituting the new default column into Fitch’s `+0.079` formula corrupts sovereign scores by up to `1.80` notches. |
| **5. "Pure `WGI 2024 → 2026` vintage revisions are small on average (`-0.017n`)."** | Confirmed openly in Section 8. The real vintage pathology is **longitudinal trend rewriting**: for India, upward `2005–2019` revisions paired with downward `2020–2023` revisions erase `85%` of a decade’s gain (`-0.41n` swing) without a single real-world event changing. |

---

## 11. Constructive Governance & Methodological Reform Agenda (Six Proposals)

1. **Publish Correlated-Error Standard Errors Alongside UCM Estimates:** Replace WGI’s conditional-independence SE formula with a block-correlated residual covariance estimator ($\mathbf{w}_j^\top \hat{\Sigma}_j \mathbf{w}_j$) and cap maximum effective weight per source cluster (NGO, commercial, survey, public) so citizen/firm surveys cannot be muted to `< 1%`.
2. **Enforce a Statistical Significance Buffer on Statutory Aid Cliffs (MCC):** Retire binary `> 0.00` pass/fail cutoffs on noisy perception indices; require a country’s upper 90% confidence bound to fall below the peer median before triggering statutory disqualification, and formalize MCC’s `FY2026` multi-indicator escape-hatch architecture.
3. **Re-Estimate Fitch’s SRM on Verified Hard-Data & Disaggregated Governance Inputs:** Fitch Ratings should (a) explicitly clarify whether its April 2026 SRM ingests recomputed WGI 2026 percentile ranks or `0–100` scores (preventing the Scale-Swap Shock), (b) propagate true correlated-error WGI uncertainty into SRM sensitivity bands, and (c) separate objective state-capacity metrics from correlated advocacy surveys.
4. **Adopt 3-Year Historical Vintage Freezes & Machine-Readable Revision Logs:** Lock historical WGI estimates beyond a rolling 3-year window and publish automated version-diff tables decomposing every retroactive shift into source additions/deletions versus methodological rescaling.
5. **Mandate Equal-Weight Sensitivity Disclosures:** Publish an equal-weighted pillar average beside the UCM composite for every economy so sovereign debt analysts and ministries can immediately flag high-discrepancy cases (such as `VA` where global $r = 0.05$).
6. **Restore Percentile-Rank Parity in WGI 2026 Workbooks:** Ship empirical percentile ranks (`pctrank`) alongside `governance score (0–100)` inside WGI’s default download bundle to prevent silent scale-swap errors across downstream financial and ESG models.

---

## 12. Open-Science Replication Protocol & Verified Checksums

Every table, correlated-error multiplier, MCC rejection count, Fitch SRM notch band, vintage revision delta, and publication figure in this White Paper is 100% locally reproducible on macOS or Linux using Python `3.11+` (`numpy`, `pandas`, `openpyxl`, `matplotlib`):

```bash
# 1. Verified 16-Year MCC Grant Cliff (FY2012–FY2027) & Global Fitch SRM Audit (2025)
python3 scripts/wgi_phase3_complete_audit.py

# 2. Calibrated WGI 2024 -> 2026 Vintage Shock (n=199) & India 2000–2025 Notches
python3 scripts/wgi_phase3c_global_vintage_shock.py

# 3. Regenerate All 6 Dual-Panel Publication Figures (Vector SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py
```

* **Phase 1 & 2 Checksums:** India `2025` `VA` UCM weights: `74%` NGO, `26%` Commercial, `0.6%` Survey; India 6-dim equal-weight gain `+8.01 pp` (`+0.63n`); Phase 2B SE inflation: `VA 1.617×`, `RL 1.608×`, `GE 1.594×`, `RQ 1.592×`, `CC 1.578×`, `PV 1.440×`.
* **Phase 3A Checksums (MCC `FY2012–FY2027`):** `1,377` country-years with SE; `625` decisive `ConCor` rulings (`45.9%` in pub 90% CI; `63.7%` in true 90% CI); `150` `ConCor`-blocked rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` within `1.0 SE`; `134/150 = 89.3%` true 90% CI); `9` exact `0.000` failures.
* **Phase 3B & 3C Checksums (Fitch SRM & Vintage):** `n = 206` economies (`2025` empirical cross-dim $r = 0.819$); median 90% CI width `1.80n` (`r = 0.50`, `90.8% ≥ 1.0n`) to `2.18n` (`r = 0.82`, `94.7% ≥ 1.0n`); Scale-Swap Shock `-0.78n` to `+1.80n` (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`); `2023` vintage (`n = 199`, `mid_nm1` `MAE = 0.0298 pp`): median `-0.017n`, India `2014→2023` swing `-5.24 pp` (`-0.41n`), India `2025` `No NGO` = `+7.76 pp` (`+0.613n`).

---

## 13. Complete Academic References & Recommended Citations

1. **Kumar, A. (2026d, December 27).** *From Perception Noise to Sovereign Credit & Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)*. Open-Science Audit White Paper. *mutursprache* (ISSN 3056-6541). CC BY-SA 4.0.
2. **Kumar, A. (2026a, 2026b, 2026c).** *V-Dem Forensic Methodological Audit Trilogy (White Papers I–III: v5–v16 & 2017–2026 Democracy Reports)*. *mutursprache* (ISSN 3056-6541). Repository: `https://github.com/ruralhuman/vdem-v16-audit-india`.
3. **World Bank (2026).** *Worldwide Governance Indicators (WGI) 2026 Release & Reproducibility Package* (`wgidataset_with_sourcedata-2026.xlsx`, `wgiparameterestimates-2026.xlsx`). Washington, DC: World Bank Group.
4. **Kaufmann, D., Kraay, A., & Mastruzzi, M. (2011).** The Worldwide Governance Indicators: Methodology and Analytical Issues. *Hague Journal on the Rule of Law*, 3(2), 220–246.
5. **Fitch Ratings (2026, April 27).** *Sovereign Rating Criteria — Master Criteria* (pp. 8, 10, 27; replacing 15 September 2025 and 27 April 2020 criteria). London & New York: Fitch Ratings.
6. **Fitch Ratings (2025, February).** *Interactive Sovereign Rating Model: Analytical Tool for Third Parties — Latest Annual Presentation* (R. Shearman). London: Fitch Ratings.
7. **Millennium Challenge Corporation (2012–2027).** *Country Scorecards Archive (`FY2012–FY2027`)* (`mcc-scorecard-lab-site`). Washington, DC: U.S. Government.

```bibtex
@report{Kumar2026WGISovereignAudit,
  author      = {Kumar, Ajay},
  title       = {From Perception Noise to Sovereign Credit \& Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)},
  type        = {Open-Science Audit White Paper},
  institution = {mutursprache},
  issn        = {3056-6541},
  date        = {2026-12-27},
  note        = {Audits WGI 2026 UCM, correlated-error SEs, 16-year MCC grant cliffs (FY2012--FY2027), and Fitch Ratings Sovereign Rating Model (April 27, 2026 Criteria); CC BY-SA 4.0}
}
```