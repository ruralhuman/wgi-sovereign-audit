#!/usr/bin/env python3
"""
Build print-ready PDF for the WGI 2026 Sovereign Audit White Paper
from docs/WGI_2026_Sovereign_Audit_White_Paper.md using Markdown + WeasyPrint.

Matches the exact mutursprache.de (ISSN 3056-6541) V-Dem Audit Trilogy visual
identity: Deep Navy (#1B365D), Crimson (#B83A2D), Teal (#0F766E), clean tables,
editorial callout boxes, embedded 300-DPI figures, and running page footers.

Usage:
    cd /Volumes/4tbSuperDrive/v-dem-workspace/wgi-sovereign-audit
    pip install markdown weasyprint
    python3 scripts/build_wgi_whitepaper_pdf.py
"""
from __future__ import annotations

from pathlib import Path
import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "docs" / "WGI_2026_Sovereign_Audit_White_Paper.md"
OUT_DIR = ROOT / "releases"
OUT_DIR.mkdir(exist_ok=True)
PDF_PATH = OUT_DIR / "WGI_2026_Sovereign_Audit_mutursprache-v1.0.pdf"

CSS = """
@page {
    size: A4 portrait;
    margin: 18mm 16mm 20mm 16mm;
    @bottom-left {
        content: "mutursprache.de (ISSN 3056-6541)  ·  Open-Science White Paper (WGI 2026 Sovereign Audit)";
        font-family: "DejaVu Sans", Arial, sans-serif;
        font-size: 7.5pt;
        color: #64748B;
        border-top: 0.6pt solid #CBD5E0;
        padding-top: 4pt;
    }
    @bottom-right {
        content: "Page " counter(page) " of " counter(pages);
        font-family: "DejaVu Sans", Arial, sans-serif;
        font-size: 7.5pt;
        font-weight: bold;
        color: #1B365D;
        border-top: 0.6pt solid #CBD5E0;
        padding-top: 4pt;
    }
}

@page :first {
    margin-top: 15mm;
}

body {
    font-family: "DejaVu Sans", Arial, sans-serif;
    font-size: 9.2pt;
    line-height: 1.48;
    color: #1E293B;
    margin: 0;
    padding: 0;
}

.eyebrow {
    font-size: 7.8pt;
    font-weight: bold;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #B83A2D;
    border-bottom: 1.8pt solid #1B365D;
    padding-bottom: 4pt;
    margin-bottom: 8pt;
}

h1 {
    font-size: 17.5pt;
    line-height: 1.22;
    color: #1B365D;
    margin: 4pt 0 6pt 0;
    font-weight: 800;
}

.subtitle {
    font-size: 9.8pt;
    line-height: 1.38;
    color: #475569;
    margin-bottom: 8pt;
}

.byline {
    font-size: 8.6pt;
    color: #334155;
    margin-bottom: 11pt;
    padding-bottom: 6pt;
    border-bottom: 0.8pt solid #E2E8F0;
}

h2 {
    font-size: 12.2pt;
    color: #1B365D;
    border-bottom: 1.2pt solid #1B365D;
    padding-bottom: 3pt;
    margin-top: 16pt;
    margin-bottom: 7pt;
    page-break-after: avoid;
}

h3 {
    font-size: 10.2pt;
    color: #B83A2D;
    margin-top: 11pt;
    margin-bottom: 5pt;
    page-break-after: avoid;
}

p {
    margin: 0 0 7pt 0;
    text-align: justify;
}

ul, ol {
    margin: 4pt 0 8pt 0;
    padding-left: 16pt;
}

li {
    margin-bottom: 4pt;
}

strong {
    color: #0F172A;
}

hr {
    border: none;
    border-top: 0.8pt solid #CBD5E0;
    margin: 10pt 0;
}

/* Callout boxes matching V-Dem Trilogy */
.callout {
    border-radius: 3pt;
    padding: 8pt 10pt;
    margin: 8pt 0;
    font-size: 8.2pt;
    line-height: 1.42;
    page-break-inside: avoid;
}

.callout-navy {
    background-color: #F8FAFC;
    border: 0.7pt solid #CBD5E0;
    border-left: 3.2pt solid #1B365D;
}

.callout-slate {
    background-color: #F8FAFC;
    border: 0.7pt solid #CBD5E0;
    border-left: 3.2pt solid #0F766E;
}

.callout-title {
    font-size: 7.8pt;
    font-weight: bold;
    letter-spacing: 0.05em;
    color: #1B365D;
    margin-bottom: 3pt;
}

/* Tables */
table {
    width: 100%;
    border-collapse: collapse;
    margin: 8pt 0 11pt 0;
    font-size: 7.9pt;
    line-height: 1.34;
    page-break-inside: auto;
}

thead {
    display: table-header-group;
}

tr {
    page-break-inside: avoid;
}

th {
    background-color: #1B365D;
    color: #FFFFFF;
    font-weight: bold;
    text-align: left;
    padding: 5pt 6pt;
    border: 0.5pt solid #1B365D;
}

td {
    padding: 4.5pt 6pt;
    border: 0.5pt solid #CBD5E0;
    vertical-align: top;
}

tbody tr:nth-child(even) {
    background-color: #F8FAFC;
}

/* Figures */
img {
    display: block;
    width: 100%;
    height: auto;
    margin: 8pt auto 3pt auto;
    border: 0.6pt solid #E2E8F0;
    border-radius: 2pt;
    page-break-inside: avoid;
}

img + em, p > em:only-child {
    display: block;
    font-size: 7.8pt;
    color: #475569;
    line-height: 1.35;
    margin-bottom: 10pt;
    text-align: left;
}

/* Code blocks */
code {
    font-family: "DejaVu Sans Mono", Menlo, Consolas, monospace;
    font-size: 7.8pt;
    background-color: #F1F5F9;
    padding: 1pt 3pt;
    border-radius: 2pt;
    color: #0F172A;
}

pre {
    background-color: #F8FAFC;
    border: 0.6pt solid #CBD5E0;
    border-left: 2.8pt solid #1B365D;
    padding: 7pt 9pt;
    border-radius: 2pt;
    overflow-x: auto;
    page-break-inside: avoid;
    margin: 7pt 0 10pt 0;
}

pre code {
    background: none;
    padding: 0;
    font-size: 7.4pt;
    line-height: 1.38;
}
"""


def main():
    if not MD_PATH.exists():
        raise FileNotFoundError(f"Markdown source not found: {MD_PATH}")

    md_text = MD_PATH.read_text(encoding="utf-8")
    body_html = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists"],
    )

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>WGI 2026 Sovereign Audit — White Paper</title>
<style>{CSS}</style>
</head>
<body>
{body_html}
</body>
</html>
"""

    # base_url resolves ../figures/*.png relative to docs/
    HTML(string=full_html, base_url=str(MD_PATH.parent)).write_pdf(str(PDF_PATH))
    size_mb = PDF_PATH.stat().st_size / (1024 * 1024)
    print(f"[OK] Built print-ready White Paper PDF: {PDF_PATH} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    main()