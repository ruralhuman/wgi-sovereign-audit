# End-to-End Replication & Verification Guide (WGI 2026 Sovereign Audit v2.0)

This runbook provides sequential, copy-paste instructions for developers, methodologists, and sovereign risk analysts to reproduce every CSV table, statistical test, dual-panel figure, WhatsApp infographic card, and publication PDF in `wgi-sovereign-audit` (`v2.0.0`).

---

## Step 0 — Prerequisites & Environment Setup

* **Software:** Python `3.11+`, Git, `shasum` (macOS/Linux).
* **System libraries (macOS WeasyPrint):** If WeasyPrint reports missing shared libraries on macOS, install Cairo/Pango via Homebrew (`brew install pango cairo gdk-pixbuf libffi`). All pure data-audit and Matplotlib scripts run without WeasyPrint.
* **Runtime expectations:** Complete Phases 3–4 data pipeline + figures + all 3 publication PDFs + 6 PNG cards execute in under **60 seconds** on Apple Silicon.

```bash
cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Step 1 — Assemble the Local Source Archive (`archive/`, Gitignored)

Raw third-party datasets and reference PDFs are kept out of Git history via `.gitignore`:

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

## Step 2 — Execute the Quantitative Audit Pipeline (Phases 3A–3C)

```bash
# Phase 3A & 3B: Verified 16-Year MCC Grant Cliff (FY2012–FY2027) & Global Fitch SRM Audit (2025)
python3 scripts/wgi_phase3_complete_audit.py

# Phase 3C: Calibrated WGI 2024 -> WGI 2026 Vintage Shock (n=199) & India 2000–2025 Notches
python3 scripts/wgi_phase3c_global_vintage_shock.py
```

### Expected Quantitative Checkpoints

| Script | Primary Outputs (`outputs/`) | Verified Checksum |
| :--- | :--- | :--- |
| `wgi_phase3_complete_audit.py` | `mcc_fy2012_fy2027_verified_panel.csv`, `mcc_yearly_verified_summary.csv`, `fitch_srm_global_2025_audit.csv` | MCC: `1,377` CYs with SE; `625` decisive (`45.9%` pub 90% CI / `63.7%` true); `150` rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` `<1 SE`; `134/150 = 89.3%` true); `FY26–27` mismatches `11` & `12`. Fitch (`n=206`, cross-dim `r=0.819`): true 90% CI median `1.80n` (`r=0.50`, `90.8% ≥ 1n`) to `2.18n` (`r=0.82`, `94.7% ≥ 1n`); Scale-Swap `-0.78n` to `+1.80n` (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`). |
| `wgi_phase3c_global_vintage_shock.py` | `india_2025_fitch_counterfactual_notches.csv`, `fitch_srm_global_vintage_shock_2023.csv`, `fitch_srm_vintage_shock_by_region.csv`, `india_2000_2023_vintage_fitch_notches.csv` | Legacy pctrank calibration (`mid_nm1`): `MAE = 0.0298 pp`. Pure `2023` vintage (`n=199`): median `-0.017n`, `ECA +0.063n` vs. `EAP -0.143n` & `South Asia -0.096n`. India `2014→2023` swing `-5.24 pp` (`-0.41n`); `2025` `No VDM +0.080n`, `No Trio +0.130n`, `No NGO +0.613n`. |

---

## Step 3 — Regenerate Publication Charts, White Paper v2.0, Magazine Guide, & Cards

```bash
# 1. Regenerate all 6 dual-panel publication figures (Vector SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py

# 2. Rebuild Full White Paper v2.0 (Markdown + 20-page Print-Ready PDF)
python3 scripts/build_wgi_whitepaper_v2.py

# 3. Rebuild 6 WhatsApp Cards (300-DPI PNG), 12-page Magazine Guide, 7-page Figure Explainers & Repo Docs
python3 scripts/build_wgi_companion_suite.py
```

---

## Step 4 — Generate Cryptographic SHA-256 Checksum Manifests

```bash
# Tracked repository artifacts
find scripts outputs figures docs README.md RELEASE_NOTES.md REPLICATION.md CITATION.cff requirements.txt -type f ! -name '.DS_Store' | sort | xargs shasum -a 256 > SHA256SUMS.txt

# Compiled release PDFs (kept in releases/, excluded from Git via .gitignore)
(cd releases && shasum -a 256 *.pdf > RELEASE_SHA256SUMS.txt)
shasum -a 256 -c SHA256SUMS.txt
```

---

## Known Edge Cases & Troubleshooting

1. **MCC `FY2026–FY2027` Schema Overhaul:** MCC expanded scorecards from `20 → 22` indicators and renamed `concor_pass → ctrlofcorrandacct` and `democratic_rights → personal_freedom`. `wgi_phase3_complete_audit.py` explicitly maps both schemas so `FY2012–FY2027` stays seamless.
2. **Legacy WGI Percentile Formula (`mid_nm1`):** WGI 2026 dropped `pctrank`. Recomputing empirical ranks via `100 * (below + 0.5*(equal - 1)) / (n - 1)` reproduces WGI 2024’s published `pctrank` to `MAE = 0.0298 pp` (`~0.002` Fitch notches).
3. **Acrobat Font Extraction Safety:** Both `build_wgi_whitepaper_v2.py` and `build_wgi_companion_suite.py` enforce a strict `DejaVu Sans` / `DejaVu Serif` / `DejaVu Sans Mono` CSS stack with HTML `<sub>`/`<sup>` instead of combining Unicode subscripts, preventing macOS/Acrobat embedded-font fallback errors.
