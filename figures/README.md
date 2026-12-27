# Audit Figures & WhatsApp Infographic Cards

**License:** All figures and infographic cards in this directory are released under **CC BY-SA 4.0** (attribute Ajay Kumar / `mutursprache.de`, World Bank WGI 2026, U.S. MCC, and Fitch Ratings 2026).

Visual assets for the **WGI 2026 Sovereign Audit White Paper (v2.0)**, **Figure Explainers**, and **Plain-English Visual Explainer Magazine**. For non-expert walkthroughs of all six quantitative charts, see [`../docs/figure-explainers.md`](../docs/figure-explainers.md).

## Quantitative Dual-Panel Figures (`fig01`–`fig06`, SVG + 300-DPI PNG)

| File Stem | Generator Script | Description |
| :--- | :--- | :--- |
| `fig01_wgi_equal_weight_and_pillars.{svg,png}` | `scripts/wgi_phase4_charts.py` | India 2025 mutually exclusive UCM weight shares (`99.4%` NGO/Commercial vs. `0.6%` Surveys in `VA`) & global 2025 UCM vs. equal-weight rank shifts (`62.9 pp` P95 in `VA`; India `+8.01 pp` / `+0.63n`). |
| `fig02_correlated_error_and_se_inflation.{svg,png}` | `scripts/wgi_phase4_charts.py` | Lower-triangle off-diagonal UCM residual correlation heatmap (`CC`, `2025`, diagonal masked) & true correlated-error SE inflation across all six dimensions (`+44.0%` to `+61.7%`). |
| `fig03_mcc_16yr_grant_cliff.{svg,png}` | `scripts/wgi_phase4_charts.py` | Ranked noise-band audit of all `150` MCC `ConCor`-blocked rejections (`72.0%` inside published `90%` CI; `89.3%` true; `9` exact `0.000` failures) & 16-year decisive noise rate (`FY2012–FY2027`). |
| `fig04_fitch_srm_uncertainty_and_scaleswap.{svg,png}` | `scripts/wgi_phase4_charts.py` | Focus-16 sovereigns’ `90%` governance noise bands in Fitch SRM notches (`India: 1.19 → 2.17n`) & WGI 2026 `0–100` Scale-Swap Shock across `206` sovereigns (`64.6% ≥ 0.50n`). |
| `fig05_global_vintage_shock_2023.{svg,png}` | `scripts/wgi_phase4_charts.py` | Global `WGI 2024 → WGI 2026` pure `2023` vintage revision by World Bank region (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`) & top tail gainers/losers (`n = 199`). |
| `fig06_india_deep_dive_vintage_and_counterfactuals.{svg,png}` | `scripts/wgi_phase4_charts.py` | India `2000–2023` retroactive trend reversal (`2020` sign flip erasing `85%` of `2014–2023` gain) & `2025` exact counterfactual Fitch SRM notch ladder (`No VDM +0.080n` vs. `No NGO +0.613n`). |

## Programmatic Public-Explainer / WhatsApp Cards (`wgi_card_01`–`wgi_card_06`, 300-DPI PNG)

| File | Generator Script | Flaw Summarized |
| :--- | :--- | :--- |
| `wgi_card_01.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #1 — The Echo-Chamber Microphone:** `99.4%` NGO/Commercial weight vs. `0.6%` Gallup/IMD in India `VA`; `62.9 pp` global P95 shift; `+0.63n` India equal-weight gain. |
| `wgi_card_02.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #2 — The Shrinking Margin of Error:** `+44%` to `+62%` correlated-error SE understatement across all 6 dimensions + `5.2%–11.5%` World Bank admitted LOCF compression. |
| `wgi_card_03.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #3 — The Aid Grant Cliff (MCC `FY12–FY27`):** `72.0%` (`89.3%` true) of `ConCor`-blocked rejections inside WGI’s `90%` noise band; `9` exact `0.000` failures; `FY26` escape hatch. |
| `wgi_card_04.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #4 — Two Notches of Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.80–2.18` notches median noise (`91%–95% ≥ 1.0n`; India `1.80–2.17n` around `BBB−`). |
| `wgi_card_05.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #5 — The `0–100` Scale-Swap Shock:** WGI 2026 dropped `pctrank`; `64.6%` of sovereigns shift `≥ 0.50n` (`35.9% ≥ 1.00n`) if substituted into Fitch’s `+0.079` formula. |
| `wgi_card_06.png` | `scripts/build_wgi_companion_suite.py` | **Flaw #6 — Rewriting History & The NGO Cluster Penalty:** India’s `2020` sign flip erased `85%` of its `2014–2023` gain; excluding correlated NGOs lifts India `+0.613n` (`BBB− → BBB`). |
