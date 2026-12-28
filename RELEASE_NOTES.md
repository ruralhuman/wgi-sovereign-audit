# WGI 2026 Sovereign Audit — `v2.1.0` (Phase 5 Econometric Robustness & Full Native Rebuild)

**Date:** December 28, 2026  
This release preserves `v2.0.0` as an immutable pre-erratum snapshot and ships **natively rebuilt `v2.1.0` PDFs, regenerated figures (`fig01`–`fig04`, `fig06`), updated WhatsApp cards (`wgi_card_01`–`06`), and synchronized project documentation** reflecting the complete Phase 5 econometric robustness suite.

## Summary of Calibrated Changes (`v2.0 → v2.1`)
* **Canonical Erratum:** [`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`](https://github.com/ruralhuman/wgi-sovereign-audit/blob/main/docs/ERRATUM_AND_ROBUSTNESS_v2.1.md) & `outputs/robustness_v21_summary.md`.
* **SE Inflation Decomposed (Check 2):** Retired `v2.0` `1.44×–1.62×` multipliers. Exact `2025` Bayesian MSE puts pure off-diagonal positive correlation at **`1.083×–1.206×`** (`+8.3%` to `+20.6%`; L2O-debiased `0.781×–1.010×`), or **`1.184×–1.287×`** combined with WGI’s admitted `5.2%–11.5%` LOCF compression (`CC = 1.220×`).
* **MCC Cascading Recalibration (Check 5):** Preserves assumption-free published-SE cliff (**`72.0%` / `108/150`** inside published `90%` CI; **`54.7%`** within `1 SE`; **9** exact `0.000` failures); retires `89.3%` (`1.578×`) in favor of **`1.105× off-diag bound`** (`1.105×` pure off-diag) and **`1.220× off-diag+LOCF bound`** (`1.220×` +LOCF).
* **Fitch SRM Direct Empirical Noise (Check 3):** Retired `v2.0` `1.80–2.18n` score-correlation proxy band. Direct empirical cross-dimension error correlation (`r = 0.181–0.509`) yields **`1.00n–1.35n`** median `90%` CI (**`52.4%–77.2% ≥ 1.00n`**; **`89.3%–95.6% ≥ 0.50n`**; **India `1.31n–1.81n`**).
* **Equal-Weight & Global General-Equilibrium Vindication (Checks 1 & 4):** Standardized implied-signal EW drops `VA` rank correlation to **`r_pct = 0.632`** (`P95 = 63.2 pp`; pillar-balanced `r_pct = 0.611`, `60.0 pp`) and lifts India **`+8.05` to `+8.63 pp` (`+0.64–+0.68n`)**. Global General-Equilibrium `No NGO` (`n = 200` move simultaneously) still lifts India **`+7.41 pp` (`+0.585n`)**, clearing Fitch’s `0.50n` cliff.
* **Native WeasyPrint PDF Rebuild:** Rebuilt all three `v2.1.pdf` assets directly from updated Markdown/HTML sources, fixing the malformed compressed Page-1 stream present in the earlier stamped `v2.1.0` draft upload.

---

# Release Notes — `v2.0.0` (WGI 2026 Sovereign Audit Complete Publication Suite)

**Date:** December 27, 2026  
**Scope:** Complete publication parity with the V-Dem Audit Trilogy (`v1.3.3`) — White Paper v2.0, Magazine-Style Visual Explainer Guide, Standalone Figure Explainers, 6 WhatsApp Infographic Cards, and full open-science replication governance.

## What’s New in `v2.0.0`
* **White Paper v2.0 (`docs/WGI_2026_Sovereign_Audit_White_Paper.md` &amp; `releases/WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf`):**
  * Expanded to 19 pages (~10,283 words) with direct engagement of World Bank’s December 2025 / September 2026 Methodology papers (PCA UCM, Section 5.2 equal-weight critique, Section 5.3 LOCF SE compression) and Fitch’s April 27, 2026 Master Criteria (`2020 → 2026` weight creep, Focus-16 sovereign table).
  * Fixed Acrobat font-extraction errors via strict `DejaVu` stack and HTML `<sub>`/`<sup>`, resolved v1.0 rating-scale typo (`7.50 = BBB`), and restored AI Transparency, CC BY-SA 4.0, and Replication Checksums.
* **12-Page Magazine Visual Explainer (`releases/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf`):**
  * Warm ivory/navy/terracotta editorial magazine designed for WhatsApp and mobile sharing, with Plain-English Analogies, “Ask This Question” prompts, India VA micro-spotlight, “You Can Say This / Do Not Say This” Reader Playbook, and Plain-English Glossary.
* **7-Page Standalone Figure Explainers (`docs/figure-explainers.md` &amp; `releases/WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf`):**
  * Non-expert chart-by-chart walkthroughs for Figures 1–6 with explicit denominators and caveats.
* **6 Programmatic WhatsApp Infographic Cards (`figures/wgi_card_01.png`–`06.png`):**
  * Crisp 300-DPI `STEP 1 / STEP 2 / STEP 3` summary plates matching V-Dem WP3 Appendix A cards.
* **Open-Science Governance Parity:** Added `LICENSE`, `REPLICATION.md`, `CITATION.cff`, `requirements.txt`, `SHA256SUMS.txt`, `docs/SOURCE_DOCUMENTS.md`, `figures/README.md`, and upgraded root `README.md` with badges, direct release links, and inline Visual Gallery.

* **Phase 5 Robustness Erratum (`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`):** Retires `v2.0` SE/Fitch bounds after exact `2025` MSE and cross-dimension error checks; preserves Check 1 and Check 4 findings.
