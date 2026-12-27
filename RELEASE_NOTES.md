# Release Notes — `v1.0.0` (WGI 2026 Sovereign Audit)

**Date:** December 27, 2026  
**Scope:** Complete reproducible data pipeline, verified CSV outputs, and 6-figure publication suite (`SVG` + `300-DPI PNG`).

## What's Included in `v1.0.0`
* **Phase 1 & 2 (WGI 2026 UCM Architecture & Correlated-Error Audit):**
  * Exact UCM weight decomposition across mutually exclusive source pillars (`NGO_Expert`, `Commercial_Expert`, `Survey`, `IO_Expert`) and global `UCM vs. Equal-Weight` rank shift tables.
  * Empirical off-diagonal UCM residual correlation matrices (`residual_corr_*_2025.csv`) and correlated-error SE inflation multipliers (`1.440×` to `1.617×`).
* **Phase 3A (MCC 16-Year Grant Cliff, `FY2012–FY2027`):**
  * Full-panel audit across `1,377` country-years properly handling MCC's `FY2026` schema overhaul (`20 → 22` indicators; `concor_pass → ctrlofcorrandacct`; `democratic_rights → personal_freedom`).
* **Phase 3B & 3C (Fitch SRM Transmission & Vintage Shock):**
  * Global 90% governance noise bands and `0–100` scale-swap distortion across `206` economies under Fitch's active April 27, 2026 criteria (`+0.079` notches/pct pt).
  * Calibrated `WGI 2024 → WGI 2026` pure vintage revision (`mid_nm1`, `MAE = 0.0298 pp`) across `199` economies plus India's `2000–2023` longitudinal reversal and `2025` exact counterfactual notch ladder.
* **Phase 4 (Publication Figure Suite):**
  * Six dual-panel figures (`fig01`–`fig06`) rendered in path-outlined vector `SVG` and `300-DPI PNG` using `DejaVu Sans` with zero missing glyphs or label collisions.

## Verification Checklist
- [x] All `scripts/` execute cleanly with zero warnings.
- [x] All `outputs/*.csv` verified against raw World Bank, MCC, and Fitch primary sources.
- [x] All 12 assets in `figures/` (`6 SVG + 6 PNG`) visually QA'd.
- [ ] White Paper Markdown/PDF manuscript (scheduled for `v1.1.0`).
- [ ] Visual Explainer Guide HTML/PDF (scheduled for `v1.1.0`).
