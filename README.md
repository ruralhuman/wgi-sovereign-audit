# WGI 2026 Sovereign Audit: From Perception Noise to Sovereign Credit & Aid Cliffs

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![ISSN](https://img.shields.io/badge/ISSN-3056--6541-blue.svg)](https://mutursprache.de)
[![Release](https://img.shields.io/badge/Release-v2.0.0-18345c.svg)](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0)

Open-science replication repository for the forensic methodological audit of the **World Bank Worldwide Governance Indicators (WGI 2026)** Unobserved Components Model (UCM), its correlated-error standard error understatement, and its downstream transmission into **U.S. Millennium Challenge Corporation (MCC)** grant eligibility (`FY2012–FY2027`) and **Fitch Ratings’ Sovereign Rating Model (SRM)** (`April 27, 2026` Master Criteria), accompanied by a full stress test on the **Republic of India (`IND`)**. Companion to the [V-Dem Forensic Methodological Audit Trilogy](https://github.com/ruralhuman/vdem-v16-audit-india).

---

## Published White Paper & Companion Suite (`v2.0.0`)

All three publication PDFs and their cryptographic checksum manifest (`RELEASE_SHA256SUMS.txt`) are bundled under GitHub Release **[`v2.0.0`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0)** (PDF binaries are kept out of Git history via `.gitignore`):

| Document | Audience &amp; Scope | Release PDF (`v2.0.0`) | Markdown / Source Companion |
| :--- | :--- | :--- | :--- |
| **Full White Paper (v2.0)** | Subject-matter experts, sovereign risk &amp; aid analysts (19 pages, 6 figures, 11 tables) | [`WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/WGI_2026_Sovereign_Audit_mutursprache-v2.0.pdf) | [`docs/WGI_2026_Sovereign_Audit_White_Paper.md`](./docs/WGI_2026_Sovereign_Audit_White_Paper.md) |
| **Visual Explainer Magazine** | WhatsApp, mobile &amp; general readers (12 pages, analogies, Reader Playbook &amp; glossary) | [`WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/WGI_2026_Visual_Explainer_Magazine_mutursprache-v2.0.pdf) | [`docs/WGI_2026_Visual_Explainer_Magazine.html`](./docs/WGI_2026_Visual_Explainer_Magazine.html) |
| **Figure Explainers Companion** | Non-expert chart-by-chart walkthrough for Figures 1–6 (7 pages, reading caveats) | [`WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/WGI_2026_Figure_Explainers_mutursprache-v2.0.pdf) | [`docs/figure-explainers.md`](./docs/figure-explainers.md) |
| **WhatsApp Infographic Cards** | 6 standalone 300-DPI shareable summary cards (`wgi_card_01.png`–`06.png`) | [`figures/README.md`](./figures/README.md) | [`scripts/build_wgi_companion_suite.py`](./scripts/build_wgi_companion_suite.py) |

* **Release Checksums:** Download [`RELEASE_SHA256SUMS.txt`](https://github.com/ruralhuman/wgi-sovereign-audit/releases/download/v2.0.0/RELEASE_SHA256SUMS.txt) and verify locally with `shasum -a 256 -c RELEASE_SHA256SUMS.txt` (see [`RELEASE_NOTES.md`](./RELEASE_NOTES.md) for the full changelog and [`docs/SOURCE_DOCUMENTS.md`](./docs/SOURCE_DOCUMENTS.md) for primary archive provenance).

---


## Robustness Erratum (`v2.1`)

See [`docs/ERRATUM_AND_ROBUSTNESS_v2.1.md`](./docs/ERRATUM_AND_ROBUSTNESS_v2.1.md) and `outputs/robustness_v21_summary.md` for Phase 5 checks that retire the `v2.0` `1.44×–1.62×` SE multipliers and `1.80–2.18n` global median band while confirming the `VA` equal-weight shift (`63.2 pp`) and general-equilibrium `No NGO` India gain (`+0.585n`).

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
git clone https://github.com/ruralhuman/wgi-sovereign-audit.git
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
    ├── fig01_*.{svg,png} ... fig06_*.{svg,png}  # 6 dual-panel quantitative figures
    └── wgi_card_01.png ... wgi_card_06.png          # 6 shareable 300-DPI WhatsApp infographic cards
```

> Raw third-party datasets (`archive/`) and compiled PDF binaries (`releases/`) are excluded from Git tracking via `.gitignore`; all compiled PDFs are distributed directly via [GitHub Releases (`v2.0.0`)](https://github.com/ruralhuman/wgi-sovereign-audit/releases/tag/v2.0.0).

---

## AI Transparency &amp; Citation

This audit pipeline, white paper, and visual explainers were directed, executed locally against official primary archives, and verified by **Ajay Kumar** using **Google Gemini** (2026).

```bibtex
@report{Kumar2026WGISovereignAudit,
  author      = {Kumar, Ajay},
  title       = {From Perception Noise to Sovereign Credit \& Aid Cliffs?
                 A Forensic Methodological Audit of the World Bank Worldwide
                 Governance Indicators (WGI 2026)},
  type        = {Open-Science Audit White Paper (v2.0)},
  institution = {mutursprache},
  issn        = {3056-6541},
  date        = {2026-12-27},
  url         = {https://github.com/ruralhuman/wgi-sovereign-audit},
  note        = {Audits WGI 2026 UCM, correlated-error SEs, 16-year MCC grant
                 cliffs (FY2012--FY2027), and Fitch Ratings April 2026 SRM;
                 licensed under CC BY-SA 4.0}
}
```

---

## License &amp; Attribution

Licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** (see [`LICENSE`](./LICENSE)). When adapting or redistributing derivative works, attribute the World Bank WGI team (Jiang, Jain, Romano, et al., 2025, 2026; Kaufmann, Kraay, &amp; Mastruzzi, 2011; CC BY 4.0), U.S. MCC public scorecards, Fitch Ratings (2025, 2026), and Ajay Kumar (2026d, *mutursprache*, ISSN 3056-6541), note modifications, and retain the CC BY-SA 4.0 license.
