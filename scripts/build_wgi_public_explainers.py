#!/usr/bin/env python3
"""
WGI 2026 Sovereign Audit (v2.1.0) — Metaphor-Driven Visual Public Explainers
Generates 6 print-grade, mobile-friendly visual explainers (wgi_card_01..06.png)
using HTML/CSS + custom inline SVG diagrams rendered via WeasyPrint + pypdfium2.
"""
from __future__ import annotations

from pathlib import Path
import weasyprint
import pypdfium2 as pdfium

CSS = """
@page {
  size: 1000px 1040px;
  margin: 0;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1000px;
  height: 1040px;
  background: #F6F5F2;
  color: #1A2332;
  font-family: 'Lato', 'Google Sans', 'DejaVu Sans', sans-serif;
  position: relative;
  overflow: hidden;
}

/* Header Banner */
.header {
  background: #0B162C;
  padding: 24px 38px 22px 38px;
  border-bottom: 5px solid #D94E43;
}
.header-top {
  display: table;
  width: 100%;
  margin-bottom: 8px;
}
.header-top-left {
  display: table-cell;
  vertical-align: middle;
}
.header-top-right {
  display: table-cell;
  vertical-align: middle;
  text-align: right;
}
.kicker {
  color: #FFB703;
  font-size: 12.5px;
  font-weight: 800;
  letter-spacing: 1.7px;
  text-transform: uppercase;
}
.site-pill {
  display: inline-block;
  background: rgba(255,255,255,0.12);
  border: 1px solid rgba(255,255,255,0.24);
  color: #E8EEF7;
  font-size: 12.5px;
  font-weight: 700;
  padding: 4px 13px;
  border-radius: 999px;
}
.title {
  color: #FFFFFF;
  font-size: 37px;
  font-weight: 900;
  line-height: 1.12;
  letter-spacing: -0.4px;
  margin-bottom: 7px;
}
.title .accent { color: #F07167; }
.title .gold { color: #FFB703; }
.subtitle {
  color: #CBD5E1;
  font-size: 15.8px;
  font-weight: 400;
  line-height: 1.38;
  max-width: 900px;
}

/* Main Content */
.content {
  padding: 20px 38px 16px 38px;
}
.section {
  margin-bottom: 16px;
}

.step-header {
  margin-bottom: 9px;
  line-height: 1.2;
}
.step-badge {
  display: inline-block;
  background: #0B162C;
  color: #FFFFFF;
  font-size: 10.5px;
  font-weight: 800;
  letter-spacing: 1.1px;
  padding: 4px 9px;
  border-radius: 5px;
  text-transform: uppercase;
  margin-right: 10px;
  vertical-align: middle;
}
.step-title {
  display: inline-block;
  color: #1E293B;
  font-size: 13px;
  font-weight: 800;
  letter-spacing: 0.85px;
  text-transform: uppercase;
  vertical-align: middle;
}

/* Step 1: Two-Column Metaphor Cards (table layout for guaranteed gutters in WeasyPrint) */
.grid-2 {
  display: table;
  width: 100%;
  table-layout: fixed;
  border-collapse: separate;
  border-spacing: 0;
}
.grid-2-cell {
  display: table-cell;
  width: 50%;
  vertical-align: top;
}
.grid-2-cell.left { padding-right: 9px; }
.grid-2-cell.right { padding-left: 9px; }

.meta-card {
  background: #FFFFFF;
  border: 1px solid #D9E1EC;
  border-radius: 10px;
  padding: 13px 16px 13px 16px;
  border-top: 4px solid #2A7B4F;
  height: 210px;
}
.meta-card.bad { border-top-color: #C93B2B; }
.meta-card-top {
  display: table;
  width: 100%;
  margin-bottom: 6px;
}
.meta-card-top-left { display: table-cell; vertical-align: middle; }
.meta-card-top-right { display: table-cell; vertical-align: middle; text-align: right; }

.pill-good {
  display: inline-block;
  background: #E6F4EC;
  color: #1B6B3F;
  font-size: 10.5px;
  font-weight: 800;
  letter-spacing: 0.65px;
  padding: 3px 8px;
  border-radius: 4px;
  text-transform: uppercase;
}
.pill-bad {
  display: inline-block;
  background: #FDECEB;
  color: #B83227;
  font-size: 10.5px;
  font-weight: 800;
  letter-spacing: 0.65px;
  padding: 3px 8px;
  border-radius: 4px;
  text-transform: uppercase;
}
.meta-tag-right {
  font-size: 12.2px;
  font-weight: 800;
  color: #1B6B3F;
}
.meta-card.bad .meta-tag-right { color: #B83227; }
.svg-wrap {
  text-align: center;
  height: 112px;
  margin-bottom: 6px;
}
.meta-caption {
  font-size: 13px;
  line-height: 1.34;
  color: #334155;
  text-align: center;
}
.meta-caption strong { color: #0B162C; }

/* Step 2: Visual Data Box */
.data-box {
  background: #FFFFFF;
  border: 1px solid #D9E1EC;
  border-radius: 10px;
  padding: 15px 20px 13px 20px;
}
.bar-row {
  margin-bottom: 12px;
}
.bar-row:last-of-type { margin-bottom: 0; }
.bar-label-line {
  display: table;
  width: 100%;
  margin-bottom: 5px;
}
.bar-label-left { display: table-cell; vertical-align: baseline; }
.bar-label-right { display: table-cell; vertical-align: baseline; text-align: right; white-space: nowrap; }
.bar-name {
  font-size: 13.8px;
  font-weight: 800;
  color: #0F172A;
}
.bar-sub {
  font-size: 12.2px;
  font-weight: 400;
  color: #64748B;
}
.bar-val {
  font-size: 13.2px;
  font-weight: 800;
  color: #B83227;
}
.bar-val.green { color: #1B6B3F; }
.bar-val.navy { color: #0B162C; }
.bar-val.amber { color: #B45309; }

.bar-track {
  width: 100%;
  height: 22px;
  background: #EDF2F7;
  border-radius: 5px;
  overflow: hidden;
  font-size: 0;
  white-space: nowrap;
}
.bar-seg {
  display: inline-block;
  height: 22px;
  line-height: 22px;
  text-align: center;
  color: #FFFFFF;
  font-size: 11px;
  font-weight: 800;
  vertical-align: top;
  overflow: hidden;
}
.bar-note-inline {
  display: inline-block;
  height: 22px;
  line-height: 22px;
  margin-left: 9px;
  font-size: 11.8px;
  font-weight: 800;
  color: #1B6B3F;
  vertical-align: top;
}

.legend-row {
  margin-top: 12px;
  padding-top: 8px;
  border-top: 1px solid #EEF2F6;
  font-size: 11.8px;
  color: #475569;
  font-weight: 700;
}
.legend-item {
  display: inline-block;
  margin-right: 22px;
}
.swatch {
  display: inline-block;
  width: 11px;
  height: 11px;
  border-radius: 3px;
  margin-right: 6px;
  vertical-align: -1px;
}

/* Step 3: 3 Impact Stat Cards */
.grid-3 {
  display: table;
  width: 100%;
  table-layout: fixed;
}
.grid-3-cell {
  display: table-cell;
  width: 33.333%;
  vertical-align: top;
}
.grid-3-cell.c1 { padding-right: 9px; }
.grid-3-cell.c2 { padding-left: 4.5px; padding-right: 4.5px; }
.grid-3-cell.c3 { padding-left: 9px; }

.stat-card {
  background: #FFFFFF;
  border: 1px solid #D9E1EC;
  border-radius: 10px;
  padding: 12px 14px;
  border-top: 3.5px solid #0B162C;
  height: 112px;
}
.stat-card.red { border-top-color: #C93B2B; }
.stat-card.amber { border-top-color: #D97706; }
.stat-card.green { border-top-color: #1B6B3F; }
.stat-kicker {
  font-size: 10.2px;
  font-weight: 800;
  letter-spacing: 0.65px;
  text-transform: uppercase;
  color: #64748B;
  margin-bottom: 3px;
}
.stat-big {
  font-size: 24px;
  font-weight: 900;
  line-height: 1.12;
  color: #0B162C;
  margin-bottom: 4px;
}
.stat-card.red .stat-big { color: #B83227; }
.stat-card.amber .stat-big { color: #B45309; }
.stat-card.green .stat-big { color: #1B6B3F; }
.stat-desc {
  font-size: 12.2px;
  line-height: 1.33;
  color: #334155;
}

/* Bottom Callout Banner (table layout -> zero overflow or pill overlap) */
.takeaway-bar {
  width: 100%;
  background: #0B162C;
  border-radius: 9px;
  padding: 13px 18px;
  border-left: 6px solid #FFB703;
  display: table;
  table-layout: fixed;
}
.takeaway-left {
  display: table-cell;
  width: 158px;
  vertical-align: middle;
  padding-right: 14px;
}
.takeaway-right {
  display: table-cell;
  vertical-align: middle;
}
.takeaway-pill {
  display: block;
  text-align: center;
  background: #C93B2B;
  color: #FFFFFF;
  font-size: 10.8px;
  font-weight: 900;
  letter-spacing: 0.85px;
  padding: 7px 10px;
  border-radius: 5px;
  text-transform: uppercase;
}
.takeaway-pill.green { background: #1B6B3F; }
.takeaway-pill.gold { background: #D97706; }
.takeaway-text {
  color: #F1F5F9;
  font-size: 13.5px;
  line-height: 1.38;
  font-weight: 500;
}
.takeaway-text strong { color: #FFB703; font-weight: 800; }

/* Footer pinned cleanly at bottom */
.footer {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 44px;
  padding: 0 38px;
  border-top: 1px solid #D9E1EC;
  background: #EFECE6;
  display: table;
  width: 100%;
  font-size: 11.2px;
  color: #475569;
}
.footer-left {
  display: table-cell;
  vertical-align: middle;
  white-space: nowrap;
}
.footer-right {
  display: table-cell;
  vertical-align: middle;
  text-align: right;
  white-space: nowrap;
}
.footer strong { color: #0B162C; }
"""


def build_card_html(card: dict) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>{CSS}</style>
</head>
<body>
  <div class="header">
    <div class="header-top">
      <div class="header-top-left">
        <div class="kicker">WGI 2026 SOVEREIGN AUDIT · FLAW 0{card['num']} OF 06 · v2.1.0</div>
      </div>
      <div class="header-top-right">
        <span class="site-pill">mutursprache.de</span>
      </div>
    </div>
    <div class="title">{card['title_html']}</div>
    <div class="subtitle">{card['subtitle']}</div>
  </div>

  <div class="content">
    <div class="section">
      <div class="step-header">
        <span class="step-badge">STEP 1</span><span class="step-title">{card['step1_title']}</span>
      </div>
      <div class="grid-2">
        <div class="grid-2-cell left">
          <div class="meta-card">
            <div class="meta-card-top">
              <div class="meta-card-top-left"><span class="pill-good">{card['left_pill']}</span></div>
              <div class="meta-card-top-right"><span class="meta-tag-right">{card['left_tag']}</span></div>
            </div>
            <div class="svg-wrap">{card['left_svg']}</div>
            <div class="meta-caption">{card['left_caption']}</div>
          </div>
        </div>
        <div class="grid-2-cell right">
          <div class="meta-card bad">
            <div class="meta-card-top">
              <div class="meta-card-top-left"><span class="pill-bad">{card['right_pill']}</span></div>
              <div class="meta-card-top-right"><span class="meta-tag-right">{card['right_tag']}</span></div>
            </div>
            <div class="svg-wrap">{card['right_svg']}</div>
            <div class="meta-caption">{card['right_caption']}</div>
          </div>
        </div>
      </div>
    </div>

    <div class="section">
      <div class="step-header">
        <span class="step-badge">STEP 2</span><span class="step-title">{card['step2_title']}</span>
      </div>
      <div class="data-box">
        {card['step2_html']}
      </div>
    </div>

    <div class="section">
      <div class="step-header">
        <span class="step-badge">STEP 3</span><span class="step-title">{card['step3_title']}</span>
      </div>
      <div class="grid-3">
        {card['step3_html']}
      </div>
    </div>

    <div class="takeaway-bar">
      <div class="takeaway-left">
        <div class="takeaway-pill {card['pill_cls']}">{card['bottom_pill']}</div>
      </div>
      <div class="takeaway-right">
        <div class="takeaway-text">{card['bottom_text']}</div>
      </div>
    </div>
  </div>

  <div class="footer">
    <div class="footer-left"><strong>Ajay Kumar</strong> (with Google Gemini Neon) · mutursprache.de (ISSN 3056-6541) · Source: {card['source']}</div>
    <div class="footer-right"><strong>Public Explainer 0{card['num']} / 06</strong> · CC BY-SA 4.0</div>
  </div>
</body>
</html>
"""


CARDS = [
    # ------------------------------------------------------------------
    # CARD 01: ECHO-CHAMBER MICROPHONE
    # ------------------------------------------------------------------
    {
        "num": 1,
        "title_html": 'The <span class="accent">Echo-Chamber</span> Microphone',
        "subtitle": "Imagine rating a restaurant by polling 7 food bloggers who copy each other—and giving 20,000 actual diners 0.6% of the vote.",
        "step1_title": "HOW THE WORLD BANK BLENDS 35 SOURCES",
        "left_pill": "WHAT PEOPLE EXPECT",
        "left_tag": "Balanced Voices",
        "left_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <rect x="8" y="14" width="82" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="49" y="42" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">Citizens</text>
          <rect x="25" y="52" width="48" height="10" rx="4" fill="#2A7B4F"/>
          <text x="49" y="80" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">25% mic</text>

          <rect x="102" y="14" width="82" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="143" y="42" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">Firms</text>
          <rect x="119" y="52" width="48" height="10" rx="4" fill="#2A7B4F"/>
          <text x="143" y="80" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">25% mic</text>

          <rect x="196" y="14" width="82" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="237" y="42" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">Risk Desks</text>
          <rect x="213" y="52" width="48" height="10" rx="4" fill="#2A7B4F"/>
          <text x="237" y="80" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">25% mic</text>

          <rect x="290" y="14" width="82" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="331" y="42" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">NGOs</text>
          <rect x="307" y="52" width="48" height="10" rx="4" fill="#2A7B4F"/>
          <text x="331" y="80" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">25% mic</text>
        </svg>""",
        "left_caption": "A fair mix where <strong>public surveys and expert panels</strong> balance each other out.",
        "right_pill": "WHAT WGI ACTUALLY DOES",
        "right_tag": "99.4% Experts!",
        "right_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <rect x="10" y="14" width="212" height="78" rx="8" fill="#C93B2B"/>
          <text x="116" y="47" text-anchor="middle" font-size="22" font-weight="900" fill="#FFFFFF">73.9%</text>
          <text x="116" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#FEE2E2">NGO &amp; Advocacy Panels</text>

          <rect x="230" y="14" width="90" height="78" rx="8" fill="#13294B"/>
          <text x="275" y="47" text-anchor="middle" font-size="18" font-weight="900" fill="#FFFFFF">25.5%</text>
          <text x="275" y="71" text-anchor="middle" font-size="11" font-weight="700" fill="#CBD5E1">Risk Desks</text>

          <rect x="328" y="14" width="10" height="78" rx="3" fill="#2A7B4F"/>
          <text x="344" y="50" text-anchor="start" font-size="12" font-weight="900" fill="#1B6B3F">0.6%</text>
          <text x="344" y="65" text-anchor="start" font-size="10.5" font-weight="700" fill="#475569">Polls</text>
        </svg>""",
        "right_caption": "WGI mistakes <strong>group agreement for accuracy</strong>—muting Gallup &amp; IMD surveys.",
        "step2_title": "INDIA 2025 VOICE & ACCOUNTABILITY: WHO RATED INDIA HIGH VS. WHO HELD THE MIC",
        "step2_html": """
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">NGO &amp; Advocacy Experts</span> <span class="bar-sub">(7 Western NGO panels — rated India NEGATIVE: −0.29)</span></div>
            <div class="bar-label-right"><span class="bar-val">73.9% of Final Score</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:73.9%; background:#C93B2B;">73.9% Weight · Pulls Headline Score Negative</span>
          </div>
        </div>
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">Commercial Risk Agencies</span> <span class="bar-sub">(EIU &amp; PRS — rated India POSITIVE: +0.42)</span></div>
            <div class="bar-label-right"><span class="bar-val navy">25.5% of Final Score</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:25.5%; background:#13294B;">25.5% Weight</span>
          </div>
        </div>
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">Citizen &amp; Business Surveys</span> <span class="bar-sub">(Gallup Poll +2.60 &amp; IMD +2.45 — STRONGLY POSITIVE)</span></div>
            <div class="bar-label-right"><span class="bar-val green">0.6% Combined (Muted!)</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:1.4%; background:#1B6B3F;"></span><span class="bar-note-inline">Gallup gets 0.28% · IMD gets 0.31% — 64× less voice than one NGO (World Justice Project)</span>
          </div>
        </div>
        <div class="legend-row">
          <span class="legend-item"><span class="swatch" style="background:#C93B2B;"></span>Negative signal, loud mic</span>
          <span class="legend-item"><span class="swatch" style="background:#13294B;"></span>Positive signal, secondary mic</span>
          <span class="legend-item"><span class="swatch" style="background:#1B6B3F;"></span>Strongly positive citizen &amp; firm surveys, muted</span>
        </div>""",
        "step3_title": "WHAT HAPPENS WHEN ALL SOURCES GET AN EQUAL VOICE",
        "step3_html": """
        <div class="grid-3-cell c1"><div class="stat-card red">
          <div class="stat-kicker">GLOBAL RANK SHAKEUP</div>
          <div class="stat-big">63.2 pts</div>
          <div class="stat-desc">Top 5% of countries jump by <strong>63+ rank points</strong> on Voice when sources get equal weight.</div>
        </div></div>
        <div class="grid-3-cell c2"><div class="stat-card amber">
          <div class="stat-kicker">SINGLE-NGO LEVERAGE</div>
          <div class="stat-big">63.8×</div>
          <div class="stat-desc">One NGO (World Justice Project) gets <strong>64× the weight</strong> of the Gallup World Poll in India.</div>
        </div></div>
        <div class="grid-3-cell c3"><div class="stat-card green">
          <div class="stat-kicker">INDIA EQUAL-WEIGHT SHIFT</div>
          <div class="stat-big">+8.1 to +8.6</div>
          <div class="stat-desc">India rises on <strong>all 6 governance pillars</strong> (+0.64 to +0.68 Fitch credit steps).</div>
        </div></div>""",
        "pill_cls": "",
        "bottom_pill": "WHY IT MATTERS",
        "bottom_text": "When citizen polls and business surveys both rate a country positively yet get <strong>0.6% of the vote</strong>, WGI stops measuring public voice and measures expert-cluster agreement.",
        "source": "World Bank WGI 2026 (n = 208–215)",
    },

    # ------------------------------------------------------------------
    # CARD 02: TEN COPIES OF ONE NEWSPAPER
    # ------------------------------------------------------------------
    {
        "num": 2,
        "title_html": 'Ten Copies of <span class="accent">One Newspaper</span>',
        "subtitle": "Buying ten copies of the same morning paper to double-check a story doesn't make your fact-check safer—it repeats the same mistake ten times.",
        "step1_title": "WHY WGI'S PUBLISHED ERROR BARS ARE TOO NARROW",
        "left_pill": "WHAT WGI'S MATH ASSUMES",
        "left_tag": "Independent Witnesses",
        "left_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <circle cx="50" cy="29" r="16" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="2"/>
          <text x="50" y="33" text-anchor="middle" font-size="11" font-weight="800" fill="#1B6B3F">W1</text>
          <circle cx="50" cy="79" r="16" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="2"/>
          <text x="50" y="83" text-anchor="middle" font-size="11" font-weight="800" fill="#1B6B3F">W2</text>
          <circle cx="130" cy="29" r="16" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="2"/>
          <text x="130" y="33" text-anchor="middle" font-size="11" font-weight="800" fill="#1B6B3F">W3</text>
          <circle cx="130" cy="79" r="16" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="2"/>
          <text x="130" y="83" text-anchor="middle" font-size="11" font-weight="800" fill="#1B6B3F">W4</text>

          <line x1="160" y1="54" x2="212" y2="54" stroke="#2A7B4F" stroke-width="3"/>
          <polygon points="212,48 224,54 212,60" fill="#2A7B4F"/>

          <rect x="236" y="22" width="130" height="64" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="301" y="46" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">Tight Error Bar</text>
          <line x1="272" y1="67" x2="330" y2="67" stroke="#1B6B3F" stroke-width="4" stroke-linecap="round"/>
          <circle cx="301" cy="67" r="5" fill="#1B6B3F"/>
        </svg>""",
        "left_caption": "Assumes all 35 sources make <strong>completely unrelated mistakes</strong>—so errors cancel out.",
        "right_pill": "WHAT ACTUALLY HAPPENS",
        "right_tag": "Overlapping Echoes",
        "right_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <rect x="18" y="10" width="96" height="58" rx="6" fill="#FEE2E2" stroke="#C93B2B" stroke-width="1.5"/>
          <rect x="28" y="18" width="96" height="58" rx="6" fill="#FEE2E2" stroke="#C93B2B" stroke-width="1.5"/>
          <rect x="38" y="26" width="96" height="58" rx="6" fill="#FFFFFF" stroke="#C93B2B" stroke-width="2"/>
          <text x="86" y="48" text-anchor="middle" font-size="11" font-weight="900" fill="#B83227">SAME NEWS</text>
          <rect x="50" y="56" width="72" height="5" rx="2" fill="#FCA5A5"/>
          <rect x="50" y="66" width="54" height="5" rx="2" fill="#FCA5A5"/>
          <rect x="28" y="90" width="122" height="15" rx="3" fill="#FEF3C7"/>
          <text x="89" y="101" text-anchor="middle" font-size="9.5" font-weight="800" fill="#B45309">+ RECYCLED OLD POLLS</text>

          <line x1="150" y1="54" x2="192" y2="54" stroke="#C93B2B" stroke-width="3"/>
          <polygon points="192,48 204,54 192,60" fill="#C93B2B"/>

          <rect x="214" y="20" width="154" height="66" rx="8" fill="#FDECEB" stroke="#C93B2B" stroke-width="1.8"/>
          <text x="291" y="44" text-anchor="middle" font-size="12" font-weight="800" fill="#B83227">True Blur Is Wider</text>
          <line x1="230" y1="66" x2="352" y2="66" stroke="#C93B2B" stroke-width="5" stroke-linecap="round"/>
          <line x1="262" y1="66" x2="320" y2="66" stroke="#0B162C" stroke-width="5"/>
          <circle cx="291" cy="66" r="5" fill="#FFFFFF" stroke="#0B162C" stroke-width="2"/>
        </svg>""",
        "right_caption": "Peer sources <strong>share the same blind spots</strong>—and WGI reuses old polls from prior years.",
        "step2_title": "HOW MUCH WIDER WGI'S REAL MARGIN OF ERROR IS ONCE YOU COUNT BOTH HIDDEN SOURCES",
        "step2_html": """
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">Published WGI Margin of Error</span> <span class="bar-sub">(Baseline = 1.00×, assumes zero overlap &amp; fresh data)</span></div>
            <div class="bar-label-right"><span class="bar-val navy">1.00× (Published)</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:68%; background:#64748B;">Published Margin of Error (1.00×)</span>
          </div>
        </div>
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">+ Overlapping Source Mistakes</span> <span class="bar-sub">(Peer panels move together: up to +0.49 error correlation)</span></div>
            <div class="bar-label-right"><span class="bar-val amber">+8% to +21% Wider (1.08×–1.21×)</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:68%; background:#64748B;">Published</span><span class="bar-seg" style="width:14%; background:#D97706;">+8–21%</span>
          </div>
        </div>
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">+ Stale Carry-Forward Polls</span> <span class="bar-sub">(World Bank Sec. 5.3 admits reusing old polls shrinks errors 5%–12%)</span></div>
            <div class="bar-label-right"><span class="bar-val">+18% to +29% Combined (1.18×–1.29×)</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:68%; background:#64748B;">Published</span><span class="bar-seg" style="width:14%; background:#D97706;">+Echo</span><span class="bar-seg" style="width:10%; background:#C93B2B;">+Stale</span>
          </div>
        </div>
        <div class="legend-row">
          <span class="legend-item"><span class="swatch" style="background:#64748B;"></span>Published WGI error bar</span>
          <span class="legend-item"><span class="swatch" style="background:#D97706;"></span>Hidden echo-chamber overlap</span>
          <span class="legend-item"><span class="swatch" style="background:#C93B2B;"></span>Admitted stale-poll compression</span>
        </div>""",
        "step3_title": "THREE VERIFIED FACTS BEHIND THE FALSE PRECISION",
        "step3_html": """
        <div class="grid-3-cell c1"><div class="stat-card amber">
          <div class="stat-kicker">CORRELATED MISTAKES</div>
          <div class="stat-big">+8% to +21%</div>
          <div class="stat-desc">Real 2025 error inflation from overlapping source mistakes across all 6 governance pillars.</div>
        </div></div>
        <div class="grid-3-cell c2"><div class="stat-card red">
          <div class="stat-kicker">STALE SURVEY REUSE</div>
          <div class="stat-big">+5% to +12%</div>
          <div class="stat-desc">Extra artificial precision admitted by WGI 2026 (p. 20) from repeating older survey scores.</div>
        </div></div>
        <div class="grid-3-cell c3"><div class="stat-card">
          <div class="stat-kicker">CORRUPTION ERROR BAND</div>
          <div class="stat-big">1.22× Wider</div>
          <div class="stat-desc">Combined real uncertainty on Control of Corruption—the exact score gating U.S. foreign aid.</div>
        </div></div>""",
        "pill_cls": "gold",
        "bottom_pill": "FALSE PRECISION",
        "bottom_text": "Credit analysts and aid agencies rely on WGI's published error bars to spot risky calls—unaware the real blur is <strong>18% to 29% wider</strong>.",
        "source": "WGI 2026 Source Panel & Sec. 5.3",
    },

    # ------------------------------------------------------------------
    # CARD 03: DISQUALIFIED BY A BLURRY CAMERA (MCC AID CLIFF)
    # ------------------------------------------------------------------
    {
        "num": 3,
        "title_html": 'Disqualified by a <span class="accent">Blurry Camera</span>',
        "subtitle": "Imagine disqualifying an Olympic runner for missing a line by 1 millimeter—when the finish-line camera itself blurs by 30 centimeters.",
        "step1_title": "HOW U.S. FOREIGN AID TURNED A BLURRY SCORE INTO A HARD VETO",
        "left_pill": "FAIR STATISTICAL CUTOFF",
        "left_tag": "Clear Verdict",
        "left_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <line x1="210" y1="10" x2="210" y2="90" stroke="#0B162C" stroke-width="2.5" stroke-dasharray="5,4"/>
          <text x="210" y="103" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0B162C">PASS LINE (0.00)</text>
          <line x1="42" y1="52" x2="146" y2="52" stroke="#1B6B3F" stroke-width="5" stroke-linecap="round"/>
          <circle cx="94" cy="52" r="7" fill="#1B6B3F"/>
          <text x="94" y="31" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1B6B3F">Clearly Below Line</text>
          <text x="296" y="48" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">PASS ZONE</text>
          <text x="296" y="65" text-anchor="middle" font-size="10.5" fill="#475569">($300M–$700M Aid)</text>
        </svg>""",
        "left_caption": "Reject a country only when its <strong>entire margin of error</strong> sits below the pass line.",
        "right_pill": "WHAT U.S. MCC ACTUALLY DID",
        "right_tag": "Exact 0.000 = Fail!",
        "right_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <rect x="122" y="18" width="152" height="64" rx="8" fill="#FEE2E2"/>
          <line x1="198" y1="10" x2="198" y2="90" stroke="#0B162C" stroke-width="2.5" stroke-dasharray="5,4"/>
          <text x="198" y="103" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0B162C">PASS LINE (0.00)</text>
          <line x1="132" y1="52" x2="264" y2="52" stroke="#C93B2B" stroke-width="5" stroke-linecap="round"/>
          <circle cx="195" cy="52" r="7" fill="#C93B2B"/>
          <rect x="18" y="34" width="96" height="36" rx="5" fill="#C93B2B"/>
          <text x="66" y="50" text-anchor="middle" font-size="11" font-weight="900" fill="#FFFFFF">BLOCKED!</text>
          <text x="66" y="63" text-anchor="middle" font-size="9.5" font-weight="700" fill="#FEE2E2">Score: 0.000</text>
          <text x="326" y="48" text-anchor="middle" font-size="11" font-weight="800" fill="#B83227">90% Blur</text>
          <text x="326" y="63" text-anchor="middle" font-size="10.5" fill="#475569">Crosses Pass!</text>
        </svg>""",
        "right_caption": "Any score of <strong>0.000 or −0.001</strong> triggered an automatic veto—ignoring the huge blur band.",
        "step2_title": "16 YEARS OF U.S. MCC GRANT REJECTIONS BLOCKED BY WGI CORRUPTION (150 TOTAL)",
        "step2_html": """
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">Using WGI's Own Published Error Bars</span> <span class="bar-sub">(Zero extra assumptions — 108 of 150 rejections)</span></div>
            <div class="bar-label-right"><span class="bar-val">72.0% Inside Blur Zone!</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:54.7%; background:#B83227;">54.7% Ultra-Close (&lt;1 Error Unit)</span><span class="bar-seg" style="width:17.3%; background:#E07A5F;">+17.3%</span><span class="bar-seg" style="width:28.0%; background:#CBD5E1; color:#334155;">28% Clear Fail</span>
          </div>
        </div>
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">Using Calibrated Real Error Bars</span> <span class="bar-sub">(Counting overlapping mistakes + stale surveys)</span></div>
            <div class="bar-label-right"><span class="bar-val">76.0% to 80.7% Inside Blur Zone</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:76.0%; background:#C93B2B;">114 / 150 (76.0%)</span><span class="bar-seg" style="width:4.7%; background:#D97706;"></span><span class="bar-seg" style="width:19.3%; background:#CBD5E1; color:#334155;">19% Clear</span>
          </div>
        </div>
        <div class="bar-row">
          <div class="bar-label-line">
            <div class="bar-label-left"><span class="bar-name">All 625 Decisive Pass/Fail Rulings (FY2012–FY2027)</span> <span class="bar-sub">(Nearly half sat inside WGI's noise)</span></div>
            <div class="bar-label-right"><span class="bar-val amber">46.1% (288/625) in Published Noise</span></div>
          </div>
          <div class="bar-track">
            <span class="bar-seg" style="width:46.1%; background:#D97706;">46.1% Inside Published 90% Blur</span><span class="bar-seg" style="width:53.9%; background:#CBD5E1; color:#334155;">53.9% Outside Blur</span>
          </div>
        </div>
        <div class="legend-row">
          <span class="legend-item"><span class="swatch" style="background:#B83227;"></span>Within 1 error unit (54.7%)</span>
          <span class="legend-item"><span class="swatch" style="background:#E07A5F;"></span>Inside published 90% blur (72.0%)</span>
          <span class="legend-item"><span class="swatch" style="background:#CBD5E1;"></span>Statistically clear fail</span>
        </div>""",
        "step3_title": "REAL COUNTRIES CAUGHT IN THE BINARY AID TRAP",
        "step3_html": """
        <div class="grid-3-cell c1"><div class="stat-card red">
          <div class="stat-kicker">EXACT-ZERO REJECTIONS</div>
          <div class="stat-big">9 Nations</div>
          <div class="stat-desc">El Salvador (15/20 passed), Kenya (15/20), Mongolia &amp; Philippines failed at <strong>literally 0.000</strong>.</div>
        </div></div>
        <div class="grid-3-cell c2"><div class="stat-card amber">
          <div class="stat-kicker">MONEY AT STAKE</div>
          <div class="stat-big">$300M–$700M</div>
          <div class="stat-desc">Typical 5-year U.S. grant compact gated by one noisy perception score.</div>
        </div></div>
        <div class="grid-3-cell c3"><div class="stat-card green">
          <div class="stat-kicker">QUIET FY2026 REFORM</div>
          <div class="stat-big">23 Rescued</div>
          <div class="stat-desc">MCC added an escape hatch in FY26–27—yet <strong>100% of remaining blocks</strong> still sat in noise.</div>
        </div></div>""",
        "pill_cls": "",
        "bottom_pill": "REAL-WORLD STAKES",
        "bottom_text": "Over <strong>7 out of 10 countries</strong> blocked from U.S. MCC aid on corruption could not be statistically separated from passing countries—using the World Bank's own numbers.",
        "source": "U.S. MCC Archives (FY12–FY27, n = 1,377)",
    },

    # ------------------------------------------------------------------
    # CARD 04: THE WOBBLING CREDIT-RATING SCALE (FITCH SRM)
    # ------------------------------------------------------------------
    {
        "num": 4,
        "title_html": 'The <span class="accent">Wobbling</span> Credit-Rating Scale',
        "subtitle": "Imagine weighing yourself on a scale that randomly wobbles ±10 kilos—when a single step separates safe “investment grade” from “junk” debt.",
        "step1_title": "WHY ONE PERCEPTION SCORE CAN MOVE A COUNTRY'S BORROWING COSTS",
        "left_pill": "WHAT INVESTORS ASSUME",
        "left_tag": "Hard Fiscal Math",
        "left_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <rect x="16" y="14" width="104" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="68" y="45" text-anchor="middle" font-size="13" font-weight="900" fill="#1B6B3F">Public Debt</text>
          <text x="68" y="64" text-anchor="middle" font-size="11" fill="#475569">&amp; Budgets</text>

          <rect x="138" y="14" width="104" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="190" y="45" text-anchor="middle" font-size="13" font-weight="900" fill="#1B6B3F">GDP Growth</text>
          <text x="190" y="64" text-anchor="middle" font-size="11" fill="#475569">&amp; Inflation</text>

          <rect x="260" y="14" width="104" height="78" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.8"/>
          <text x="312" y="45" text-anchor="middle" font-size="13" font-weight="900" fill="#1B6B3F">FX Reserves</text>
          <text x="312" y="64" text-anchor="middle" font-size="11" fill="#475569">&amp; Trade</text>
        </svg>""",
        "left_caption": "People assume hard fiscal facts—like <strong>debt and growth</strong>—are the #1 driver of credit ratings.",
        "right_pill": "FITCH'S REAL APRIL 2026 FORMULA",
        "right_tag": "WGI = #1 Input!",
        "right_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <text x="12" y="24" font-size="11.5" font-weight="900" fill="#B83227">WGI Perception Score (#1 Variable)</text>
          <rect x="12" y="30" width="288" height="22" rx="4" fill="#C93B2B"/>
          <text x="307" y="46" font-size="13" font-weight="900" fill="#B83227">22.1%</text>

          <text x="12" y="72" font-size="11.5" font-weight="700" fill="#334155">Gross Government Debt / GDP</text>
          <rect x="12" y="78" width="120" height="20" rx="4" fill="#13294B"/>
          <text x="140" y="93" font-size="12.5" font-weight="800" fill="#13294B">9.2% (2.4× smaller!)</text>
        </svg>""",
        "right_caption": "WGI carries <strong>22.1% weight</strong>—outweighing Public Finances (19.1%) and 2.4× Gross Debt.",
        "step2_title": "SIZE OF THE GOVERNANCE NOISE WOBBLE INSIDE FITCH'S CREDIT RATING SCALE",
        "step2_html": """
        <svg viewBox="0 0 884 182" width="884" height="182">
          <!-- Bar origin x=265, scale: 1.0 step = 250px (0.5 -> 390, 1.0 -> 515, 1.5 -> 640, 2.0 -> 765) -->
          <line x1="265" y1="22" x2="265" y2="158" stroke="#CBD5E1" stroke-width="1.5"/>
          <line x1="390" y1="22" x2="390" y2="158" stroke="#D97706" stroke-width="1.5" stroke-dasharray="4,4"/>
          <line x1="515" y1="22" x2="515" y2="158" stroke="#0B162C" stroke-width="2" stroke-dasharray="5,4"/>
          <line x1="640" y1="22" x2="640" y2="158" stroke="#E2E8F0" stroke-width="1"/>
          <line x1="765" y1="22" x2="765" y2="158" stroke="#E2E8F0" stroke-width="1"/>

          <text x="390" y="14" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">0.50 Cliff</text>
          <text x="515" y="14" text-anchor="middle" font-size="11.5" font-weight="900" fill="#0B162C">1.00 FULL CREDIT STEP</text>

          <!-- Highlight row for India -->
          <rect x="0" y="26" width="884" height="32" rx="5" fill="#FDECEB"/>
          <text x="10" y="47" font-size="13.5" font-weight="900" fill="#B83227">India (BBB− · 1 Step Above Junk)</text>
          <rect x="265" y="35" width="328" height="14" rx="4" fill="#E07A5F"/>
          <rect x="593" y="35" width="125" height="14" rx="4" fill="#B83227"/>
          <text x="728" y="47" font-size="13" font-weight="900" fill="#B83227">1.31–1.81 Steps</text>

          <!-- Row 2: Brazil & Vietnam -->
          <text x="10" y="80" font-size="13" font-weight="700" fill="#0F172A">Brazil &amp; Vietnam</text>
          <rect x="265" y="69" width="300" height="13" rx="4" fill="#64748B"/>
          <rect x="565" y="69" width="125" height="13" rx="4" fill="#13294B"/>
          <text x="700" y="80" font-size="12.5" font-weight="800" fill="#13294B">1.20–1.70 Steps</text>

          <!-- Row 3: Global Median -->
          <text x="10" y="112" font-size="13" font-weight="800" fill="#0F172A">Global Median (206 Nations)</text>
          <rect x="265" y="101" width="250" height="13" rx="4" fill="#F59E0B"/>
          <rect x="515" y="101" width="88" height="13" rx="4" fill="#B45309"/>
          <text x="613" y="112" font-size="12.5" font-weight="900" fill="#B45309">1.00–1.35 Steps</text>

          <!-- Row 4: Germany & UK -->
          <text x="10" y="144" font-size="13" font-weight="700" fill="#475569">Germany &amp; United Kingdom</text>
          <rect x="265" y="133" width="173" height="13" rx="4" fill="#84A98C"/>
          <rect x="438" y="133" width="60" height="13" rx="4" fill="#1B6B3F"/>
          <rect x="504" y="130" width="110" height="18" rx="3" fill="#FFFFFF"/>
          <text x="508" y="144" font-size="12.5" font-weight="800" fill="#1B6B3F">0.69–0.93 Steps</text>

          <!-- X Axis Labels -->
          <text x="265" y="175" text-anchor="middle" font-size="11" fill="#64748B">0.0</text>
          <text x="390" y="175" text-anchor="middle" font-size="11" fill="#64748B">0.5 Steps</text>
          <text x="515" y="175" text-anchor="middle" font-size="11" font-weight="800" fill="#0B162C">1.0 Full Step</text>
          <text x="640" y="175" text-anchor="middle" font-size="11" fill="#64748B">1.5 Steps</text>
          <text x="765" y="175" text-anchor="middle" font-size="11" fill="#64748B">2.0 Steps</text>
        </svg>""",
        "step3_title": "WHAT THIS MEANS FOR SOVEREIGN DEBT & BORROWING COSTS",
        "step3_html": """
        <div class="grid-3-cell c1"><div class="stat-card red">
          <div class="stat-kicker">OVER HALF THE WORLD</div>
          <div class="stat-big">52%–77%</div>
          <div class="stat-desc">Of all 206 countries carry <strong>at least 1 full credit-rating step</strong> of pure WGI survey noise.</div>
        </div></div>
        <div class="grid-3-cell c2"><div class="stat-card amber">
          <div class="stat-kicker">INDIA ON THE CLIFF</div>
          <div class="stat-big">BB+ ↔ BBB</div>
          <div class="stat-desc">At BBB− (1 step above junk), India's 1.3–1.8 step noise band straddles <strong>junk and upgrade</strong>.</div>
        </div></div>
        <div class="grid-3-cell c3"><div class="stat-card">
          <div class="stat-kicker">MODEL POWER</div>
          <div class="stat-big">79% Within ±1</div>
          <div class="stat-desc">38% of Fitch ratings match its formula exactly (79% within ±1 step)—noise isn't harmless.</div>
        </div></div>""",
        "pill_cls": "",
        "bottom_pill": "WHY IT MATTERS",
        "bottom_text": "One credit-rating step moves interest rates for an entire country—yet Fitch's #1 variable wobbles by <strong>over a full notch</strong> from perception noise alone.",
        "source": "Fitch Criteria (27 Apr 2026) & WGI 2026 (n = 206)",
    },

    # ------------------------------------------------------------------
    # CARD 05: CELSIUS PLUGGED INTO A FAHRENHEIT RULE (SCALE-SWAP SHOCK)
    # ------------------------------------------------------------------
    {
        "num": 5,
        "title_html": '<span class="accent">Celsius</span> Plugged Into a <span class="gold">Fahrenheit</span> Rule',
        "subtitle": "Both temperature scales work fine on their own—but plugging Celsius into a Fahrenheit grading formula scrambles two-thirds of the class.",
        "step1_title": "THE SILENT UNIT MISMATCH INTRODUCED BY WGI 2026",
        "left_pill": "WHAT FITCH'S FORMULA EXPECTS",
        "left_tag": "Country Ranks (0–100)",
        "left_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <line x1="25" y1="56" x2="355" y2="56" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>
          <circle cx="38" cy="56" r="8" fill="#1B6B3F"/>
          <circle cx="98" cy="56" r="8" fill="#1B6B3F"/>
          <circle cx="158" cy="56" r="8" fill="#1B6B3F"/>
          <circle cx="218" cy="56" r="8" fill="#1B6B3F"/>
          <circle cx="278" cy="56" r="8" fill="#1B6B3F"/>
          <circle cx="340" cy="56" r="8" fill="#1B6B3F"/>
          <text x="25" y="88" font-size="11" font-weight="800" fill="#475569">0 (Lowest)</text>
          <text x="190" y="32" text-anchor="middle" font-size="12" font-weight="800" fill="#1B6B3F">Evenly Spread 0 → 100 Ranks</text>
          <text x="355" y="88" text-anchor="end" font-size="11" font-weight="800" fill="#475569">100 (Highest)</text>
        </svg>""",
        "left_caption": "Fitch's April 2026 equation was built for <strong>even 0–100 percentile ranks</strong>.",
        "right_pill": "WHAT WGI 2026 NOW SHIPS",
        "right_tag": "Squeezed 0–100 Score",
        "right_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <line x1="25" y1="56" x2="355" y2="56" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>
          <rect x="92" y="40" width="196" height="32" rx="8" fill="#FEE2E2" stroke="#C93B2B" stroke-width="1.5" stroke-dasharray="4,3"/>
          <circle cx="115" cy="56" r="7" fill="#C93B2B"/>
          <circle cx="145" cy="56" r="7" fill="#C93B2B"/>
          <circle cx="178" cy="56" r="7" fill="#C93B2B"/>
          <circle cx="210" cy="56" r="7" fill="#C93B2B"/>
          <circle cx="242" cy="56" r="7" fill="#C93B2B"/>
          <circle cx="268" cy="56" r="7" fill="#C93B2B"/>
          <text x="56" y="61" text-anchor="middle" font-size="16" font-weight="900" fill="#C93B2B">→</text>
          <text x="324" y="61" text-anchor="middle" font-size="16" font-weight="900" fill="#C93B2B">←</text>
          <text x="190" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#B83227">Top &amp; Bottom Squeezed Inward!</text>
          <text x="25" y="90" font-size="10.5" fill="#64748B">0 (Empty)</text>
          <text x="355" y="90" text-anchor="end" font-size="10.5" fill="#64748B">100 (Empty)</text>
        </svg>""",
        "right_caption": "WGI 2026 dropped ranks from its main file in favor of a <strong>tail-squeezed score</strong>.",
        "step2_title": "FAKE CREDIT-RATING SHIFTS IF ANALYSTS PLUG WGI'S DEFAULT FILE INTO FITCH'S FORMULA",
        "step2_html": """
        <svg viewBox="0 0 884 182" width="884" height="182">
          <!-- Center zero axis at x=420; scale: 1.0 step = 190px -->
          <line x1="325" y1="22" x2="325" y2="164" stroke="#C93B2B" stroke-width="1.3" stroke-dasharray="4,4"/>
          <line x1="420" y1="18" x2="420" y2="164" stroke="#0B162C" stroke-width="2"/>
          <line x1="515" y1="22" x2="515" y2="164" stroke="#1B6B3F" stroke-width="1.3" stroke-dasharray="4,4"/>
          <line x1="610" y1="22" x2="610" y2="164" stroke="#94A3B8" stroke-width="1" stroke-dasharray="3,4"/>

          <text x="325" y="14" text-anchor="middle" font-size="10.5" font-weight="800" fill="#B83227">−0.50 Cliff</text>
          <text x="420" y="13" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">0.00</text>
          <text x="515" y="14" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1B6B3F">+0.50 Cliff</text>
          <text x="610" y="14" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">+1.00 Full Step</text>

          <!-- Losers -->
          <text x="10" y="42" font-size="13" font-weight="800" fill="#0F172A">Luxembourg / Japan</text>
          <rect x="296" y="30" width="124" height="15" rx="3" fill="#C93B2B"/>
          <text x="288" y="42" text-anchor="end" font-size="12.2" font-weight="900" fill="#B83227">−0.65 / −0.64</text>
          <rect x="430" y="29" width="236" height="17" rx="3" fill="#FFFFFF"/>
          <text x="434" y="42" font-size="11.5" font-weight="700" fill="#64748B">AAA/AA nations artificially penalized</text>

          <text x="10" y="72" font-size="13" font-weight="700" fill="#0F172A">UK / Germany</text>
          <rect x="331" y="60" width="89" height="15" rx="3" fill="#E07A5F"/>
          <rect x="234" y="59" width="90" height="17" rx="3" fill="#FFFFFF"/>
          <text x="322" y="72" text-anchor="end" font-size="12" font-weight="800" fill="#B83227">−0.47 / −0.46</text>

          <!-- Gainers -->
          <text x="10" y="102" font-size="13" font-weight="900" fill="#0F172A">India &amp; China</text>
          <rect x="420" y="90" width="127" height="15" rx="3" fill="#2B6CB0"/>
          <rect x="554" y="89" width="185" height="17" rx="3" fill="#FFFFFF"/>
          <text x="556" y="102" font-size="12.2" font-weight="900" fill="#1E40AF">+0.67 Steps (Artificial Boost)</text>

          <text x="10" y="132" font-size="13" font-weight="700" fill="#0F172A">Brazil / Mexico</text>
          <rect x="420" y="120" width="238" height="15" rx="3" fill="#1B6B3F"/>
          <text x="666" y="132" font-size="12" font-weight="800" fill="#1B6B3F">+0.89 / +1.25 Steps</text>

          <text x="10" y="160" font-size="13" font-weight="800" fill="#0F172A">Russia / Zimbabwe</text>
          <rect x="420" y="148" width="342" height="15" rx="3" fill="#0F766E"/>
          <text x="770" y="160" font-size="12.2" font-weight="900" fill="#0F766E">+1.67 / +1.80</text>
        </svg>""",
        "step3_title": "HOW BIG IS THE SILENT SCALE-SWAP HAZARD?",
        "step3_html": """
        <div class="grid-3-cell c1"><div class="stat-card red">
          <div class="stat-kicker">CROSS ROUNDING CLIFF</div>
          <div class="stat-big">64.6%</div>
          <div class="stat-desc"><strong>133 of 206 nations</strong> shift by at least half a credit notch if scales are swapped.</div>
        </div></div>
        <div class="grid-3-cell c2"><div class="stat-card amber">
          <div class="stat-kicker">FULL-NOTCH DISTORTION</div>
          <div class="stat-big">35.9%</div>
          <div class="stat-desc"><strong>74 of 206 nations</strong> jump or fall by a full credit rating step (up to +1.80 steps).</div>
        </div></div>
        <div class="grid-3-cell c3"><div class="stat-card green">
          <div class="stat-kicker">SIMPLE 1-COLUMN FIX</div>
          <div class="stat-big">Ship Both</div>
          <div class="stat-desc">Keeping percentile ranks beside 0–100 scores in WGI's default workbook fixes this overnight.</div>
        </div></div>""",
        "pill_cls": "gold",
        "bottom_pill": "OPERATIONAL RISK",
        "bottom_text": "WGI's new 0–100 score is fine on its own—but until Fitch updates its credit formula, plugging in WGI's default column <strong>corrupts 65% of countries</strong>.",
        "source": "WGI 2026 Workbook vs. Fitch Criteria (n = 206)",
    },

    # ------------------------------------------------------------------
    # CARD 06: REWRITING YESTERDAY'S WEATHER REPORT (INDIA CASE STUDY)
    # ------------------------------------------------------------------
    {
        "num": 6,
        "title_html": 'Rewriting Yesterday’s <span class="accent">Weather Report</span>',
        "subtitle": "Imagine a weather office quietly revising past years upward and recent years downward—making a decade of progress vanish on paper overnight.",
        "step1_title": "HOW WGI 2026 REWROTE INDIA'S PAST WITHOUT REAL EVENTS CHANGING",
        "left_pill": "WHAT WGI 2024 REPORTED",
        "left_tag": "+6.19 Rank Gain",
        "left_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <line x1="36" y1="84" x2="344" y2="84" stroke="#CBD5E1" stroke-width="1.5"/>
          <polyline points="48,72 118,62 188,50 258,40 328,24" fill="none" stroke="#1B6B3F" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="48" cy="72" r="6" fill="#1B6B3F"/>
          <circle cx="328" cy="24" r="7" fill="#1B6B3F"/>
          <text x="48" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">2014</text>
          <text x="328" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">2023</text>
          <rect x="128" y="10" width="134" height="24" rx="5" fill="#E6F4EC"/>
          <text x="195" y="26" text-anchor="middle" font-size="12" font-weight="900" fill="#1B6B3F">Steady +6.19 Rise</text>
        </svg>""",
        "left_caption": "Legacy WGI 2024 showed India climbing <strong>+6.19 rank points</strong> from 2014 to 2023.",
        "right_pill": "HOW WGI 2026 REWROTE IT",
        "right_tag": "85% Gain Erased!",
        "right_svg": """
        <svg viewBox="0 0 380 108" width="380" height="108">
          <line x1="36" y1="84" x2="344" y2="84" stroke="#CBD5E1" stroke-width="1.5"/>
          <line x1="215" y1="10" x2="215" y2="86" stroke="#0B162C" stroke-width="1.8" stroke-dasharray="4,3"/>
          <text x="215" y="100" text-anchor="middle" font-size="10.5" font-weight="900" fill="#0B162C">2020 FLIP</text>
          <rect x="42" y="14" width="166" height="22" rx="4" fill="#E6F4EC"/>
          <text x="125" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1B6B3F">2005–19 Pushed UP ↑</text>
          <rect x="222" y="14" width="124" height="22" rx="4" fill="#FDECEB"/>
          <text x="284" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#B83227">2020–23 Down ↓</text>
          <polyline points="48,54 130,44 205,46 250,62 328,58" fill="none" stroke="#C93B2B" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="48" cy="54" r="6" fill="#C93B2B"/>
          <circle cx="328" cy="58" r="7" fill="#C93B2B"/>
          <text x="48" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">2014</text>
          <text x="328" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">2023</text>
        </svg>""",
        "right_caption": "A <strong>2020 sign flip</strong> cut the same decade's gain to +0.95—and flipped 2016–23 negative.",
        "step2_title": "NOT ONE ROGUE INDEX: HOW THE NGO CLUSTER MOVES INDIA'S CREDIT RATING BASELINE (2025)",
        "step2_html": """
        <svg viewBox="0 0 884 176" width="884" height="176">
          <line x1="286" y1="22" x2="286" y2="162" stroke="#94A3B8" stroke-width="1.5"/>
          <line x1="666" y1="22" x2="666" y2="162" stroke="#C93B2B" stroke-width="2.2" stroke-dasharray="5,4"/>
          <rect x="540" y="0" width="252" height="20" rx="4" fill="#FDECEB"/>
          <text x="666" y="14" text-anchor="middle" font-size="11" font-weight="900" fill="#B83227">Fitch +0.50 Upgrade Cliff (BBB− → BBB)</text>

          <text x="8" y="48" font-size="13" font-weight="700" fill="#334155">Drop V-Dem Alone</text>
          <rect x="286" y="35" width="61" height="18" rx="4" fill="#64748B"/>
          <text x="356" y="49" font-size="12.5" font-weight="800" fill="#475569">+0.08 Steps (Tiny — NOT one NGO!)</text>

          <text x="8" y="83" font-size="13" font-weight="700" fill="#334155">Drop V-Dem + Freedom House + RSF</text>
          <rect x="286" y="70" width="99" height="18" rx="4" fill="#13294B"/>
          <text x="394" y="84" font-size="12.5" font-weight="800" fill="#13294B">+0.13 Steps (Still modest)</text>

          <text x="8" y="119" font-size="13.5" font-weight="900" fill="#0F766E">Drop NGO Cluster (All 200 Nations)</text>
          <rect x="286" y="105" width="445" height="20" rx="4" fill="#0F766E"/>
          <text x="740" y="120" font-size="13" font-weight="900" fill="#0F766E">+0.59 Steps ✓</text>

          <text x="8" y="153" font-size="13" font-weight="800" fill="#1B6B3F">Drop NGO Cluster (India Alone)</text>
          <rect x="286" y="140" width="466" height="18" rx="4" fill="#1B6B3F"/>
          <text x="761" y="154" font-size="12.5" font-weight="900" fill="#1B6B3F">+0.61 Steps ✓</text>
        </svg>""",
        "step3_title": "WHAT THE INDIA STRESS TEST PROVES",
        "step3_html": """
        <div class="grid-3-cell c1"><div class="stat-card red">
          <div class="stat-kicker">RETROACTIVE ERASURE</div>
          <div class="stat-big">85% Gone</div>
          <div class="stat-desc">WGI 2026 erased 85% of India's 2014–23 gain solely via a retroactive rewrite.</div>
        </div></div>
        <div class="grid-3-cell c2"><div class="stat-card">
          <div class="stat-kicker">FAIR ATTRIBUTION</div>
          <div class="stat-big">Not 1 NGO</div>
          <div class="stat-desc">Removing V-Dem alone moves India only <strong>+0.08 notches</strong>; the drag is cluster-wide.</div>
        </div></div>
        <div class="grid-3-cell c3"><div class="stat-card green">
          <div class="stat-kicker">GLOBAL RE-RANKING</div>
          <div class="stat-big">BBB− → BBB</div>
          <div class="stat-desc">Even re-ranking all 200 nations together, dropping NGOs lifts India <strong>+0.585 notches</strong>.</div>
        </div></div>""",
        "pill_cls": "green",
        "bottom_pill": "FAIR BOUNDARY",
        "bottom_text": "NGOs shouldn't be silenced—but <strong>one correlated cluster</strong> shouldn't single-handedly hold back a nation's credit baseline, and past scores should be frozen.",
        "source": "WGI 2024 vs. 2026 Overlap & Global GE (n = 200)",
    },
]


def render_all(out_dir: Path = Path(".")) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for card in CARDS:
        html = build_card_html(card)
        pdf_bytes = weasyprint.HTML(string=html).write_pdf()
        pdf = pdfium.PdfDocument(pdf_bytes)
        assert len(pdf) == 1, f"Card {card['num']} spilled onto {len(pdf)} pages!"
        page = pdf[0]
        bitmap = page.render(scale=2.0)  # 2000 x 2080 px crisp retina PNG
        pil_img = bitmap.to_pil()
        out_path = out_dir / f"wgi_card_{card['num']:02d}.png"
        pil_img.save(out_path, format="PNG", optimize=True)
        print(f"[PASS] Rendered {out_path} ({pil_img.size[0]}x{pil_img.size[1]} px, 1 page exact)")


if __name__ == "__main__":
    render_all()
