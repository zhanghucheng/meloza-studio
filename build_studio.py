#!/usr/bin/env python3
"""
Builds Meloza Studio (https://studio.meloza.app) — Bilingual (EN / 中文)
High-Ticket Productized Engineering, Interactive Prototype & Consulting Deck Portal
+ Client Demo Hosting for Demo-First Cold Outreach.
"""
import json
import os
from pathlib import Path

BASE_DIR = Path("/Users/zhanghucheng/Documents/盈利/agency/meloza-studio")
DOCS_DIR = BASE_DIR / "docs"
DEMOS_DIR = DOCS_DIR / "demos"

TIER_1_URL = "https://www.creem.io/product/prod_3Yiswr2Jp8IgImhwfdWFLi"  # $149
TIER_2_URL = "https://www.creem.io/product/prod_3EP4IaeqGK5Tavym5pYD87"  # $299
TIER_3_URL = "https://www.creem.io/product/prod_4p3qtLQiE2DtdIPiet34Av"  # $499

INDEX_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Meloza Studio — 24h High-Converting Web, Interactive MVP & Executive Deck Sprint</title>
  <meta name="description" content="Preview your custom sample in 15 minutes before you pay. Turnkey landing page revamps ($149), interactive MVP prototypes & Chrome/MCP automations ($299), and full-stack launch bundles ($499)." />
  <link rel="canonical" href="https://studio.meloza.app/" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "Meloza Studio",
    "url": "https://studio.meloza.app/",
    "description": "24-48h turnkey landing page source bundles, interactive MVP prototypes, Python/MCP workflow automation, and executive consulting decks.",
    "priceRange": "$149 - $499"
  }}
  </script>
  <style>
    :root {{
      --bg: #090b10;
      --surface: #11151f;
      --surface-2: #171d2b;
      --border: rgba(255,255,255,0.09);
      --text: #f3f6fc;
      --muted: #94a3b8;
      --accent: #3b82f6;
      --accent-2: #10b981;
      --amber: #f59e0b;
      --radius: 14px;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
      background: radial-gradient(circle at 20% 0%, rgba(59,130,246,0.14), transparent 42%),
                  radial-gradient(circle at 85% 10%, rgba(16,185,129,0.10), transparent 38%),
                  var(--bg);
      color: var(--text);
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }}
    a {{ color: inherit; text-decoration: none; }}
    .container {{ max-width: 1120px; margin: 0 auto; padding: 0 22px; }}
    header {{
      position: sticky; top: 0; z-index: 50;
      backdrop-filter: blur(16px);
      background: rgba(9,11,16,0.82);
      border-bottom: 1px solid var(--border);
    }}
    .nav {{
      display: flex; align-items: center; justify-content: space-between;
      height: 66px; gap: 16px;
    }}
    .brand {{ display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 18px; letter-spacing: -0.02em; }}
    .brand-badge {{
      width: 30px; height: 30px; border-radius: 8px;
      background: linear-gradient(135deg, #3b82f6, #10b981);
      display: grid; place-items: center; font-weight: 900; color: #fff; font-size: 15px;
    }}
    .nav-actions {{ display: flex; align-items: center; gap: 10px; }}
    .lang-btn {{
      background: var(--surface-2); border: 1px solid var(--border); color: var(--text);
      padding: 6px 12px; border-radius: 99px; font-size: 13px; cursor: pointer; font-weight: 600;
    }}
    .lang-btn:hover {{ border-color: var(--accent); }}
    .btn {{
      display: inline-flex; align-items: center; justify-content: center; gap: 8px;
      padding: 11px 20px; border-radius: 10px; font-weight: 700; font-size: 14px;
      transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.15s ease;
      cursor: pointer; border: 1px solid transparent;
    }}
    .btn:hover {{ transform: translateY(-1px); }}
    .btn-primary {{
      background: linear-gradient(135deg, #2563eb, #3b82f6);
      color: #fff; box-shadow: 0 8px 24px rgba(59,130,246,0.32);
    }}
    .btn-emerald {{
      background: linear-gradient(135deg, #059669, #10b981);
      color: #fff; box-shadow: 0 8px 24px rgba(16,185,129,0.28);
    }}
    .btn-ghost {{
      background: var(--surface); border-color: var(--border); color: var(--text);
    }}
    .hero {{ padding: 72px 0 48px; text-align: center; }}
    .pill {{
      display: inline-flex; align-items: center; gap: 8px;
      padding: 6px 14px; border-radius: 99px; font-size: 12px; font-weight: 700;
      background: rgba(16,185,129,0.12); color: #34d399; border: 1px solid rgba(16,185,129,0.28);
      margin-bottom: 20px;
    }}
    h1 {{
      font-size: clamp(32px, 5vw, 54px); line-height: 1.12; letter-spacing: -0.03em;
      max-width: 880px; margin: 0 auto 18px; font-weight: 850;
    }}
    .grad {{
      background: linear-gradient(90deg, #60a5fa, #34d399);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }}
    .sub {{
      font-size: clamp(16px, 2vw, 19px); color: var(--muted);
      max-width: 720px; margin: 0 auto 30px;
    }}
    .hero-cta {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; margin-bottom: 36px; }}
    .trust-strip {{
      display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
      max-width: 920px; margin: 0 auto;
    }}
    .stat-card {{
      background: rgba(17,21,31,0.75); border: 1px solid var(--border);
      border-radius: 12px; padding: 14px; text-align: center;
    }}
    .stat-num {{ font-size: 22px; font-weight: 800; color: #fff; }}
    .stat-lbl {{ font-size: 12px; color: var(--muted); margin-top: 2px; }}

    /* Interactive Showcase Tabs */
    .section {{ padding: 54px 0; }}
    .sec-head {{ text-align: center; margin-bottom: 32px; }}
    .sec-head h2 {{ font-size: clamp(24px, 3.4vw, 36px); letter-spacing: -0.02em; margin-bottom: 8px; }}
    .sec-head p {{ color: var(--muted); font-size: 15px; }}
    .tabs {{ display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; margin-bottom: 22px; }}
    .tab-btn {{
      padding: 10px 18px; border-radius: 10px; border: 1px solid var(--border);
      background: var(--surface); color: var(--muted); font-weight: 700; font-size: 13px; cursor: pointer;
    }}
    .tab-btn.active {{ background: rgba(59,130,246,0.16); color: #fff; border-color: var(--accent); }}
    .demo-stage {{
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 16px; padding: 24px; box-shadow: 0 24px 60px rgba(0,0,0,0.45);
    }}
    .demo-pane {{ display: none; }}
    .demo-pane.active {{ display: block; }}
    .split-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; align-items: stretch; }}
    .mock-card {{
      border-radius: 12px; padding: 20px; border: 1px solid var(--border);
      display: flex; flex-direction: column; justify-content: space-between;
    }}
    .mock-before {{ background: #181416; border-color: rgba(239,68,68,0.28); }}
    .mock-after {{ background: linear-gradient(160deg, #0f1b2d, #0d1f1c); border-color: rgba(16,185,129,0.38); }}
    .badge-red {{ display:inline-block; font-size:11px; font-weight:700; padding:3px 9px; border-radius:99px; background:rgba(239,68,68,0.18); color:#f87171; margin-bottom:12px; }}
    .badge-green {{ display:inline-block; font-size:11px; font-weight:700; padding:3px 9px; border-radius:99px; background:rgba(16,185,129,0.18); color:#34d399; margin-bottom:12px; }}
    .check-list {{ list-style: none; display: flex; flex-direction: column; gap: 8px; margin: 14px 0; font-size: 13.5px; }}
    .check-list li::before {{ content: "✓ "; color: #34d399; font-weight: 800; }}
    .cross-list {{ list-style: none; display: flex; flex-direction: column; gap: 8px; margin: 14px 0; font-size: 13.5px; color: #cbd5e1; }}
    .cross-list li::before {{ content: "✕ "; color: #f87171; font-weight: 800; }}

    /* Interactive ROI / Prototype Sandbox inside Tab 2 */
    .proto-ui {{
      background: #0b101b; border: 1px solid var(--border); border-radius: 12px; padding: 18px;
    }}
    .proto-bar {{ display:flex; justify-content:space-between; align-items:center; padding-bottom:12px; border-bottom:1px solid var(--border); margin-bottom:14px; }}
    .proto-grid {{ display:grid; grid-template-columns: repeat(3, 1fr); gap:10px; margin-bottom:14px; }}
    .proto-kpi {{ background: var(--surface-2); padding:12px; border-radius:8px; }}
    .slide-deck-grid {{ display:grid; grid-template-columns: repeat(3, 1fr); gap:14px; }}
    .slide-card {{
      background: #fff; color: #0f172a; border-radius: 10px; padding: 16px;
      aspect-ratio: 16 / 10; display: flex; flex-direction: column; justify-content: space-between;
      box-shadow: 0 10px 24px rgba(0,0,0,0.35);
    }}
    .slide-top {{ border-bottom: 2px solid #0f172a; padding-bottom: 6px; font-size: 12px; font-weight: 800; display:flex; justify-content:space-between; }}
    .slide-bars {{ display:flex; align-items:flex-end; gap:8px; height:68px; padding-top:8px; }}
    .s-bar {{ flex:1; background:#2563eb; border-radius:4px 4px 0 0; }}

    /* Pricing Grid */
    .pricing-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; align-items: stretch; }}
    .price-card {{
      background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
      padding: 28px 24px; display: flex; flex-direction: column; justify-content: space-between;
      position: relative;
    }}
    .price-card.featured {{
      border-color: #3b82f6;
      box-shadow: 0 0 0 1px #3b82f6, 0 24px 50px rgba(59,130,246,0.22);
      background: linear-gradient(180deg, rgba(37,99,235,0.10), var(--surface) 36%);
    }}
    .pop-tag {{
      position: absolute; top: -12px; right: 20px;
      background: linear-gradient(90deg, #2563eb, #10b981); color: #fff;
      font-size: 11px; font-weight: 800; padding: 4px 12px; border-radius: 99px;
    }}
    .tier-name {{ font-size: 18px; font-weight: 800; margin-bottom: 6px; }}
    .tier-price {{ font-size: 38px; font-weight: 900; letter-spacing: -0.03em; margin: 10px 0 4px; }}
    .tier-price span {{ font-size: 14px; font-weight: 500; color: var(--muted); }}
    .tier-desc {{ font-size: 13.5px; color: var(--muted); margin-bottom: 16px; }}
    footer {{
      border-top: 1px solid var(--border); padding: 36px 0; margin-top: 48px;
      color: var(--muted); font-size: 13px; text-align: center;
    }}
    [data-zh] {{ display: none; }}
    body.zh [data-en] {{ display: none; }}
    body.zh [data-zh] {{ display: inline; }}
    body.zh div[data-zh], body.zh p[data-zh], body.zh h1[data-zh], body.zh h2[data-zh], body.zh ul[data-zh] {{ display: block; }}
    body.zh div[data-en], body.zh p[data-en], body.zh h1[data-en], body.zh h2[data-en], body.zh ul[data-en] {{ display: none; }}
    @media (max-width: 840px) {{
      .trust-strip, .split-grid, .pricing-grid, .slide-deck-grid, .proto-grid {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="container nav">
      <a href="/" class="brand">
        <span class="brand-badge">M</span>
        <span>Meloza Studio</span>
      </a>
      <div class="nav-actions">
        <button class="lang-btn" id="langToggle" onclick="toggleLang()">中文 / EN</button>
        <a href="#showcase" class="btn btn-ghost" data-en>Live Samples</a>
        <a href="#showcase" class="btn btn-ghost" data-zh>在线看样片</a>
        <a href="#packages" class="btn btn-primary" data-en>Packages & Checkout →</a>
        <a href="#packages" class="btn btn-primary" data-zh>方案与定价 →</a>
      </div>
    </div>
  </header>

  <main class="container">
    <section class="hero">
      <div class="pill">
        <span data-en>⚡ ZERO-RISK SPRINT: See a Custom Preview in 15 Mins Before Paying</span>
        <span data-zh>⚡ 先看定制小样再付款：15分钟极速出初稿，满意再拍单</span>
      </div>
      <h1 data-en>We Turn Ideas, Ugly Pages & Messy Docs into <span class="grad">Revenue-Ready Assets in 24h</span></h1>
      <h1 data-zh>把模糊想法、老旧网页与杂乱文档，<span class="grad">24小时变成高转化成品交付包</span></h1>
      <p class="sub" data-en>
        Stop waiting 3 weeks and paying $4,000+ to slow agencies. Get production-clean landing page codebases, clickable MVP prototypes, custom Chrome/MCP/Python automations, and McKinsey-grade pitch decks at fixed flat rates.
      </p>
      <p class="sub" data-zh>
        告别传统外包漫长排期与漫天要价。提供「高保真可交互产品原型」、「高转化独立站源码改版」、「咨询级可编辑商业BP/述职PPTX」与「Python/AI自动化工作流软件」一口价极速交付。
      </p>
      <div class="hero-cta">
        <a href="#packages" class="btn btn-primary" data-en>Explore Fixed-Price Bundles ($149–$499) →</a>
        <a href="#packages" class="btn btn-primary" data-zh>查看一口价交付套餐 →</a>
        <a href="/demos/b2b-ai-saas-revamp.html" class="btn btn-emerald" data-en>Open Full-Screen Live Demo ↗</a>
        <a href="/demos/b2b-ai-saas-revamp.html" class="btn btn-emerald" data-zh>打开全屏交互实机样片 ↗</a>
      </div>

      <div class="trust-strip">
        <div class="stat-card">
          <div class="stat-num">15 min</div>
          <div class="stat-lbl" data-en>Free Custom Preview</div>
          <div class="stat-lbl" data-zh>免费先出定制预览小样</div>
        </div>
        <div class="stat-card">
          <div class="stat-num">24–48h</div>
          <div class="stat-lbl" data-en>Full Source Delivery</div>
          <div class="stat-lbl" data-zh>全套干净源码/源文件交付</div>
        </div>
        <div class="stat-card">
          <div class="stat-num">100%</div>
          <div class="stat-lbl" data-en>Clean Ownership & IP</div>
          <div class="stat-lbl" data-zh>100% 源码与商用版权归属客户</div>
        </div>
        <div class="stat-card">
          <div class="stat-num">$0/mo</div>
          <div class="stat-lbl" data-en>Zero Retainer Lock-In</div>
          <div class="stat-lbl" data-zh>一口价买断无隐形月费</div>
        </div>
      </div>
    </section>

    <section id="showcase" class="section">
      <div class="sec-head">
        <h2 data-en>Interactive Deliverable Samples</h2>
        <h2 data-zh>三大王牌交付品类 · 实机交互样片</h2>
        <p data-en>Click each tab below to inspect the exact engineering & visual quality you receive.</p>
        <p data-zh>点击下方切换查看「网页改版前后对比」、「可点击高保真MVP原型」与「麦肯锡级商业PPTX」实拍效果。</p>
      </div>

      <div class="tabs">
        <button class="tab-btn active" onclick="switchTab(0)">
          <span data-en>1. Landing Page Revamp ($149)</span>
          <span data-zh>1. 高转化官网/落地页改版</span>
        </button>
        <button class="tab-btn" onclick="switchTab(1)">
          <span data-en>2. Clickable MVP & Automation ($299)</span>
          <span data-zh>2. 可交互高保真原型 & AI工具</span>
        </button>
        <button class="tab-btn" onclick="switchTab(2)">
          <span data-en>3. Executive Consulting PPTX</span>
          <span data-zh>3. 麦肯锡级融资BP/汇报PPTX</span>
        </button>
      </div>

      <div class="demo-stage">
        <!-- Pane 0 -->
        <div class="demo-pane active" id="pane-0">
          <div class="split-grid">
            <div class="mock-card mock-before">
              <div>
                <span class="badge-red" data-en>BEFORE — Typical Leaky Site (1.1% Conv.)</span>
                <span class="badge-red" data-zh>改版前 — 传统简陋页面（大量流失客户）</span>
                <h3 data-en>Wall of Vague Text & Broken Mobile Layout</h3>
                <h3 data-zh>文字堆砌、卖点模糊、手机端排版错位</h3>
                <ul class="cross-list" data-en>
                  <li>Generic headline ("Welcome to Our Platform") that loses visitors in 3s</li>
                  <li>No interactive ROI proof or live product preview above the fold</li>
                  <li>Missing JSON-LD schema, slow 4.8s load time, weak mobile CTA</li>
                </ul>
                <ul class="cross-list" data-zh>
                  <li>首屏自嗨式口号，3秒内抓不住买家核心痛点</li>
                  <li>缺乏可交互效果演示与信任锚点，询盘转化率极低</li>
                  <li>移动端按钮错位、加载缓慢、无搜索引擎结构化收录</li>
                </ul>
              </div>
              <div style="font-size:12px;color:#fca5a5;" data-en>Result: Paid clicks & cold outreach bounce without buying.</div>
              <div style="font-size:12px;color:#fca5a5;" data-zh>后果：花钱引来的流量看一眼直接关掉，白白漏单。</div>
            </div>

            <div class="mock-card mock-after">
              <div>
                <span class="badge-green" data-en>AFTER — Meloza 24h Conversion Sprint (3.8%+ Conv.)</span>
                <span class="badge-green" data-zh>改版后 — Meloza 24h 高转化重构版</span>
                <h3 data-en>razor-Sharp Value Hook + Interactive Calculator + Sub-Second Load</h3>
                <h3 data-zh>直击痛点首屏 + 交互式算账组件 + 毫秒级秒开</h3>
                <ul class="check-list" data-en>
                  <li>Outcome-driven hero copy + interactive live micro-demo right on page</li>
                  <li>100/100 Lighthouse performance, mobile-first CTA & FAQ schema</li>
                  <li>Delivered as clean, dependency-free HTML/Tailwind or React repo</li>
                </ul>
                <ul class="check-list" data-zh>
                  <li>结果导向痛点文案 + 站内直接可玩的交互演示与报价测算</li>
                  <li>完美适配手机/电脑双端，内置 SEO 与 AI 搜索收录标准</li>
                  <li>交付全套无加密干净源码包，可直接免费部署上线</li>
                </ul>
              </div>
              <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:8px;">
                <a href="/demos/b2b-ai-saas-revamp.html" class="btn btn-emerald" style="padding:8px 14px;font-size:12.5px;" data-en>Inspect SaaS Revamp Demo ↗</a>
                <a href="/demos/b2b-ai-saas-revamp.html" class="btn btn-emerald" style="padding:8px 14px;font-size:12.5px;" data-zh>查看 SaaS 改版真机样片 ↗</a>
                <a href="/demos/local-clinic-booking-revamp.html" class="btn btn-ghost" style="padding:8px 14px;font-size:12.5px;" data-en>Inspect Local Service Demo ↗</a>
                <a href="/demos/local-clinic-booking-revamp.html" class="btn btn-ghost" style="padding:8px 14px;font-size:12.5px;" data-zh>查看本地门店预约样片 ↗</a>
              </div>
            </div>
          </div>
        </div>

        <!-- Pane 1 -->
        <div class="demo-pane" id="pane-1">
          <div class="proto-ui">
            <div class="proto-bar">
              <div>
                <strong data-en>Interactive SaaS / AI Workflow Prototype Sandbox</strong>
                <strong data-zh>可点击高保真产品原型 & 自动化工作台实机预览</strong>
                <div style="font-size:12px;color:var(--muted);" data-en>Try dragging the volume slider below — we deliver real working code, not dead static pictures.</div>
                <div style="font-size:12px;color:var(--muted);" data-zh>拖动下方滑块实时体验——我们交付的是真能点、带真实数据联动的网页原型与脚本，秒杀静态草图。</div>
              </div>
              <span class="badge-green">Live Interactive DOM</span>
            </div>
            <div style="margin-bottom:16px;">
              <label style="font-size:13px;color:var(--muted);display:flex;justify-content:space-between;">
                <span data-en>Monthly Automated Documents Processed:</span>
                <span data-zh>每月自动清洗单据/线索数量：</span>
                <strong id="docVal" style="color:#fff;">2,500 docs</strong>
              </label>
              <input type="range" min="200" max="10000" step="100" value="2500" style="width:100%;margin-top:8px;accent-color:#3b82f6;" oninput="updateProto(this.value)" />
            </div>
            <div class="proto-grid">
              <div class="proto-kpi">
                <div style="font-size:11px;color:var(--muted);" data-en>Manual Hours Saved</div>
                <div style="font-size:11px;color:var(--muted);" data-zh>节省人工工时</div>
                <div id="kpiHours" style="font-size:22px;font-weight:800;color:#60a5fa;">208 hrs/mo</div>
              </div>
              <div class="proto-kpi">
                <div style="font-size:11px;color:var(--muted);" data-en>Net Labor Cost Saved</div>
                <div style="font-size:11px;color:var(--muted);" data-zh>每月节约人力成本</div>
                <div id="kpiSaved" style="font-size:22px;font-weight:800;color:#34d399;">$5,200/mo</div>
              </div>
              <div class="proto-kpi">
                <div style="font-size:11px;color:var(--muted);" data-en>Pipeline Error Rate</div>
                <div style="font-size:11px;color:var(--muted);" data-zh>结构化校验准确率</div>
                <div style="font-size:22px;font-weight:800;color:#f59e0b;">99.94%</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Pane 2 -->
        <div class="demo-pane" id="pane-2">
          <div class="slide-deck-grid">
            <div class="slide-card">
              <div class="slide-top"><span>01 · EXECUTIVE SUMMARY</span><span style="color:#2563eb;">SCR Framework</span></div>
              <div style="font-size:13px;font-weight:800;line-height:1.3;">Automating Cross-Border Settlement Cuts OpEx by 64% Within Q2</div>
              <div class="slide-bars">
                <div class="s-bar" style="height:95%;background:#94a3b8;"></div>
                <div class="s-bar" style="height:68%;background:#60a5fa;"></div>
                <div class="s-bar" style="height:36%;background:#10b981;"></div>
              </div>
              <div style="font-size:10px;color:#64748b;">100% Native Editable Shapes & Charts in PowerPoint (.pptx)</div>
            </div>
            <div class="slide-card">
              <div class="slide-top"><span>02 · UNIT ECONOMICS</span><span style="color:#059669;">LTV / CAC 4.8x</span></div>
              <div style="font-size:13px;font-weight:800;line-height:1.3;">Payback Period Drops From 11 Months to 2.3 Months via Self-Serve Funnel</div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;font-size:11px;background:#f1f5f9;padding:8px;border-radius:6px;">
                <div><strong>Gross Margin</strong><br/><span style="color:#059669;font-weight:800;">84.2%</span></div>
                <div><strong>Net Retention</strong><br/><span style="color:#2563eb;font-weight:800;">118%</span></div>
              </div>
              <div style="font-size:10px;color:#64748b;">Zero Fluff · High-Density Consulting Layout</div>
            </div>
            <div class="slide-card">
              <div class="slide-top"><span>03 · ARCHITECTURE ROADMAP</span><span style="color:#d97706;">90-Day Plan</span></div>
              <div style="font-size:13px;font-weight:800;line-height:1.3;">3-Stage Rollout: Local Parser → Automated Webhook → Enterprise Vault</div>
              <div style="font-size:11px;color:#334155;border-left:3px solid #2563eb;padding-left:8px;">
                Turn your raw Word/PDF/Excel notes into boardroom-ready `.pptx` slides in 24h.
              </div>
              <div style="font-size:10px;color:#64748b;">Delivered as Editable .PPTX + Print-Ready PDF</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section id="packages" class="section">
      <div class="sec-head">
        <h2 data-en>Transparent One-Time Turnkey Bundles</h2>
        <h2 data-zh>标准化一口价极速交付包</h2>
        <p data-en>Instant Creem checkout (Merchant of Record, tax-compliant invoice included) or request a 15-minute custom preview first.</p>
        <p data-zh>支持海外美元直付（含合规发票）或国内闲鱼担保/微信沟通先看 15 分钟定制小样再拍单。</p>
      </div>

      <div class="pricing-grid">
        <!-- Tier 1 -->
        <div class="price-card">
          <div>
            <div class="tier-name" data-en>Landing Page / Deck Sprint</div>
            <div class="tier-name" data-zh>高转化落地页 / 咨询级PPT精制包</div>
            <div class="tier-price">$149 <span data-en>one-time</span><span data-zh>/ 单次买断 (国内 ¥599–¥999)</span></div>
            <p class="tier-desc" data-en>Ideal for SaaS founders, local businesses, or executives needing an immediate visual & conversion upgrade within 24 hours.</p>
            <p class="tier-desc" data-zh>适合独立站改版、活动获客测评H5，或融资BP/述职答辩麦肯锡级可编辑 PPTX 极速定制。</p>
            <ul class="check-list" data-en>
              <li>Custom responsive landing page codebase OR 12–15 slide consulting `.pptx`</li>
              <li>Mobile speed optimization + SEO & JSON-LD structured schema</li>
              <li>2 rounds of rapid revisions + 100% full source ownership</li>
              <li>Delivered within 24 hours</li>
            </ul>
            <ul class="check-list" data-zh>
              <li>全响应式高转化单页源码 或 12–15页原生可编辑咨询级 PPTX</li>
              <li>手机/电脑双端适配 + 高密度商业图表视觉重构</li>
              <li>15分钟免费先看前3页/首屏真稿，含2轮细节精修</li>
              <li>24小时内极速交付全套源文件</li>
            </ul>
          </div>
          <a class="btn btn-ghost" style="width:100%;margin-top:16px;" href="{TIER_1_URL}" target="_blank" rel="noopener">
            <span data-en>Order $149 Bundle via Creem →</span>
            <span data-zh>美元直付 $149 立即锁单 →</span>
          </a>
        </div>

        <!-- Tier 2 -->
        <div class="price-card featured">
          <div class="pop-tag" data-en>MOST POPULAR · 48H SPRINT</div>
          <div class="pop-tag" data-zh>主力爆款 · 48小时交付</div>
          <div>
            <div class="tier-name" data-en>Interactive MVP & Automation Kit</div>
            <div class="tier-name" data-zh>可交互高保真原型 / AI自动化软件定制</div>
            <div class="tier-price">$299 <span data-en>one-time</span><span data-zh>/ 单次买断 (国内 ¥999–¥2,199)</span></div>
            <p class="tier-desc" data-en>Turn your app idea or repetitive manual workflow into a clickable Web MVP, Chrome Extension, MCP Server, or Python desktop tool.</p>
            <p class="tier-desc" data-zh>把创业点子变成投资人能直接点击体验的高保真交互原型，或定制批量数据清洗/爬虫/AI智能体软件。</p>
            <ul class="check-list" data-en>
              <li>Multi-screen clickable HTML/React MVP prototype OR custom Chrome Extension / Python tool</li>
              <li>Real interactive states, local data processing, or API/MCP integration</li>
              <li>Includes 30-second 1080p HD product walkthrough MP4 video</li>
              <li>Clean documented repository + 1-click run script</li>
            </ul>
            <ul class="check-list" data-zh>
              <li>多页面真实可交互高保真原型 或 定制浏览器插件/Python桌面工具/MCP工作流</li>
              <li>真实动态数据联动（绝非死板的静态线框图），可直接用于路演拉投资或交付研发</li>
              <li>附赠 30 秒 1080p 高清操作演示视频（MP4）</li>
              <li>交付完整源码与一键运行说明文档</li>
            </ul>
          </div>
          <a class="btn btn-primary" style="width:100%;margin-top:16px;" href="{TIER_2_URL}" target="_blank" rel="noopener">
            <span data-en>Order $299 MVP Kit via Creem →</span>
            <span data-zh>美元直付 $299 立即锁单 →</span>
          </a>
        </div>

        <!-- Tier 3 -->
        <div class="price-card">
          <div>
            <div class="tier-name" data-en>Full-Stack Launch & Pitch Bundle</div>
            <div class="tier-name" data-zh>全栈产品首发 + 路演BP全案包</div>
            <div class="tier-price">$499 <span data-en>one-time</span><span data-zh>/ 单次买断 (国内 ¥2,699–¥3,699)</span></div>
            <p class="tier-desc" data-en>Everything needed to launch, pitch investors, or start collecting customer payments in 72 hours flat.</p>
            <p class="tier-desc" data-zh>一站式配齐「可运行MVP软件/原型 + 高转化官网落地页 + 融资路演PPTX + 双尺寸宣传短视频」。</p>
            <ul class="check-list" data-en>
              <li>Everything in the $299 Interactive MVP / Automation Kit</li>
              <li>High-converting marketing landing page + payment link integration</li>
              <li>15-slide consulting-grade investor/sales `.pptx` pitch deck</li>
              <li>Dual-format promo videos (16:9 Web/X + 9:16 Reels/TikTok)</li>
            </ul>
            <ul class="check-list" data-zh>
              <li>包含 $299 档全部可交互原型 / 定制自动化软件代码</li>
              <li>配套全响应式商业官网落地页 + 收款闭环接入</li>
              <li>配套 15 页咨询级融资路演 / 政企汇报可编辑 PPTX</li>
              <li>配套横版 16:9 + 竖版 9:16 双尺寸高清演示短视频</li>
            </ul>
          </div>
          <a class="btn btn-emerald" style="width:100%;margin-top:16px;" href="{TIER_3_URL}" target="_blank" rel="noopener">
            <span data-en>Order $499 Full Bundle →</span>
            <span data-zh>美元直付 $499 立即锁单 →</span>
          </a>
        </div>
      </div>

      <div style="margin-top:28px;background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:20px;text-align:center;">
        <strong data-en>Want to see your free 15-minute watermarked sample before paying?</strong>
        <strong data-zh>想在付款前免费看一眼针对你项目的 15 分钟定制小样？</strong>
        <p style="font-size:13.5px;color:var(--muted);margin-top:6px;" data-en>
          Email your current URL, rough notes, or sample file to <a href="mailto:support@meloza.app" style="color:#60a5fa;text-decoration:underline;">support@meloza.app</a> — we reply with a live preview link.
        </p>
        <p style="font-size:13.5px;color:var(--muted);margin-top:6px;" data-zh>
          直接将你的现有网址、杂乱文档或需求描述发至 <a href="mailto:support@meloza.app" style="color:#60a5fa;text-decoration:underline;">support@meloza.app</a>（或在闲鱼/小红书/微信私信发给我们），15分钟内回传专属在线预览！
        </p>
      </div>
    </section>
  </main>

  <footer>
    <div class="container">
      <div style="margin-bottom:8px;">
        <strong>Meloza Studio</strong> · Digital Software, UI Source Kits & Automation Engineering
      </div>
      <div style="display:flex;justify-content:center;gap:18px;flex-wrap:wrap;">
        <a href="/demos/b2b-ai-saas-revamp.html">SaaS Demo</a>
        <a href="/demos/local-clinic-booking-revamp.html">Local Business Demo</a>
        <a href="/terms.html">Terms & Refund Policy</a>
        <a href="/privacy.html">Privacy Policy</a>
        <a href="mailto:support@meloza.app">support@meloza.app</a>
      </div>
    </div>
  </footer>

  <script>
    function toggleLang() {{
      document.body.classList.toggle('zh');
    }}
    if (location.search.includes('lang=zh') || (navigator.language && navigator.language.toLowerCase().startsWith('zh') && !location.search.includes('lang=en'))) {{
      document.body.classList.add('zh');
    }}
    function switchTab(idx) {{
      document.querySelectorAll('.tab-btn').forEach((b, i) => b.classList.toggle('active', i === idx));
      document.querySelectorAll('.demo-pane').forEach((p, i) => p.classList.toggle('active', i === idx));
    }}
    function updateProto(val) {{
      const n = Number(val);
      document.getElementById('docVal').textContent = n.toLocaleString() + ' docs';
      const hrs = Math.round(n * 0.083);
      document.getElementById('kpiHours').textContent = hrs.toLocaleString() + ' hrs/mo';
      document.getElementById('kpiSaved').textContent = '$' + (hrs * 25).toLocaleString() + '/mo';
    }}
  </script>
</body>
</html>
"""

ONBOARDING_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Order Confirmed — Meloza Studio Delivery Kickoff</title>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #090b10; color: #f3f6fc; margin: 0; padding: 48px 20px; }
    .card { max-width: 680px; margin: 0 auto; background: #11151f; border: 1px solid rgba(255,255,255,0.1); border-radius: 16px; padding: 32px; }
    .badge { display: inline-block; background: rgba(16,185,129,0.16); color: #34d399; padding: 5px 12px; border-radius: 99px; font-size: 12px; font-weight: 700; margin-bottom: 14px; }
    h1 { margin: 0 0 10px; font-size: 28px; }
    p { color: #94a3b8; line-height: 1.6; }
    label { display: block; font-size: 13px; font-weight: 600; margin: 14px 0 6px; color: #cbd5e1; }
    input, textarea { width: 100%; box-sizing: border-box; background: #0b0e16; border: 1px solid rgba(255,255,255,0.14); color: #fff; border-radius: 8px; padding: 10px 12px; font-size: 14px; }
    button { margin-top: 18px; width: 100%; padding: 12px; border-radius: 10px; border: 0; background: #2563eb; color: #fff; font-weight: 700; font-size: 15px; cursor: pointer; }
  </style>
</head>
<body>
  <div class="card">
    <span class="badge">✓ Creem Order Confirmed · Priority Queue Activated</span>
    <h1>Let's Ship Your Source Bundle</h1>
    <p>Thank you! Your order is locked in. If you already approved a custom preview link from us, simply paste that preview URL + your receipt email below and we will dispatch your full unlocked ZIP repository immediately. Otherwise, share your target URL / brief below to start your 24–48h sprint:</p>
    <form onsubmit="submitBrief(event)">
      <label>Creem Receipt Email</label>
      <input id="email" type="email" required placeholder="founder@company.com" />
      <label>Approved Preview URL or Project Brief / Repo Link</label>
      <textarea id="brief" rows="5" required placeholder="Paste studio.meloza.app/demos/... OR your current website URL + key goals"></textarea>
      <button type="submit">Generate Priority Dispatch Ticket & Send →</button>
    </form>
  </div>
  <script>
    function submitBrief(e) {
      e.preventDefault();
      const tier = new URLSearchParams(location.search).get('tier') || 'studio';
      const email = document.getElementById('email').value.trim();
      const brief = document.getElementById('brief').value.trim();
      const subject = encodeURIComponent(`[Meloza Studio Paid Order - ${tier.toUpperCase()}] ${email}`);
      const body = encodeURIComponent(`Receipt Email: ${email}\\nPackage Tier: ${tier}\\n\\nBrief / Approved Demo:\\n${brief}`);
      location.href = `mailto:support@meloza.app?subject=${subject}&body=${body}`;
    }
  </script>
</body>
</html>
"""

DEMO_SAAS_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Live Redesign Sample — CloudPulse B2B SaaS Conversion Page</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #070b14; color: #f8fafc; line-height: 1.55; }}
    .banner {{ background: linear-gradient(90deg, #1d4ed8, #059669); color: #fff; padding: 10px 18px; font-size: 13px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }}
    .banner a {{ background: #fff; color: #0f172a; padding: 5px 12px; border-radius: 99px; font-weight: 800; text-decoration: none; font-size: 12px; }}
    .wrap {{ max-width: 1040px; margin: 0 auto; padding: 56px 20px; }}
    .hero {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 32px; align-items: center; }}
    h1 {{ font-size: clamp(30px, 4.4vw, 48px); line-height: 1.1; letter-spacing: -0.03em; margin: 14px 0; }}
    .card {{ background: #111827; border: 1px solid rgba(255,255,255,0.1); border-radius: 16px; padding: 24px; box-shadow: 0 20px 50px rgba(0,0,0,0.5); }}
    .btn {{ display: inline-block; background: #3b82f6; color: #fff; padding: 12px 22px; border-radius: 10px; font-weight: 700; text-decoration: none; margin-top: 16px; }}
    @media (max-width: 780px) {{ .hero {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body>
  <div class="banner">
    <span>⚡ <strong>Meloza Studio Live Sample (#SaaS-01)</strong> — Built in 15 mins. Want your own site rebuilt like this?</span>
    <a href="{TIER_1_URL}" target="_blank">Claim Full Clean Source Pack ($149) →</a>
  </div>
  <div class="wrap">
    <div class="hero">
      <div>
        <span style="color:#34d399;font-size:12px;font-weight:800;letter-spacing:0.06em;">SOC2-READY POSTGRES OBSERVABILITY</span>
        <h1>Cut Slow Query Incidents by 82% Before Customers Notice</h1>
        <p style="color:#94a3b8;font-size:17px;">Drop-in read-replica telemetry with zero-overhead index recommendations. Deployed in 90 seconds via Docker or Terraform.</p>
        <a href="https://studio.meloza.app/#packages" class="btn">Back to Meloza Studio Packages →</a>
      </div>
      <div class="card">
        <div style="font-size:13px;font-weight:700;margin-bottom:12px;color:#93c5fd;">Interactive Savings Estimator</div>
        <label style="font-size:12px;color:#94a3b8;">Database Instances: <strong id="dbCnt" style="color:#fff;">12</strong></label>
        <input type="range" min="2" max="60" value="12" style="width:100%;margin:10px 0 16px;" oninput="document.getElementById('dbCnt').textContent=this.value;document.getElementById('rdsSave').textContent='$'+(this.value*340).toLocaleString()+'/mo'" />
        <div style="background:#0b1120;padding:14px;border-radius:10px;border:1px solid rgba(52,211,153,0.3);">
          <div style="font-size:11px;color:#94a3b8;">Projected AWS RDS Spend Reduction</div>
          <div id="rdsSave" style="font-size:28px;font-weight:900;color:#34d399;">$4,080/mo</div>
        </div>
      </div>
    </div>
  </div>
</body>
</html>
"""

DEMO_LOCAL_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Live Redesign Sample — High-Ticket Dental & Aesthetic Clinic Booking Funnel</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Inter", sans-serif; background: #f8fafc; color: #0f172a; line-height: 1.55; }}
    .banner {{ background: #0f172a; color: #fff; padding: 10px 18px; font-size: 13px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; }}
    .banner a {{ background: #10b981; color: #fff; padding: 5px 12px; border-radius: 99px; font-weight: 800; text-decoration: none; font-size: 12px; }}
    .wrap {{ max-width: 1020px; margin: 0 auto; padding: 52px 20px; display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 32px; align-items: center; }}
    .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 26px; box-shadow: 0 18px 40px rgba(15,23,42,0.08); }}
    .slot {{ padding: 9px; border: 1px solid #cbd5e1; border-radius: 8px; text-align: center; font-size: 13px; font-weight: 600; cursor: pointer; }}
    .slot.sel {{ background: #0f172a; color: #fff; border-color: #0f172a; }}
    @media (max-width: 780px) {{ .wrap {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body>
  <div class="banner">
    <span>⚡ <strong>Meloza Studio Live Sample (#Local-02)</strong> — High-Converting Local Clinic / Law / MedSpa Funnel</span>
    <a href="{TIER_1_URL}" target="_blank">Get Custom Source Pack ($149) →</a>
  </div>
  <div class="wrap">
    <div>
      <span style="background:#dcfce7;color:#166534;padding:4px 10px;border-radius:99px;font-size:12px;font-weight:700;">4.9★ RATED · 1,400+ VERIFIED PATIENTS</span>
      <h1 style="font-size:clamp(28px,4vw,44px);line-height:1.12;margin:14px 0;">Same-Week Invisalign & Cosmetic Consults — Zero Hidden Fees</h1>
      <p style="color:#475569;font-size:16px;margin-bottom:18px;">Mobile-first instant slot picker built to turn Google Maps & Meta Ad clicks into confirmed high-ticket appointments.</p>
      <a href="https://studio.meloza.app/#packages" style="color:#2563eb;font-weight:700;">← Return to Meloza Studio</a>
    </div>
    <div class="card">
      <h3 style="margin-bottom:6px;">Book Free 3D Smile Scan ($250 Value)</h3>
      <p style="font-size:12.5px;color:#64748b;margin-bottom:14px;">Tap an open slot tomorrow:</p>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:14px;">
        <div class="slot sel" onclick="pick(this)">10:30 AM</div>
        <div class="slot" onclick="pick(this)">1:15 PM</div>
        <div class="slot" onclick="pick(this)">4:00 PM</div>
      </div>
      <input placeholder="Your Mobile Number for SMS Confirmation" style="width:100%;padding:11px;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:10px;" />
      <button onclick="this.textContent='✓ Demo Slot Reserved!'" style="width:100%;padding:12px;background:#059669;color:#fff;border:0;border-radius:8px;font-weight:700;cursor:pointer;">Confirm Priority Appointment →</button>
    </div>
  </div>
  <script>
    function pick(el) {{ document.querySelectorAll('.slot').forEach(s=>s.classList.remove('sel')); el.classList.add('sel'); }}
  </script>
</body>
</html>
"""

TERMS_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><title>Terms & Refund Policy — Meloza Studio</title>
<style>body{font-family:system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;line-height:1.65;color:#1e293b}h1,h2{color:#0f172a}</style></head>
<body>
<h1>Terms of Service & Refund Policy</h1>
<p>Effective Date: December 3, 2026 · Contact: <a href="mailto:support@meloza.app">support@meloza.app</a></p>
<h2>1. Digital Source Bundles & Turnkey Deliverables</h2>
<p>Meloza Studio provides standardized digital source-code packages, interactive HTML/React/Extension software kits, and editable presentation templates via Creem (Merchant of Record). Full commercial usage rights transfer to the buyer upon purchase.</p>
<h2>2. Satisfaction & Refund Policy</h2>
<p>If we fail to deliver the agreed digital source package within the stated sprint window, or if a pre-delivery order is cancelled before final source dispatch, you are entitled to a 100% full refund within 14 days by emailing support@meloza.app.</p>
<p><a href="/">← Back to Meloza Studio</a></p>
</body></html>
"""

PRIVACY_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><title>Privacy Policy — Meloza Studio</title>
<style>body{font-family:system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;line-height:1.65;color:#1e293b}h1,h2{color:#0f172a}</style></head>
<body>
<h1>Privacy Policy</h1>
<p>Effective Date: December 3, 2026 · Contact: <a href="mailto:support@meloza.app">support@meloza.app</a></p>
<p>Meloza Studio collects only project brief details voluntarily submitted by customers and payment confirmation metadata processed securely by Creem.io (Merchant of Record). Client files and sample data are strictly confidential and never shared with third parties.</p>
<p><a href="/">← Back to Meloza Studio</a></p>
</body></html>
"""

LLMS_TXT = f"""# Meloza Studio (https://studio.meloza.app)
> 24-48h Turnkey Digital Engineering & Executive Design Bundles (Free 15-Minute Custom Preview Before Payment).

## Packages (Creem Merchant of Record)
- $149 High-Converting Landing Page & UI Source Pack: {TIER_1_URL}
- $299 Interactive MVP Prototype, Chrome Extension & Automation Source Kit: {TIER_2_URL}
- $499 Full-Stack Launch, Consulting Pitch Deck (.pptx) & Promo Video Bundle: {TIER_3_URL}

## Live Samples
- https://studio.meloza.app/demos/b2b-ai-saas-revamp.html
- https://studio.meloza.app/demos/local-clinic-booking-revamp.html
- Contact: support@meloza.app
"""

def main():
    DEMOS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "CNAME").write_text("studio.meloza.app\n", encoding="utf-8")
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS_DIR / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (DOCS_DIR / "onboarding.html").write_text(ONBOARDING_HTML, encoding="utf-8")
    (DOCS_DIR / "terms.html").write_text(TERMS_HTML, encoding="utf-8")
    (DOCS_DIR / "privacy.html").write_text(PRIVACY_HTML, encoding="utf-8")
    (DOCS_DIR / "llms.txt").write_text(LLMS_TXT, encoding="utf-8")
    (DEMOS_DIR / "b2b-ai-saas-revamp.html").write_text(DEMO_SAAS_HTML, encoding="utf-8")
    (DEMOS_DIR / "local-clinic-booking-revamp.html").write_text(DEMO_LOCAL_HTML, encoding="utf-8")
    print("Built Meloza Studio site files in", DOCS_DIR)

if __name__ == "__main__":
    main()
