#!/usr/bin/env python3
"""
WGI 2026 Sovereign Audit — Post-Launch Consistency & V-Dem Parity Sync Script (v2.0.5)

Fixes every consistency error and missing governance file identified after publishing
https://github.com/ruralhuman/wgi-sovereign-audit (v2.0.0):
  1. Replaces stale 'Local Git repository (v1.1.x)' / 'Local Archive' labels in White Paper v2.0,
     Magazine Visual Guide, and Figure Explainers with the live public GitHub repo URL.
  2. Turns all PDF & RELEASE_SHA256SUMS.txt entries in README.md into direct clickable GitHub
     Release v2.0.0 download URLs, updates the Release badge, fixes Quick Start (git clone),
     syncs exact file counts (27 CSVs, 11 active scripts), and adds dedicated License & Attribution.
  3. Upgrades REPLICATION.md: replaces hardcoded local macOS path with git clone, documents all
     Phases 1-4 scripts sequentially, fixes '20-page' -> '19-page', and links docs/SOURCE_DOCUMENTS.md.
  4. Adds repository-code & keywords to CITATION.cff and url field to BibTeX entries.
  5. Writes root LICENSE (CC BY-SA 4.0) and docs/SOURCE_DOCUMENTS.md (primary source catalog).
  6. Removes obsolete v1.0 builder scripts/build_wgi_whitepaper_pdf.py if still present.

Usage:
    cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
    source .venv/bin/activate
    python3 scripts/sync_wgi_repo_v2.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(".")
REPO_URL = "https://github.com/ruralhuman/wgi-sovereign-audit"
REL_TAG = "v2.0.0"
REL_DL = f"{REPO_URL}/releases/download/{REL_TAG}"


def write_license_and_source_docs():
    lic_text = """Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)

Copyright (c) 2026 Ajay Kumar (mutursprache.de, ISSN 3056-6541)

This work—including all independent audit scripts, derived CSV verification tables,
publication figures, WhatsApp infographic cards, white paper manuscripts, and visual
explainer guides—is licensed under the Creative Commons Attribution-ShareAlike 4.0
International License.

To view a copy of the full legal code, visit:
  https://creativecommons.org/licenses/by-sa/4.0/legalcode

You are free to:
  * Share — copy and redistribute the material in any medium or format for any purpose.
  * Adapt — remix, transform, and build upon the material for any purpose.

Under the following terms:
  * Attribution — You must give appropriate credit to Ajay Kumar (2026, mutursprache.de,
    ISSN 3056-6541) and upstream primary data providers (World Bank WGI 2026 / CC BY 4.0,
    U.S. Millennium Challenge Corporation public scorecards, and Fitch Ratings published
    Sovereign Rating Criteria), provide a link to the license, and indicate if changes
    were made.
  * ShareAlike — If you remix, transform, or build upon the material, you must distribute
    your contributions under the same license (CC BY-SA 4.0) as the original.
  * No additional restrictions — You may not apply legal terms or technological measures
    that legally restrict others from doing anything the license permits.
"""
    (ROOT / "LICENSE").write_text(lic_text, encoding="utf-8")
    print("[OK] Wrote root LICENSE (CC BY-SA 4.0)")

    src_docs = f"""# Audited Primary Source Archives & Reference Documents

This catalog documents every third-party dataset, scorecard archive, and institutional methodology PDF audited locally in **`wgi-sovereign-audit`**. Raw third-party archives are kept outside Git tracking under `archive/` (excluded via `.gitignore`) to keep repository history lightweight and respect upstream redistribution boundaries.

---

## 1. World Bank Worldwide Governance Indicators (WGI)

| Artifact | Release / Date | Official Source | Role in Audit |
| :--- | :---: | :--- | :--- |
| `wgidataset_with_sourcedata-2026.xlsx` | WGI 2026 (Sep 2026; `2025` data) | [govindicators.org](https://www.govindicators.org) (CC BY 4.0) | Primary `2025` cross-section (`n = 206–215` economies, `35` sources); UCM weight decomposition, equal-weight rank audit, residual covariance (`Phase 1–2B`), and `0–100` Scale-Swap audit (`Phase 3B`). |
| `wgiparameterestimates-2026.xlsx` | WGI 2026 (Sep 2026) | [govindicators.org](https://www.govindicators.org) (CC BY 4.0) | Time-invariant PCA-estimated UCM parameters (`α_k`, `β_k`, `σ_k`) used for exact source-weight shares and India `2025` exact counterfactuals (`No VDM`, `No Trio`, `No NGO`). |
| `reproducibility-package/` | WGI 2026 (Sep 2026) | World Bank DECIG Policy Indicators Group | Official Stata/data reproducibility files used to cross-verify UCM equations, rescaling rules, and Section 5.2 equal-weight checks. |
| `wgidataset.dta` | WGI 2024 Legacy (`1996–2023`) | [govindicators.org](https://www.govindicators.org) (CC BY 4.0) | Legacy release containing published `pctrank` column; used to calibrate `mid_nm1` (`MAE = 0.0298 pp`), audit global `2023` vintage revisions (`n = 199`), and trace India’s `2000–2023` sign flip (`Phase 3C`). |
| *The Worldwide Governance Indicators: Methodology for Measuring Governance Using Perception Data* | Sep 2026 (C. N. Jiang, A. Jain, &amp; T. Romano) | World Bank Group (DECIG) | Primary methodology specification audited for Section 5.2 (equal-weight claim), Section 5.3 (`5.2%–11.5%` LOCF SE compression), and Annex 4 (`Eq. 9–10` independence assumption). |
| *The Worldwide Governance Indicators: Revised Methodology for Measuring Governance Using Perception Data* | Dec 2025 (C. N. Jiang, A. Jain, T. Romano, &amp; T. Boyce) | World Bank Group (DECIG) | Documents transition to time-invariant PCA parameters and linear `0–100` synthetic-bound rescaling (`Eq. 5`, p. 19). |

---

## 2. U.S. Millennium Challenge Corporation (MCC)

| Artifact | Release / Date | Official Source | Role in Audit |
| :--- | :---: | :--- | :--- |
| `mcc-scorecard-lab-site/cards/fy2012.json` – `fy2027.json` | 16 Fiscal Years (`FY2012–FY2027`) | [MCC Country Scorecards](https://www.mcc.gov/who-we-select/scorecards/) (U.S. Gov. Public Record) | Full 16-year longitudinal panel (`1,386` country-years; `1,377` with published WGI SEs; `625` decisive `ConCor` rulings; `150` `ConCor`-blocked rejections); includes `FY2026–FY2027` schema rewrite (`20 → 22` indicators, `ctrlofcorrandacct` escape hatch). |
| Millennium Challenge Act (`22 USC §7706`) | U.S. Statute | U.S. Code | Statutory legal basis for MCC’s Control of Corruption hard hurdle. |

---

## 3. Fitch Ratings Sovereign Credit Criteria

| Artifact | Effective Date | Official Source | Role in Audit |
| :--- | :---: | :--- | :--- |
| *Sovereign Rating Criteria — Master Criteria* | **27 April 2026** (active) | [Fitch Ratings](https://www.fitchratings.com/sovereigns) | Active 18-variable Sovereign Rating Model (SRM) weights (`WGI = 22.1%`, OLS coef `+0.079`, intercept `+4.877`, pp. 8, 27) and Qualitative Overlay (QO) reliance on WGI margins of error (p. 10). |
| *Sovereign Rating Criteria* (prior editions) | 15 Sep 2025 &amp; 27 Apr 2020 | Fitch Ratings | Documents six-year WGI weight creep inside Fitch’s SRM (`20.4%` / `+0.075` in 2020 → `22.1%` / `+0.079` in 2026). |
| *Interactive Sovereign Rating Model: Analytical Tool for Third Parties — Latest Annual Presentation* | 6 Feb 2025 (R. Shearman) | Fitch Ratings | Empirical SRM-to-final-rating distribution (`38%` exact match, `79%` within `±1` notch, `100%` within `±3` notches as of end-Dec 2024, p. 3). |

---

## 4. Open-Science Verification

Verify all derived CSV tables (`outputs/`), figures (`figures/`), scripts (`scripts/`), and documentation against [`../SHA256SUMS.txt`](../SHA256SUMS.txt):

```bash
shasum -a 256 -c SHA256SUMS.txt
```

Verify compiled PDFs downloaded from [GitHub Release `{REL_TAG}`]({REPO_URL}/releases/tag/{REL_TAG}) against [`RELEASE_SHA256SUMS.txt`]({REL_DL}/RELEASE_SHA256SUMS.txt):

```bash
cd releases && shasum -a 256 -c RELEASE_SHA256SUMS.txt
```
"""
    (ROOT / "docs" / "SOURCE_DOCUMENTS.md").write_text(src_docs, encoding="utf-8")
    print("[OK] Wrote docs/SOURCE_DOCUMENTS.md")


def patch_whitepaper_builder():
    p = ROOT / "scripts" / "build_wgi_whitepaper_v2.py"
    s = p.read_text(encoding="utf-8")

    s = s.replace(
        "Local Git repository `wgi-sovereign-audit` (`v1.1.x`; open Python scripts under `scripts/`, verified CSV tables under `outputs/`, vector/raster figures under `figures/`)",
        f"[{REPO_URL}]({REPO_URL}) (`{REL_TAG}`; open Python scripts under `scripts/`, `27` verified CSV tables under `outputs/`, vector/raster figures &amp; cards under `figures/`)"
    )

    if "github.com/ruralhuman/wgi-sovereign-audit" not in s[s.index("@report{Kumar2026WGI"):]:
        s = s.replace(
            "  date        = {2026-12-27},\n  note        =",
            f"  date        = {{2026-12-27}},\n  url         = {{{REPO_URL}}},\n  note        ="
        )

    s = s.replace("padding: 7pt 9pt;\n  margin: 7pt 0 10pt 0;", "padding: 5.5pt 8pt;\n  margin: 5pt 0 6pt 0;")

    p.write_text(s, encoding="utf-8")
    print("[OK] Patched scripts/build_wgi_whitepaper_v2.py with live GitHub URL & BibTeX url")


def patch_companion_suite():
    p = ROOT / "scripts" / "build_wgi_companion_suite.py"
    s = p.read_text(encoding="utf-8")

    # 1. Magazine Cover Page 1, Page 11, Page 12 -> live GitHub URL
    s = s.replace(
        "Local Archive: wgi-sovereign-audit &middot; <strong>CC BY-SA 4.0</strong>",
        "github.com/ruralhuman/wgi-sovereign-audit &middot; <strong>CC BY-SA 4.0</strong>"
    )
    s = s.replace(
        "(companion to <code>github.com/ruralhuman/vdem-v16-audit-india</code>).",
        "at <code>github.com/ruralhuman/wgi-sovereign-audit</code> (companion to <code>vdem-v16-audit-india</code>)."
    )
    s = s.replace(
        "wgi-sovereign-audit (v2.0)<br/>6 Charts &middot; 6 Cards &middot; Full Scripts",
        "github.com/ruralhuman/<br/>wgi-sovereign-audit (v2.0.0)"
    )

    # 2. Figure Explainers Page 1 metadata table -> add live repo link
    s = s.replace(
        '<tr><td><strong>Open License:</strong></td><td>Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)</td></tr>',
        f'<tr><td><strong>Replication Repo:</strong></td><td><code>{REPO_URL}</code> &middot; CC BY-SA 4.0</td></tr>'
    )

    # 3. Upgrade CITATION.cff block inside build_repo_docs()
    dq3 = '"' * 3
    cff_body = f"""cff-version: 1.2.0
message: "If you use this audit repository, scripts, white paper, or visual explainers, please cite it as below."
type: software
title: "WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs"
version: "2.0.0"
date-released: "2026-12-27"
license: "CC-BY-SA-4.0"
repository-code: "{REPO_URL}"
url: "https://mutursprache.de"
keywords:
  - "world-bank"
  - "wgi"
  - "governance-indicators"
  - "sovereign-credit"
  - "fitch-ratings"
  - "mcc"
  - "econometrics"
  - "india"
  - "open-science"
abstract: "Open-science forensic methodological audit of the World Bank Worldwide Governance Indicators (WGI 2026) Unobserved Components Model (UCM), correlated-error standard error understatement, 16-year U.S. MCC grant-eligibility fragility (FY2012-FY2027), Fitch Ratings Sovereign Rating Model transmission (April 27, 2026 Master Criteria), WGI 0-100 scale-swap distortion, and retroactive vintage drift across 206 economies."
authors:
  - family-names: "Kumar"
    given-names: "Ajay"
    address: "Münster"
    country: "DE"
identifiers:
  - type: other
    value: "ISSN 3056-6541"
    description: "mutursprache publication ISSN"
references:
  - type: report
    title: "From Perception Noise to Sovereign Credit & Aid Cliffs? A Forensic Methodological Audit of the World Bank Worldwide Governance Indicators (WGI 2026)"
    authors:
      - family-names: "Kumar"
        given-names: "Ajay"
    year: 2026
    url: "{REPO_URL}"
    license: "CC-BY-SA-4.0"
  - type: dataset
    title: "Worldwide Governance Indicators (WGI) 2026 Release & Reproducibility Package"
    authors:
      - name: "World Bank Group (DECIG)"
    year: 2026
    url: "https://www.govindicators.org"
"""
    s, n_cff = re.subn(r'cff = """[\s\S]*?"""', lambda m: f"cff = {dq3}{cff_body}{dq3}", s, count=1)
    assert n_cff == 1, "CITATION.cff block not found"

    # 4. Upgrade REPLICATION.md block inside build_repo_docs()
    repl_body = f"""# End-to-End Replication & Verification Guide (WGI 2026 Sovereign Audit `{REL_TAG}`)

This runbook provides sequential, copy-paste instructions for developers, methodologists, and sovereign risk analysts to reproduce every CSV table, statistical test, dual-panel figure, WhatsApp infographic card, and publication PDF in **`wgi-sovereign-audit`** (`{REL_TAG}`).

> **Source Provenance:** For exact editions, official URLs, and scope of all audited World Bank WGI, U.S. MCC, and Fitch Ratings primary files, see [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md).

---

## Step 0 — Prerequisites & Environment Setup

* **Software:** Python `3.11+`, Git, `shasum` (macOS/Linux).
* **System libraries (macOS WeasyPrint):** If WeasyPrint reports missing shared libraries on macOS, install Cairo/Pango via Homebrew (`brew install pango cairo gdk-pixbuf libffi`). All pure data-audit and Matplotlib scripts run without WeasyPrint.
* **Runtime expectations:** Complete Phases 1–4 audit pipeline, all 6 charts, all 6 WhatsApp PNG cards, and all 3 publication PDFs execute in under **90 seconds** on Apple Silicon.

```bash
git clone {REPO_URL}.git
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
| `wgi_phase1*.py` &amp; `wgi_phase2*.py` | `india_2025_source_weights_detail.csv`, `global_2025_ucm_vs_equal_weight_illusion.csv`, `india_2025_exact_counterfactuals.csv`, `residual_corr_*_2025.csv`, `india_2025_correlated_se_audit.csv` | India `2025` VA UCM weights: `73.91%` NGO, `25.50%` Commercial, `0.59%` Survey (`GWP 0.28% / +2.598`, `WCY 0.31% / +2.450`); global equal-weight P95 shift `62.91 pp` (`VA`, `r = 0.048`); India 6-dim equal-weight gain `+8.01 pp` (`+0.63n`); correlated-error SE multipliers `VA 1.617×`, `RL 1.608×`, `GE 1.594×`, `RQ 1.592×`, `CC 1.578×`, `PV 1.440×`. |
| `wgi_phase3_complete_audit.py` | `mcc_fy2012_fy2027_verified_panel.csv`, `mcc_yearly_verified_summary.csv`, `fitch_srm_global_2025_audit.csv` | MCC: `1,377` CYs with SE; `625` decisive (`45.9%` pub 90% CI / `63.7%` true); `150` rejections (`108/150 = 72.0%` pub 90% CI; `82/150 = 54.7%` `<1 SE`; `134/150 = 89.3%` true); `9` exact `0.000` failures; `FY26–27` rescues `11` &amp; `12`. Fitch (`n=206`, cross-dim `r=0.819`): true 90% CI median `1.80n` (`r=0.50`, `90.8% ≥ 1n`) to `2.18n` (`r=0.82`, `94.7% ≥ 1n`); Scale-Swap `-0.78n` to `+1.80n` (`64.6% ≥ 0.50n`, `35.9% ≥ 1.00n`). |
| `wgi_phase3c_global_vintage_shock.py` | `india_2025_fitch_counterfactual_notches.csv`, `fitch_srm_global_vintage_shock_2023.csv`, `fitch_srm_vintage_shock_by_region.csv`, `india_2000_2023_vintage_fitch_notches.csv` | Legacy pctrank calibration (`mid_nm1`): `MAE = 0.0298 pp`. Pure `2023` vintage (`n=199`): median `-0.017n`, `ECA +0.063n` vs. `EAP -0.143n` &amp; `South Asia -0.096n`. India `2014→2023` swing `-5.24 pp` (`-0.41n`); `2025` `No VDM +0.080n`, `No Trio +0.130n`, `No NGO +0.613n`. |

---

## Step 3 — Regenerate Publication Charts, White Paper v2.0, Magazine Guide, &amp; Cards

```bash
# 1. Regenerate all 6 dual-panel publication figures (Vector SVG + 300-DPI PNG)
python3 scripts/wgi_phase4_charts.py

# 2. Rebuild Full White Paper v2.0 (Markdown + 19-page Print-Ready PDF)
python3 scripts/build_wgi_whitepaper_v2.py

# 3. Rebuild 6 WhatsApp Cards (300-DPI PNG), 12-page Magazine Guide, 7-page Figure Explainers & Repo Docs
python3 scripts/build_wgi_companion_suite.py
```

---

## Step 4 — Cryptographic Checksum Verification

Verify all tracked scripts, CSV outputs, figures, WhatsApp cards, and documentation against `SHA256SUMS.txt`:

```bash
shasum -a 256 -c SHA256SUMS.txt
```

If you downloaded the compiled PDF bundle from [GitHub Release `{REL_TAG}`]({REPO_URL}/releases/tag/{REL_TAG}) into `./releases/`, verify all three PDFs with:

```bash
cd releases && shasum -a 256 -c RELEASE_SHA256SUMS.txt
```

---

## Known Edge Cases &amp; Troubleshooting

1. **MCC `FY2026–FY2027` Schema Overhaul:** MCC expanded scorecards from `20 → 22` indicators and renamed `concor_pass → ctrlofcorrandacct` and `democratic_rights → personal_freedom`. `wgi_phase3_complete_audit.py` explicitly maps both schemas so `FY2012–FY2027` stays seamless.
2. **Legacy WGI Percentile Formula (`mid_nm1`):** WGI 2026 dropped `pctrank`. Recomputing empirical ranks via `100 * (below + 0.5*(equal - 1)) / (n - 1)` reproduces WGI 2024’s published `pctrank` to `MAE = 0.0298 pp` (`~0.002` Fitch notches).
3. **Acrobat Font Extraction Safety:** Both `build_wgi_whitepaper_v2.py` and `build_wgi_companion_suite.py` enforce a strict `DejaVu Sans` / `DejaVu Serif` / `DejaVu Sans Mono` CSS stack with HTML `<sub>`/`<sup>` instead of combining Unicode subscripts, preventing macOS/Acrobat embedded-font fallback errors.
"""
    s, n_repl = re.subn(r'repl_md = """[\s\S]*?"""', lambda m: f"repl_md = {dq3}{repl_body}{dq3}", s, count=1)
    assert n_repl == 1, "REPLICATION.md block not found"

    # 5. Upgrade root README.md block inside build_repo_docs()
    readme_body = f"""# WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![ISSN](https://img.shields.io/badge/ISSN-3056--6541-blue.svg)](https://mutursprache.de)
[![Release](https://img.shields.io/badge/Release-{REL_TAG}-18345c.svg)]({REPO_URL}/releases/tag/{REL_TAG})

Open-science replication repository for the forensic methodological audit of the **World Bank Worldwide Governance Indicators (WGI 2026)** Unobserved Components Model (UCM), its correlated-error standard error understatement, and its downstream transmission into **U.S. Millennium Challenge Corporation (MCC)** grant eligibility (`FY2012–FY2027`) and **Fitch Ratings’ Sovereign Rating Model (SRM)** (`April 27, 2026` Master Criteria), accompanied by a full stress test on the **Republic of India (`IND`)**. Companion to the [V-Dem Forensic Methodological Audit Trilogy](https://github.com/ruralhuman/vdem-v16-audit-india).

---

## Published White Paper & Companion Suite (`{REL_TAG}`)

All three publication PDFs and their cryptographic checksum manifest (`RELEASE_SHA256SUMS.txt`) are bundled under GitHub Release **[`{REL_TAG}`]({REPO_URL}/releases/tag/{REL_TAG})** (PDF binaries are kept out of Git history via `.gitignore`):

| Document | Audience &amp; Scope | Release PDF (`{REL_TAG}`) | Markdown / Source Companion |
| :--- | :--- | :--- | :--- |
| **Full White Paper (v2.0)** | Subject-matter experts, sovereign risk &amp; aid analysts (19 pages, 6 figures, 11 tables) | [`WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf`]({REL_DL}/WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf) | [`docs/WGI_2026_Sovereign_Audit_White_Paper.md`](./docs/WGI_2026_Sovereign_Audit_White_Paper.md) |
| **Visual Explainer Magazine** | WhatsApp, mobile &amp; general readers (12 pages, analogies, Reader Playbook &amp; glossary) | [`WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf`]({REL_DL}/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf) | [`docs/WGI_2026_Visual_Explainer_Magazine.html`](./docs/WGI_2026_Visual_Explainer_Magazine.html) |
| **Figure Explainers Companion** | Non-expert chart-by-chart walkthrough for Figures 1–6 (7 pages, reading caveats) | [`WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf`]({REL_DL}/WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf) | [`docs/figure-explainers.md`](./docs/figure-explainers.md) |
| **WhatsApp Infographic Cards** | 6 standalone 300-DPI shareable summary cards (`wgi_card_01.png`–`06.png`) | [`figures/README.md`](./figures/README.md) | [`scripts/build_wgi_companion_suite.py`](./scripts/build_wgi_companion_suite.py) |

* **Release Checksums:** Download [`RELEASE_SHA256SUMS.txt`]({REL_DL}/RELEASE_SHA256SUMS.txt) and verify locally with `shasum -a 256 -c RELEASE_SHA256SUMS.txt` (see [`RELEASE_NOTES.md`](./RELEASE_NOTES.md) for the full changelog and [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md) for primary archive provenance).

---

## Six Verified Headline Findings

| # | Structural Flaw | Scope | Verified Quantitative Evidence |
| :---: | :--- | :--- | :--- |
| **1** | **Equal-Weight Illusion &amp; Expert Concentration** | WGI 2026 (`2025`, `n = 208–215`) | In India `VA`, NGOs (`73.9%`) + Commercial (`25.5%`) hold **`99.4%`** of UCM weight vs. **`0.6%`** for Gallup &amp; IMD surveys (`+2.52` signal). Equal weights shift global P95 ranks up to **`62.9 pp`** (`VA`, `r = 0.05`) and lift India **`+8.01 pp` (`+0.63n`)**. |
| **2** | **Correlated-Error SE Understatement** | UCM Residuals (`2025`, 6 dims) | Positive residual covariance inflates true SEs by **`+44.0%` (`PV`) to `+61.7%` (`VA`)** (`1.44×–1.62×`; `CC = 1.578×`)—on top of `5.2%–11.5%` LOCF compression admitted by WGI 2026 (p. 20). |
| **3** | **16-Year MCC Grant Cliff** | `FY2012–FY2027` (`n = 1,377`, `625` decisive) | **`72.0%` (`108/150`)** of `ConCor`-blocked rejections sat inside WGI’s published `90%` CI (`54.7%` `< 1.0 SE`); **`89.3%` (`134/150`)** inside true correlated-error `90%` CI; **9** failed at exact `0.000`. |
| **4** | **Fitch SRM Rating-Notch Noise** | `206` sovereigns (`27 Apr 2026` coef `+0.079`) | WGI is Fitch’s **`#1` variable (`22.1%` wt., `2.40×` Gross Debt)**. With cross-dim `r = 0.819`, true `90%` noise spans **`1.80–2.18` notches** median (**`90.8%–94.7% ≥ 1.0n`**; India: **`1.80–2.17n`** around `BBB−`). |
| **5** | **WGI 2026 Scale-Swap Shock** | `0–100` score vs. `pctrank` (`n = 206`) | WGI 2026 dropped `pctrank` from its default workbook while Fitch still specifies percentile ranks. Substituting scales shifts **`64.6%` (`133/206`)** by `≥ 0.50n` and **`35.9%` (`74/206`)** by `≥ 1.00n` (`-0.78n` to `+1.80n`). |
| **6** | **Vintage Reversal &amp; NGO Cluster Drag** | `WGI 2024 → 2026` (`n = 199`) &amp; India (`2000–2025`) | Pure `2023` median is `-0.017n`, but regional means diverge (`ECA +0.063n` vs. `EAP -0.143n`, `South Asia -0.096n`). For India, a **2020 sign flip** erases **`85%`** of its `2014–2023` gain (`-0.41n`), while removing correlated NGOs in `2025` lifts India **`+7.76 pp` (`+0.613n`)**. |

---

## Quick Start

> **Full Developer Runbook:** See **[`REPLICATION.md`](./REPLICATION.md)** for the local `archive/` layout, exact verification checkpoints across Phases 1–4, and SHA-256 commands.

```bash
git clone {REPO_URL}.git
cd wgi-sovereign-audit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Phases 1–3 Quantitative Audits (requires primary archives under archive/)
python3 scripts/wgi_phase1_source_decomposition.py
python3 scripts/wgi_phase1b_echo_chamber_and_drift.py
python3 scripts/wgi_phase2_exact_ucm_and_flaws.py
python3 scripts/wgi_phase2b_exact_fixes.py
python3 scripts/wgi_phase3_complete_audit.py
python3 scripts/wgi_phase3c_global_vintage_shock.py

# 2. Publication Figures, White Paper v2.0, Magazine Guide, Figure Explainers & WhatsApp Cards
python3 scripts/wgi_phase4_charts.py
python3 scripts/build_wgi_whitepaper_v2.py
python3 scripts/build_wgi_companion_suite.py
```

---

## Visual Gallery (Six Shareable Public-Explainer Cards)

For chart-by-chart walkthroughs of the six dual-panel quantitative figures (`fig01`–`fig06`), see [`docs/figure-explainers.md`](./docs/figure-explainers.md) and [`figures/README.md`](./figures/README.md).

| Infographic Card | Flaw &amp; Headline Takeaway |
| :--- | :--- |
| ![Flaw 01](figures/wgi_card_01.png) | **Flaw #1 — The Echo-Chamber Microphone:** `99.4%` NGO/Commercial vs. `0.6%` Gallup/IMD in India `VA`; `62.9 pp` global P95 equal-weight shift (`r = 0.05`); `+0.63n` India gain. |
| ![Flaw 02](figures/wgi_card_02.png) | **Flaw #2 — The Shrinking Margin of Error:** Off-diagonal residual correlations inflate true SEs by `+44.0%` to `+61.7%` (`1.44×–1.62×`), compounding `5.2%–11.5%` LOCF compression. |
| ![Flaw 03](figures/wgi_card_03.png) | **Flaw #3 — The Aid Grant Cliff (MCC `FY12–FY27`):** `72.0%` (`108/150`) of `ConCor`-blocked rejections sat inside published `90%` CI (`89.3%` true); `9` exact `0.000` failures. |
| ![Flaw 04](figures/wgi_card_04.png) | **Flaw #4 — Two Notches of Noise in Fitch’s `#1` Input:** `22.1%` SRM weight (`2.40×` Gross Debt); `1.80–2.18` notches median noise (`90.8%–94.7% ≥ 1.0n`; India `1.80–2.17n`). |
| ![Flaw 05](figures/wgi_card_05.png) | **Flaw #5 — The `0–100` Scale-Swap Shock:** Swapping WGI 2026’s `0–100` score into Fitch’s percentile equation shifts `64.6%` of sovereigns `≥ 0.50n` (`-0.78n` to `+1.80n`). |
| ![Flaw 06](figures/wgi_card_06.png) | **Flaw #6 — Rewriting History &amp; The NGO Cluster Penalty:** India’s `2020` sign flip erased `85%` of its `2014–2023` gain; excluding correlated NGOs lifts India `+0.613n` (`BBB− → BBB`). |

---

## Repository Structure

```text
wgi-sovereign-audit/
├── README.md                                        # Overview, release links, findings & Visual Gallery
├── LICENSE                                          # CC BY-SA 4.0 license notice
├── CITATION.cff                                     # Machine-readable citation manifest (v2.0.0)
├── REPLICATION.md                                   # Sequential Phases 1–4 runbook & checkpoints
├── RELEASE_NOTES.md                                 # Versioned release changelog
├── SHA256SUMS.txt                                   # Tracked-artifact SHA-256 checksum manifest
├── requirements.txt                                 # Python dependencies
├── .gitignore                                       # Excludes .venv/, archive/, downloads/, releases/
├── docs/
│   ├── WGI_2026_Sovereign_Audit_White_Paper.md      # Complete White Paper v2.0 manuscript (19 pp PDF)
│   ├── WGI_2026_Visual_Explainer_Magazine.html      # 12-page Magazine Visual Guide HTML source
│   ├── figure-explainers.md                         # Non-expert walkthroughs for Figures 1–6
│   └── SOURCE_DOCUMENTS.md                          # Provenance catalog of audited WGI, MCC & Fitch files
├── scripts/
│   ├── wgi_phase1_source_decomposition.py           # Phase 1: Exact UCM source-weight decomposition
│   ├── wgi_phase1b_echo_chamber_and_drift.py        # Phase 1B: Echo-chamber & early drift diagnostics
│   ├── wgi_phase2_exact_ucm_and_flaws.py            # Phase 2A: Equal-weight rank audit & counterfactuals
│   ├── wgi_phase2b_exact_fixes.py                   # Phase 2B: Off-diagonal residual covariance & true SEs
│   ├── wgi_phase3_mcc_fragility.py                  # Phase 3 (diagnostic): Initial MCC scorecard parser
│   ├── wgi_phase3b_fitch_srm_and_mcc26.py           # Phase 3B (diagnostic): FY2026 MCC schema & Fitch SRM
│   ├── wgi_phase3_complete_audit.py                 # Phase 3A/3B: Consolidated FY12–FY27 MCC & Fitch SRM
│   ├── wgi_phase3c_global_vintage_shock.py          # Phase 3C: Calibrated WGI 2024->2026 vintage & India
│   ├── wgi_phase4_charts.py                         # Phase 4: 6 dual-panel figures (SVG + 300-DPI PNG)
│   ├── build_wgi_whitepaper_v2.py                   # White Paper v2.0 Markdown + 19-page PDF builder
│   └── build_wgi_companion_suite.py                 # 6 WhatsApp cards, Magazine Guide, Explainers & Docs
├── outputs/                                         # 27 verified CSV audit tables (Phases 1–3)
└── figures/
    ├── README.md                                    # Figure & card provenance catalog
    ├── fig01_*.{{svg,png}} ... fig06_*.{{svg,png}}  # 6 dual-panel quantitative figures
    └── wgi_card_01.png ... wgi_card_06.png          # 6 shareable 300-DPI WhatsApp infographic cards
```

> Raw third-party datasets (`archive/`) and compiled PDF binaries (`releases/`) are excluded from Git tracking via `.gitignore`; all compiled PDFs are distributed directly via [GitHub Releases (`{REL_TAG}`)]({REPO_URL}/releases/tag/{REL_TAG}).

---

## AI Transparency &amp; Citation

This audit pipeline, white paper, and visual explainers were directed, executed locally against official primary archives, and verified by **Ajay Kumar** using **Google Gemini** (2026).

```bibtex
@report{{Kumar2026WGISovereignAudit,
  author      = {{Kumar, Ajay}},
  title       = {{From Perception Noise to Sovereign Credit \\& Aid Cliffs?
                 A Forensic Methodological Audit of the World Bank Worldwide
                 Governance Indicators (WGI 2026)}},
  type        = {{Open-Science Audit White Paper (v2.0)}},
  institution = {{mutursprache}},
  issn        = {{3056-6541}},
  date        = {{2026-12-27}},
  url         = {{{REPO_URL}}},
  note        = {{Audits WGI 2026 UCM, correlated-error SEs, 16-year MCC grant
                 cliffs (FY2012--FY2027), and Fitch Ratings April 2026 SRM;
                 licensed under CC BY-SA 4.0}}
}}
```

---

## License &amp; Attribution

Licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** (see [`LICENSE`](./LICENSE)). When adapting or redistributing derivative works, attribute the World Bank WGI team (Jiang, Jain, Romano, et al., 2025, 2026; Kaufmann, Kraay, &amp; Mastruzzi, 2011; CC BY 4.0), U.S. MCC public scorecards, Fitch Ratings (2025, 2026), and Ajay Kumar (2026d, *mutursprache*, ISSN 3056-6541), note modifications, and retain the CC BY-SA 4.0 license.
"""
    s, n_rm = re.subn(r'root_readme = """[\s\S]*?"""', lambda m: f"root_readme = {dq3}{readme_body}{dq3}", s, count=1)
    assert n_rm == 1, "README.md block not found"

    p.write_text(s, encoding="utf-8")
    print("[OK] Patched scripts/build_wgi_companion_suite.py with full GitHub links, CITATION.cff, REPLICATION.md & README.md")


def main():
    write_license_and_source_docs()
    patch_whitepaper_builder()
    patch_companion_suite()

    old_v1 = ROOT / "scripts" / "build_wgi_whitepaper_pdf.py"
    if old_v1.exists():
        old_v1.unlink()
        print("[OK] Removed obsolete v1.0 builder: scripts/build_wgi_whitepaper_pdf.py")

    print("\n[DONE] Ready to run build_wgi_whitepaper_v2.py and build_wgi_companion_suite.py!")


if __name__ == "__main__":
    main()
