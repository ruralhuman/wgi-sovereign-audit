# End-to-End Replication & Verification Guide (WGI 2026 Sovereign Audit `v2.1.0`)

This runbook provides sequential, copy-paste instructions for developers, methodologists, and sovereign risk analysts to reproduce every CSV table, statistical test, dual-panel figure, public explainer, and publication PDF in **`wgi-sovereign-audit`** (`v2.1.0`).

> **Source Provenance:** For exact editions, official URLs, and scope of all audited World Bank WGI, U.S. MCC, and Fitch Ratings primary files, see [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md).

---

## Step 0 — Prerequisites & Environment Setup

* **Software:** Python `3.11+`, Git, `shasum` (macOS/Linux).
* **System libraries (macOS WeasyPrint):** If WeasyPrint reports missing shared libraries on macOS, install Cairo/Pango via Homebrew (`brew install pango cairo gdk-pixbuf libffi`). All pure data-audit and Matplotlib scripts run without WeasyPrint.
* **Runtime expectations:** Complete Phases 1–4 audit pipeline, all 6 charts, all 6 public explainer PNGs, and all 4 publication PDFs execute in under **90 seconds** on Apple Silicon.

```bash
git clone https://github.com/ruralhuman/wgi-sovereign-audit.git
cd wgi-sovereign-audit

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Step 1 — Assemble the Local Source Archive (`archive/`, Gitignored)

Raw third-party datasets and reference PDFs are kept out of Git history via `.gitignore` (see [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md) for download URLs):

```text
archive/
├── wgidataset_with_sourcedata-2026.xlsx        # World Bank WGI 2026 Release
├── wgiparameterestimates-2026.xlsx             # WGI 2026 UCM Parameters
├── wgidataset.dta                              # World Bank WGI 2024 Legacy Release
├── reproducibility-package/                    # WGI 2026 Official Reproducibility Package
├── mcc/
│   └── mcc-scorecard-lab-site/cards/
│       └── fy2012.json ... fy2027.json         # 16 U.S. MCC Country Scorecard Archives
└── reference-pdfs/
    ├── The Worldwide Governance Indicators 2025 Methodology Revision.pdf
    ├── The Worldwide Governance Indicators 2026 Methodology.pdf
    ├── Sovereign_Rating_Criteria_27April2026.pdf
    └── Interactive_SRM_Annual_Presentation_20250206.pdf
```

---

## Step 2 — Execute the Quantitative Audit Pipeline (Phases 1–3)

```bash
# Phase 1 & 2: Exact UCM Source-Weight Decomposition, Equal-Weight Illusion & Residual Covariance SEs
python3 scripts/wgi_phase1_source_decomposition.py
python3 scripts/wgi_phase1b_echo_chamber_and_drift.py
python3 scripts/wgi_phase2_exact_ucm_and_flaws.py
python3 scripts/wgi_phase2b_exact_fixes.py

# Phase 3A & 3B: Verified 16-Year MCC Grant Cliff (FY2012–FY2027) & Global Fitch SRM Audit (2025)
python3 scripts/wgi_phase3_complete_audit.py

# Phase 3C: Calibrated WGI 2024 -> WGI 2026 Vintage Shock (n=199) & India 2000–2025 Notches
python3 scripts/wgi_phase3c_global_vintage_shock.py
```

*(Note: `wgi_phase3_mcc_fragility.py` and `wgi_phase3b_fitch_srm_and_mcc26.py` are preserved in `scripts/` as intermediate diagnostic steps consolidated into `wgi_phase3_complete_audit.py`.)*

### Expected Quantitative Checkpoints

| Script | Primary Outputs (`outputs/`) | Verified Checksum |
| :--- | :--- | :--- |
| `wgi_phase1*.py` &amp; `wgi_phase2*.py` | `india_2025_source_weights_detail.csv`, `global_2025_ucm_vs_equal_weight_illusion.csv`, `india_2025_exact_counterfactuals.csv`, `residual_corr_*_2025.csv`, `india_2025_correlated_se_audit.csv` | India `2025` VA UCM weights: `73.91%` NGO, `25.50%` Commercial, `0.59%` Survey (`GWP 0.28% / +2.598`, `WCY 0.31% / +2.450`); Phase 5 Check 1 std implied-signal EW P95 `63.21 pp` (`VA r_pct = 0.632`, `r_est = 0.048`; pillar-balanced `r_pct = 0.611`), India `+8.05`–`+8.63 pp` (`+0.64–+0.68n`); Phase 5 Check 2 pure off-diag pos. SEs `VA 1.122×`, `PV 1.139×`, `GE 1.105×`, `RQ 1.083×`, `RL 1.206×`, `CC 1.105×` (L2O `0.781×–1.010×`; combined with LOCF `1.184×–1.287×`). |
| `wgi_phase3_complete_audit.py` | `mcc_fy2012_fy2027_verified_panel.csv`, `mcc_yearly_verified_summary.csv`, `fitch_srm_global_2025_audit.csv` | MCC: `1,377` CYs with SE; `625` decisive (`46.1%` / `288/625` pub 90% CI; `49.3%` / `308/625` at `1.105×`; `53.4%` / `334/625` at `1.220×` +LOCF); `150` rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` `<1 SE`; `114/150 = 76.0%` at `1.105×`; `121/150 = 80.7%` at `1.220×` +LOCF); `9` exact `0.000` failures; `FY26–27` rescues `11` &amp; `12`. Fitch (`n=206`, Phase 5 Check 3 direct empirical cross-dim error `r=0.181–0.509`): `90%` CI median `1.00n` (`52.4% ≥ 1n`) to `1.35n` (`77.2% ≥ 1n`; India `1.31–1.81n`); Scale-Swap `-0.78n` to `+1.80n` (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`). |
| `wgi_phase3c_global_vintage_shock.py` | `india_2025_fitch_counterfactual_notches.csv`, `fitch_srm_global_vintage_shock_2023.csv`, `fitch_srm_vintage_shock_by_region.csv`, `india_2000_2023_vintage_fitch_notches.csv` | Legacy pctrank calibration (`mid_nm1`): `MAE = 0.0298 pp`. Pure `2023` vintage (`n=199`): median `-0.017n`, `ECA +0.063n` vs. `EAP -0.143n` &amp; `South Asia -0.096n`. India `2014→2023` swing `-5.24 pp` (`-0.41n`); `2025` `No VDM +0.080n`, `No Trio +0.130n`, `No NGO +0.613n PE / +0.585n Global GE (n=200)`. |

---

## Step 3 — Regenerate Publication Charts, White Paper v2.1, Magazine Guide, &amp; Public Explainers

```bash
# 1. Regenerate all 6 dual-panel publication figures (Vector SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py

# 2. Rebuild Full White Paper v2.1 (Markdown + Print-Ready PDF)
python3 scripts/build_wgi_whitepaper_v2.py

# 3. Rebuild 6 Public Explainers (300-DPI PNG), 12-page Magazine Guide, 6-page Figure Explainers & Repo Docs
python3 scripts/build_wgi_companion_suite.py
```

---

## Step 4 — Cryptographic Checksum Verification

Verify all tracked scripts, CSV outputs, figures, public explainers, and documentation against `SHA256SUMS.txt`:

```bash
shasum -a 256 -c SHA256SUMS.txt
```

If you downloaded the compiled PDF bundle from [GitHub Release `v2.1.0`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.1.0) into `./releases/`, verify all four PDFs with:

```bash
cd releases && shasum -a 256 -c RELEASE_SHA256SUMS.txt
```

---

## Known Edge Cases &amp; Troubleshooting

1. **MCC `FY2026–FY2027` Schema Overhaul:** MCC expanded scorecards from `20 → 22` indicators and renamed `concor_pass → ctrlofcorrandacct` and `democratic_rights → personal_freedom`. `wgi_phase3_complete_audit.py` explicitly maps both schemas so `FY2012–FY2027` stays seamless.
2. **Legacy WGI Percentile Formula (`mid_nm1`):** WGI 2026 dropped `pctrank`. Recomputing empirical ranks via `100 * (below + 0.5*(equal - 1)) / (n - 1)` reproduces WGI 2024’s published `pctrank` to `MAE = 0.0298 pp` (`~0.002` Fitch notches).
3. **Acrobat Font Extraction Safety:** Both `build_wgi_whitepaper_v2.py` and `build_wgi_companion_suite.py` enforce a strict `DejaVu Sans` / `DejaVu Serif` / `DejaVu Sans Mono` CSS stack with HTML `<sub>`/`<sup>` instead of combining Unicode subscripts, preventing macOS/Acrobat embedded-font fallback errors.


## Phase 5 Robustness & `v2.1.0` Full Rebuild

```bash
python3 scripts/wgi_phase5_robustness_checks.py
python3 scripts/wgi_v21_full_rebuild.py
```

### Rebuild the 18-Page Plain-English Illustrated Guide (*The Wobbling Yardstick*, World Bank Blue Edition)

```bash
python3 scripts/build_wgi_illustrated_guide.py \
  --front-cover figures/wgi_cover_front_wb_blue.jpg \
  --back-cover figures/wgi_cover_back_wb_blue.jpg \
  --save-html
```

- **Output PDF:** `releases/The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide_mutursprache-v2.1.pdf` (**18 pages**, 13 bespoke 220-DPI institutional-blue charts, zero private paths or `file://` URIs verified via `pypdf`).
- **HTML Preview:** `docs/The_Wobbling_Yardstick_WGI_2026_Illustrated_Guide.html`

### Optional Cross-Study Synthesis (Tests 1–3, `v2.1.1`)

```bash
python3 scripts/meta_audit_tests_1_to_3.py --workspace .. --out-dir outputs/meta_cross_audit
```
