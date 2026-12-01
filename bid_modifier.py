
Here is a polished, executive-ready email you can copy, fill in her name and yours, and send with the HTML file attached:
Subject: Proposed Automated Approach for Weekly Bid Modifier Tuning (Interactive Walkthrough Attached)
Hi [Manager's Name],
I hope you’re doing well!
Following up on our task to automate the weekly bid modifier optimizations across the 4 DMA buckets, I’ve analyzed our historical Weeks 19–30 data, designed a proposed weekly approach, and documented the full rationale in the attached interactive walkthrough (Automated_Bid_Modifier_Optimization_Docs.html).
Please review it at your convenience and let me know if this approach looks good to you or if you’d like any alterations before we move forward.
Quick Tip to View: Please download the attached .html file and open it in Chrome or Edge—it includes interactive sliders and tabs (Sections 5 & 6) so you can test different Target % splits directly in your browser.
How to Navigate the Document (Section-by-Section Guide)
1. Business Problem & Scope: Recaps the $100M / 196-DMA 4-bucket setup, why Bid Modifiers preserve budget liquidity over hard dollar caps, and why Target % Spend Guidance serves as our weekly anchor (note: for this document, Target % Guidance is treated as an input so we can finalize the weekly tuning logic first).
2. Current Manual Process (Iter 1+): Walks through the exact Iteration 1 manual math (+10%, +5%, -5%, -15%) and merges our real historical Cost, Impressions, Spend %, CPM, and Bid logs across Weeks 19–30 into one baseline view.
3. Current Issues & Constraints: Highlights what the historical data revealed—~60% spend leakage into Low-Efficiency buckets, Wk 19–20 good-bucket cuts, multi-week freezes and 5–6 day execution lags, missing organic-growth checks, and #N/A / #VALUE! data hygiene—along with the hard guardrails the system must respect.
4. Architecture & Analogy: A simple 4-stage visual flowchart ("Smart Cruise Control + Fuel Gauge") showing how Day-1 launch enters our continuous Monday feedback loop.
5. Proposed Engine & Live Math (Interactive): Presents our unified 3-Signal Cruise Control rule (Spend Gap, Spend Momentum, and CPM Guardrail—including the Organic Hold rule so we don't raise bids when spend is already growing cheaply). Each formula sits side-by-side with live Week 23 → Week 24 math, and you can drag the Target % and Weight sliders to see recommendations update in real time.
6. Proving Value: Replay & Live Plan (Interactive): Runs a 12-week "flight simulator" replay on our real Weeks 19–30 telemetry (with tabs to audit any individual bucket and a toggle to test Monthly Target Shifts: May → June → July), followed by an objective 4–8 week live production evaluation plan.
7. Monthly Cadence & Rollover: Recommends a Monthly Target % refresh cadence, explains how prior month-end bid modifiers carry forward seamlessly into Week 1 of the next month (never resetting to 0%), and outlines 3 boundary safeguards.
8. Controls, Safeguards & Next: Covers two production safety gates (unmapped DMA halt & inventory-ceiling alerts) and outlines the next phase.
Next Step
Once you confirm that this weekly bid optimization framework (Part 2) looks solid, I will focus next on Part 1—building the methodology to derive the Monthly Target % of Spend Guidance across the 4 DMA buckets from our MMM and EDA data.
Looking forward to your feedback!
Best regards,
[Your Name]

import os
from pathlib import Path
import webbrowser

"""
HOW TO EMBED YOUR SCREENSHOTS:
1. Create a folder named 'images' in the same directory as this script.
2. Save your screenshots inside 'images/' using these filenames:
   - images/screenshot1_manual_iter1.png      (Iteration 1 manual calculation table)
   - images/screenshot2_bid_history.png       (Historical manual bid modifier dates)
   - images/screenshot3_problem_notes.png     (Manager's system design ask)
   - images/screenshot4_spend_share.png       (Weekly % of spend across 4 DMA buckets)
   - images/screenshot5_cpm_weekly.png        (Weekly CPM across 4 DMA buckets)
   - images/screenshot6_june1_notes.png       (June 1st annotated analysis sheet)
3. Even if the images are not placed yet, the HTML automatically displays clean
   fallback placeholders AND full reconstructed data tables so nothing breaks.
"""

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Automated Weekly Optimization Tuning on Bid Modifiers</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Fira+Code:wght@400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #2563eb;
            --primary-light: #eff6ff;
            --primary-border: #bfdbfe;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --bg-body: #f8fafc;
            --bg-card: #ffffff;
            --border-color: #e2e8f0;
            --success: #10b981;
            --success-light: #ecfdf5;
            --warning: #f59e0b;
            --warning-light: #fffbeb;
            --danger: #ef4444;
            --danger-light: #fef2f2;
            --sidebar-width: 260px;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-main);
            display: flex;
            height: 100vh;
            overflow: hidden;
        }

        /* --- SIDEBAR --- */
        .sidebar {
            width: var(--sidebar-width);
            background: #0f172a;
            color: #f8fafc;
            display: flex;
            flex-direction: column;
            border-right: 1px solid #1e293b;
            flex-shrink: 0;
        }

        .sidebar-header {
            padding: 24px 20px;
            border-bottom: 1px solid #1e293b;
        }

        .sidebar-header h2 {
            font-size: 16px;
            font-weight: 700;
            letter-spacing: -0.3px;
            color: #ffffff;
            margin: 0;
        }

        .sidebar-header span {
            font-size: 12px;
            color: #94a3b8;
            display: block;
            margin-top: 4px;
        }

        .nav-list {
            list-style: none;
            padding: 16px 12px;
            overflow-y: auto;
            flex-grow: 1;
        }

        .nav-section-title {
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #64748b;
            padding: 12px 10px 6px;
            font-weight: 600;
        }

        .nav-item a {
            display: flex;
            align-items: center;
            padding: 9px 12px;
            color: #cbd5e1;
            text-decoration: none;
            font-size: 13px;
            border-radius: 6px;
            font-weight: 500;
            transition: all 0.15s ease;
        }

        .nav-item a:hover {
            background: #1e293b;
            color: #ffffff;
        }

        .nav-item.active a {
            background: var(--primary);
            color: #ffffff;
            font-weight: 600;
        }

        .nav-placeholder {
            opacity: 0.5;
            cursor: not-allowed;
        }

        /* --- MAIN CONTENT AREA --- */
        .main-wrapper {
            flex-grow: 1;
            overflow-y: auto;
            padding: 32px 34px;
        }

        .container {
            max-width: 1500px;
            margin: 0 auto;
        }

        .doc-badge {
            display: inline-block;
            background: var(--primary-light);
            color: var(--primary);
            border: 1px solid var(--primary-border);
            padding: 4px 12px;
            border-radius: 9999px;
            font-size: 12px;
            font-weight: 600;
            margin-bottom: 12px;
        }

        h1 {
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -0.8px;
            color: #0f172a;
            margin-bottom: 8px;
        }

        .doc-meta {
            color: var(--text-muted);
            font-size: 13.5px;
            margin-bottom: 24px;
            padding-bottom: 18px;
            border-bottom: 1px solid var(--border-color);
        }

        h2 {
            font-size: 21px;
            font-weight: 700;
            color: #0f172a;
            margin: 40px 0 16px;
            padding-top: 8px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        h3 {
            font-size: 16px;
            font-weight: 700;
            color: #1e293b;
            margin: 18px 0 8px;
        }

        p, li {
            font-size: 14.5px;
            line-height: 1.75;
            color: #334155;
            text-align: justify;
            text-justify: inter-word;
        }

        td.justify {
            text-align: justify;
            text-justify: inter-word;
        }

        .badge-info {
            background: #dbeafe;
            color: #1d4ed8;
            padding: 4px 10px;
            border-radius: 9999px;
            font-weight: 600;
            font-size: 11.5px;
            display: inline-block;
        }

        p {
            margin-bottom: 12px;
        }

        ul, ol {
            padding-left: 22px;
            margin-bottom: 14px;
        }

        li {
            margin-bottom: 6px;
        }

        code {
            background: #f1f5f9;
            color: #0f172a;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'Fira Code', monospace;
            font-size: 12.5px;
        }

        /* --- SCOPE BANNER --- */
        .scope-banner {
            background: #eff6ff;
            border: 1px solid #bfdbfe;
            border-left: 4px solid var(--primary);
            border-radius: 8px;
            padding: 16px 20px;
            margin-bottom: 28px;
            font-size: 14px;
            color: #1e3a8a;
        }

        /* --- Q&A STYLING --- */
        .qa-card {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 22px 24px;
            margin: 18px 0;
            box-shadow: 0 1px 3px rgba(0,0,0,0.03);
        }

        .qa-card.warning-border {
            border-left: 4px solid var(--warning);
        }

        .qa-card.danger-border {
            border-left: 4px solid var(--danger);
        }

        .qa-card.success-border {
            border-left: 4px solid var(--success);
        }

        .qa-question {
            font-size: 15.5px;
            font-weight: 700;
            color: #1e293b;
            display: flex;
            align-items: flex-start;
            gap: 10px;
            margin-bottom: 12px;
        }

        .qa-badge {
            background: #eff6ff;
            color: #2563eb;
            font-size: 12px;
            font-weight: 800;
            padding: 2px 8px;
            border-radius: 4px;
            border: 1px solid #bfdbfe;
            flex-shrink: 0;
            margin-top: 1px;
        }

        .qa-badge.warn {
            background: #fef3c7;
            color: #b45309;
            border-color: #fde68a;
        }

        .qa-badge.danger {
            background: #fee2e2;
            color: #b91c1c;
            border-color: #fecaca;
        }

        .qa-badge.success {
            background: #dcfce7;
            color: #15803d;
            border-color: #bbf7d0;
        }

        /* --- SCREENSHOT CARDS --- */
        .screenshot-box {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 16px;
            margin: 16px 0 22px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.03);
        }

        .screenshot-caption {
            font-size: 12px;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .screenshot-box img {
            width: 100%;
            height: auto;
            border-radius: 6px;
            border: 1px solid #e2e8f0;
            display: block;
        }

        .img-fallback {
            display: none;
            background: #f8fafc;
            border: 1.5px dashed #cbd5e1;
            border-radius: 6px;
            padding: 18px;
            text-align: center;
            color: #64748b;
            font-size: 13px;
        }

        /* --- ARCHITECTURE FLOW DIAGRAM --- */
        .diagram-container {
            background: #090d16;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 24px;
            margin: 20px 0 30px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }

        .diagram-header {
            font-size: 12px;
            font-weight: 600;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 16px;
            display: flex;
            justify-content: space-between;
        }

        .diagram-code {
            font-family: 'Fira Code', monospace;
            font-size: 12.5px;
            line-height: 1.55;
            color: #e2e8f0;
            overflow-x: auto;
            white-space: pre;
        }

        .diagram-code .highlight-ds { color: #38bdf8; font-weight: 600; }
        .diagram-code .highlight-db { color: #a78bfa; font-weight: 600; }
        .diagram-code .highlight-ttd { color: #34d399; font-weight: 600; }
        .diagram-code .highlight-warn { color: #fbbf24; font-weight: 600; }

        /* --- SIDE-BY-SIDE GRID --- */
        .side-by-side-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin: 20px 0 30px;
        }

        .card {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        }

        .card.theory { border-top: 4px solid var(--primary); }
        .card.realtime { border-top: 4px solid var(--success); }
        .card.option1 { border-top: 4px solid #6366f1; }
        .card.option2 { border-top: 4px solid #0ea5e9; }

        .card-badge {
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            padding: 3px 8px;
            border-radius: 4px;
            display: inline-block;
            margin-bottom: 12px;
        }

        .card.theory .card-badge { background: var(--primary-light); color: var(--primary); }
        .card.realtime .card-badge { background: var(--success-light); color: var(--success); }
        .card.option1 .card-badge { background: #eef2ff; color: #4f46e5; }
        .card.option2 .card-badge { background: #e0f2fe; color: #0284c7; }

        /* --- FORMULA CARDS --- */
        .formula-card {
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-left: 4px solid #6366f1;
            border-radius: 8px;
            padding: 20px 24px;
            margin: 16px 0;
            box-shadow: 0 1px 3px rgba(0,0,0,0.03);
        }

        .formula-title {
            font-size: 14.5px;
            font-weight: 700;
            color: #1e293b;
            margin-bottom: 8px;
        }

        .math-display {
            background: #0f172a;
            color: #f8fafc;
            padding: 14px 18px;
            border-radius: 6px;
            font-family: 'Fira Code', monospace;
            font-size: 13px;
            line-height: 1.65;
            margin: 10px 0;
            display: block;
            overflow-x: auto;
        }

        .math-display .var { color: #38bdf8; font-weight: 600; }
        .math-display .op { color: #f43f5e; }
        .math-display .cmt { color: #94a3b8; font-style: italic; }
        
        .code-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
            margin: 14px 0;
        }

        .code-window {
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.12);
        }

        .code-window-header {
            background: #1e293b;
            color: #94a3b8;
            font-family: 'Fira Code', monospace;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            padding: 7px 14px;
            display: flex;
            justify-content: space-between;
            border-bottom: 1px solid #334155;
        }

        .code-window-body {
            padding: 12px 16px;
            font-family: 'Fira Code', monospace;
            font-size: 12px;
            line-height: 1.65;
            color: #e2e8f0;
            white-space: pre;
            overflow-x: auto;
        }

        .code-window-body .var { color: #38bdf8; font-weight: 600; }
        .code-window-body .op  { color: #f43f5e; }
        .code-window-body .val { color: #34d399; font-weight: 600; }
        .code-window-body .neg { color: #f87171; font-weight: 600; }
        .code-window-body .cmt { color: #94a3b8; font-style: italic; }

        @media (max-width: 960px) {
            .code-grid { grid-template-columns: 1fr; }
        }

        /* --- CALCULATION BLOCKS --- */
        .calculation-block {
            background: #f8fafc;
            border: 1px dashed #cbd5e1;
            border-radius: 6px;
            padding: 14px 18px;
            margin: 12px 0;
            font-family: 'Fira Code', monospace;
            font-size: 12.5px;
            line-height: 1.75;
            color: #1e293b;
            white-space: pre-wrap;
            overflow-x: auto;
        }

        .input-tile-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 16px;
            margin: 14px 0;
        }

        .input-tile {
            background: #f8fafc;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 16px 18px;
        }

        .input-tile.eda { border-top: 3px solid #2563eb; }
        .input-tile.mmm { border-top: 3px solid #7c3aed; }
        .input-tile.rule { border-top: 3px solid #10b981; margin-top: 4px; }

        .tile-label {
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #64748b;
            margin-bottom: 6px;
        }

        .tile-title {
            font-size: 14.5px;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 8px;
        }

        @media (max-width: 900px) {
            .input-tile-grid { grid-template-columns: 1fr; }
        }           

        /* --- TABLES --- */
        .table-responsive {
            margin: 18px auto 26px;
            border-radius: 8px;
            border: 1px solid var(--border-color);
            background: #ffffff;
            overflow-x: auto;
            box-shadow: 0 1px 2px rgba(0,0,0,0.02);
        }

        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
            text-align: center;
        }

        th {
            background: #f8fafc;
            color: #334155;
            font-weight: 600;
            padding: 11px 12px;
            border-bottom: 1px solid var(--border-color);
            text-align: center;
            white-space: nowrap;
        }

        td {
            padding: 10px 12px;
            border-bottom: 1px solid #f1f5f9;
            color: #334155;
            text-align: center;
        }

        td.left, th.left {
            text-align: left;
        }

        tr:last-child td { border-bottom: none; }

        tr.highlight-row td {
            background: #fefce8;
            font-weight: 600;
        }

        tr.total-row td {
            background: #f8fafc;
            font-weight: 700;
            border-top: 1px solid var(--border-color);
        }

        .badge-inline {
            background: #dcfce7;
            color: #15803d;
            padding: 3px 10px;
            border-radius: 9999px;
            font-weight: 600;
            font-size: 11.5px;
            display: inline-block;
        }

        .badge-outlier {
            background: #fef3c7;
            color: #b45309;
            padding: 3px 10px;
            border-radius: 9999px;
            font-weight: 600;
            font-size: 11.5px;
            display: inline-block;
        }

        .badge-bad {
            background: #fee2e2;
            color: #b91c1c;
            padding: 3px 10px;
            border-radius: 9999px;
            font-weight: 600;
            font-size: 11.5px;
            display: inline-block;
        }

        @media (max-width: 1024px) {
            .side-by-side-grid { grid-template-columns: 1fr; }
            .main-wrapper { padding: 28px 24px; }
        }

        /* --- INTERACTIVE TARGET SIMULATOR --- */
        .sim-panel {
            background: #ffffff;
            border: 1px solid #bfdbfe;
            border-top: 4px solid var(--primary);
            border-radius: 10px;
            padding: 20px 24px;
            margin: 18px 0 24px;
            box-shadow: 0 2px 8px rgba(37, 99, 235, 0.06);
        }

        .sim-header {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-bottom: 16px;
            padding-bottom: 12px;
            border-bottom: 1px solid var(--border-color);
        }

        .sim-controls {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            align-items: center;
        }

        .sim-btn {
            background: #f1f5f9;
            color: #334155;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            padding: 5px 11px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.15s ease;
        }

        .sim-btn:hover { background: #e2e8f0; color: #0f172a; }
        .sim-btn.active { background: var(--primary); color: #ffffff; border-color: var(--primary); }

        .slider-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 14px;
        }

        .slider-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 12px 14px;
        }

        .slider-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
            font-size: 12.5px;
            font-weight: 700;
            color: #1e293b;
        }

        .slider-val {
            background: #eff6ff;
            color: #1d4ed8;
            border: 1px solid #bfdbfe;
            padding: 2px 8px;
            border-radius: 9999px;
            font-family: 'Fira Code', monospace;
            font-size: 12px;
        }

        .slider-card input[type="range"] {
            width: 100%;
            accent-color: #2563eb;
            cursor: pointer;
        }

        .tab-bar {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin: 14px 0 12px;
        }

        @media (max-width: 1024px) {
            .slider-grid { grid-template-columns: repeat(2, 1fr); }
        }

        #replay-table th { white-space: normal; font-size: 12.5px; padding: 10px 8px; }
        #replay-table td { font-size: 12.5px; padding: 9px 8px; }
        #replay-table td:first-child { white-space: nowrap; }
        #replay-table th.proof-th {
            text-align: center;
            background: #dcfce7;
            color: #065f46;
            width: 34%;
        }

        #replay-table td.proof-td {
            text-align: left;
            background: #f0fdf4;
            color: #1e293b;
            width: 34%;
            line-height: 1.55;
            padding: 10px 14px;
        }

        #replay-table tr.highlight-row td.proof-td {
            background: #e2fbe8;
        }

        /* --- VISUAL ARCHITECTURE FLOWCHART --- */
        .arch-board {
            background: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 22px 24px;
            margin: 18px 0 28px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.16);
        }

        .arch-board-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 11.5px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #94a3b8;
            margin-bottom: 16px;
            padding-bottom: 10px;
            border-bottom: 1px solid #1e293b;
        }

        .arch-flow {
            display: flex;
            align-items: stretch;
            gap: 10px;
        }

        .arch-node {
            flex: 1;
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 10px;
            padding: 16px;
            color: #e2e8f0;
            display: flex;
            flex-direction: column;
        }

        .arch-node.s1 { border-top: 4px solid #38bdf8; }
        .arch-node.s2 { border-top: 4px solid #fbbf24; }
        .arch-node.s3 { border-top: 4px solid #a78bfa; }
        .arch-node.s4 { border-top: 4px solid #34d399; }

        .arch-step-pill {
            display: inline-block;
            align-self: flex-start;
            font-size: 10.5px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            padding: 3px 8px;
            border-radius: 9999px;
            margin-bottom: 8px;
        }

        .arch-node.s1 .arch-step-pill { background: rgba(56, 189, 248, 0.15); color: #38bdf8; }
        .arch-node.s2 .arch-step-pill { background: rgba(251, 191, 36, 0.15); color: #fbbf24; }
        .arch-node.s3 .arch-step-pill { background: rgba(167, 139, 250, 0.15); color: #c4b5fd; }
        .arch-node.s4 .arch-step-pill { background: rgba(52, 211, 153, 0.15); color: #34d399; }

        .arch-node-title {
            font-size: 14px;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 10px;
        }

        .arch-node ul {
            margin: 0;
            padding-left: 16px;
        }

        .arch-node li {
            font-size: 12.5px;
            line-height: 1.55;
            color: #cbd5e1;
            text-align: left;
            margin-bottom: 6px;
        }

        .arch-node code { background: rgba(255, 255, 255, 0.12); color: #f8fafc; padding: 1px 6px; font-size: 11.5px; }

        .arch-arrow {
            display: flex;
            align-items: center;
            justify-content: center;
            color: #64748b;
            font-size: 20px;
            font-weight: 700;
            flex-shrink: 0;
            padding: 0 2px;
        }

        .arch-loop {
            margin-top: 14px;
            background: rgba(52, 211, 153, 0.08);
            border: 1px dashed rgba(52, 211, 153, 0.45);
            border-radius: 8px;
            padding: 11px 16px;
            text-align: center;
            font-size: 12.5px;
            color: #a7f3d0;
            line-height: 1.55;
        }

        @media (max-width: 1100px) {
            .arch-flow { flex-direction: column; }
            .arch-arrow { transform: rotate(90deg); padding: 4px 0; }
        }
        
    </style>
</head>
<body>

    <!-- LEFT SIDEBAR -->
    <aside class="sidebar">
        <div class="sidebar-header">
            <h2>Media &amp; AdTech Wiki</h2>
            <span>MMM Bid Optimization Architecture</span>
        </div>
        <ul class="nav-list">
            <li class="nav-section-title">Walkthrough Sections</li>
            <li class="nav-item active"><a href="#problem">1. Business Problem &amp; Scope</a></li>
            <li class="nav-item"><a href="#manual-current">2. Current Manual Process (Iter 1+)</a></li>
            <li class="nav-item"><a href="#issues-constraints">3. Current Issues &amp; Constraints</a></li>
            <li class="nav-item"><a href="#architecture">4. Architecture &amp; Analogy</a></li>
            <li class="nav-item"><a href="#proposed-methods">5. Proposed Engine &amp; Live Math</a></li>
            <li class="nav-item"><a href="#validation">6. Proving Value: Replay &amp; Live Plan</a></li>
            <li class="nav-item"><a href="#monthly-rollover">7. Monthly Cadence &amp; Rollover</a></li>
            <li class="nav-item"><a href="#safeguards">8. Controls, Safeguards &amp; Next</a></li>

            <li class="nav-section-title" style="margin-top: 24px;">Upcoming Module (Phase 2 Doc)</li>
            <li class="nav-item nav-placeholder"><a href="#next-phase">+ Deriving Spend % Guidance (MMM)</a></li>
        </ul>
    </aside>

    <!-- MAIN CONTENT -->
    <main class="main-wrapper">
        <div class="container">

            <span class="doc-badge">MMM &amp; Programmatic Bidding Specification</span>
            <h1>Automated Weekly Optimization Tuning on Bid Modifiers</h1>
            <div class="doc-meta">
                <strong>Context:</strong> $100M Annual Retail Media Optimization across 196 DMAs (4 MMM Buckets) &nbsp;|&nbsp;
                <strong>Cadence:</strong> Manual Launch (Iteration 1) &rarr; Automated Weekly Tuning (Iteration 2+)
            </div>

            <div class="scope-banner">
                <strong>Scope Assumption for This Specification:</strong> This document focuses on the <strong>Weekly Automated Bid Modifier Optimization Engine (Iteration 2 onward)</strong>. For now, we assume the <strong>Target % of Spend Guidance</strong> for each of the 4 DMA buckets is already provided as a fixed input (e.g., from MMM response curves). A separate companion module will document how to derive those target spend percentages from MMM and historical EDA.
            </div>

            <!-- SECTION 1: BUSINESS PROBLEM -->
            <section id="problem">
                <h2>1. The Business Problem &amp; Objective</h2>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Q1</span>
                        <span>What are we trying to optimize, and how are the 196 US DMAs structured?</span>
                    </div>
                    <div class="qa-answer">
                        <p>We manage a <strong>$100 Million annual media budget</strong> across <strong>196 Designated Market Areas (DMAs)</strong> in the United States to drive retail store sales. Using historical media data and our Marketing Mix Model (MMM), the 196 DMAs are grouped into <strong>4 strategic buckets</strong> so each region is managed according to its cost and sales return:</p>

                        <div class="table-responsive" style="margin-bottom: 6px;">
                            <table>
                                <thead>
                                    <tr>
                                        <th style="white-space: nowrap;">Bucket</th>
                                        <th style="white-space: nowrap;">Profile (Sales Efficiency &times; CPM)</th>
                                        <th style="white-space: nowrap;">Strategic Tag</th>
                                        <th>What It Means &amp; Optimization Goal</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td style="white-space: nowrap;"><strong>Bucket 1</strong></td>
                                        <td style="white-space: nowrap;">High Sales Efficiency + Low Media CPM</td>
                                        <td style="white-space: nowrap;"><span class="badge-inline">The Goldmine</span></td>
                                        <td class="Center">Cheap ad inventory delivering strong retail sales return.<br><strong>Goal:</strong> Push spend share higher aggressively without unnecessarily inflating CPM.</td>
                                    </tr>
                                    <tr>
                                        <td style="white-space: nowrap;"><strong>Bucket 2</strong></td>
                                        <td style="white-space: nowrap;">High Sales Efficiency + High Media CPM</td>
                                        <td style="white-space: nowrap;"><span class="badge-info">Worth It, But Pricey</span></td>
                                        <td class="Center">Strong sales return, though ad space is expensive.<br><strong>Goal:</strong> Maintain healthy spend volume while guarding against sharp CPM spikes.</td>
                                    </tr>
                                    <tr>
                                        <td style="white-space: nowrap;"><strong>Bucket 3</strong></td>
                                        <td style="white-space: nowrap;">Low Sales Efficiency + Low Media CPM</td>
                                        <td style="white-space: nowrap;"><span class="badge-outlier">The Budget Trap</span></td>
                                        <td class="Center">Cheap inventory with weak sales return; DSPs naturally dump excess budget here.<br><strong>Goal:</strong> Curb overspending firmly across low-return cheap inventory.</td>
                                    </tr>
                                    <tr>
                                        <td style="white-space: nowrap;"><strong>Bucket 4</strong></td>
                                        <td style="white-space: nowrap;">Low Sales Efficiency + High Media CPM</td>
                                        <td style="white-space: nowrap;"><span class="badge-bad">The Money Pit</span></td>
                                        <td class="Center">Expensive ad inventory paired with weak sales return.<br><strong>Goal:</strong> Cut bids and restrict spend aggressively.</td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Q2</span>
                        <span>Why do we use Bid Modifiers instead of setting hard dollar budgets for the 4 DMA buckets?</span>
                    </div>
                    <div class="qa-answer">
                        <p>Setting hard dollar budget caps—whether across all 196 individual DMAs or even by splitting campaigns into 4 separate bucket-level budgets—causes two major operational problems in live programmatic execution:</p>
                        <ul>
                            <li><strong>Campaign Fragmentation:</strong> Breaking every brand campaign into 4 (or 196) rigid sub-budgets multiplies ad groups and line items across the account, creating heavy operational overhead.</li>
                            <li><strong>Loss of Bidding Liquidity:</strong> Hard budget walls trap unspent dollars. If one DMA bucket runs low on available impressions in a given week, locked budget sits idle instead of flowing to high-performing buckets that still have room to scale.</li>
                        </ul>
                        <p>To solve this, the campaign keeps a <strong>single unified budget</strong> and steers spend using <strong>Bid Modifiers</strong> (e.g., <code>+10%</code>, <code>0%</code>, <code>-50%</code>) assigned to the <strong>4 DMA buckets</strong>. Every DMA inherits its bucket's bid modifier automatically, guiding money toward better cities while keeping total budget liquidity intact.</p>
                    </div>
                </div>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Q3</span>
                        <span>Why do we need "Target % of Spend Guidance" as an anchor for the weekly algorithm?</span>
                    </div>
                    <div class="qa-answer">
                        <p>In retail media, clean weekly incremental store sales are <strong>not</strong> available in real time per DMA due to offline purchase lag, seasonality, and promotional noise. Every week, the automated engine only observes three live operational signals:</p>
                        <ul>
                            <li><strong>Actual Spend %:</strong> How much of this week's total budget actually went into each of the 4 DMA buckets.</li>
                            <li><strong>CPM Changes:</strong> How each bucket's clearing cost per 1,000 impressions is moving week-over-week or against historical benchmarks.</li>
                            <li><strong>Last Bid Modifier:</strong> The current bid adjustment percentage active on each bucket from the prior cycle.</li>
                        </ul>
                        <p>Without a <strong>Target % of Spend Guidance</strong> from MMM defining the <em>ideal</em> budget split, the algorithm cannot judge whether <code>24%</code> spend in a High Efficiency bucket is healthy or still under-spending.</p> 
                        <div style="background: #ecfdf5; border: 1px solid #a7f3d0; border-radius: 8px; padding: 12px 18px; margin-top: 14px; color: #065f46; text-align: center; font-size: 14px; line-height: 1.6;">
                            <strong>In short:</strong> MMM sets the Target Spend % ("Destination"), and the Weekly Bid Optimizer acts like cruise control to steer actual spend % toward that destination without overpaying on CPM.
                        </div>
                    </div>
                </div>
            </section>

            <!-- SECTION 2: CURRENT MANUAL PROCESS -->
            <section id="manual-current">
                <h2>2. Current Implementation: Manual Launch (Iteration 1) &amp; Ad-Hoc Tweaks</h2>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Q4</span>
                        <span>How is Iteration 1 (Week 0 Launch) calculated manually, and how are its metrics derived?</span>
                    </div>
                    <div class="qa-answer">
                        <p>Before the campaign launches, there is zero live weekly pacing telemetry. Therefore, <strong>Iteration 1 is calculated manually</strong> using two baseline performance metrics (with illustrative national averages below) to set the starting bid modifiers:</p>

                        <div class="input-tile-grid">
                            <div class="input-tile eda">
                                <div class="tile-title">1. CPM Difference vs. National Average</div>
                                <p style="font-size: 13.5px; margin-bottom: 8px;">
                                    <strong>What it is:</strong> CPM is the ad cost per 1,000 impressions (<code>Total Ad Spend &divide; Total Impressions &times; 1,000</code>). The national average benchmark (e.g., <strong>$3.80 at $1M spend</strong>) comes from dividing total national spend by total national impressions. We compare each bucket's CPM against that $3.80 average.
                                </p>
                                <div class="code-window" style="margin-top: 8px;">
                                    <div class="code-window-header"><span>CPM Diff Formula</span><span>Bucket 1 Calc</span></div>
                                    <div class="code-window-body"><span class="var">cpm_diff</span> = (<span class="var">bucket_cpm</span> <span class="op">-</span> <span class="var">nat_avg</span>) <span class="op">/</span> <span class="var">nat_avg</span>
<span class="cmt"># Bucket 1 Example ($3.69 vs. $3.80):</span>
(<span class="val">3.69</span> <span class="op">-</span> <span class="val">3.80</span>) <span class="op">/</span> <span class="val">3.80</span> = <span class="val">-3%</span> <span class="cmt"># 3% cheaper</span></div>
                                </div>
                            </div>

                            <div class="input-tile mmm">
                                <div class="tile-title">2. Sales/$ Difference vs. National Average</div>
                                <p style="font-size: 13.5px; margin-bottom: 8px;">
                                    <strong>What it is:</strong> Sales per dollar is simply <strong>ROAS (Return on Ad Spend)</strong>—how many dollars in retail sales are generated for every $1 spent on ads (<code>Sales Revenue &divide; Ad Spend</code>). The national average (e.g., <strong>$4.00</strong>) is not guessed—it is simply overall sales divided by overall spend (e.g., $4M sales &divide; $1M spend = <strong>$4.00</strong> per $1).
                                </p>
                                <div class="code-window" style="margin-top: 8px;">
                                    <div class="code-window-header"><span>Sales/$ (ROAS) Formula</span><span>Bucket 1 Calc</span></div>
                                    <div class="code-window-body"><span class="var">roas_diff</span> = (<span class="var">bucket_roas</span> <span class="op">-</span> <span class="var">nat_avg</span>) <span class="op">/</span> <span class="var">nat_avg</span>
<span class="cmt"># Bucket 1 Example ($5.00 vs. $4.00):</span>
(<span class="val">5.00</span> <span class="op">-</span> <span class="val">4.00</span>) <span class="op">/</span> <span class="val">4.00</span> = <span class="val">+25%</span> <span class="cmt"># 25% higher ROI</span></div>
                                </div>
                            </div>
                        </div>

                        <div class="input-tile rule">
                            <div class="tile-title">3. Combining Both Metrics into Final Reco (Scoring &amp; Day-1 Cap Rule)</div>
                            <p style="font-size: 13.5px; margin-bottom: 8px;">
                                <strong>1) Raw Score:</strong> Reverses the CPM difference (cheaper CPM = room to bid up; pricier CPM = pull back) and adds half of the Sales/$ difference.<br>
                                <strong>2) Final Reco Rule:</strong> Round the Raw Score to the <strong>nearest 5%</strong> increment, and apply a <strong>conservative +10% ceiling</strong> on positive Day-1 increases (so we don't spike auction CPMs on launch day, while allowing up to -15% cuts on low-efficiency buckets).
                            </p>
                            <div class="math-display" style="margin-bottom: 10px;">
<span class="var">Raw Score</span>  = <span class="op">-</span>(<span class="var">CPM Diff %</span>) <span class="op">+</span> 0.5 <span class="op">×</span> (<span class="var">Sales/$ Diff %</span>)<br>
<span class="var">Final Reco</span> = min( round_to_nearest_5%(<span class="var">Raw Score</span>), <span class="op">+10%</span> )
                            </div>
                            <div class="calculation-block" style="margin: 0; background: #ffffff;"><strong>Worked Example &mdash; Bucket 1 (High Efficiency + Low CPM):</strong>
  Step 1 (CPM Diff):    ($3.69 - $3.80) / $3.80 = -0.11 / 3.80 = <strong>-3%</strong>
  Step 2 (Sales/$):     ($5.00 - $4.00) / $4.00 = +1.00 / 4.00 = <strong>+25%</strong>
  Step 3 (Raw Score):   -(-3%) + 0.5 × (+25%) = +3% + 12.5% = <strong>15.5%</strong> (≈ 15% in Excel)
  Step 4 (Final Reco):  Nearest 5% is +15%, capped at Day-1 max ceiling &rarr; <strong>+10%</strong></div>
                        </div>
                    </div>
                </div>

                <div class="screenshot-box">
                    <div class="screenshot-caption">
                        <span>Reference Screenshot 1: Manual Iteration 1 Calculation</span>
                        <span>images/screenshot1_manual_iter1.png</span>
                    </div>
                    <img src="images/screenshot1_manual_iter1.png" alt="Manual Iteration 1 Table" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
                    <div class="img-fallback">Screenshot placeholder: Place <code>screenshot1_manual_iter1.png</code> inside an <code>images/</code> folder to render the original image above this reconstructed table.</div>
                </div>

                <div class="table-responsive">
                    <table>
                        <thead>
                            <tr>
                                <th class="left" style="white-space: nowrap;">DMA Bucket</th>
                                <th>CPM Diff vs. Avg ($3.80)<br><span style="font-weight: 400; font-size: 11.5px;">(Bucket &minus; $3.80) / $3.80</span></th>
                                <th>Sales/$ Diff vs. Avg ($4.00)<br><span style="font-weight: 400; font-size: 11.5px;">(Bucket &minus; $4.00) / $4.00</span></th>
                                <th>Raw Score Formula:<br><span style="font-weight: 400; font-size: 11.5px;">-(CPM Diff) + 0.5 &times; (Sales/$ Diff)</span></th>
                                <th>Final Reco Derivation<br><span style="font-weight: 400; font-size: 11.5px;">Nearest 5% + (+10% Cap)</span></th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="left" style="white-space: nowrap;"><strong>High Efficiency + Low CPM</strong><br><span style="font-size: 11.5px; color: #64748b;">(Increase bid)</span></td>
                                <td><code>($3.69 &minus; $3.80) / $3.80</code><br>= -0.11 / 3.80 &approx; <strong>-3%</strong></td>
                                <td><code>($5.00 &minus; $4.00) / $4.00</code><br>= +1.00 / 4.00 = <strong>+25%</strong></td>
                                <td><code>-(-3%) + 0.5 &times; (25%)</code><br>= +3% + 12.5% = <strong>15.5%</strong> (&approx; 15%)</td>
                                <td><span class="badge-inline">+10%</span><br><span style="font-size: 11.5px; color: #64748b;">15% capped at +10% Day-1 max</span></td>
                            </tr>
                            <tr>
                                <td class="left" style="white-space: nowrap;"><strong>High Efficiency + High CPM</strong></td>
                                <td><code>($4.18 &minus; $3.80) / $3.80</code><br>= +0.38 / 3.80 = <strong>+10%</strong></td>
                                <td><code>($5.40 &minus; $4.00) / $4.00</code><br>= +1.40 / 4.00 = <strong>+35%</strong></td>
                                <td><code>-(10%) + 0.5 &times; (35%)</code><br>= -10% + 17.5% = <strong>7.5%</strong> (&approx; 7%)</td>
                                <td><span class="badge-inline">+5%</span><br><span style="font-size: 11.5px; color: #64748b;">7% rounded to nearest 5%</span></td>
                            </tr>
                            <tr>
                                <td class="left" style="white-space: nowrap;"><strong>Low Efficiency + Low CPM</strong></td>
                                <td><code>($3.69 &minus; $3.80) / $3.80</code><br>= -0.11 / 3.80 &approx; <strong>-3%</strong></td>
                                <td><code>($3.40 &minus; $4.00) / $4.00</code><br>= -0.60 / 4.00 = <strong>-15%</strong></td>
                                <td><code>-(-3%) + 0.5 &times; (-15%)</code><br>= +3% - 7.5% = <strong>-4.5%</strong> (&approx; -4%)</td>
                                <td><span class="badge-outlier">-5%</span><br><span style="font-size: 11.5px; color: #64748b;">-4% rounded to nearest 5%</span></td>
                            </tr>
                            <tr>
                                <td class="left" style="white-space: nowrap;"><strong>Low Efficiency + High CPM</strong></td>
                                <td><code>($4.14 &minus; $3.80) / $3.80</code><br>= +0.34 / 3.80 &approx; <strong>+9%</strong></td>
                                <td><code>($3.48 &minus; $4.00) / $4.00</code><br>= -0.52 / 4.00 = <strong>-13%</strong></td>
                                <td><code>-(9%) + 0.5 &times; (-13%)</code><br>= -9% - 6.5% = <strong>-15.5%</strong> (&approx; -16%)</td>
                                <td><span class="badge-bad">-15%</span><br><span style="font-size: 11.5px; color: #64748b;">-16% rounded to nearest 5%</span></td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <div style="background: #ecfdf5; border: 1px solid #a7f3d0; border-left: 4px solid #10b981; border-radius: 8px; padding: 18px 22px; margin: -8px 0 26px; color: #065f46;">
                    <div style="font-size: 14.5px; font-weight: 700; margin-bottom: 10px; text-align: center;">
                        Why Doesn&rsquo;t Final Reco Use the Exact Raw Score (e.g., +15% &rarr; +10%, while -16% &rarr; -15%)?
                    </div>
                    <p style="color: #065f46; font-size: 13.5px; margin-bottom: 10px;">
                        Think of the <strong>Raw Score (Col 4)</strong> as rough math, and the <strong>Final Reco (Col 5)</strong> as practical Day-1 safety rules before putting real money on the line:
                    </p>
                    <ul style="margin-bottom: 10px;">
                        <li style="color: #065f46; font-size: 13.5px;">
                            <strong>1. Rounding to Clean 5% Steps (<code>7% &rarr; +5%</code>, <code>-4% &rarr; -5%</code>, <code>-16% &rarr; -15%</code>):</strong> Tiny 1&ndash;2% differences don&rsquo;t meaningfully change auction outcomes—clean 5% steps keep execution simple and clutter-free.
                        </li>
                        <li style="color: #065f46; font-size: 13.5px;">
                            <strong>2. Why Positive Boosts Stop at <code>+10%</code> (<code>+15% &rarr; +10%</code>):</strong> On Launch Day (Week 0), jumping +15% before seeing live market behavior can trigger bidding wars, inflate your cheap $3.69 CPM, and burn cash too fast. Capping at <code>+10%</code> tests the waters safely—if it performs well in Week 1, Iteration 2+ can push higher.
                        </li>
                        <li style="color: #065f46; font-size: 13.5px;">
                            <strong>3. Why Negative Cuts Allow <code>-15%</code> Immediately:</strong> Cutting bids by -15% in under-performing cities carries almost zero financial risk—it won&rsquo;t spark a bidding war or overspend, and it immediately protects budget for better-performing cities.
                        </li>
                    </ul>
                    <div style="background: #d1fae5; border-radius: 6px; padding: 8px 14px; font-size: 13px; font-weight: 600; text-align: center; color: #064e3b;">
                        In short: Be cautious when spending extra cash (cap boosts at +10%), and aggressive when stopping waste (allow full -15% cuts).
                    </div>
                </div>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Q5</span>
                        <span>What happened after Iteration 1 went live, and where does this historical data come from?</span>
                    </div>
                    <div class="qa-answer">
                        <p>Once live on <strong>May 4th (Week 19)</strong>, the team adjusted bid modifiers manually in Excel on irregular dates whenever spend looked off-track. <strong>Every number in the table below is real historical campaign data across Weeks 19&ndash;30</strong> (<strong>$552,110.15</strong> total media spend and <strong>158,247,835</strong> impressions), merged from three live tracking sheets:</p>
                        <ul>
                            <li><strong>Bid Modifiers (<em>Screenshot 2</em>):</strong> Pulled from the team&rsquo;s manual Execution &amp; Reco log. Only <strong>6 manual edits</strong> occurred across 12 weeks (<code>Reco</code> = Recommendation Date, <code>Exec</code> = Execution Date); unchanged weeks (e.g., Wks 21&ndash;23 &amp; 29&ndash;30) simply carried prior bid modifiers forward (confirmed by <em>Screenshot 5</em> showing <code>0%, +5%, -20%, -20%</code> on June 1st).</li>
                            <li><strong>Actual Spend % &amp; Grand Total Row (<em>Screenshot 3</em>):</strong> Derived from the raw DSP Cost pivot across the 4 valid buckets (excluding <code>#VALUE!</code> and <code>#N/A</code>). The bottom <strong>Grand Total</strong> row is a dollar-weighted 12-week split (not an average of weekly %), proving <code>Low Eff + Low CPM</code> still absorbed <strong>46.33%</strong> of all spend despite <code>-50%</code> cuts.</li>
                            <li><strong>Actual CPM &amp; Total CPM Column (<em>Screenshots 4 &amp; 5</em>):</strong> Calculated from raw Cost &amp; Impressions, with the rightmost <strong>Total CPM</strong> column showing the blended weekly national CPM dropping from <strong>$4.56</strong> in May to <strong>$2.65</strong> in July vs. Last Year&rsquo;s <strong>$3.80</strong> benchmark.</li>
                        </ul>

                        <div class="code-grid">
                            <div class="code-window">
                                <div class="code-window-header">
                                    <span>1. Spend % &amp; 12-Week Share</span>
                                    <span>Wk 19 &amp; Grand Total</span>
                                </div>
                                <div class="code-window-body"><span class="cmt"># Valid 4-Bucket Weekly Total (Excl. #VALUE! / #N/A)</span>
<span class="var">wk19_valid_cost</span> = <span class="val">3569.81</span> + <span class="val">8007.25</span> + <span class="val">4002.72</span> + <span class="val">21520.26</span>
                = <span class="val">$37,100.04</span>

<span class="var">spend_pct</span> = <span class="var">bucket_cost</span> <span class="op">/</span> <span class="var">wk19_valid_cost</span>
<span class="var">high_high</span> = <span class="val">3569.81</span>  <span class="op">/</span> <span class="val">37100.04</span> = <span class="val">9.62%</span>
<span class="var">low_low</span>   = <span class="val">21520.26</span> <span class="op">/</span> <span class="val">37100.04</span> = <span class="val">58.01%</span>

<span class="cmt"># Grand Total Row (12-Wk Valid Total = $549,620.04)</span>
<span class="var">low_low_12wk</span> = <span class="val">254633.19</span> <span class="op">/</span> <span class="val">549620.04</span> = <span class="val">46.33%</span></div>
                            </div>

                            <div class="code-window">
                                <div class="code-window-header">
                                    <span>2. Weekly Bucket &amp; Total CPM</span>
                                    <span>Excel =Cost*1000/Impr</span>
                                </div>
                                <div class="code-window-body"><span class="cmt"># Bucket CPM Formula (=B6*1000/C6)</span>
<span class="var">bucket_cpm</span> = (<span class="var">bucket_cost</span> <span class="op">*</span> <span class="val">1000</span>) <span class="op">/</span> <span class="var">bucket_impr</span>
<span class="var">wk19_high_high</span> = (<span class="val">3569.81</span> <span class="op">*</span> <span class="val">1000</span>) <span class="op">/</span> <span class="val">790933</span> = <span class="val">$4.51</span>

<span class="cmt"># Blended Total CPM Formula (=N6*1000/O6)</span>
<span class="var">total_cpm</span> = (<span class="var">total_cost</span> <span class="op">*</span> <span class="val">1000</span>) <span class="op">/</span> <span class="var">total_impr</span>
<span class="var">wk19_total</span> = (<span class="val">38796.62</span> <span class="op">*</span> <span class="val">1000</span>) <span class="op">/</span> <span class="val">8508782</span> = <span class="val">$4.56</span>

<span class="cmt"># Historical Benchmark (Screenshot 5):</span>
<span class="var">ly_avg_cpm</span> = <span class="val">$3.80</span> <span class="cmt"># at $1M spend</span></div>
                            </div>
                        </div>

                        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-left: 4px solid #64748b; border-radius: 6px; padding: 12px 16px; margin-top: 10px; font-size: 13px; color: #334155;">
                            <strong>Note on <code>#VALUE!</code> &amp; <code>#N/A</code> Columns in the Raw Workbook:</strong> The underlying Excel pivot table also contains two tiny error/unmapped columns&mdash;<code>#N/A</code> (<strong>$1,271.64</strong> from unmapped/unknown DMA strings in the lookup) and <code>#VALUE!</code> (<strong>$1,218.47</strong> from formula parsing errors in early weeks, dropping to $0 by Wk 23 and causing <code>#DIV/0!</code> in the CPM sheet). Together they represent just <strong>0.45%</strong> ($2,490.11) of total spend and are excluded from the 4-bucket Spend % split, though included in <code>Total Sum of Total cost</code>.
                        </div>
                    </div>

                <div class="screenshot-box">
                    <div class="screenshot-caption">
                        <span>Reference Screenshot 2: Manual Bid Modifier History (Reco &amp; Execution Dates)</span>
                        <span>images/screenshot2_bid_history.png</span>
                    </div>
                    <img src="images/screenshot2_bid_history.png" alt="Manual Bid History" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
                    <div class="img-fallback">Place <code>screenshot2_bid_history.png</code> inside an <code>images/</code> folder.</div>
                </div>

                <div class="screenshot-box">
                    <div class="screenshot-caption">
                        <span>Underlying Raw Source: Weekly Cost &amp; Impressions Pivot (Weeks 19&ndash;30 | $552,110.15 Total)</span>
                        <span>images/screenshot_raw_cost_impressions.png</span>
                    </div>
                    <img src="images/screenshot_raw_cost_impressions.png" alt="Raw Cost and Impressions Pivot" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
                    <div class="img-fallback">Place <code>screenshot_raw_cost_impressions.png</code> inside an <code>images/</code> folder.</div>
                </div>

                <div class="screenshot-box">
                    <div class="screenshot-caption">
                        <span>Reference Screenshot 3 &amp; 4: Actual Weekly Spend % Share and Actual Weekly CPM (Weeks 19&ndash;30)</span>
                        <span>images/screenshot3_spend_share.png &amp; screenshot4_cpm_weekly.png</span>
                    </div>
                    <img src="images/screenshot3_spend_share.png" alt="Spend Share Weekly" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';" style="margin-bottom: 10px;">
                    <div class="img-fallback" style="margin-bottom: 10px;">Place <code>screenshot3_spend_share.png</code> inside an <code>images/</code> folder.</div>
                    <img src="images/screenshot4_cpm_weekly.png" alt="CPM Weekly" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
                    <div class="img-fallback">Place <code>screenshot4_cpm_weekly.png</code> inside an <code>images/</code> folder.</div>
                </div>

                <div class="table-responsive">
                    <table>
                        <thead>
                            <tr>
                                <th class="left">Week / Execution Date</th>
                                <th>High Eff + High CPM<br>(Bid | Spend% | CPM)</th>
                                <th>High Eff + Low CPM<br>(Bid | Spend% | CPM)</th>
                                <th>Low Eff + High CPM<br>(Bid | Spend% | CPM)</th>
                                <th>Low Eff + Low CPM<br>(Bid | Spend% | CPM)</th>
                                <th>Total CPM</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="left"><strong>Wk 19 (May 4)</strong></td>
                                <td>+5% | 9.62% | $4.51</td>
                                <td>+10% | 21.58% | $4.58</td>
                                <td>-15% | 10.79% | $4.40</td>
                                <td>-5% | <strong>58.01%</strong> | $4.60</td>
                                <td>$4.56</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 20 (May 11 / Reco May 13)</strong></td>
                                <td>0% | 10.17% | $3.79</td>
                                <td>+5% | 23.07% | $3.94</td>
                                <td>-20% | 9.70% | $3.45</td>
                                <td>-20% | <strong>57.06%</strong> | $3.82</td>
                                <td>$3.81</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 21 (May 18)</strong></td>
                                <td>0% | 12.22% | $3.29</td>
                                <td>+5% | 25.53% | $3.47</td>
                                <td>-20% | 10.00% | $2.73</td>
                                <td>-20% | <strong>52.25%</strong> | $3.06</td>
                                <td>$3.14</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 22 (May 25)</strong></td>
                                <td>0% | 12.68% | $3.82</td>
                                <td>+5% | 25.81% | $4.01</td>
                                <td>-20% | 10.54% | $3.22</td>
                                <td>-20% | <strong>50.96%</strong> | $3.59</td>
                                <td>$3.67</td>
                            </tr>
                            <tr class="highlight-row">
                                <td class="left"><strong>Wk 23 (June 1 - Annotated)</strong></td>
                                <td>0% | 12.50% | $3.86</td>
                                <td>+5% | 24.12% | $4.04</td>
                                <td>-20% | 11.61% | $3.34</td>
                                <td>-20% | <strong>51.76%</strong> | $3.68</td>
                                <td>$3.74</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 24 (June 8 / Reco June 12)</strong></td>
                                <td>-5% | 13.27% | $3.96</td>
                                <td>0% | 23.87% | $4.19</td>
                                <td>-20% | 14.19% | $3.56</td>
                                <td>-40% | <strong>48.67%</strong> | $3.61</td>
                                <td>$3.77</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 25 (June 15 / Reco June 17)</strong></td>
                                <td>-5% | 15.36% | $4.07</td>
                                <td>0% | 27.37% | $4.27</td>
                                <td>-30% | 16.91% | $3.71</td>
                                <td>-40% | <strong>40.36%</strong> | $3.18</td>
                                <td>$3.65</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 26 (June 22 / Exec June 23)</strong></td>
                                <td>-5% | 15.86% | $3.99</td>
                                <td>0% | 27.08% | $4.15</td>
                                <td>-30% | 14.91% | $3.38</td>
                                <td>-40% | <strong>42.16%</strong> | $3.17</td>
                                <td>$3.55</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 27 (June 29 / Reco July 1)</strong></td>
                                <td>-5% | 16.57% | $4.19</td>
                                <td>0% | 29.81% | $4.39</td>
                                <td>-40% | 14.14% | $3.32</td>
                                <td>-50% | <strong>39.48%</strong> | $3.07</td>
                                <td>$3.59</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 28 (July 6 / Reco July 8)</strong></td>
                                <td>0% | 16.17% | $3.51</td>
                                <td>0% | 26.90% | $3.63</td>
                                <td>-50% | 14.04% | $2.78</td>
                                <td>-50% | <strong>42.88%</strong> | $2.72</td>
                                <td>$3.05</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 29 (July 13)</strong></td>
                                <td>0% | 15.80% | $2.98</td>
                                <td>0% | 22.16% | $2.96</td>
                                <td>-50% | 15.48% | $2.46</td>
                                <td>-50% | <strong>46.55%</strong> | $2.50</td>
                                <td>$2.65</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>Wk 30 (July 20)</strong></td>
                                <td>0% | 15.26% | $3.09</td>
                                <td>0% | 24.54% | $3.12</td>
                                <td>-50% | 14.17% | $2.53</td>
                                <td>-50% | <strong>46.03%</strong> | $2.57</td>
                                <td>$2.75</td>
                            </tr>
                            <tr class="total-row">
                                <td class="left">Grand Total Spend Share (Wks 19&ndash;30)</td>
                                <td>14.28%</td>
                                <td>25.79%</td>
                                <td>13.60%</td>
                                <td>46.33%</td>
                                <td>LY Avg: $3.80</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                
                <div style="background: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid #f59e0b; border-radius: 8px; padding: 14px 18px; margin: -10px 0 22px; color: #78350f; font-size: 13.5px;">
                    <strong>Why Week 23 (June 1) is Highlighted &amp; What This Table Proves:</strong>
                    <ul style="margin: 6px 0 0; padding-left: 20px;">
                        <li style="color: #78350f; font-size: 13.5px;"><strong>Yellow Row (Wk 23 &mdash; Audit Notes):</strong> Highlighted because <em>Screenshot 5</em> below was audited on June 1st (where the review notes flagged <em>&ldquo;Need to lower bids further&rdquo;</em>), and it serves as our live test week in <em>Section 6</em>.</li>
                        <li style="color: #78350f; font-size: 13.5px;"><strong>Why All Bids Dropped Immediately in Wk 20 (Wk 19 &rarr; Wk 20 Comparison):</strong> In Wk 19, <strong>Total CPM spiked to $4.56</strong> (20% above Last Year&rsquo;s <strong>$3.80</strong> benchmark) across every bucket ($4.40&ndash;$4.60), while <code>Low+Low</code> ate <strong>58.01%</strong> at the highest CPM ($4.60). Reacting manually on May 13, the team cut <em>all</em> buckets by <code>-5%</code> (<code>High+High: +5% &rarr; 0%</code>, <code>High+Low: +10% &rarr; +5%</code>, <code>Low+High: -15% &rarr; -20%</code>) and slammed <code>Low+Low</code> by <code>-15%</code> (<code>-5% &rarr; -20%</code>). This cooled Wk 20 Total CPM right down to <strong>$3.81</strong>, <em>but</em> because High Efficiency buckets were lowered too, the relative gap barely widened&mdash;leaving <code>Low+Low</code> at <strong>57.06%</strong>.</li>
                        <li style="color: #78350f; font-size: 13.5px;"><strong>Budget Leak:</strong> Even after eventually cutting <code>Low Eff + Low CPM</code> down to <code>-50%</code> by July, it still consumed <strong>46.33%</strong> of total 12-week spend (and Low Efficiency buckets combined took <strong>59.93%</strong>).</li>
                        <li style="color: #78350f; font-size: 13.5px;"><strong>Slow Reaction &amp; Date-Lag Impact:</strong> After the May 13 cut to <code>-20%</code> (Wk 20), bids stayed frozen for <strong>4 straight weeks (Wks 20&ndash;23)</strong> while <code>Low+Low</code> remained above 50%. The next cut wasn&rsquo;t recommended until Friday <strong>June 12</strong> (5 days into Wk 24, which started June 8)&mdash;so Wk 24&rsquo;s heavy ~$69K spend still ran mostly at <code>-20%</code> (48.67%), delaying the drop to 40.36% until Wk 25.</li>
                    </ul>
                </div>        

                <div class="screenshot-box">
                    <div class="screenshot-caption">
                        <span>Reference Screenshot 5: Week 23 (June 1st) Audit Tracker &amp; Review Observations</span>
                        <span>images/screenshot5_june1_notes.png</span>
                    </div>
                    <img src="images/screenshot5_june1_notes.png" alt="June 1st Annotated Sheet" onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
                    <div class="img-fallback">Place <code>screenshot5_june1_notes.png</code> inside an <code>images/</code> folder.</div>
                </div>
            </section>

           <!-- SECTION 3: ISSUES & CONSTRAINTS -->
            <section id="issues-constraints">
                <h2>3. Issues in Current Approach &amp; System Constraints</h2>

                <div class="qa-card danger-border">
                    <div class="qa-question">
                        <span class="qa-badge danger">Issue 1</span>
                        <span>Massive Budget Leakage into Low Efficiency Markets (~60% of Total Spend)</span>
                    </div>
                    <div class="qa-answer">
                        <p>Across Weeks 19&ndash;30, <strong>59.93% of all spend</strong> went to the two Low Sales Efficiency buckets (<code>46.33%</code> Low+Low + <code>13.60%</code> Low+High), while High Sales Efficiency buckets only received <strong>40.07%</strong>. Because DSPs naturally chase cheap impressions in Low+Low cities, mild cuts weren&rsquo;t enough—and worse, when the team panicked over Week 19&rsquo;s <code>$4.56</code> CPM and <strong>also cut High Efficiency bids</strong> (<code>+5% &rarr; 0% &rarr; -5%</code> and <code>+10% &rarr; +5% &rarr; 0%</code>), the relative bid advantage between good and bad buckets barely widened, leaving Low+Low above 50% for 5 straight weeks.</p>
                    </div>
                </div>

                <div class="qa-card danger-border">
                    <div class="qa-question">
                        <span class="qa-badge danger">Issue 2</span>
                        <span>Slow, Reactive Manual Cadence &amp; Execution Lags Against Dynamic CPMs</span>
                    </div>
                    <div class="qa-answer">
                        <p>Tweaks happened on irregular dates (May 4 &rarr; May 13 &rarr; June 12 &rarr; June 17/23 &rarr; July 1 &rarr; July 8). Between May 13 and June 12, bids stayed frozen for <strong>nearly a full month</strong> while Low+Low stayed above 50%. Even when a cut was recommended—such as Friday <strong>June 12</strong> (5 days into Wk 24) or <strong>Reco June 17 &rarr; Exec June 23</strong> (a 6-day handoff lag)—heavy ~$69K/week June budgets still ran under old settings while market CPMs swung from <strong>$4.56</strong> in May down to <strong>$2.65</strong> in July.</p>
                    </div>
                </div>

                <div class="qa-card warning-border">
                    <div class="qa-question">
                        <span class="qa-badge warn">Issue 3</span>
                        <span>Blind Bid Inflation &amp; Missing &ldquo;Headroom&rdquo; Intelligence (Review Notes, Screenshot 5)</span>
                    </div>
                    <div class="qa-answer">
                        <p>In <em>Screenshot 5</em> (Week 23, June 1st), the team explicitly flagged two unanswered operational questions:</p>
                        <ul>
                            <li>Under <code>High Eff + Low CPM</code> (<code>+5%</code> bid, <code>24.12%</code> spend, <code>$4.04</code> CPM): <em>&ldquo;How do we know this group has room to grow spend without increasing bids?&rdquo;</em> Raising bids when organic market supply is already cheap inflates CPM unnecessarily and reduces profit.</li>
                            <li>Under <code>Low Eff + Low CPM</code> (<code>-20%</code> bid, <code>$22,274.50</code> spend): <em>&ldquo;At week 21, were able to spend 11k. Need to lower bids further.&rdquo;</em> In Week 21 it spent only <strong>$10,877.74</strong> (~$11K), yet by Week 23 at the exact same <code>-20%</code> bid it doubled to <strong>$22,274.50</strong>—proving <code>-20%</code> could not contain spend when cheap inventory flooded in.</li>
                        </ul>
                    </div>
                </div>

                <div class="qa-card warning-border">
                    <div class="qa-question">
                        <span class="qa-badge warn">Issue 4</span>
                        <span>Data Hygiene &amp; Unmapped DMA Errors (Raw Pivot &amp; Screenshot 4)</span>
                    </div>
                    <div class="qa-answer">
                        <p>In the underlying raw Cost &amp; Impressions pivot and weekly CPM tracker (<em>Screenshot 4</em>), two lookup-error columns appear: <strong><code>#N/A</code></strong> (<strong>$1,271.64</strong> from unmapped/unknown DMA strings, with CPM up to <strong>$5.46</strong>) and <strong><code>#VALUE!</code></strong> (<strong>$1,218.47</strong> from formula parsing errors in Weeks 19&ndash;22, which dropped to $0 from Wk 23 onward and triggered <strong><code>#DIV/0!</code></strong> in the CPM sheet). While small (<strong>$2,490.11</strong> or <strong>0.45%</strong> of the $552,110.15 pilot spend), an automated weekly pipeline must enforce strict 196-DMA mapping and zero-impression safeguards before computing bid updates.</p>
                    </div>
                </div>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Constraints</span>
                        <span>Hard Technical &amp; Business Constraints the Automated System Must Respect</span>
                    </div>
                    <div class="qa-answer">
                        <ol>
                            <li><strong>Strict Input Boundary:</strong> Weekly optimization logic can only consume: (a) <em>CPM changes</em>, (b) <em>% of spend across the 4 DMA buckets</em>, (c) <em>last active bid modifier</em>, and (d) <em>Target % Spend Guidance</em>.</li>
                            <li><strong>Consistent Weekly Cadence (No Mid-Week Drift):</strong> Recommendations run and execute automatically on a fixed weekly schedule (e.g., every Monday), eliminating multi-day <code>Reco &rarr; Exec</code> delays and giving each change 7 clean days to settle in auction telemetry.</li>
                            <li><strong>Weekly Step-Change Caps:</strong> Never swing a bid modifier by more than <strong>&plusmn;10% in a single week</strong> (prevents auction shock and wild CPM spikes).</li>
                            <li><strong>Absolute Bid Bounds:</strong> Bid modifiers must remain within safe operating limits (e.g., <strong><code>-70%</code> floor to <code>+40%</code> ceiling</strong>).</li>
                            <li><strong>Total $100M Pacing Guardrail:</strong> At full annual $100M scale (~$1.92M/week average or seasonal plan, scaled up from the ~$552K 12-week pilot), cutting Low Efficiency bids must never starve total campaign delivery below weekly budget targets.</li>
                        </ol>
                    </div>
                </div>
            </section>

            <!-- SECTION 4: ARCHITECTURE & ANALOGY -->
            <section id="architecture">
                <h2>4. Proposed System Architecture &amp; Intuitive Analogy</h2>

                <div class="arch-board">
                    <div class="arch-board-top">
                        <span>Proposed End-to-End Weekly Architecture (Layman View)</span>
                        <span>Entry: Day-1 Manual Launch (+10%, +5%, -5%, -15%) &rarr; Enters Weekly Loop Every Monday</span>
                    </div>

                    <div class="arch-flow">
                        <div class="arch-node s1">
                            <span class="arch-step-pill">Stage 1 &bull; Inputs</span>
                            <div class="arch-node-title">Goal + Last Week&rsquo;s Reality</div>
                            <ul>
                                <li><strong>The Goal (Monthly):</strong> Target % of spend each of the 4 city buckets <em>should</em> get.</li>
                                <li><strong>What Actually Happened:</strong> Just-finished week&rsquo;s Spend % &amp; CPM (compared against the prior week) from the DSP.</li>
                                <li><strong>Current Valve Settings:</strong> Active Bid Modifiers from last week (or Day-1 launch).</li>
                            </ul>
                        </div>

                        <div class="arch-arrow">&#10140;</div>

                        <div class="arch-node s2">
                            <span class="arch-step-pill">Stage 2 &bull; Health &amp; Signals</span>
                            <div class="arch-node-title">Clean Data &amp; Ask 3 Questions</div>
                            <ul>
                                <li><strong>Safety Check:</strong> Confirm all 196 cities map cleanly (pause if unmapped data &gt;0.5%).</li>
                                <li><strong>Q1 (Gap):</strong> Are we over- or under-spending vs. Target?</li>
                                <li><strong>Q2 (Momentum):</strong> Is spend already fixing itself vs. last week?</li>
                                <li><strong>Q3 (Price):</strong> Did ad costs (CPM) spike or drop?</li>
                            </ul>
                        </div>

                        <div class="arch-arrow">&#10140;</div>

                        <div class="arch-node s3">
                            <span class="arch-step-pill">Stage 3 &bull; Smart Rules</span>
                            <div class="arch-node-title">Decide Safe Bid Adjustments</div>
                            <ul>
                                <li><strong>Growing Cheaply on Its Own?</strong> Hold bid at <code>0%</code>&mdash;get extra volume without paying higher CPM.</li>
                                <li><strong>Tiny Wiggle (&plusmn;2.5%)?</strong> Ignore minor noise (hold <code>0%</code>).</li>
                                <li><strong>Real Gap?</strong> Nudge bid up/down in <code>5%</code> steps (capped at <code>&plusmn;10%</code>/wk within <code>[-70%, +40%]</code>).</li>
                                <li><strong>$100M Pace Check:</strong> If total weekly spend is &lt;95% of plan, lift all 4 buckets <code>+5%</code>.</li>
                            </ul>
                        </div>

                        <div class="arch-arrow">&#10140;</div>

                        <div class="arch-node s4">
                            <span class="arch-step-pill">Stage 4 &bull; Live DSP</span>
                            <div class="arch-node-title">Steer the Next 7 Days</div>
                            <ul>
                                <li>Sends updated Bid Modifiers to the 4 city buckets (e.g., <code>+5%, +10%, -20%, -30%</code>).</li>
                                <li>Keeps the <strong>$100M budget unified</strong> so unspent cash never gets trapped.</li>
                                <li>Automatically shifts live auction spend away from low-return cities into high-return cities.</li>
                            </ul>
                        </div>
                    </div>

                    <div class="arch-loop">
                        <strong>&#8634; Every Monday (7-Day Feedback Loop):</strong> Actual Spend % and CPM from the past 7 days flow back into <strong>Stage 1</strong> to tune next week&rsquo;s bids&mdash;and at month-end, ending Bid Modifiers carry forward smoothly into next month&rsquo;s new Target % Goal (never resetting to 0%).
                    </div>
                </div>
            </section>

            <!-- SECTION 5: PROPOSED OPTIMIZATION ENGINE + INTERACTIVE SIMULATOR -->
            <section id="proposed-methods">
                <h2>5. Proposed Weekly Engine: The 3-Signal &ldquo;Smart Cruise Control&rdquo;</h2>
                <p>Instead of complex math jargon, our proposed system uses <strong>one unified weekly rule</strong>. Every week, it checks three intuitive signals for each bucket. Adjust the <strong>Target % Spend Guidance sliders</strong> below to test different MMM allocations and watch all formulas, Week 23 outputs, and the 12-week replay recalculate live.</p>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Overview</span>
                        <span>What are the 3 signals in plain English?</span>
                    </div>
                    <div class="qa-answer">
                        <ul>
                            <li><strong>Signal 1 &mdash; Spend Gap (<em>&ldquo;Are we off target?&rdquo;</em>):</strong> Checks how far each bucket&rsquo;s actual spend % is from its Target Spend % Guidance. Too low? Nudge bids up. Too high? Cut bids down.</li>
                            <li><strong>Signal 2 &mdash; Spend Momentum (<em>&ldquo;Is it already fixing itself?&rdquo;</em>):</strong> Checks if a bucket&rsquo;s spend % is <em>already</em> moving toward the target this week on its own. If an under-spending bucket is growing nicely while CPM is flat or falling, <strong>hold bids steady</strong> instead of overpaying!</li>
                            <li><strong>Signal 3 &mdash; CPM Guardrail (<em>&ldquo;Are ad prices spiking?&rdquo;</em>):</strong> Checks whether CPM jumped this week. If prices are surging, hold back bid increases so we protect profit margin.</li>
                        </ul>
                    </div>
                </div>

                <!-- INTERACTIVE TARGET SPEND % SLIDER PANEL -->
                <div class="sim-panel">
                    <div class="sim-header">
                        <div>
                            <strong style="font-size: 15px; color: #0f172a;">Interactive Target % of Spend Guidance Simulator</strong>
                            <div style="font-size: 12.5px; color: #64748b; margin-top: 2px;">Slide any bucket below (auto-balanced to 100%) &mdash; updates all calculations in Sections 5 &amp; 6 dynamically.</div>
                        </div>
                        <div class="sim-controls">
                            <span id="target-total-badge" class="badge-inline">Total: 100%</span>
                            <button type="button" class="sim-btn" onclick="setTargets(20, 35, 10, 35)">Balanced (20/35/10/35)</button>
                            <button type="button" class="sim-btn" onclick="setTargets(25, 40, 8, 27)">Push High-Eff (25/40/8/27)</button>
                            <button type="button" class="sim-btn" onclick="setTargets(16, 30, 12, 42)">Conservative (16/30/12/42)</button>
                        </div>
                    </div>

                    <div class="slider-grid">
                        <div class="slider-card">
                            <div class="slider-top"><span>High Eff + High CPM</span><span class="slider-val" id="lbl-t0">20%</span></div>
                            <input type="range" id="sl-0" min="0" max="70" step="1" value="20" oninput="onSliderChange(0, this.value)">
                            <div style="font-size: 11px; color: #64748b; margin-top: 4px;">Historical Avg: 14.3%</div>
                        </div>
                        <div class="slider-card">
                            <div class="slider-top"><span>High Eff + Low CPM</span><span class="slider-val" id="lbl-t1">35%</span></div>
                            <input type="range" id="sl-1" min="0" max="70" step="1" value="35" oninput="onSliderChange(1, this.value)">
                            <div style="font-size: 11px; color: #64748b; margin-top: 4px;">Historical Avg: 25.8%</div>
                        </div>
                        <div class="slider-card">
                            <div class="slider-top"><span>Low Eff + High CPM</span><span class="slider-val" id="lbl-t2">10%</span></div>
                            <input type="range" id="sl-2" min="0" max="70" step="1" value="10" oninput="onSliderChange(2, this.value)">
                            <div style="font-size: 11px; color: #64748b; margin-top: 4px;">Historical Avg: 13.6%</div>
                        </div>
                        <div class="slider-card">
                            <div class="slider-top"><span>Low Eff + Low CPM</span><span class="slider-val" id="lbl-t3">35%</span></div>
                            <input type="range" id="sl-3" min="0" max="70" step="1" value="35" oninput="onSliderChange(3, this.value)">
                            <div style="font-size: 11px; color: #64748b; margin-top: 4px;">Historical Avg: 46.3%</div>
                        </div>
                    </div>

                    <div style="margin-top: 14px; padding-top: 12px; border-top: 1px dashed #cbd5e1;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                            <span style="font-size: 12.5px; font-weight: 700; color: #334155;">Formula Tuning Weights (Optional &mdash; Default: 0.50 / 0.30 / 0.20)</span>
                            <button type="button" class="sim-btn" onclick="setWeights(0.50, 0.30, 0.20)">Reset Weights (0.50 / 0.30 / 0.20)</button>
                        </div>
                        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;">
                            <div class="slider-card" style="padding: 10px 12px;">
                                <div class="slider-top" style="margin-bottom: 4px;"><span>Gap Weight (<code>k_p</code>)</span><span class="slider-val" id="lbl-kp">0.50</span></div>
                                <input type="range" id="sl-kp" min="0.10" max="1.00" step="0.05" value="0.50" oninput="onWeightChange()">
                            </div>
                            <div class="slider-card" style="padding: 10px 12px;">
                                <div class="slider-top" style="margin-bottom: 4px;"><span>Momentum Brake (<code>k_d</code>)</span><span class="slider-val" id="lbl-kd">0.30</span></div>
                                <input type="range" id="sl-kd" min="0.00" max="0.80" step="0.05" value="0.30" oninput="onWeightChange()">
                            </div>
                            <div class="slider-card" style="padding: 10px 12px;">
                                <div class="slider-top" style="margin-bottom: 4px;"><span>CPM Guardrail (<code>k_c</code>)</span><span class="slider-val" id="lbl-kc">0.20</span></div>
                                <input type="range" id="sl-kc" min="0.00" max="0.80" step="0.05" value="0.20" oninput="onWeightChange()">
                            </div>
                        </div>
                    </div>
                </div>

                <!-- SOURCE DATA MINI-TABLE SO NUMBERS ARE VISIBLE RIGHT HERE -->
                <h3>Source Data Used Below (Exact Rows from Section 2 Tracker: Wk 22 &rarr; Wk 23)</h3>
                <div class="table-responsive" style="margin-top: 10px;">
                    <table>
                        <thead>
                            <tr>
                                <th class="left">Week (From Section 2)</th>
                                <th>High Eff + High CPM<br>(Bid | Spend% | CPM)</th>
                                <th>High Eff + Low CPM<br>(Bid | Spend% | CPM)</th>
                                <th>Low Eff + High CPM<br>(Bid | Spend% | CPM)</th>
                                <th>Low Eff + Low CPM<br>(Bid | Spend% | CPM)</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="left"><strong>Wk 22 (May 25) &mdash; Prior Week</strong></td>
                                <td>0% | 12.68% | $3.82</td>
                                <td>+5% | <strong>25.81%</strong> | <strong>$4.01</strong></td>
                                <td>-20% | 10.54% | $3.22</td>
                                <td>-20% | <strong>50.96%</strong> | <strong>$3.59</strong></td>
                            </tr>
                            <tr class="highlight-row">
                                <td class="left"><strong>Wk 23 (June 1) &mdash; Current Week</strong></td>
                                <td>0% | 12.50% | $3.86</td>
                                <td>+5% | <strong>24.12%</strong> | <strong>$4.04</strong></td>
                                <td>-20% | 11.61% | $3.34</td>
                                <td>-20% | <strong>51.76%</strong> | <strong>$3.68</strong></td>
                            </tr>
                        </tbody>
                    </table>
                </div>

                <!-- STEP 1: FORMULA + LIVE EXAMPLE SIDE BY SIDE -->
                <div class="formula-card">
                    <div class="formula-title">Step 1: Measure the 3 Weekly Signals (Formula vs. Live Week 23 Numbers)</div>
                    <p style="font-size: 13.5px;">All three signals are measured in <strong>percentage points</strong> directly from the two rows above:</p>
                    <div class="code-grid">
                        <div class="code-window">
                            <div class="code-window-header"><span>Step 1 &bull; General Formula</span><span>Weekly Inputs</span></div>
                            <div class="code-window-body"><span class="var">Gap</span>    = <span class="var">Target_%</span> <span class="op">-</span> <span class="var">Actual_%_{t}</span>
<span class="cmt"># (+) Under-spending | (-) Over-spending</span>

<span class="var">dSpend</span> = <span class="var">Actual_%_{t}</span> <span class="op">-</span> <span class="var">Actual_%_{t-1}</span>
<span class="cmt"># (+) Growing on its own | (-) Shrinking</span>

<span class="var">dCPM</span>   = ((<span class="var">CPM_{t}</span> <span class="op">-</span> <span class="var">CPM_{t-1}</span>) <span class="op">/</span> <span class="var">CPM_{t-1}</span>) <span class="op">*</span> <span class="val">100</span>
<span class="cmt"># (+) Ad cost rising | (-) Ad cost falling</span></div>
                        </div>
                        <div class="code-window">
                            <div class="code-window-header"><span>End-of-Wk 23 Telemetry (For Wk 24 Bid)</span><span>Dynamic Output</span></div>
                            <div class="code-window-body" id="live-step1-code"></div>
                        </div>
                    </div>
                </div>

                <!-- STEP 2: FORMULA + LIVE EXAMPLE SIDE BY SIDE -->
                <div class="formula-card">
                    <div class="formula-title">Step 2: Calculate Next Week&rsquo;s Bid Change &amp; Apply Safety Caps</div>
                    <p style="font-size: 13.5px;">Combines the 3 signals using weights (<code>k_p</code>, <code>k_d</code>, <code>k_c</code>) and picks one of <strong>3 clear actions</strong>: (1) <strong>Hold <code>0%</code></strong> if already growing organically at flat/falling CPM, (2) <strong>Hold <code>0%</code></strong> if the signal is tiny noise (<code>&plusmn;2.5%</code>), or (3) <strong>Nudge Up / Cut Down</strong> in <code>5%</code> steps (max <code>&plusmn;10%</code>/week):</p>
                    <div class="code-grid">
                        <div class="code-window">
                            <div class="code-window-header"><span>Step 2 &bull; Decision Rule</span><span>Safety Clamps</span></div>
                            <div class="code-window-body" id="step2-formula-code"></div>
                        </div>
                        <div class="code-window">
                            <div class="code-window-header"><span>Output Applied for Wk 24 (June 8)</span><span>Dynamic Output</span></div>
                            <div class="code-window-body" id="live-step2-code"></div>
                        </div>
                    </div>
                </div>

                <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-left: 4px solid #6366f1; border-radius: 6px; padding: 12px 16px; margin-top: 12px; font-size: 13px; color: #334155;">
                        <strong>Why These Specific Weights &amp; Rules? (How We Justify Them):</strong>
                        <ul style="margin: 6px 0 0; padding-left: 20px;">
                            <li style="font-size: 13px;"><strong><code>k_p = 0.50</code> (Half-Step Damping):</strong> Trying to close 100% of a gap in one week (<code>1.0</code>) overshoots. Taking 50% (mirroring the <code>0.5</code> factor already used in Iteration 1) closes gaps smoothly over 2&ndash;3 weeks.</li>
                            <li style="font-size: 13px;"><strong><code>k_d = 0.30</code> &amp; <code>k_c = 0.20</code> (Secondary Brakes &lt; 0.50):</strong> Momentum and CPM act as stabilizers—kept smaller than <code>k_p</code> so normal <code>&plusmn;1&ndash;3%</code> weekly CPM noise doesn&rsquo;t block fixing a large spend leak (avoiding the Week 20 manual overreaction), while large <code>15%+</code> CPM spikes still trigger a <code>3%+</code> brake.</li>
                            <li style="font-size: 13px;"><strong><code>5%</code> Rounding, <code>&plusmn;2.5%</code> Deadband &amp; <code>&plusmn;10%</code> Cap:</strong> Directly matches your trading team&rsquo;s existing <code>5%</code> bid increments (anything inside <code>&plusmn;2.49%</code> naturally rounds to <code>0%</code>) and Iteration 1&rsquo;s <code>+10%</code> safety cap.</li>
                        </ul>
                </div>  

                <!-- STEP 3: GLOBAL PACING -->
                <div class="formula-card" style="border-left-color: #10b981;">
                    <div class="formula-title">Step 3: Global $100M Weekly Budget Check (Protect Total Delivery)</div>
                    <p style="font-size: 13.5px;">After updating all 4 bucket bids, verify total weekly spend is &ge;95% of weekly plan (~$1.92M/wk at $100M scale). If light, shift all 4 valves up equally by <code>+5%</code> to preserve total delivery while keeping bucket spreads intact.</p>
                </div>

                <!-- FULL 4-BUCKET WEEK 23 SUMMARY TABLE (DYNAMIC) -->
                <h3>End-of-Week 23 Calculation &rarr; Bids Applied for Week 24 (June 8)</h3>
                <div class="table-responsive">
                    <table>
                        <thead>
                            <tr>
                                <th class="left">DMA Bucket</th>
                                <th>Target vs. Actual Spend %<br>(Gap)</th>
                                <th>dSpend &amp; dCPM<br>(Wk 22 &rarr; Wk 23)</th>
                                <th>Calculated Step<br>(Raw &rarr; Rounded)</th>
                                <th>Last Bid &rarr; Proposed New Bid</th>
                                <th>What Manual Actually Did (June 1)</th>
                            </tr>
                        </thead>
                        <tbody id="wk23-summary-tbody"></tbody>
                    </table>                    
                </div>
                <p style="font-size: 13px; color: #475569; margin-top: -14px;"><em>Why didn&rsquo;t <strong>Organic Hold (0%)</strong> trigger in Week 23?</em> Because in Week 23, both High Efficiency buckets actually <strong>shrank</strong> (<code>dSpend = -0.18%</code> and <code>-1.69%</code>) while under-spending their targets&mdash;so a <code>+5%</code> nudge is needed. By contrast, in <strong>Week 21</strong> (when <code>High+Low</code> grew <code>+2.46%</code> while CPM fell <code>-12%</code>), the rule automatically holds at <code>0%</code> (shown in Section 6).</p>
            </section>

            <!-- SECTION 6: SEQUENTIAL 12-WEEK REPLAY + LIVE PRODUCTION PLAN -->
            <section id="validation">
                <h2>6. Sequential 12-Week Formula Replay &amp; Proving Value</h2>

                <div class="qa-card warning-border">
                    <div class="qa-question">
                        <span class="qa-badge warn">Key Question</span>
                        <span>How do we cross-check Proposed vs. Existing before running live in production?</span>
                    </div>
                    <div class="qa-answer">
                        <p>Because we never ran the proposed bids in May&ndash;July, we cannot claim exact hypothetical spend % numbers—only production can measure real auction spend shifts. Instead, we validate in two honest stages:</p>
                        <ol>
                            <li>
                                <strong>Sequential 12-Week &ldquo;Flight Simulator&rdquo; Replay (Stage 1 Below):</strong> Feeds your <em>real</em> observed Spend % and CPMs (Weeks 19&ndash;30) into Steps 1 &amp; 2 of the Proposed Approach. While an offline replay cannot measure the exact future Spend % an untested bid would have caused, it <strong>proves three crucial pre-launch requirements</strong>:
                                <ul style="margin-top: 6px; margin-bottom: 6px;">
                                    <li><strong>Smooth &amp; Bounded Behavior:</strong> The formula stays steady and respects safety caps even on volatile CPMs (<code>$4.56 &rarr; $2.65</code>).</li>
                                    <li><strong>Fixes Every Known Manual Mistake:</strong> Avoids the Wk 20 good-bucket cut, triggers the Wk 21 organic hold cleanly, and eliminates the 4-week freeze (Wks 21&ndash;23) and 5&ndash;6 day execution lags.</li>
                                    <li><strong>Earlier Capture of Proven Spend Shifts:</strong> Since Wk 25 already proved <code>-40%</code> cuts shifted <code>-8.3%</code> out of <code>Low+Low</code>, reaching those levels 2&ndash;3 weeks earlier captures that benefit sooner.</li>
                                </ul>
                            </li>
                            <li><strong>4&ndash;8 Week Live Production Pilot (Stage 2):</strong> Once deployed in production (Pre/Post or 50/50 A/B split), we measure the actual Spend % shift, blended CPM, and MMM sales lift directly.</li>
                        </ol>
                    </div>
                </div>

                <h3>Stage 1: Sequential 12-Week Formula Execution (Wk 19 &rarr; Wk 30, Live with Sliders)</h3>
                <p style="font-size: 13.5px; color: #475569;">Select <strong>All 4 Buckets</strong> for a side-by-side comparison of <em>Manual Bids</em> vs. <em>Proposed Engine Bids</em>, or click any individual bucket tab to inspect every single intermediate formula calculation (<code>Gap</code>, <code>dSpend</code>, <code>dCPM</code>, <code>Raw</code>, <code>Step</code>, <code>Bid</code>) across all 12 weeks:</p>

                <div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 14px; margin: 12px 0;">
                    <span style="font-size: 12.5px; font-weight: 600; color: #334155;">Replay Target Mode:</span>
                    <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                        <button type="button" class="sim-btn active" id="mode-fixed" onclick="setReplayMode('fixed')">Use Fixed Sliders Above (All 12 Wks)</button>
                        <button type="button" class="sim-btn" id="mode-monthly" onclick="setReplayMode('monthly')">Simulate Monthly Target Shifts (May 18/34/12/36 &rarr; Jun 20/35/10/35 &rarr; Jul 24/36/10/30)</button>
                    </div>
                </div>

                <div class="tab-bar">
                    <button type="button" class="sim-btn active" id="tab-all" onclick="setReplayTab('all')">All 4 Buckets (Manual vs. Proposed)</button>
                    <button type="button" class="sim-btn" id="tab-0" onclick="setReplayTab(0)">Audit: High Eff + High CPM</button>
                    <button type="button" class="sim-btn" id="tab-1" onclick="setReplayTab(1)">Audit: High Eff + Low CPM</button>
                    <button type="button" class="sim-btn" id="tab-2" onclick="setReplayTab(2)">Audit: Low Eff + High CPM</button>
                    <button type="button" class="sim-btn" id="tab-3" onclick="setReplayTab(3)">Audit: Low Eff + Low CPM</button>
                </div>

                <div class="table-responsive">
                    <table id="replay-table">
                        <thead id="replay-thead"></thead>
                        <tbody id="replay-tbody"></tbody>
                    </table>
                </div>

                <p style="font-size: 12.5px; color: #475569; margin-top: -14px; margin-bottom: 20px;"><em>Note on Open-Loop Replay:</em> In Weeks 26&ndash;30, historical spend remains tied to what Manual actually spent (~40&ndash;46% in <code>Low+Low</code>), so the engine keeps stepping toward the bounds (<code>+40%</code> / <code>-70%</code>). In live production, actual spend shifts dynamically as bids change, causing the engine to level off automatically once each bucket converges to its target.</p>

                <h3>Stage 2: How We Will Measure Success Once Live (4&ndash;8 Week Production Pilot Plan)</h3>
                <p style="font-size: 13.5px; color: #475569;">We do not pre-judge live auction numbers before deployment. Instead, once the automated engine runs in production for 4&ndash;8 weeks (via Pre/Post comparison or a 50/50 campaign split), leadership will evaluate it against the historical manual baseline using these four criteria:</p>
                <div class="table-responsive">
                    <table>
                        <thead>
                            <tr>
                                <th class="left">Evaluation Metric to Track Live</th>
                                <th>Historical Manual Baseline (Wks 19&ndash;30)</th>
                                <th class="left">How We Judge Success in Production</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="left"><strong>1. High Efficiency Spend Share</strong></td>
                                <td>40.1% (<code>14.3% + 25.8%</code>)</td>
                                <td class="left">Did combined High-Eff spend share move closer to Monthly Guidance than Manual&rsquo;s 40.1%?</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>2. <code>Low Eff + Low CPM</code> Leakage</strong></td>
                                <td>46.3% average (up to 58.0%)</td>
                                <td class="left">Did automated weekly cuts bring <code>Low+Low</code> spend share closer to Guidance without manual panic?</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>3. Blended National CPM Efficiency</strong></td>
                                <td>Swung $4.56 &rarr; $2.65 (Avg ~$3.77 vs $3.80 LY)</td>
                                <td class="left">Did blended CPM remain competitive (at/below seasonal benchmark) without unnecessary bid inflation?</td>
                            </tr>
                            <tr>
                                <td class="left"><strong>4. Execution Discipline &amp; Lag</strong></td>
                                <td>9&ndash;30 days between edits; 4&ndash;6 day handoff lag</td>
                                <td class="left">Did bid recommendations run strictly every 7 days with zero multi-day handoff delays?</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </section>

            <!-- SECTION 7: MONTHLY GUIDANCE CADENCE & MONTH-TO-MONTH ROLLOVER -->
            <section id="monthly-rollover">
                <h2>7. Monthly Guidance Cadence &amp; Month-to-Month Rollover</h2>
                <p>When Target % Spend Guidance is refreshed periodically (e.g., Monthly), the weekly optimizer needs a smooth handoff between the end of one month and Week 1 of the next month so bidding stability is never lost.</p>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Cadence</span>
                        <span>Monthly vs. Periodic Guidance &mdash; Which Cadence Is Best?</span>
                    </div>
                    <div class="qa-answer">
                        <p><strong>Recommended Strategy:</strong> Use a <strong>Monthly Target % Guidance refresh</strong> (aligned with media agency monthly budgets and DSP flights), paired with a <strong>2&ndash;3% Stability Rule</strong>:</p>
                        <ul>
                            <li><strong>Why Monthly beats Weekly:</strong> Because weekly bid steps are capped at <code>&plusmn;10%</code>, the optimizer needs <strong>4&ndash;5 weeks</strong> of runway to steer spend smoothly to a target. Moving targets every week creates a moving goalpost that never stabilizes.</li>
                            <li><strong>Why Monthly beats Once-a-Year:</strong> Retail demand, promos, and auction CPMs shift across seasons (e.g., Spring vs. Summer vs. Back-to-School vs. Q4 Holidays).</li>
                            <li><strong>The Stability Rule (When a &ldquo;Period&rdquo; Makes Sense):</strong> If MMM outputs barely change between two consecutive months (e.g., all 4 bucket targets shift by less than <strong>2&ndash;3%</strong>), simply carry the same Target % forward across that multi-month period rather than introducing unnecessary noise.</li>
                        </ul>
                    </div>
                </div>

                <div class="qa-card success-border">
                    <div class="qa-question">
                        <span class="qa-badge success">Rollover</span>
                        <span>How Does Week 1 of a New Month Adapt from Month-End Bid Modifiers?</span>
                    </div>
                    <div class="qa-answer">
                        <p><strong>Golden Rule: Never reset Bid Modifiers back to <code>0%</code> on the 1st of a new month.</strong> Instead, carry forward the previous month&rsquo;s ending active bid modifiers as the starting <code>Last_Bid</code> for Week 1 of the new month, and let the formula steer smoothly toward the new Target %.</p>

                        <div class="code-grid">
                            <div class="code-window">
                                <div class="code-window-header"><span>Example: June End &rarr; July Week 1</span><span>Carry-Forward</span></div>
                                <div class="code-window-body"><span class="cmt"># June Ends (Wk 4) at Equilibrium:</span>
<span class="var">June_Target</span>  = [<span class="val">20%</span>, <span class="val">35%</span>, <span class="val">10%</span>, <span class="val">35%</span>]
<span class="var">June_Actual</span>  = [<span class="val">19.5%</span>, <span class="val">34.5%</span>, <span class="val">10.0%</span>, <span class="val">36.0%</span>]
<span class="var">Ending_Bids</span>  = [<span class="val">+15%</span>, <span class="val">+20%</span>, <span class="val">-15%</span>, <span class="val">-40%</span>]

<span class="cmt"># July 1st New Targets Arrive:</span>
<span class="var">July_Target</span>  = [<span class="val">25%</span>, <span class="val">35%</span>, <span class="val">10%</span>, <span class="val">30%</span>]
<span class="var">July_Wk1_Start_Bid</span> = <span class="var">Ending_Bids</span> <span class="cmt"># Keep -40% on Low+Low!</span></div>
                            </div>
                            <div class="code-window">
                                <div class="code-window-header"><span>End of July Wk 1 Recalibration</span><span>Smooth Glide</span></div>
                                <div class="code-window-body"><span class="cmt"># Engine compares June/Wk1 actuals vs NEW July Target:</span>
<span class="var">High+High Gap</span> = <span class="val">25.0%</span> <span class="op">-</span> <span class="val">19.5%</span> = <span class="val">+5.5%</span>
  &rarr; Step = <span class="val">+5%</span>  (<span class="var">Bid</span>: <span class="val">+15%</span> &rarr; <span class="val">+20%</span>)

<span class="var">Low+Low Gap</span>   = <span class="val">30.0%</span> <span class="op">-</span> <span class="val">36.0%</span> = <span class="val">-6.0%</span>
  &rarr; Step = <span class="val">-5%</span>  (<span class="var">Bid</span>: <span class="val">-40%</span> &rarr; <span class="val">-45%</span>)

<span class="cmt"># Spend glides smoothly to July split in 1-2 weeks!</span></div>
                            </div>
                        </div>
                        <p style="font-size: 13.5px; margin-top: 6px;"><em>Why carry-forward is essential:</em> The <code>-40%</code> bid modifier on <code>Low+Low</code> is the exact pressure keeping it near <code>35%</code>. Resetting bids to <code>0%</code> on July 1st would wipe out prior progress and let <code>Low+Low</code> immediately surge back to 58%.</p>
                    </div>
                </div>

                <div class="qa-card warning-border">
                    <div class="qa-question">
                        <span class="qa-badge warn">Constraints</span>
                        <span>3 Transition Constraints to Watch at Month Boundaries</span>
                    </div>
                    <div class="qa-answer">
                        <ol>
                            <li><strong>Max Target Jump Cap (Avoid Whiplash):</strong> Because weekly bid steps are capped at <code>&plusmn;10%</code>, a sudden <code>20%+</code> jump in Target % between two months takes 3&ndash;4 weeks to catch up. Keep month-over-month Target % shifts smooth (ideally <strong>&le; &plusmn;10% per bucket per month</strong> unless entering a major seasonal peak).</li>
                            <li><strong>Month-Start Budget Reset Noise (1-Week Hold Rule):</strong> If the agency increases or cuts the <em>overall monthly dollar budget</em> by <strong>&gt;15&ndash;20%</strong> on the 1st of a new month (e.g., ramping up for Q4 or launching new ad groups), Week-1 auction telemetry can be temporarily noisy. Wait for <strong>1 full 7-day week</strong> at the new budget level (or hold bids steady for 1 week) before applying aggressive bid shifts.</li>
                            <li><strong>Seasonal Holiday CPM Spikes Across Boundaries:</strong> When transitioning from a normal month into a holiday week (e.g., July 4th or Black Friday), CPMs can jump across all buckets at once. The <code>k_c = 0.20</code> CPM guardrail and <code>&plusmn;10%</code> step cap prevent panicking and cutting High Efficiency bids, while Step 3 protects total campaign pacing.</li>
                        </ol>
                    </div>
                </div>
            </section>

            <!-- SECTION 8: CONTROLS, SAFEGUARDS & NEXT PHASE -->
            <section id="safeguards">
                <h2>8. Operational Controls, Safeguards &amp; Next Phase</h2>

                <div class="qa-card">
                    <div class="qa-question">
                        <span class="qa-badge">Alerts</span>
                        <span>Two Production Safeguards (Beyond Steps 2 &amp; 3 Bounds)</span>
                    </div>
                    <div class="qa-answer">
                        <ul>
                            <li><strong>DMA Mapping Integrity Gate:</strong> If unmapped/error spend (<code>#N/A</code> or <code>#VALUE!</code>) ever exceeds <strong>0.5%</strong> of weekly spend, halt the automated bid push and alert the analytics team before recalculating shares.</li>
                            <li><strong>Inventory Ceiling Detection:</strong> If a High Efficiency bucket stays pinned at the <strong><code>+40%</code> ceiling for 3+ consecutive weeks</strong> without gaining spend share, flag it as inventory-saturated so next month&rsquo;s Target % Guidance can be adjusted realistically.</li>
                        </ul>
                    </div>
                </div>

                <div class="qa-card success-border" id="next-phase">
                    <div class="qa-question">
                        <span class="qa-badge success">Next Phase</span>
                        <span>Part 1 Companion Module (Upcoming): Deriving Target % of Spend Guidance from MMM &amp; EDA</span>
                    </div>
                    <div class="qa-answer">
                        <p>Once this weekly optimization engine is approved and implemented, the companion specification will detail how to systematically compute the <strong>Target % of Spend Guidance</strong> for the 4 DMA buckets by optimizing MMM saturation/response curves subject to each DMA group's store count, population, and impression capacity under the $100M annual budget.</p>
                    </div>
                </div>
            </section>

        </div>
    </main>

    <script>
        // Highlight active sidebar link on scroll and on click
        const mainWrapper = document.querySelector('.main-wrapper');
        const navItems = Array.from(document.querySelectorAll('.nav-item')).filter(el => !el.classList.contains('nav-placeholder'));
        const sectionEls = navItems.map(item => {
            const href = item.querySelector('a').getAttribute('href');
            return href && href.startsWith('#') ? document.getElementById(href.slice(1)) : null;
        });

        function updateActiveSidebarOnScroll() {
            const wrapperTop = mainWrapper.getBoundingClientRect().top;
            const atBottom = (mainWrapper.scrollTop + mainWrapper.clientHeight) >= (mainWrapper.scrollHeight - 24);
            let activeIdx = 0;

            if (atBottom) {
                activeIdx = sectionEls.length - 1;
            } else {
                for (let i = 0; i < sectionEls.length; i++) {
                    if (sectionEls[i]) {
                        const relTop = sectionEls[i].getBoundingClientRect().top - wrapperTop;
                        if (relTop <= 140) activeIdx = i;
                    }
                }
            }

            navItems.forEach((item, idx) => {
                item.classList.toggle('active', idx === activeIdx);
            });
        }

        mainWrapper.addEventListener('scroll', updateActiveSidebarOnScroll);

        navItems.forEach((item, idx) => {
            item.querySelector('a').addEventListener('click', function() {
                navItems.forEach(el => el.classList.remove('active'));
                item.classList.add('active');
            });
        });

        // Real historical data (Weeks 19-30): [High+High, High+Low, Low+High, Low+Low]
        const BUCKET_NAMES = [
            "High Eff + High CPM",
            "High Eff + Low CPM",
            "Low Eff + High CPM",
            "Low Eff + Low CPM"
        ];

        const WEEKS_DATA = [
            { wk: "Wk 19 (May 4)",   spend: [9.62, 21.58, 10.79, 58.01], cpm: [4.51, 4.58, 4.40, 4.60], manual: [5, 10, -15, -5] },
            { wk: "Wk 20 (May 11)",  spend: [10.17, 23.07, 9.70, 57.06], cpm: [3.79, 3.94, 3.45, 3.82], manual: [0, 5, -20, -20] },
            { wk: "Wk 21 (May 18)",  spend: [12.22, 25.53, 10.00, 52.25], cpm: [3.29, 3.47, 2.73, 3.06], manual: [0, 5, -20, -20] },
            { wk: "Wk 22 (May 25)",  spend: [12.68, 25.81, 10.54, 50.96], cpm: [3.82, 4.01, 3.22, 3.59], manual: [0, 5, -20, -20] },
            { wk: "Wk 23 (June 1)",  spend: [12.50, 24.12, 11.61, 51.76], cpm: [3.86, 4.04, 3.34, 3.68], manual: [0, 5, -20, -20] },
            { wk: "Wk 24 (June 8)",  spend: [13.27, 23.87, 14.19, 48.67], cpm: [3.96, 4.19, 3.56, 3.61], manual: [-5, 0, -20, -40] },
            { wk: "Wk 25 (June 15)", spend: [15.36, 27.37, 16.91, 40.36], cpm: [4.07, 4.27, 3.71, 3.18], manual: [-5, 0, -30, -40] },
            { wk: "Wk 26 (June 22)", spend: [15.86, 27.08, 14.91, 42.16], cpm: [3.99, 4.15, 3.38, 3.17], manual: [-5, 0, -30, -40] },
            { wk: "Wk 27 (June 29)", spend: [16.57, 29.81, 14.14, 39.48], cpm: [4.19, 4.39, 3.32, 3.07], manual: [-5, 0, -40, -50] },
            { wk: "Wk 28 (July 6)",  spend: [16.17, 26.90, 14.04, 42.88], cpm: [3.51, 3.63, 2.78, 2.72], manual: [0, 0, -50, -50] },
            { wk: "Wk 29 (July 13)", spend: [15.80, 22.16, 15.48, 46.55], cpm: [2.98, 2.96, 2.46, 2.50], manual: [0, 0, -50, -50] },
            { wk: "Wk 30 (July 20)", spend: [15.26, 24.54, 14.17, 46.03], cpm: [3.09, 3.12, 2.53, 2.57], manual: [0, 0, -50, -50] }
        ];

        let targets = [20, 35, 10, 35];
        let activeTab = 'all';
        let kp = 0.50, kd = 0.30, kc = 0.20;
        let replayMode = 'fixed';
            const MONTHLY_TARGETS = {
                may:  [18, 34, 12, 36], // Wks 19-22
                june: [20, 35, 10, 35], // Wks 23-27
                july: [24, 36, 10, 30]  // Wks 28-30
            };

            function getWeekTargets(t) {
                if (replayMode === 'fixed') return targets;
                if (t <= 3) return MONTHLY_TARGETS.may;
                if (t <= 8) return MONTHLY_TARGETS.june;
                return MONTHLY_TARGETS.july;
            }

            function setReplayMode(mode) {
                replayMode = mode;
                document.getElementById('mode-fixed').classList.toggle('active', mode === 'fixed');
                document.getElementById('mode-monthly').classList.toggle('active', mode === 'monthly');
                renderReplayTable();
            }

        function fmtSign(v, dec = 2, suffix = '%') {
            const n = Number(v.toFixed(dec));
            const s = n > 0 ? '+' : '';
            return s + n.toFixed(dec) + suffix;
        }

        function fmtBid(v) {
            return (v > 0 ? '+' : '') + v + '%';
        }

        function clamp(v, lo, hi) {
            return Math.max(lo, Math.min(hi, v));
        }

        function roundStep(raw) {
            if (Math.abs(raw) < 2.5) return 0;
            let r = Math.round(raw / 5) * 5;
            if (r === 0) r = 0;
            return clamp(r, -10, 10);
        }

        function computeBucketStep(gap, dSpend, dCPM, lastBid) {
            const raw = (kp * gap) - (kd * dSpend) - (kc * dCPM);
            let step = 0;
            let rule = "Normal";
            let caseTag = "";

            if (gap > 0 && dSpend >= 2.0 && dCPM <= 0) {
                step = 0;
                rule = "Organic Hold";
                caseTag = "Case 1: Organic Hold";
            } else if (Math.abs(raw) < 2.5) {
                step = 0;
                rule = "Deadband (0%)";
                caseTag = "Case 2: Tiny Noise Hold";
            } else {
                step = roundStep(raw);
                caseTag = step > 0 ? "Case 3: Push Bid UP" : (step < 0 ? "Case 3: Cut Bid DOWN" : "Case 2: Hold 0%");
            }
            const newBid = clamp(lastBid + step, -70, 40);
            return { raw, step, newBid, rule, caseTag };
        }

        function onWeightChange() {
            kp = parseFloat(document.getElementById('sl-kp').value);
            kd = parseFloat(document.getElementById('sl-kd').value);
            kc = parseFloat(document.getElementById('sl-kc').value);
            syncUI();
        }

        function setWeights(p, d, c) {
            kp = p; kd = d; kc = c;
            syncUI();
        }

        function syncUI() {
            for (let i = 0; i < 4; i++) {
                document.getElementById('sl-' + i).value = targets[i];
                document.getElementById('lbl-t' + i).textContent = targets[i] + '%';
            }
            document.getElementById('sl-kp').value = kp.toFixed(2);
            document.getElementById('lbl-kp').textContent = kp.toFixed(2);
            document.getElementById('sl-kd').value = kd.toFixed(2);
            document.getElementById('lbl-kd').textContent = kd.toFixed(2);
            document.getElementById('sl-kc').value = kc.toFixed(2);
            document.getElementById('lbl-kc').textContent = kc.toFixed(2);

            const sum = targets.reduce((a, b) => a + b, 0);
            document.getElementById('target-total-badge').textContent = 'Total: ' + sum + '%';
            renderWk23Live();
            renderReplayTable();
        }

        function labelGap(g)   { return g > 0.5 ? "Under-spending" : (g < -0.5 ? "Over-spending" : "On Target"); }
        function labelSpend(s) { return s > 0.2 ? "Growing" : (s < -0.2 ? "Shrinking" : "Flat"); }
        function labelCPM(c)   { return c > 0.5 ? "Cost rising" : (c < -0.5 ? "Cost falling" : "Cost flat"); }

        function cVal(v, text) {
                    return `<span class="${v < 0 ? 'neg' : 'val'}">${text}</span>`;
                }

            function renderWk23Live() {
                const w22 = WEEKS_DATA[3]; // Wk 22
                const w23 = WEEKS_DATA[4]; // Wk 23
                const results = [];

                for (let i = 0; i < 4; i++) {
                    const gap = targets[i] - w23.spend[i];
                    const dSpend = w23.spend[i] - w22.spend[i];
                    const dCPM = ((w23.cpm[i] - w22.cpm[i]) / w22.cpm[i]) * 100;
                    const lastBid = w23.manual[i];
                    const res = computeBucketStep(gap, dSpend, dCPM, lastBid);
                    results.push({ gap, dSpend, dCPM, lastBid, ...res });
                }

                // Dynamic Step 2 General Formula Box
                document.getElementById('step2-formula-code').innerHTML =
    `<span class="var">Raw_Delta</span> = (<span class="val">${kp.toFixed(2)}</span><span class="op">*</span><span class="var">Gap</span>) <span class="op">-</span> (<span class="val">${kd.toFixed(2)}</span><span class="op">*</span><span class="var">dSpend</span>) <span class="op">-</span> (<span class="val">${kc.toFixed(2)}</span><span class="op">*</span><span class="var">dCPM</span>)
    <span class="cmt"># (+) Push Bid UP | (-) Cut Bid DOWN | (within &plusmn;2.5%) Tiny Noise</span>

    <span class="cmt"># Case 1: Already Growing Organically &rarr; Save CPM!</span>
    <span class="op">if</span> (<span class="var">Gap</span> <span class="op">&gt;</span> <span class="val">0</span>) <span class="op">and</span> (<span class="var">dSpend</span> <span class="op">&gt;=</span> <span class="val">2.0</span>) <span class="op">and</span> (<span class="var">dCPM</span> <span class="op">&lt;=</span> <span class="val">0</span>):
        <span class="var">Step</span> = <span class="val">0%</span>    <span class="cmt"># Organic Hold (already gaining &ge;2% share cheaply)</span>
    <span class="cmt"># Case 2: Tiny Signal (&plusmn;2.5% Deadband) &rarr; Ignore Noise!</span>
    <span class="op">elif</span> abs(<span class="var">Raw_Delta</span>) <span class="op">&lt;</span> <span class="val">2.5</span>:
        <span class="var">Step</span> = <span class="val">0%</span>    <span class="cmt"># Deadband Hold (too small to touch)</span>
    <span class="cmt"># Case 3: Real Gap &rarr; Adjust in 5% Steps (Max &plusmn;10%/wk)</span>
    <span class="op">else</span>:
        <span class="var">Step</span> = clamp( round_5%(<span class="var">Raw_Delta</span>), <span class="neg">-10%</span>, <span class="val">+10%</span> )

    <span class="var">New_Bid_Wk24</span> = clamp( <span class="var">Last_Bid_Wk23</span> <span class="op">+</span> <span class="var">Step</span>, <span class="neg">-70%</span>, <span class="val">+40%</span> )`;

                // Dynamic Step 1 Live Code Window (Green for +, Red for -)
                const b1 = results[1], b3 = results[3];
                document.getElementById('live-step1-code').innerHTML =
    `<span class="cmt"># High Eff + Low CPM (Target ${targets[1]}%)</span>
    <span class="var">Gap</span>    = <span class="val">${targets[1].toFixed(2)}%</span> <span class="op">-</span> <span class="val">${w23.spend[1].toFixed(2)}%</span> = ${cVal(b1.gap, fmtSign(b1.gap))}  <span class="cmt"># &rarr; ${labelGap(b1.gap)}</span>
    <span class="var">dSpend</span> = <span class="val">${w23.spend[1].toFixed(2)}%</span> <span class="op">-</span> <span class="val">${w22.spend[1].toFixed(2)}%</span> = ${cVal(b1.dSpend, fmtSign(b1.dSpend))}  <span class="cmt"># &rarr; ${labelSpend(b1.dSpend)}</span>
    <span class="var">dCPM</span>   = (<span class="val">${w23.cpm[1].toFixed(2)}</span> <span class="op">-</span> <span class="val">${w22.cpm[1].toFixed(2)}</span>) <span class="op">/</span> <span class="val">${w22.cpm[1].toFixed(2)}</span> <span class="op">*</span> <span class="val">100</span> = ${cVal(b1.dCPM, fmtSign(b1.dCPM))}  <span class="cmt"># &rarr; ${labelCPM(b1.dCPM)}</span>

    <span class="cmt"># Low Eff + Low CPM (Target ${targets[3]}%)</span>
    <span class="var">Gap</span>    = <span class="val">${targets[3].toFixed(2)}%</span> <span class="op">-</span> <span class="val">${w23.spend[3].toFixed(2)}%</span> = ${cVal(b3.gap, fmtSign(b3.gap))}  <span class="cmt"># &rarr; ${labelGap(b3.gap)}</span>
    <span class="var">dSpend</span> = <span class="val">${w23.spend[3].toFixed(2)}%</span> <span class="op">-</span> <span class="val">${w22.spend[3].toFixed(2)}%</span> = ${cVal(b3.dSpend, fmtSign(b3.dSpend))}  <span class="cmt"># &rarr; ${labelSpend(b3.dSpend)}</span>
    <span class="var">dCPM</span>   = (<span class="val">${w23.cpm[3].toFixed(2)}</span> <span class="op">-</span> <span class="val">${w22.cpm[3].toFixed(2)}</span>) <span class="op">/</span> <span class="val">${w22.cpm[3].toFixed(2)}</span> <span class="op">*</span> <span class="val">100</span> = ${cVal(b3.dCPM, fmtSign(b3.dCPM))}  <span class="cmt"># &rarr; ${labelCPM(b3.dCPM)}</span>`;

                // Dynamic Step 2 Live Code Window (Green for +, Red for -, Case 1/2/3 Labels)
                document.getElementById('live-step2-code').innerHTML =
    `<span class="cmt"># High Eff + Low CPM (Wk 23 Bid = ${cVal(b1.lastBid, fmtBid(b1.lastBid))})</span>
    <span class="var">Raw</span> = (<span class="val">${kp.toFixed(2)}</span><span class="op">*</span>${cVal(b1.gap, b1.gap.toFixed(2))}) <span class="op">-</span> (<span class="val">${kd.toFixed(2)}</span><span class="op">*</span>${cVal(b1.dSpend, b1.dSpend.toFixed(2))}) <span class="op">-</span> (<span class="val">${kc.toFixed(2)}</span><span class="op">*</span>${cVal(b1.dCPM, b1.dCPM.toFixed(2))})
        = ${cVal(b1.raw, fmtSign(b1.raw))} &rarr; Step = ${cVal(b1.step, fmtBid(b1.step))} <span class="cmt"># ${b1.caseTag}</span>
    <span class="var">New_Bid_Wk24</span> = ${cVal(b1.lastBid, fmtBid(b1.lastBid))} + (${cVal(b1.step, fmtBid(b1.step))}) = ${cVal(b1.newBid, fmtBid(b1.newBid))}

    <span class="cmt"># Low Eff + Low CPM (Wk 23 Bid = ${cVal(b3.lastBid, fmtBid(b3.lastBid))})</span>
    <span class="var">Raw</span> = (<span class="val">${kp.toFixed(2)}</span><span class="op">*</span>${cVal(b3.gap, b3.gap.toFixed(2))}) <span class="op">-</span> (<span class="val">${kd.toFixed(2)}</span><span class="op">*</span>${cVal(b3.dSpend, b3.dSpend.toFixed(2))}) <span class="op">-</span> (<span class="val">${kc.toFixed(2)}</span><span class="op">*</span>${cVal(b3.dCPM, b3.dCPM.toFixed(2))})
        = ${cVal(b3.raw, fmtSign(b3.raw))} &rarr; Step = ${cVal(b3.step, fmtBid(b3.step))} <span class="cmt"># ${b3.caseTag}</span>
    <span class="var">New_Bid_Wk24</span> = ${cVal(b3.lastBid, fmtBid(b3.lastBid))} + (${cVal(b3.step, fmtBid(b3.step))}) = ${cVal(b3.newBid, fmtBid(b3.newBid))}`;

                // Update Full Summary Table
                const order = [1, 0, 2, 3];
                const manualNotes = [
                    "Froze at 0% (later cut to -5%)",
                    "Froze at +5% (later cut to 0%)",
                    "Froze at -20%",
                    "Froze at -20% until June 12!"
                ];
                let html = "";
                order.forEach(i => {
                    const r = results[i];
                    const badgeClass = r.newBid > 0 ? "badge-inline" : (r.newBid <= -30 ? "badge-bad" : "badge-outlier");
                    html += `<tr>
                        <td class="left"><strong>${BUCKET_NAMES[i]}</strong></td>
                        <td>${targets[i].toFixed(1)}% vs ${w23.spend[i].toFixed(2)}% (<strong>${fmtSign(r.gap)}</strong>)</td>
                        <td>${fmtSign(r.dSpend)} | ${fmtSign(r.dCPM)}</td>
                        <td>${fmtSign(r.raw)} &rarr; <strong>${fmtBid(r.step)}</strong> <span style="font-size:11px;color:#64748b;">(${r.caseTag})</span></td>
                        <td>${fmtBid(r.lastBid)} &rarr; <span class="${badgeClass}">${fmtBid(r.newBid)}</span></td>
                        <td>${manualNotes[i]}</td>
                    </tr>`;
                });
                document.getElementById('wk23-summary-tbody').innerHTML = html;
            }

        function onSliderChange(idx, valStr) {
            const newVal = parseInt(valStr, 10);
            targets[idx] = newVal;
            const remaining = 100 - newVal;
            const otherIdx = [0, 1, 2, 3].filter(i => i !== idx);
            const otherSum = otherIdx.reduce((acc, i) => acc + targets[i], 0);

            if (otherSum === 0) {
                const base = Math.floor(remaining / 3);
                otherIdx.forEach((i, pos) => {
                    targets[i] = base + (pos === 0 ? remaining - base * 3 : 0);
                });
            } else {
                otherIdx.forEach(i => {
                    targets[i] = Math.round((targets[i] / otherSum) * remaining);
                });
                const diff = 100 - targets.reduce((a, b) => a + b, 0);
                if (diff !== 0) {
                    let maxI = otherIdx[0];
                    otherIdx.forEach(i => { if (targets[i] > targets[maxI]) maxI = i; });
                    targets[maxI] = clamp(targets[maxI] + diff, 0, 100);
                }
            }
            syncUI();
        }

        function setTargets(t0, t1, t2, t3) {
            targets = [t0, t1, t2, t3];
            syncUI();
        }

        function setReplayTab(tab) {
            activeTab = tab;
            document.querySelectorAll('.tab-bar .sim-btn').forEach(b => b.classList.remove('active'));
            document.getElementById('tab-' + tab).classList.add('active');
            renderReplayTable();
        }

        function renderReplayTable() {
            // Active bids running DURING Wk 19 = exact Iteration 1 launch settings!
            let activeBids = [5, 10, -15, -5];
            const rows = [];

            for (let t = 0; t < WEEKS_DATA.length; t++) {
                const cur = WEEKS_DATA[t];
                const prev = t > 0 ? WEEKS_DATA[t - 1] : null;
                const wkTargets = getWeekTargets(t);
                const weekBuckets = [];
                const nextWeekBids = [];

                for (let i = 0; i < 4; i++) {
                    const gap = wkTargets[i] - cur.spend[i];
                    const dSpend = prev ? (cur.spend[i] - prev.spend[i]) : 0;
                    const dCPM = prev ? (((cur.cpm[i] - prev.cpm[i]) / prev.cpm[i]) * 100) : 0;
                    const res = computeBucketStep(gap, dSpend, dCPM, activeBids[i]);
                    weekBuckets.push({
                        target: wkTargets[i],
                        spend: cur.spend[i],
                        cpm: cur.cpm[i],
                        activeBid: activeBids[i],
                        manualBid: cur.manual[i],
                        gap, dSpend, dCPM,
                        nextRaw: res.raw,
                        nextStep: res.step,
                        nextBid: res.newBid,
                        caseTag: res.caseTag,
                        rule: res.rule
                    });
                    nextWeekBids.push(res.newBid);
                }
                const monthStart = (replayMode === 'monthly') && (t === 0 || t === 4 || t === 9);
                const monthName = t <= 3 ? "May" : (t <= 8 ? "June" : "July");
                rows.push({ wk: cur.wk, isWk23: t === 4, monthStart, monthName, wkTargets, buckets: weekBuckets });
                activeBids = nextWeekBids;
            }

            const thead = document.getElementById('replay-thead');
            const tbody = document.getElementById('replay-tbody');

            if (activeTab === 'all') {
                thead.innerHTML = `<tr>
                    <th>Week</th>
                    <th>High Eff + High CPM<br><span style="font-weight:400;font-size:11px;">(Manual vs Proposed)</span></th>
                    <th>High Eff + Low CPM<br><span style="font-weight:400;font-size:11px;">(Manual vs Proposed)</span></th>
                    <th>Low Eff + High CPM<br><span style="font-weight:400;font-size:11px;">(Manual vs Proposed)</span></th>
                    <th>Low Eff + Low CPM<br><span style="font-weight:400;font-size:11px;">(Manual vs Proposed)</span></th>
                    <th class="proof-th">Key Automated Advantage &amp; Evidence</th>
                </tr>`;
                let bodyHtml = "";
                rows.forEach((r, idx) => {
                    const hl = r.isWk23 ? ' class="highlight-row"' : '';
                    const b = r.buckets;
                    let note = "";

                    if (idx === 0) {
                        note = `<strong>Same Iter 1 Launch:</strong> Both start identically. In Wk 19, Low+Low ate <strong>${b[3].spend.toFixed(1)}%</strong> at the highest CPM ($4.60) while High+Low got only <strong>${b[1].spend.toFixed(1)}%</strong>. Manual reacted to $4.56 Total CPM by cutting High Eff for Wk 20; Proposed cuts Low+Low to <strong>${fmtBid(b[3].nextBid)}</strong> while boosting High Eff (<strong>${fmtBid(b[0].nextBid)}/${fmtBid(b[1].nextBid)}</strong>) to widen the good-vs-bad spread.`;
                    } else if (idx === 1) {
                        note = `<strong>Avoids Good-Bucket Cut:</strong> Total CPM cooled to $3.81 (matching LY $3.80), yet Low+Low still took <strong>${b[3].spend.toFixed(1)}%</strong>. Because Manual cut High Eff down (0%/+5%), its bid edge shrank. Proposed keeps High Eff strong (<strong>${fmtBid(b[0].activeBid)}/${fmtBid(b[1].activeBid)}</strong>) and steps Low+Low down to <strong>${fmtBid(b[3].nextBid)}</strong> for Wk 21.`;
                    } else if (b[1].rule === "Organic Hold") {
                        note = `<strong>Organic Hold Proof (Case 1):</strong> High+Low grew <strong>+2.46%</strong> (23.1%&rarr;25.5%) while its CPM dropped <strong>-11.9%</strong> ($3.94&rarr;$3.47). Proposed holds High+Low at <strong>${fmtBid(b[1].nextBid)} (0% step)</strong>&mdash;capturing extra spend share without paying higher CPM&mdash;while stepping Low+Low down to <strong>${fmtBid(b[3].nextBid)}</strong> (Manual stayed frozen at -20%).`;
                    } else if (idx === 3) {
                        note = `<strong>Eliminates Manual Freeze:</strong> Low+Low stayed above half the budget (<strong>${b[3].spend.toFixed(1)}%</strong>, CPM rising $3.06&rarr;$3.59) and High+Low stalled at ${b[1].spend.toFixed(1)}%. Manual sat frozen at -20% for a 3rd straight week; Proposed acts immediately, cutting Low+Low to <strong>${fmtBid(b[3].nextBid)}</strong> for Wk 23.`;
                    } else if (idx === 4) {
                        const rollTxt = r.monthStart ? `<strong>June Target (${r.wkTargets.join('/')}) Applied (Bids Carried Forward):</strong> ` : `<strong>June 1 Audit Proof:</strong> `;
                        note = `${rollTxt}Low+Low surged back up to <strong>${b[3].spend.toFixed(1)}%</strong> (CPM $3.68) while High+Low slipped to <strong>${b[1].spend.toFixed(1)}%</strong>, where the review notes flagged <em>&ldquo;Need to lower bids further.&rdquo;</em> Manual still stayed at -20% for 11 more days; Proposed is already running <strong>${fmtBid(b[3].activeBid)}</strong> and steps to <strong>${fmtBid(b[3].nextBid)}</strong>.`;
                    } else if (idx === 5) {
                        note = `<strong>Zero Execution Lag:</strong> Manual waited until <strong>Fri June 12</strong> (day 5 of Wk 24) to recommend -40% and cut High Eff to -5%/0%, leaving Low+Low at <strong>${b[3].spend.toFixed(1)}%</strong>. Proposed has no handoff lag, holding High Eff positive (<strong>${fmtBid(b[0].activeBid)}/${fmtBid(b[1].activeBid)}</strong>) and Low+Low at <strong>${fmtBid(b[3].activeBid)}</strong>.`;
                    } else if (idx === 6) {
                        note = `<strong>Historical Proof That Deeper Cuts Work:</strong> The moment Manual&rsquo;s -40% cut took full effect in Wk 25 (CPM $3.18), Low+Low <strong>dropped 48.7%&rarr;40.4%</strong> (-8.3 pts) and High+Low <strong>jumped 23.9%&rarr;27.4%</strong> (+3.5 pts). This proves deeper cuts shift spend&mdash;and Proposed reached ${fmtBid(b[3].activeBid)} weeks earlier.`;
                    } else if (idx === 7) {
                        note = `<strong>Avoids 6-Day Execution Delay:</strong> Low+Low crept back up to <strong>${b[3].spend.toFixed(1)}%</strong> while Manual had a 6-day lag (<em>Reco June 17 &rarr; Exec June 23</em>) and kept High Eff suppressed at -5%/0%. Proposed reacts on schedule, adjusting Low+Low to <strong>${fmtBid(b[3].nextBid)}</strong> and High+Low to <strong>${fmtBid(b[1].nextBid)}</strong>.`;
                    } else if (idx === 8) {
                        note = `<strong>Peak High-Efficiency Share Proof:</strong> When Manual finally cut Low+Low to -50% (July 1), Low+Low hit its lowest share (<strong>${b[3].spend.toFixed(1)}%</strong>, CPM $3.07) and High+Low peaked at <strong>${b[1].spend.toFixed(1)}%</strong>. Proposed had already held Low+Low at <strong>${fmtBid(b[3].activeBid)}</strong> with High+Low at <strong>${fmtBid(b[1].activeBid)}</strong>.`;
                    } else if (idx === 9) {
                        const rollTxt = r.monthStart ? `<strong>July Target (${r.wkTargets.join('/')}) Applied (Bids Carried Forward):</strong> ` : `<strong>Adapts to Cheap Market Drift:</strong> `;
                        note = `${rollTxt}Total CPM dropped to $3.05 and cheap $2.72 inventory pulled Low+Low back up to <strong>${b[3].spend.toFixed(1)}%</strong> even at Manual&rsquo;s -50%. Proposed immediately counters cheap-CPM drift by stepping Low+Low to <strong>${fmtBid(b[3].nextBid)}</strong> and High+High to <strong>${fmtBid(b[0].nextBid)}</strong>.`;
                    } else if (idx === 10) {
                        note = `<strong>Prevents Late-July Rebound:</strong> At the lowest Total CPM ($2.65), Manual stayed frozen after July 8, letting High+Low fall to <strong>${b[1].spend.toFixed(1)}%</strong> ($2.96 CPM) and Low+Low climb back to <strong>${b[3].spend.toFixed(1)}%</strong> ($2.50 CPM). Proposed keeps pushing against the gap (open-loop note: hits bounds against frozen historical spend).`;
                    } else {
                        note = `<strong>Consistent Automated Governance:</strong> Manual stayed frozen a 2nd week with Low+Low still at <strong>${b[3].spend.toFixed(1)}%</strong> ($2.57 CPM) vs High+Low at <strong>${b[1].spend.toFixed(1)}%</strong> ($3.12 CPM). Proposed maintains maximum protective spread (<strong>${fmtBid(b[1].activeBid)}</strong> High+Low vs <strong>${fmtBid(b[3].activeBid)}</strong> Low+Low) automatically every Monday.`;
                    }

                    const monthTag = r.monthStart ? `<br><span style="font-size:10.5px;color:#2563eb;font-weight:700;">${r.monthName} Target (${r.wkTargets.join('/')})</span>` : '';
                    const cell = (bk) => idx === 0
                        ? `<div style="white-space:nowrap;"><strong>${fmtBid(bk.manualBid)} vs ${fmtBid(bk.activeBid)}</strong></div><div style="font-size:11px;color:#64748b;white-space:nowrap;">Spend: ${bk.spend.toFixed(1)}%</div><div style="font-size:11px;color:#475569;white-space:nowrap;">CPM: $${bk.cpm.toFixed(2)}</div><div style="font-size:11px;color:#2563eb;font-weight:600;white-space:nowrap;">Next Wk Bid: ${fmtBid(bk.nextBid)}</div>`
                        : `<div style="white-space:nowrap;">${fmtBid(bk.manualBid)} vs <strong>${fmtBid(bk.activeBid)}</strong></div><div style="font-size:11px;color:#64748b;white-space:nowrap;">Spend: ${bk.spend.toFixed(1)}%</div><div style="font-size:11px;color:#475569;white-space:nowrap;">CPM: $${bk.cpm.toFixed(2)}</div><div style="font-size:11px;color:#2563eb;font-weight:600;white-space:nowrap;">Next Wk Bid: ${fmtBid(bk.nextBid)}</div>`;

                    bodyHtml += `<tr${hl}>
                        <td><strong>${r.wk}</strong>${monthTag}</td>
                        <td>${cell(b[0])}</td>
                        <td>${cell(b[1])}</td>
                        <td>${cell(b[2])}</td>
                        <td>${cell(b[3])}</td>
                        <td class="proof-td" style="font-size:12px;">${note}</td>
                    </tr>`;
                });
                tbody.innerHTML = bodyHtml;
            } else {
                const i = Number(activeTab);
                const targetHeader = replayMode === 'monthly' ? 'Real Spend% vs Monthly Target' : `Real Spend% (Target ${targets[i]}%)`;
                thead.innerHTML = `<tr>
                    <th>Week (${BUCKET_NAMES[i]})</th>
                    <th>Active Bid This Wk<br>(Manual vs Proposed)</th>
                    <th>${targetHeader}</th>
                    <th>Gap (End of Wk)</th>
                    <th>dSpend | dCPM</th>
                    <th>End-of-Wk Calc &rarr; Next Wk Bid</th>
                </tr>`;
                let bodyHtml = "";
                rows.forEach((r, idx) => {
                    const hl = r.isWk23 ? ' class="highlight-row"' : '';
                    const bk = r.buckets[i];
                    const badgeClass = bk.nextBid > 0 ? "badge-inline" : (bk.nextBid <= -30 ? "badge-bad" : "badge-outlier");
                    const monthTag = r.monthStart ? `<br><span style="font-size:10.5px;color:#2563eb;font-weight:700;">${r.monthName} Target: ${bk.target}%</span>` : '';
                    const targetTag = replayMode === 'monthly' ? ` vs ${bk.target}%` : '';
                    bodyHtml += `<tr${hl}>
                        <td class="left"><strong>${r.wk}</strong>${monthTag}</td>
                        <td>${fmtBid(bk.manualBid)} vs <strong>${fmtBid(bk.activeBid)}</strong></td>
                        <td>${bk.spend.toFixed(2)}%${targetTag} <span style="font-size:11px;color:#64748b;">($${bk.cpm.toFixed(2)})</span></td>
                        <td style="color:${bk.gap < 0 ? '#dc2626' : '#059669'};"><strong>${fmtSign(bk.gap)}</strong></td>
                        <td>${idx === 0 ? "Launch (0% | 0%)" : fmtSign(bk.dSpend) + " | " + fmtSign(bk.dCPM)}</td>
                        <td>${fmtSign(bk.nextRaw)} &rarr; <strong>${fmtBid(bk.nextStep)}</strong> <span style="font-size:11px;color:#64748b;">(${bk.caseTag})</span> &rarr; <span class="${badgeClass}">${fmtBid(bk.nextBid)}</span></td>
                    </tr>`;
                });
                tbody.innerHTML = bodyHtml;
            }
        }
        // Initial render on load
        syncUI();
    </script>

</body>
</html>
"""

# Embed all PNGs from ./images/ directly as Base64 so the HTML is 100% standalone
base_dir = Path(__file__).resolve().parent
images_dir = base_dir / "images"

# Maps HTML src paths to the exact filenames in your images/ folder
image_map = {
    "images/screenshot1_manual_iter1.png": "screenshot1_manual_iter1.png",
    "images/screenshot2_bid_history.png": "screenshot2_bid_history.png",
    "images/screenshot_raw_cost_impressions.png": "screenshot_raw_cost_impressions.png",
    "images/screenshot3_spend_share.png": "screenshot4_spend_share.png",
    "images/screenshot4_cpm_weekly.png": "screenshot5_cpm_weekly.png",
    "images/screenshot5_june1_notes.png": "screenshot6_june1_notes.png",
}

for html_src, disk_name in image_map.items():
    img_path = images_dir / disk_name
    if not img_path.exists():
        alt_path = images_dir / Path(html_src).name
        if alt_path.exists():
            img_path = alt_path
    if img_path.exists():
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        html_content = html_content.replace(f'src="{html_src}"', f'src="data:image/png;base64,{b64}"')
        print(f"Embedded: {img_path.name}")
    else:
        print(f"Warning - not found: {img_path}")

output_file = base_dir / "Automated_Bid_Modifier_Optimization_Docs.html"
output_file.write_text(html_content, encoding="utf-8")

print(f"Standalone HTML created successfully: {output_file}")
webbrowser.open(output_file.as_uri())
