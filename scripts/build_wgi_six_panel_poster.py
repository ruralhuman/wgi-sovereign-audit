#!/usr/bin/env python3
"""
WGI 2026 Sovereign Audit (v2.1.0) — Six-Panel Editorial Summary Poster
Generates a single-sheet, print- and web-ready 6-panel visual poster
(wgi_2026_flaws_six_panel_v2.1.png) matching the mutursprache.de editorial format.
"""
from __future__ import annotations

from pathlib import Path
import weasyprint
import pypdfium2 as pdfium

CSS = """
@page {
  size: 1120px 1410px;
  margin: 0;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1120px;
  height: 1410px;
  background: #F6F3EC;
  color: #1A2332;
  font-family: 'Lato', 'Google Sans', 'DejaVu Sans', sans-serif;
  position: relative;
  overflow: hidden;
}

/* Top Masthead Banner */
.masthead {
  background: #0B162C;
  padding: 20px 36px 17px 36px;
  text-align: center;
  border-bottom: 5px solid #FFB703;
}
.top-pill {
  display: inline-block;
  background: #FFFFFF;
  color: #0B162C;
  font-size: 12px;
  font-weight: 900;
  letter-spacing: 1.4px;
  text-transform: uppercase;
  padding: 4px 18px;
  border-radius: 999px;
  margin-bottom: 9px;
}
.mast-title {
  color: #FFFFFF;
  font-size: 38px;
  font-weight: 900;
  letter-spacing: 0.4px;
  line-height: 1.08;
  text-transform: uppercase;
  margin-bottom: 6px;
}
.mast-title .gold { color: #FFB703; }
.mast-sub {
  color: #DCE5F2;
  font-size: 17.5px;
  font-weight: 500;
  margin-bottom: 9px;
}
.mast-meta {
  display: inline-block;
  border-top: 1px solid rgba(255,255,255,0.22);
  padding-top: 7px;
  color: #CBD5E1;
  font-size: 12.2px;
  font-weight: 600;
}
.mast-meta strong { color: #FFFFFF; }

/* 2 x 3 Panel Grid */
.grid-wrap {
  padding: 18px 26px 10px 26px;
}
.panel-row {
  display: table;
  width: 100%;
  table-layout: fixed;
  margin-bottom: 15px;
}
.panel-row:last-child { margin-bottom: 0; }
.panel-cell {
  display: table-cell;
  width: 50%;
  vertical-align: top;
}
.panel-cell.left { padding-right: 9px; }
.panel-cell.right { padding-left: 9px; }

.card {
  background: #FFFFFF;
  border: 1.5px solid #D6CFC2;
  border-radius: 12px;
  overflow: hidden;
  height: 348px;
}
.card-head {
  background: #9E2A2B;
  color: #FFFFFF;
  padding: 10px 16px;
  font-size: 14px;
  font-weight: 900;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  line-height: 1.2;
}

.card-body {
  display: table;
  width: 100%;
  table-layout: fixed;
  height: 306px;
  padding: 12px 14px 12px 16px;
}
.card-text {
  display: table-cell;
  width: 52%;
  vertical-align: middle;
  padding-right: 12px;
}
.card-art {
  display: table-cell;
  width: 48%;
  vertical-align: middle;
  text-align: center;
}

.meta-label {
  font-size: 10.8px;
  font-weight: 900;
  letter-spacing: 0.8px;
  color: #9E2A2B;
  text-transform: uppercase;
  margin-bottom: 3px;
}
.meta-name {
  font-size: 18px;
  font-weight: 900;
  color: #0B162C;
  line-height: 1.15;
  margin-bottom: 7px;
}
.meta-desc {
  font-size: 13.3px;
  line-height: 1.4;
  color: #334155;
  margin-bottom: 13px;
}
.data-box {
  background: #F8F6F1;
  border-left: 3.5px solid #0B162C;
  border-radius: 0 6px 6px 0;
  padding: 9px 11px;
}
.data-label {
  font-size: 10.5px;
  font-weight: 900;
  letter-spacing: 0.7px;
  color: #0B162C;
  text-transform: uppercase;
  margin-bottom: 4px;
}
.data-line {
  font-size: 12.3px;
  line-height: 1.38;
  color: #1E293B;
  margin-bottom: 4px;
}
.data-line:last-child { margin-bottom: 0; }
.data-line strong { color: #9E2A2B; }
.data-line strong.navy { color: #0B162C; }
.data-line strong.green { color: #1B6B3F; }

/* Bottom Key Takeaway Banner */
.takeaway-wrap {
  padding: 6px 26px 0 26px;
}
.takeaway-box {
  background: #FFFBF0;
  border: 2px solid #D97706;
  border-radius: 10px;
  padding: 13px 22px;
  text-align: center;
}
.takeaway-main {
  font-size: 15.2px;
  font-weight: 800;
  color: #0B162C;
  line-height: 1.35;
  margin-bottom: 3px;
}
.takeaway-main .tag {
  color: #9E2A2B;
  font-weight: 900;
}
.takeaway-sub {
  font-size: 13.5px;
  font-weight: 700;
  color: #1B6B3F;
}

/* Footer pinned on one razor-sharp line */
.footer {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 40px;
  padding: 0 26px;
  border-top: 1px solid #D6CFC2;
  background: #ECE7DC;
  display: table;
  width: 100%;
  font-size: 11px;
  color: #475569;
}
.footer-left { display: table-cell; vertical-align: middle; white-space: nowrap; }
.footer-right { display: table-cell; vertical-align: middle; text-align: right; white-space: nowrap; font-weight: 800; color: #0B162C; }
.footer strong { color: #0B162C; }
"""

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<style>{CSS}</style>
</head>
<body>
  <div class="masthead">
    <div class="top-pill">OPEN-SCIENCE SOVEREIGN AUDIT · RELEASE v2.1.0</div>
    <div class="mast-title">WHEN PERCEPTION NOISE MOVES <span class="gold">CREDIT &amp; AID</span></div>
    <div class="mast-sub">World Bank WGI 2026 Forensic Audit · 6 Structural Flaws, Everyday Metaphors &amp; Verified Data</div>
    <div class="mast-meta">
      <strong>By Ajay Kumar</strong> (with Google Gemini Neon) · mutursprache.de (ISSN 3056-6541) · CC BY-SA 4.0 · github.com/ruralhuman/wgi-sovereign-audit
    </div>
  </div>

  <div class="grid-wrap">
    <!-- ROW 1 -->
    <div class="panel-row">
      <!-- FLAW 1 -->
      <div class="panel-cell left">
        <div class="card">
          <div class="card-head">FLAW 1: THE ECHO-CHAMBER MICROPHONE</div>
          <div class="card-body">
            <div class="card-text">
              <div class="meta-label">METAPHOR</div>
              <div class="meta-name">7 Bloggers Outvote 20,000 Diners</div>
              <div class="meta-desc">Rating a restaurant by polling 7 food bloggers who copy each other—while giving 20,000 actual diners 0.6% of the vote.</div>
              <div class="data-box">
                <div class="data-label">VERIFIED DATA (v2.1)</div>
                <div class="data-line">India Voice: <strong>99.4%</strong> NGOs (73.9%) &amp; risk desks (25.5%) vs. <strong class="green">0.6%</strong> citizen/firm polls.</div>
                <div class="data-line">Equal weighting shifts top 5% global ranks by <strong>63.2 pts</strong> &amp; lifts India <strong class="green">+8.1–8.6 pts</strong>.</div>
              </div>
            </div>
            <div class="card-art">
              <svg viewBox="0 0 236 270" width="232" height="266">
                <rect x="3" y="4" width="230" height="262" rx="10" fill="#FBF9F5" stroke="#E5DFD3" stroke-width="1.2"/>
                <text x="118" y="25" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">INDIA 2025 VOICE WEIGHTS</text>

                <!-- Giant NGO Block with cleanly separated megaphone icon -->
                <rect x="16" y="38" width="204" height="84" rx="8" fill="#B83227"/>
                <polygon points="27,76 47,65 47,91 27,80" fill="#FFB703"/>
                <rect x="47" y="63" width="5" height="30" rx="2" fill="#FDE68A"/>
                <path d="M 57 70 Q 62 78 57 86" fill="none" stroke="#FDE68A" stroke-width="2" stroke-linecap="round"/>
                <path d="M 62 66 Q 69 78 62 90" fill="none" stroke="#FDE68A" stroke-width="1.8" stroke-linecap="round"/>
                <text x="145" y="75" text-anchor="middle" font-size="25" font-weight="900" fill="#FFFFFF">73.9%</text>
                <text x="145" y="96" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FEE2E2">NGOs (Negative: −0.29)</text>

                <!-- Commercial Risk Block -->
                <rect x="16" y="132" width="204" height="46" rx="8" fill="#16325C"/>
                <text x="118" y="154" text-anchor="middle" font-size="16" font-weight="900" fill="#FFFFFF">25.5% Risk Desks</text>
                <text x="118" y="170" text-anchor="middle" font-size="10.5" font-weight="600" fill="#CBD5E1">Positive signal (+0.42)</text>

                <!-- Tiny Muted Survey Bar -->
                <rect x="16" y="188" width="204" height="64" rx="8" fill="#EBF7F0" stroke="#2A7B4F" stroke-width="1.5" stroke-dasharray="4,3"/>
                <rect x="26" y="203" width="10" height="34" rx="3" fill="#1B6B3F"/>
                <text x="46" y="217" font-size="14" font-weight="900" fill="#1B6B3F">0.6% Citizen Polls</text>
                <text x="46" y="233" font-size="10.5" font-weight="700" fill="#334155">Gallup (+2.60) &amp; IMD (+2.45)</text>
                <text x="46" y="246" font-size="9.5" font-weight="800" fill="#9E2A2B">MUTED · 64× smaller than 1 NGO</text>
              </svg>
            </div>
          </div>
        </div>
      </div>

      <!-- FLAW 2 -->
      <div class="panel-cell right">
        <div class="card">
          <div class="card-head">FLAW 2: CORRELATED-ERROR MARGINS</div>
          <div class="card-body">
            <div class="card-text">
              <div class="meta-label">METAPHOR</div>
              <div class="meta-name">Ten Copies of One Newspaper</div>
              <div class="meta-desc">Buying 10 copies of the same morning paper doesn't double-check a story—it just repeats the same blind spot 10 times.</div>
              <div class="data-box">
                <div class="data-label">VERIFIED DATA (v2.1)</div>
                <div class="data-line">Overlapping mistakes widen error bars <strong>+8% to +21%</strong> (1.08×–1.21×).</div>
                <div class="data-line">Plus <strong>5%–12%</strong> stale-poll reuse = <strong>18%–29%</strong> wider real blur (CC: 1.22×).</div>
              </div>
            </div>
            <div class="card-art">
              <svg viewBox="0 0 236 270" width="232" height="266">
                <rect x="3" y="4" width="230" height="262" rx="10" fill="#FBF9F5" stroke="#E5DFD3" stroke-width="1.2"/>
                <text x="118" y="25" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">WHY ERROR BARS ARE TOO NARROW</text>

                <!-- Stacked Newspapers Illustration -->
                <rect x="36" y="38" width="128" height="72" rx="6" fill="#FEE2E2" stroke="#C93B2B" stroke-width="1.4"/>
                <rect x="48" y="48" width="128" height="72" rx="6" fill="#FECACA" stroke="#C93B2B" stroke-width="1.4"/>
                <rect x="60" y="58" width="128" height="72" rx="6" fill="#FFFFFF" stroke="#9E2A2B" stroke-width="2"/>
                <rect x="70" y="68" width="108" height="14" rx="3" fill="#9E2A2B"/>
                <text x="124" y="79" text-anchor="middle" font-size="9.5" font-weight="900" fill="#FFFFFF">THE DAILY ECHO</text>
                <rect x="70" y="88" width="52" height="6" rx="2" fill="#CBD5E1"/>
                <rect x="70" y="99" width="52" height="6" rx="2" fill="#CBD5E1"/>
                <rect x="70" y="110" width="40" height="6" rx="2" fill="#CBD5E1"/>
                <rect x="130" y="88" width="48" height="28" rx="3" fill="#FDECEB" stroke="#F07167"/>
                <text x="154" y="106" text-anchor="middle" font-size="10" font-weight="900" fill="#9E2A2B">SAME!</text>

                <!-- Stale pill -->
                <rect x="48" y="138" width="140" height="20" rx="10" fill="#FEF3C7" stroke="#D97706" stroke-width="1.2"/>
                <text x="118" y="152" text-anchor="middle" font-size="10" font-weight="900" fill="#B45309">+ RECYCLED OLD POLLS</text>

                <!-- Error Bar Comparison -->
                <text x="20" y="182" font-size="10.5" font-weight="800" fill="#475569">Published Bar (1.00×)</text>
                <rect x="20" y="188" width="134" height="17" rx="4" fill="#64748B"/>
                <text x="87" y="200" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">Assumes 0 Overlap</text>

                <text x="20" y="226" font-size="10.5" font-weight="900" fill="#9E2A2B">Real Blur (+18% to +29%)</text>
                <rect x="20" y="232" width="134" height="18" rx="4" fill="#64748B"/>
                <rect x="154" y="232" width="34" height="18" fill="#D97706"/>
                <rect x="188" y="232" width="28" height="18" rx="4" fill="#B83227"/>
                <text x="171" y="244" text-anchor="middle" font-size="8.8" font-weight="900" fill="#FFFFFF">Echo</text>
                <text x="202" y="244" text-anchor="middle" font-size="8.8" font-weight="900" fill="#FFFFFF">Old</text>
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ROW 2 -->
    <div class="panel-row">
      <!-- FLAW 3 -->
      <div class="panel-cell left">
        <div class="card">
          <div class="card-head">FLAW 3: THE 16-YEAR U.S. AID CLIFF</div>
          <div class="card-body">
            <div class="card-text">
              <div class="meta-label">METAPHOR</div>
              <div class="meta-name">Disqualified by a Blurry Camera</div>
              <div class="meta-desc">Eliminating a runner for missing a line by 1 mm when the finish-line camera itself blurs by 30 cm.</div>
              <div class="data-box">
                <div class="data-label">VERIFIED DATA (FY2012–FY2027)</div>
                <div class="data-line"><strong>72.0%</strong> (108/150) of MCC aid blocks sat inside WGI's own 90% blur (<strong>76%–81%</strong> real).</div>
                <div class="data-line"><strong>9 nations</strong> failed at exact <strong>0.000</strong>—gating $300M–$700M grants.</div>
              </div>
            </div>
            <div class="card-art">
              <svg viewBox="0 0 236 270" width="232" height="266">
                <rect x="3" y="4" width="230" height="262" rx="10" fill="#FBF9F5" stroke="#E5DFD3" stroke-width="1.2"/>
                <text x="118" y="25" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">FINISH-LINE BLUR TRAP</text>

                <!-- Camera / Blurry Band visual -->
                <rect x="16" y="36" width="204" height="112" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>
                <rect x="124" y="37" width="95" height="110" rx="0" fill="#EBF7F0"/>
                <rect x="66" y="54" width="116" height="62" rx="8" fill="#FCA5A5" opacity="0.48"/>
                <!-- Dashed line stops cleanly ABOVE cutoff label -->
                <line x1="124" y1="42" x2="124" y2="122" stroke="#0B162C" stroke-width="2.4" stroke-dasharray="5,4"/>
                <line x1="74" y1="85" x2="174" y2="85" stroke="#B83227" stroke-width="5" stroke-linecap="round"/>
                <circle cx="122" cy="85" r="7" fill="#B83227"/>

                <text x="66" y="50" text-anchor="middle" font-size="9.5" font-weight="900" fill="#B83227">REJECT</text>
                <text x="174" y="50" text-anchor="middle" font-size="9.5" font-weight="900" fill="#1B6B3F">PASS AID</text>
                <rect x="82" y="126" width="84" height="16" rx="3" fill="#FFFFFF" opacity="0.92"/>
                <text x="124" y="138" text-anchor="middle" font-size="9.5" font-weight="900" fill="#0B162C">CUTOFF 0.000</text>
                <rect x="24" y="69" width="60" height="32" rx="4" fill="#B83227"/>
                <text x="54" y="83" text-anchor="middle" font-size="9" font-weight="900" fill="#FFFFFF">BLOCKED</text>
                <text x="54" y="95" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FEE2E2">at 0.000!</text>

                <!-- Bottom stat bar -->
                <text x="118" y="170" text-anchor="middle" font-size="10.5" font-weight="900" fill="#0B162C">150 CORRUPTION REJECTIONS</text>
                <rect x="16" y="178" width="204" height="22" rx="5" fill="#CBD5E1"/>
                <rect x="16" y="178" width="147" height="22" rx="5" fill="#B83227"/>
                <text x="89" y="193" text-anchor="middle" font-size="10.5" font-weight="900" fill="#FFFFFF">72.0% IN BLUR</text>
                <text x="191" y="193" text-anchor="middle" font-size="9.5" font-weight="800" fill="#334155">28%</text>

                <rect x="16" y="212" width="204" height="42" rx="7" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
                <text x="118" y="229" text-anchor="middle" font-size="10.5" font-weight="900" fill="#B45309">9 Exact-Zero Failures</text>
                <text x="118" y="244" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">El Salvador '19 · Kenya '20 · PH '18/'24</text>
              </svg>
            </div>
          </div>
        </div>
      </div>

      <!-- FLAW 4 -->
      <div class="panel-cell right">
        <div class="card">
          <div class="card-head">FLAW 4: CREDIT-RATING NOISE BAND</div>
          <div class="card-body">
            <div class="card-text">
              <div class="meta-label">METAPHOR</div>
              <div class="meta-name">The Wobbling Bathroom Scale</div>
              <div class="meta-desc">Stepping on a scale that wobbles ±10 kilos when a single step separates safe "investment grade" from "junk" debt.</div>
              <div class="data-box">
                <div class="data-label">VERIFIED DATA (FITCH APR 2026)</div>
                <div class="data-line">WGI is Fitch's <strong>#1 variable (22.1%</strong> = <strong>2.4×</strong> Gross Government Debt).</div>
                <div class="data-line"><strong>52%–77%</strong> of 206 nations carry <strong>≥1 full step</strong> of noise (India: <strong>1.31–1.81</strong>).</div>
              </div>
            </div>
            <div class="card-art">
              <svg viewBox="0 0 236 270" width="232" height="266">
                <rect x="3" y="4" width="230" height="262" rx="10" fill="#FBF9F5" stroke="#E5DFD3" stroke-width="1.2"/>
                <text x="118" y="24" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">WOBBLE AROUND INDIA'S BBB−</text>

                <!-- Bathroom scale / gauge dial (widened & clean clearance for all labels) -->
                <rect x="16" y="34" width="204" height="130" rx="12" fill="#FFFFFF" stroke="#16325C" stroke-width="2"/>
                <!-- Top BBB- badge clearly ABOVE the arc -->
                <rect x="94" y="40" width="48" height="16" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
                <text x="118" y="52" text-anchor="middle" font-size="10.2" font-weight="900" fill="#0B162C">BBB−</text>

                <!-- Gauge arc centered at (118, 128), radius 56 -->
                <path d="M 62 128 A 56 56 0 0 1 95 77" fill="none" stroke="#C93B2B" stroke-width="14" stroke-linecap="round"/>
                <path d="M 95 77 A 56 56 0 0 1 141 77" fill="none" stroke="#FFB703" stroke-width="14"/>
                <path d="M 141 77 A 56 56 0 0 1 174 128" fill="none" stroke="#1B6B3F" stroke-width="14" stroke-linecap="round"/>

                <!-- Wobbling ghost needles & center needle -->
                <line x1="118" y1="128" x2="84" y2="94" stroke="#C93B2B" stroke-width="2" stroke-dasharray="3,2"/>
                <line x1="118" y1="128" x2="152" y2="94" stroke="#1B6B3F" stroke-width="2" stroke-dasharray="3,2"/>
                <line x1="118" y1="128" x2="118" y2="82" stroke="#0B162C" stroke-width="3.2" stroke-linecap="round"/>
                <circle cx="118" cy="128" r="5.5" fill="#0B162C"/>

                <!-- Clean labels BELOW pivot inside dial -->
                <text x="54" y="152" text-anchor="middle" font-size="9.8" font-weight="900" fill="#B83227">BB+ JUNK</text>
                <text x="118" y="152" text-anchor="middle" font-size="9.5" font-weight="900" fill="#B45309">↔ WOBBLE ↔</text>
                <text x="184" y="152" text-anchor="middle" font-size="9.8" font-weight="900" fill="#1B6B3F">BBB UP</text>

                <!-- Mini weight comparison below -->
                <text x="18" y="185" font-size="10.5" font-weight="900" fill="#9E2A2B">Fitch #1: WGI Perceptions (22.1%)</text>
                <rect x="18" y="191" width="200" height="16" rx="4" fill="#B83227"/>
                <text x="18" y="226" font-size="10.5" font-weight="800" fill="#16325C">Gross Public Debt / GDP (9.2%)</text>
                <rect x="18" y="232" width="83" height="16" rx="4" fill="#16325C"/>
                <text x="109" y="244" font-size="10.5" font-weight="900" fill="#16325C">2.4× smaller!</text>
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ROW 3 -->
    <div class="panel-row">
      <!-- FLAW 5 -->
      <div class="panel-cell left">
        <div class="card">
          <div class="card-head">FLAW 5: THE WGI 2026 SCALE-SWAP SHOCK</div>
          <div class="card-body">
            <div class="card-text">
              <div class="meta-label">METAPHOR</div>
              <div class="meta-name">Celsius in a Fahrenheit Rule</div>
              <div class="meta-desc">Swapping temperature scales mid-exam without updating the grading key—scrambling two-thirds of the class.</div>
              <div class="data-box">
                <div class="data-label">VERIFIED DATA (206 NATIONS)</div>
                <div class="data-line">WGI 2026 dropped ranks for a tail-squeezed 0–100 score.</div>
                <div class="data-line">Swapping scales shifts <strong>64.6%</strong> (133/206) <strong>≥0.50 steps</strong> (<strong>35.9% ≥1.0</strong>).</div>
              </div>
            </div>
            <div class="card-art">
              <svg viewBox="0 0 236 270" width="232" height="266">
                <rect x="3" y="4" width="230" height="262" rx="10" fill="#FBF9F5" stroke="#E5DFD3" stroke-width="1.2"/>
                <text x="118" y="25" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">SILENT UNIT MISMATCH</text>

                <!-- Two contrasting scale badges -->
                <rect x="16" y="36" width="90" height="58" rx="8" fill="#EBF7F0" stroke="#1B6B3F" stroke-width="1.6"/>
                <text x="61" y="57" text-anchor="middle" font-size="16" font-weight="900" fill="#1B6B3F">°F</text>
                <text x="61" y="72" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0B162C">Fitch Expects</text>
                <text x="61" y="84" text-anchor="middle" font-size="9" font-weight="700" fill="#475569">0–100 Ranks</text>

                <text x="118" y="71" text-anchor="middle" font-size="18" font-weight="900" fill="#B83227">≠</text>

                <rect x="130" y="36" width="90" height="58" rx="8" fill="#FDECEB" stroke="#C93B2B" stroke-width="1.6"/>
                <text x="175" y="57" text-anchor="middle" font-size="16" font-weight="900" fill="#B83227">°C</text>
                <text x="175" y="72" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0B162C">WGI 2026 File</text>
                <text x="175" y="84" text-anchor="middle" font-size="9" font-weight="700" fill="#475569">Squeezed Score</text>

                <!-- Mini Diverging Shift Chart -->
                <text x="118" y="114" text-anchor="middle" font-size="10.2" font-weight="900" fill="#0B162C">FAKE CREDIT-STEP SHIFTS</text>
                <line x1="96" y1="122" x2="96" y2="248" stroke="#0B162C" stroke-width="1.8"/>

                <text x="16" y="141" font-size="10" font-weight="800" fill="#334155">LUX/JPN</text>
                <rect x="66" y="130" width="30" height="14" rx="2" fill="#C93B2B"/>
                <text x="102" y="141" font-size="10" font-weight="900" fill="#B83227">−0.65 / −0.64</text>

                <text x="16" y="167" font-size="10" font-weight="800" fill="#334155">UK/DEU</text>
                <rect x="74" y="156" width="22" height="14" rx="2" fill="#E07A5F"/>
                <text x="102" y="167" font-size="10" font-weight="800" fill="#B83227">−0.47 / −0.46</text>

                <text x="16" y="195" font-size="10.5" font-weight="900" fill="#1E40AF">IND/CHN</text>
                <rect x="96" y="184" width="44" height="14" rx="2" fill="#2B6CB0"/>
                <text x="145" y="195" font-size="10.5" font-weight="900" fill="#1E40AF">+0.67</text>

                <text x="16" y="221" font-size="10" font-weight="800" fill="#334155">BRA/MEX</text>
                <rect x="96" y="210" width="64" height="14" rx="2" fill="#1B6B3F"/>
                <text x="165" y="221" font-size="9.8" font-weight="800" fill="#1B6B3F">+0.89/+1.25</text>

                <text x="16" y="247" font-size="10" font-weight="800" fill="#334155">RUS/ZWE</text>
                <rect x="96" y="236" width="88" height="14" rx="2" fill="#0F766E"/>
                <text x="189" y="247" font-size="10" font-weight="900" fill="#0F766E">+1.80</text>
              </svg>
            </div>
          </div>
        </div>
      </div>

      <!-- FLAW 6 -->
      <div class="panel-cell right">
        <div class="card">
          <div class="card-head">FLAW 6: RETROACTIVE FLIP &amp; NGO DRAG</div>
          <div class="card-body">
            <div class="card-text">
              <div class="meta-label">METAPHOR</div>
              <div class="meta-name">Rewriting Yesterday's Weather</div>
              <div class="meta-desc">Quietly nudging past years upward and recent years downward—making a decade of progress vanish on paper.</div>
              <div class="data-box">
                <div class="data-label">VERIFIED DATA (INDIA STRESS TEST)</div>
                <div class="data-line"><strong>2020 sign flip</strong> erased <strong>85%</strong> of India's 2014–23 gain (+6.19 → +0.95).</div>
                <div class="data-line">V-Dem alone = <strong class="navy">+0.08</strong>; dropping NGOs globally lifts India <strong class="green">+0.59 steps</strong> (BBB).</div>
              </div>
            </div>
            <div class="card-art">
              <svg viewBox="0 0 236 270" width="232" height="266">
                <rect x="3" y="4" width="230" height="262" rx="10" fill="#FBF9F5" stroke="#E5DFD3" stroke-width="1.2"/>
                <text x="118" y="25" text-anchor="middle" font-size="11" font-weight="900" fill="#0B162C">INDIA 2014→2023 SIGN FLIP</text>

                <!-- Mini Vintage Flip Chart (all text strictly inside box!) -->
                <rect x="14" y="34" width="208" height="114" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>
                <!-- Dashed flip line stops cleanly above 2020 FLIP label -->
                <line x1="128" y1="40" x2="128" y2="128" stroke="#0B162C" stroke-width="1.6" stroke-dasharray="4,3"/>
                <text x="128" y="142" text-anchor="middle" font-size="8.8" font-weight="900" fill="#0B162C">2020 FLIP</text>

                <!-- WGI 2024 rising green line -->
                <polyline points="26,122 76,102 124,84 166,76 206,58" fill="none" stroke="#1B6B3F" stroke-width="3.2" stroke-linecap="round"/>
                <circle cx="206" cy="58" r="4.5" fill="#1B6B3F"/>
                <text x="212" y="50" text-anchor="end" font-size="9.5" font-weight="900" fill="#1B6B3F">WGI '24 (+6.19)</text>

                <!-- WGI 2026 seesaw red line -->
                <polyline points="26,94 76,68 124,62 166,100 206,96" fill="none" stroke="#C93B2B" stroke-width="3.2" stroke-linecap="round"/>
                <circle cx="206" cy="96" r="4.5" fill="#C93B2B"/>
                <text x="212" y="114" text-anchor="end" font-size="9.5" font-weight="900" fill="#B83227">WGI '26 (−85%)</text>
                <text x="26" y="142" font-size="9" font-weight="700" fill="#64748B">2014</text>
                <text x="212" y="142" text-anchor="end" font-size="9" font-weight="700" fill="#64748B">2023</text>

                <!-- Mini Cluster vs Single NGO Ladder -->
                <text x="118" y="170" text-anchor="middle" font-size="10.2" font-weight="900" fill="#0B162C">2025 INDIA CREDIT-STEP LIFT</text>
                <!-- Cliff line at x=164 -->
                <line x1="164" y1="178" x2="164" y2="250" stroke="#B83227" stroke-width="1.6" stroke-dasharray="3,3"/>
                <text x="164" y="261" text-anchor="middle" font-size="8.6" font-weight="900" fill="#B83227">+0.50 CLIFF</text>

                <text x="16" y="193" font-size="9.8" font-weight="700" fill="#334155">No V-Dem</text>
                <rect x="82" y="182" width="13" height="14" rx="2" fill="#64748B"/>
                <text x="100" y="193" font-size="9.5" font-weight="800" fill="#475569">+0.08 (Tiny)</text>

                <text x="16" y="218" font-size="9.8" font-weight="900" fill="#0F766E">Global GE</text>
                <rect x="82" y="207" width="94" height="15" rx="3" fill="#0F766E"/>
                <text x="181" y="218" font-size="10" font-weight="900" fill="#0F766E">+0.59 ✓</text>

                <text x="16" y="242" font-size="9.8" font-weight="800" fill="#1B6B3F">India Only</text>
                <rect x="82" y="231" width="98" height="14" rx="3" fill="#1B6B3F"/>
                <text x="185" y="242" font-size="10" font-weight="900" fill="#1B6B3F">+0.61 ✓</text>
              </svg>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Key Takeaway Banner -->
  <div class="takeaway-wrap">
    <div class="takeaway-box">
      <div class="takeaway-main"><span class="tag">KEY TAKEAWAY:</span> Sovereign credit ratings and U.S. aid compacts are too consequential to hinge on unexamined perception noise.</div>
      <div class="takeaway-sub">4 Concrete Fixes: Cap Source-Cluster Weights · Publish Real Correlated Error Bars · Ship Ranks Beside 0–100 Scores · Freeze Past Vintages</div>
    </div>
  </div>

  <div class="footer">
    <div class="footer-left"><strong>Independent Audit by Ajay Kumar</strong> (with Google Gemini Neon) · mutursprache.de (ISSN 3056-6541) · World Bank WGI 2024/2026, U.S. MCC (FY12–27), Fitch (Apr 2026)</div>
    <div class="footer-right">Release v2.1.0 · CC BY-SA 4.0</div>
  </div>
</body>
</html>
"""


def render_poster(out_path: Path = Path("wgi_2026_flaws_six_panel_v2.1.png")) -> None:
    pdf_bytes = weasyprint.HTML(string=HTML).write_pdf()
    pdf = pdfium.PdfDocument(pdf_bytes)
    assert len(pdf) == 1, f"Poster spilled onto {len(pdf)} pages!"
    bitmap = pdf[0].render(scale=2.0)
    pil_img = bitmap.to_pil()
    pil_img.save(out_path, format="PNG", optimize=True)
    print(f"[PASS] Rendered {out_path} ({pil_img.size[0]}x{pil_img.size[1]} px, 1 page exact)")


if __name__ == "__main__":
    render_poster()
