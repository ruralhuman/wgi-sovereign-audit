# Cross-Audit Errata & Update Patch Note (v2.1.1)
**Repository:** `ruralhuman/wgi-sovereign-audit`  
**Series:** WGI 2026 Sovereign Audit (White Paper v2.1, Illustrated Guide, Magazine & Figure Explainers)  
**Publisher:** *mutursprache* (`mutursprache.de`, ISSN 3056-6541) — CC BY-SA 4.0  
**Date:** December 29, 2026

This patch note adds three verified cross-study empirical findings from our companion **V-Dem Trilogy** (`ruralhuman/vdem-v16-audit-india`) and **Grier & Grier (2026) Re-Audit** (`ruralhuman/grier-2026-india-audit`), inserts the World Bank's verbatim WGI 2026 Usage Advisory, and logs minor WeasyPrint typographic fixes for release `v2.1.1`.

---

## 1. Substantive Cross-Audit Upgrades

### A. Official World Bank WGI 2026 Usage Advisory (Insert in Sec. 1 & Table 10.1 Row 2)
The official World Bank WGI 2026 portal (`worldbank.org/en/publication/worldwide-governance-indicators`) publishes an explicit Usage Advisory warning:
> *"Consequently, the WGI are intended strictly for research, policy analysis, and government reflection. They should not serve as definitive criteria for credit ratings, investment risk, or other critical financial decisions."*

Contrasting this verbatim World Bank disclaimer directly against Fitch Ratings' active April 27, 2026 Sovereign Rating Model—where WGI is the **#1 single variable (`22.1%` weight, `+0.079` notches/pct pt, `2.40x` Gross Government Debt)**—makes Institutional Defense #1 and #2 in Table 10.1 airtight.

### B. New Finding: The Mega-Federation Credit Penalty (`-0.956` Fitch Notches per 100x Population)
Extending the HC3 robust OLS population-scale test from V-Dem WP I (`log10 Pop`, controlling for `log10 GDP/capita` and 6-region fixed effects) into WGI 2026 and Fitch's active SRM (`scripts/meta_audit_tests_1_to_3.py`, `outputs/meta_cross_audit/`, `n = 171` matched sovereigns) reveals that large polities pay a steep, statistically significant governance penalty in sovereign credit math:
* **Official WGI 2026 Composite Estimate (`n = 171`):** `b = -0.2039` (`SE = 0.0508`, `partial r = -0.290`, `p = 0.00006`); among competitive regimes (`EDI >= 0.35`, `n = 107`), `partial r = -0.383` (`p = 0.00079`).
* **Official WGI 2026 Percentile Rank (`n = 171`):** `b = -6.050 pp` per 10x population (`partial r = -0.297`, `p = 0.000070`) -> **`-12.10 pp` per 100x population jump** (`-10.91 pp` in competitive regimes, `n = 107`, `p = 0.00058`).
* **Official Fitch SRM Governance Notches (`n = 171`):** `b = -0.4780` notches per 10x population -> **`-0.956` full credit rating notches per 100x population jump** (`-0.862` notches among competitive regimes, `n = 107`, `p = 0.00058`).
* **NGO Cluster Share (`Global GE No-NGO`, `n = 171`):** Removing NGO sources globally reduces the 100x population penalty from `-0.956` notches to **`-0.763` notches** (`b = -0.3816`, `partial r = -0.243`, `p = 0.0013`), proving that **20.2% (`-0.193` notches)** of the mega-country credit drag enters through the NGO cluster while `-0.763` notches persists across commercial risk desks and surveys.

### C. Upstream V-Dem Coder Fragility Directly Widens Fitch Sovereign Credit Noise (`n = 171`)
Linking WGI Phase 5 Check 3 (`robustness_check3_fitch_srm_empirical_noise.csv`) to V-Dem v16 coder forensics (`n = 171` matched sovereigns) proves that Fitch's `1.00–1.81`-notch empirical governance blur is systematically driven by upstream expert-panel polarization and IRT weight concentration:
* **V-Dem Posterior Uncertainty (`v2x_polyarchy_sd`):** Spearman `rho = +0.4608` (`p < 0.000001`, HC3 OLS controlling for GDP/cap & Pop `p < 0.000001`) with `ci90_emp_full_pos` (`rho = +0.4133` with `ci90_emp_same_provider`).
* **V-Dem Raw Inter-Coder SD (`raw_sd`):** `rho = +0.2617` (`p = 0.00055`, HC3 OLS `p = 0.000001`).
* **V-Dem IRT Weight Ratio (`max_min_beta_ratio`):** `rho = +0.2552` (`p = 0.00079`, HC3 OLS `p = 0.000005`).
* **V-Dem Kish Effective Sample Retention (`neff_ratio`):** `rho = -0.1823` (`p = 0.0170`, HC3 OLS `p = 0.0020`).
* **V-Dem-to-WGI Vintage Comovement (`n = 171`):** V-Dem `v16 - v10` retroactive drift correlates positively with WGI's 2023 vintage shift (`rho = +0.1697`, `p = 0.0273`; Pearson `r = +0.1664`, `p = 0.0311`).

### D. Dissecting WJP Inside WGI & Linking the "Wrong-Gauge Taxonomy"
* **WJP Sub-Factor Split Screen (Sec. 4.2):** WJP is the #1 single weighted source in India's 2025 VA (`18.03%`), RL (`28.6%`), and CC (`19.4%`). Our Grier re-audit of **WJP 2026** (`18/18` emerging-market peers) shows India *outperforming* peers on Audit/Review (`+0.0739`), Executive Corruption (`+0.0676`), Absence of Corruption (`+0.0335`), and Civil Justice (`+0.0296`) while lagging on Criminal Justice (`-0.0558`) and Judicial Checks (`-0.0596`)—demonstrating how WGI's compression turns a split institutional reality into a blunt `-0.49` RL / `-0.60` CC drag.
* **Wrong-Gauge Cross-Link (Sec. 7.3):** Pair WGI 2026's **Scale-Swap Shock** (`0–100` absolute score substituted into Fitch's `+0.079` percentile-rank SRM) with Grier & Grier's **PWT 11.0 `rgdpe` vs. `rgdpna` misuse** as two instances of the same econometric failure mode: feeding a metric calibrated for one scale/purpose into a downstream rule built for another.

---

## 2. Minor WeasyPrint & Formatting Fixes (`v2.1 -> v2.1.1`)

| File | Location | Typographic Glitch | Patched Replacement |
| :--- | :--- | :--- | :--- |
| `WGI_2026_Sovereign_Audit_mutursprache-v2.1.pdf` | p. 2 (Abstract), p. 19 | Arrow dropped in `BBB- BBB` and `0.781x-1.010` spacing. | Use explicit HTML entity `BBB&minus; &rarr; BBB` and `&times;` spacing. |
| `WGI_2026_Sovereign_Audit_mutursprache-v2.1.pdf` | p. 6, p. 10 | Inline math equations (`y_ck = ...`, `w_c^T Sigma w_c`) show broken glyph fallback (`...`). | Render equations in clean styled `<span class="math">` HTML spans with UTF-8 `&Sigma;`, `&sigma;`, `&epsilon;`, `&beta;`. |
| `WGI_2026_Visual_Explainer_Magazine` | p. 11 | Glossary line-wrap glitch splits `0.50` from `-Notch Rounding Cliff`. | Add `white-space: nowrap;` on the glossary term column (`0.50-Notch Rounding Cliff`). |
| `The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide` | p. 4 | System split text reads `(+8.42)` OCR/font glitch on commercial risk desk average (`+0.42`). | Verify source HTML reads `+0.42` cleanly in body font. |
