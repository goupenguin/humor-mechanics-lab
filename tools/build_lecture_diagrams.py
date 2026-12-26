#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Render crisp 2x PNG diagrams for HUMOR-301 seminar lectures (course/assets/*.png)
following clean dark-navy frosted-glass hierarchy: large CJK typography, generous padding,
true Unicode arrows (→), symmetric margins, and zero text/line overlap.
"""

import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "course" / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

COMMON_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1280px;
  background: #071018;
  color: #f6f8ff;
  font-family: "Microsoft YaHei UI", "Microsoft YaHei", "Noto Sans CJK SC", "PingFang SC", sans-serif;
}
.canvas {
  width: 1280px;
  padding: 48px 52px;
  position: relative;
  overflow: hidden;
}
.bg-glow-tl {
  position: absolute; top: -120px; left: -100px; width: 640px; height: 440px;
  background: radial-gradient(circle, rgba(91,140,255,0.22) 0%, rgba(7,16,24,0) 70%);
  pointer-events: none;
}
.bg-glow-tr {
  position: absolute; top: -100px; right: -80px; width: 540px; height: 400px;
  background: radial-gradient(circle, rgba(46,215,189,0.17) 0%, rgba(7,16,24,0) 70%);
  pointer-events: none;
}
.title { font-size: 35px; font-weight: 700; letter-spacing: 0.4px; margin-bottom: 10px; position: relative; }
.subtitle { font-size: 18.5px; color: rgba(200,212,232,0.8); margin-bottom: 30px; line-height: 1.5; position: relative; }
.card {
  background: linear-gradient(145deg, rgba(255,255,255,0.08) 0%, rgba(46,215,189,0.03) 100%);
  border: 1.5px solid rgba(186,208,255,0.22);
  border-radius: 22px;
  padding: 22px 26px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.18);
  position: relative;
}
.card-blue { border-color: rgba(91,140,255,0.68); background: linear-gradient(145deg, rgba(91,140,255,0.14), rgba(7,16,24,0.88)); }
.card-gold { border-color: rgba(255,212,59,0.75); background: linear-gradient(145deg, rgba(255,212,59,0.15), rgba(7,16,24,0.88)); }
.card-teal { border-color: rgba(46,215,189,0.8); background: linear-gradient(145deg, rgba(46,215,189,0.16), rgba(7,16,24,0.88)); }
.card-orange { border-color: rgba(255,155,82,0.75); background: linear-gradient(145deg, rgba(255,155,82,0.14), rgba(7,16,24,0.88)); }
.badge {
  display: inline-block; font-size: 14px; font-weight: 700; padding: 4px 12px;
  border-radius: 999px; margin-bottom: 10px;
}
.b-blue { background: rgba(91,140,255,0.22); color: #9ec0ff; }
.b-gold { background: rgba(255,212,59,0.22); color: #ffe066; }
.b-teal { background: rgba(46,215,189,0.22); color: #63f5df; }
.b-orange { background: rgba(255,155,82,0.22); color: #ffc18a; }
"""

L01_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
.flow-col {{ display: flex; flex-direction: column; gap: 16px; width: 100%; }}
.arrow-down {{ text-align: center; font-size: 23px; color: #5b8cff; font-weight: 700; line-height: 1.2; padding: 2px 0; }}
.grid-3 {{ display: grid; grid-template-columns: 1fr 1fr 1.08fr; gap: 20px; margin-top: 4px; width: 100%; }}
.node-title {{ font-size: 21px; font-weight: 700; margin-bottom: 10px; line-height: 1.4; }}
.node-desc {{ font-size: 16.5px; color: rgba(200,212,232,0.88); line-height: 1.6; }}
.teal {{ color: #63f5df; font-weight: 700; }}
.footer-note {{
  margin-top: 22px; padding: 18px 24px; border-radius: 16px;
  background: rgba(255,255,255,0.045); border: 1px solid rgba(186,208,255,0.18);
  font-size: 16.5px; color: rgba(200,212,232,0.88); line-height: 1.55; width: 100%;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🧠 第一讲核心机制图：为什么“意外 + 解开谜团”不一定好笑？</div>
<div class="subtitle">从 Suls (1972) 失谐-消解两阶段模型 → Hurley, Dennett &amp; Adams (2011)《Inside Jokes》心智排错分流</div>

<div class="flow-col">
  <div class="card card-blue">
    <span class="badge b-blue">1. 输入与即时扩散激活 (JITSA)</span>
    <div class="node-title">接收前半句铺垫 → 大脑在工作记忆中自动搭建临时“心智空间”</div>
    <div class="node-desc">• 若结尾毫无意外（例：“买台跑步机，每天坚持跑步”）→ 预测完全命中 → <b>平淡接收，不发笑</b></div>
  </div>

  <div class="arrow-down">↓ 结尾出现意外冲突（遇到失谐 Incongruity）</div>

  <div class="card card-gold">
    <span class="badge b-gold">2. 关键分水岭（《Inside Jokes》破局点）</span>
    <div class="node-title">半秒内找到规则讲通了，但被推翻的假设是怎么来的？有没有现实损失？</div>
    <div class="node-desc">同样完成了“失谐 → 消解”，根据 <b>是否暗中脑补（Covert）</b> 与 <b>是否安全无损</b>，大脑走向三条截然不同的分支：</div>
  </div>

  <div class="grid-3">
    <div class="card card-orange">
      <span class="badge b-orange">分支 A · 现实排障（不笑）</span>
      <div class="node-title">🛠️ 地板有水 → 空调管松了</div>
      <div class="node-desc">1. 推门前<b>并未暗自脑补</b>默认故事，是先见异常再找原因<br>2. 有真实麻烦（得拿拖把擦地）<br>→ <b>反应：叹气干活</b></div>
    </div>

    <div class="card">
      <span class="badge b-blue">分支 B · 公开解谜（Aha!）</span>
      <div class="node-title">🔍 侦探小说揭晓真凶</div>
      <div class="node-desc">1. 从第一页就拉响警报，全程处于<b>主动防备猜谜（Overt）</b><br>2. 解开的是明面智力题<br>→ <b>反应：哦！恍然大悟</b></div>
    </div>

    <div class="card card-teal">
      <span class="badge b-teal">分支 C · 心智排错奖赏（Ha-ha!）</span>
      <div class="node-title">😂 马克·吐温：戒烟戒过上千次</div>
      <div class="node-desc">1. 前半句“戒烟最容易”诱使<b>暗中塞入默认假设 H₀</b>（一次彻底断根）<br>2. “上千次”自证复吸 999 次 + 零危险<br>→ <span class="teal">反应：发放排错奖金，扑哧发笑</span></div>
    </div>
  </div>
</div>

<div class="footer-note">
  💡 <b>为什么一解释笑话就死？</b> 一旦作者提前写“我本来以为…”或事后多嘴解释，就把听众本该<b>暗中私自脑补（Covert）</b>的假设变成了<b>台面明牌（Overt）</b>，直接从分支 C 退化为普通陈述。
</div>
</div></body></html>
"""

L02_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
.two-col {{ display: grid; grid-template-columns: 1.08fr 0.92fr; gap: 24px; align-items: stretch; width: 100%; }}
.sec-title {{ font-size: 21px; font-weight: 700; margin-bottom: 14px; display: flex; align-items: center; gap: 8px; }}
.bar-row {{ margin-bottom: 16px; }}
.bar-label {{ display: flex; justify-content: space-between; font-size: 15.5px; margin-bottom: 6px; color: #e6eeff; }}
.bar-track {{ width: 100%; height: 20px; background: rgba(255,255,255,0.07); border-radius: 10px; overflow: hidden; }}
.bar-fill {{ height: 100%; border-radius: 10px; }}
.brain-flow {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px; width: 100%; }}
.converge {{
  margin-top: 16px; padding: 18px 24px; border-radius: 18px; width: 100%;
  border: 1.5px solid rgba(46,215,189,0.75);
  background: linear-gradient(145deg, rgba(46,215,189,0.16), rgba(7,16,24,0.9));
  text-align: center; position: relative;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">⚡ 第二讲定量动力学图：倒 U 型甜点区、压缩率导数与脑成像双通路</div>
<div class="subtitle">Goel &amp; Dolan (2001) fMRI 硬件阀门 × Wyer &amp; Collins (1992) 倒 U 曲线 × Schmidhuber (2009) I ≈ ΔC ÷ Δt</div>

<div class="two-col">
  <div class="card" style="padding:22px 24px">
    <div class="sec-title">📈 Wyer &amp; Collins 理解难度倒 U 型曲线</div>
    <svg viewBox="0 0 580 330" width="100%" height="315" style="display:block">
      <defs>
        <linearGradient id="curveGrad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#ff9b52"/>
          <stop offset="46%" stop-color="#2ed7bd"/>
          <stop offset="100%" stop-color="#a66bff"/>
        </linearGradient>
        <linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#2ed7bd" stop-opacity="0.26"/>
          <stop offset="100%" stop-color="#2ed7bd" stop-opacity="0.0"/>
        </linearGradient>
      </defs>

      <!-- Y Axis title placed cleanly at top-left -->
      <text x="20" y="22" fill="#c8d4e8" font-size="13.5" font-weight="600">▲ 好笑程度 (VmPFC 奖赏脉冲)</text>

      <!-- Axes -->
      <line x1="42" y1="268" x2="556" y2="268" stroke="#5c7099" stroke-width="2"/>
      <line x1="42" y1="268" x2="42" y2="36" stroke="#5c7099" stroke-width="2"/>

      <!-- Threshold dashed line -->
      <line x1="42" y1="164" x2="552" y2="164" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="6,6" opacity="0.72"/>
      <rect x="424" y="141" width="124" height="20" rx="5" fill="#071018" fill-opacity="0.88"/>
      <text x="430" y="156" fill="#ffd43b" font-size="13" font-weight="600">VmPFC 点火阈值</text>

      <!-- Curve (peak at x=265, y=86) -->
      <path d="M 64 252 C 145 244, 195 86, 265 86 C 335 86, 415 240, 520 252 L 520 268 L 64 268 Z" fill="url(#areaGrad)"/>
      <path d="M 64 252 C 145 244, 195 86, 265 86 C 335 86, 415 240, 520 252" fill="none" stroke="url(#curveGrad)" stroke-width="4.5" stroke-linecap="round"/>

      <!-- Peak D label cleanly ABOVE peak with dark pill backing -->
      <rect x="141" y="40" width="256" height="32" rx="8" fill="#091a22" stroke="#2ed7bd" stroke-opacity="0.55" stroke-width="1.2"/>
      <text x="269" y="61" text-anchor="middle" fill="#63f5df" font-size="14" font-weight="700">★ 版本 D：0.8s 甜点波峰 (句末留白)</text>
      <circle cx="265" cy="86" r="8.5" fill="#2ed7bd" stroke="#ffffff" stroke-width="2.5"/>

      <!-- Point A label cleanly ABOVE-LEFT of curve foot -->
      <rect x="52" y="204" width="132" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="58" y="222" fill="#ffc18a" font-size="13.5" font-weight="700">版本 A (0.1s 直给)</text>
      <circle cx="80" cy="250" r="6.5" fill="#ff9b52"/>
      <text x="52" y="290" fill="#9fb0cc" font-size="12.5">全说破 · 零挑战</text>

      <!-- Point B label cleanly to the RIGHT of right slope -->
      <circle cx="344" cy="176" r="6.5" fill="#ffd43b"/>
      <rect x="358" y="166" width="166" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="364" y="184" fill="#ffe066" font-size="13" font-weight="700">版本 B (句中拖尾泄气)</text>

      <!-- Point C label cleanly ABOVE right tail -->
      <rect x="398" y="212" width="144" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="404" y="230" fill="#d0bfff" font-size="13.5" font-weight="700">版本 C (4.0s 谜语)</text>
      <circle cx="496" cy="250" r="6.5" fill="#a66bff"/>
      <text x="412" y="290" fill="#9fb0cc" font-size="12.5">C4–C6 骨赘术语 · 疲劳</text>

      <!-- X Axis title cleanly at bottom center -->
      <text x="295" y="320" text-anchor="middle" fill="#c8d4e8" font-size="13.5" font-weight="600">理解消解难度 / 耗时 Δt →</text>
    </svg>
  </div>

  <div class="card" style="padding:22px 24px">
    <div class="sec-title">🧮 四版本压缩率导数手算 (I = ΔC ÷ Δt)</div>

    <div class="bar-row">
      <div class="bar-label"><span><b>1. 版本 D · 句末留白</b> (24 bits ÷ 0.8s)</span><span style="color:#63f5df;font-weight:700">30.0 bits/s</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:100%;background:linear-gradient(90deg,#2ed7bd,#5b8cff)"></div></div>
    </div>

    <div class="bar-row">
      <div class="bar-label"><span><b>2. 版本 B · 句中拖尾</b> (14 bits ÷ 2.0s)</span><span style="color:#ffe066;font-weight:700">7.0 bits/s</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:23.3%;background:#ffd43b"></div></div>
    </div>

    <div class="bar-row">
      <div class="bar-label"><span><b>3. 版本 C · 冷门词烧脑</b> (24 bits ÷ 4.0s)</span><span style="color:#d0bfff;font-weight:700">6.0 bits/s</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:20%;background:#a66bff"></div></div>
    </div>

    <div class="bar-row">
      <div class="bar-label"><span><b>4. 版本 A · 开头全说破</b> (2 bits ÷ 0.5s)</span><span style="color:#ffc18a;font-weight:700">4.0 bits/s</span></div>
      <div class="bar-track"><div class="bar-fill" style="width:13.3%;background:#ff9b52"></div></div>
    </div>

    <div style="margin-top:22px;padding:16px 18px;border-radius:14px;background:rgba(255,255,255,0.045);border:1px solid rgba(186,208,255,0.14);font-size:15px;color:#c8d4e8;line-height:1.6">
      ✂️ <b>句号后为什么必须闭嘴？</b><br>接通后的 1~2 秒大脑自动开启 <b>认知详述（脑内小剧场衍生画面）</b>；句尾多塞“哈哈哈”或解释词会强行打断脑内延展带宽。
    </div>
  </div>
</div>

<div class="brain-flow">
  <div class="card card-blue" style="padding:18px 22px">
    <div style="font-size:18px;font-weight:700;margin-bottom:6px">🔤 表层语音双关通路（谐音梗）</div>
    <div style="font-size:15px;color:#c8d4e8;line-height:1.5">激活左后颞下回 + 左额下回（布洛卡区附近）→ 仅在声音外壳层打转，脉冲较弱</div>
  </div>
  <div class="card card-gold" style="padding:18px 22px">
    <div style="font-size:18px;font-weight:700;margin-bottom:6px">🌐 深层语义概念通路（动机与常识反转）</div>
    <div style="font-size:15px;color:#c8d4e8;line-height:1.5">激活双侧后颞中回（Bilateral Posterior MTG）→ 调动世界常识跨界重整，高压缩落差</div>
  </div>
</div>
<div class="converge">
  <div style="font-size:18.5px;font-weight:700;color:#63f5df">↓ 双路汇流总阀门：腹内侧前额叶（VmPFC · 多巴胺奖赏中枢）</div>
  <div style="font-size:15px;color:#d6e4ff;margin-top:5px">只有“解谜脉冲强度 ΔC ÷ Δt”在短时间内集中猛敲过阈值，才会从“听懂冷笑话”变成真正的发笑愉悦感</div>
</div>
</div></body></html>
"""


L03_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
.two-col {{ display: grid; grid-template-columns: 1fr 1.05fr; gap: 24px; align-items: stretch; width: 100%; }}
.sec-title {{ font-size: 21px; font-weight: 700; margin-bottom: 14px; display: flex; align-items: center; gap: 8px; }}
.tickle-list {{ display: flex; flex-direction: column; gap: 10px; margin-top: 14px; }}
.t-item {{
  padding: 12px 16px; border-radius: 14px; font-size: 15px; line-height: 1.5;
  background: rgba(255,255,255,0.045); border: 1px solid rgba(186,208,255,0.15);
}}
.bottom-grid {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 18px; margin-top: 20px; width: 100%; }}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🛡️ 第三讲核心机制图：良性冒犯交集（BVT）与心理距离双向交叉定律</div>
<div class="subtitle">Hobbes (1651) 优越论 × Freud (1905) 释压论 → McGraw &amp; Warren (2010, 2012) 破格 ∩ 安全统合模型</div>

<div class="two-col">
  <div class="card" style="padding:22px 24px">
    <div class="sec-title">⭕ 良性冒犯韦恩交集（红绿双灯同时亮起）</div>
    <svg viewBox="0 0 520 215" width="100%" height="205" style="display:block">
      <circle cx="202" cy="108" r="92" fill="#ff9b52" fill-opacity="0.18" stroke="#ff9b52" stroke-width="2.5"/>
      <circle cx="318" cy="108" r="92" fill="#5b8cff" fill-opacity="0.18" stroke="#5b8cff" stroke-width="2.5"/>

      <text x="142" y="95" text-anchor="middle" fill="#ffc18a" font-size="14.5" font-weight="700">纯冒犯 / 威胁</text>
      <text x="142" y="117" text-anchor="middle" fill="#e2e8f0" font-size="12">(Violation Only)</text>
      <text x="142" y="138" text-anchor="middle" fill="#ffc18a" font-size="12">恐惧 · 愤怒 · 厌恶</text>

      <text x="378" y="95" text-anchor="middle" fill="#9ec0ff" font-size="14.5" font-weight="700">纯安全 / 常规</text>
      <text x="378" y="117" text-anchor="middle" fill="#e2e8f0" font-size="12">(Benign Only)</text>
      <text x="378" y="138" text-anchor="middle" fill="#9ec0ff" font-size="12">礼貌平淡 · 几何题</text>

      <rect x="223" y="80" width="74" height="54" rx="10" fill="#092228" fill-opacity="0.88" stroke="#63f5df" stroke-width="1.5"/>
      <text x="260" y="102" text-anchor="middle" fill="#ffffff" font-size="14.5" font-weight="700">良性冒犯</text>
      <text x="260" y="123" text-anchor="middle" fill="#63f5df" font-size="13" font-weight="700">😂 发笑</text>
    </svg>

    <div class="tickle-list">
      <div class="t-item">🖐️ <b>自己挠自己</b>：100% 安全，但零破格威胁 → <b>不笑</b>（右圆）</div>
      <div class="t-item">😱 <b>黑巷陌生人挠你</b>：强侵犯，但零安全感 → <b>惊恐报警</b>（左圆）</div>
      <div class="t-item" style="border-color:rgba(46,215,189,0.6)">😂 <b>熟人嬉闹挠你</b>：身体边界被破格 ∩ 绝对安全 → <b>笑到喘不上气</b>（交集）</div>
    </div>
  </div>

  <div class="card" style="padding:22px 24px">
    <div class="sec-title">🔀 McGraw (2012) 心理距离双向交叉定律</div>
    <svg viewBox="0 0 560 325" width="100%" height="315" style="display:block">
      <text x="18" y="20" fill="#c8d4e8" font-size="13.5" font-weight="600">▲ 好笑程度 (Humor Intensity)</text>
      <line x1="44" y1="262" x2="538" y2="262" stroke="#5c7099" stroke-width="2"/>
      <line x1="44" y1="262" x2="44" y2="36" stroke="#5c7099" stroke-width="2"/>

      <!-- Curve 1: Mild Mishap (Close = Funny, Far = Boring) -->
      <path d="M 72 82 C 190 98, 340 202, 512 244" fill="none" stroke="#2ed7bd" stroke-width="4" stroke-linecap="round"/>
      <circle cx="72" cy="82" r="7" fill="#2ed7bd" stroke="#fff" stroke-width="2"/>
      <rect x="58" y="42" width="212" height="28" rx="7" fill="#091a22" stroke="#2ed7bd" stroke-opacity="0.55"/>
      <text x="164" y="61" text-anchor="middle" fill="#63f5df" font-size="13.5" font-weight="700">轻度小狼狈：越近越好笑</text>

      <rect x="342" y="218" width="184" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="348" y="236" fill="#9fb0cc" font-size="12.5">太远无聊：“十年前陌生人打嗝”</text>

      <!-- Curve 2: Severe Tragedy (Close = Too Soon, Far = Funny) -->
      <path d="M 72 244 C 215 220, 355 112, 512 82" fill="none" stroke="#ffd43b" stroke-width="4" stroke-linecap="round"/>
      <circle cx="512" cy="82" r="7" fill="#ffd43b" stroke="#fff" stroke-width="2"/>
      <rect x="304" y="42" width="218" height="28" rx="7" fill="#1d1a09" stroke="#ffd43b" stroke-opacity="0.55"/>
      <text x="413" y="61" text-anchor="middle" fill="#ffe066" font-size="13.5" font-weight="700">重度大麻烦：拉远才变笑谈</text>

      <rect x="56" y="212" width="176" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="62" y="230" fill="#ffc18a" font-size="12.5">太近刺痛 (Too soon · 真惨剧)</text>

      <!-- Axis labels -->
      <text x="76" y="286" text-anchor="middle" fill="#9fb0cc" font-size="12.5">近（刚刚 / 我自己 / 真实）</text>
      <text x="485" y="286" text-anchor="middle" fill="#9fb0cc" font-size="12.5">远（多年后 / 他人 / 夸张假想）</text>
      <text x="292" y="314" text-anchor="middle" fill="#c8d4e8" font-size="13.5" font-weight="600">心理距离（时间 · 空间 · 关系 · 假想度） →</text>
    </svg>
  </div>
</div>

<div class="bottom-grid">
  <div class="card card-teal" style="padding:16px 20px">
    <div style="font-size:17px;font-weight:700;margin-bottom:6px">1. 🛡️ 全年龄通杀第一招：自嘲</div>
    <div style="font-size:14.5px;color:#c8d4e8;line-height:1.5">拿“一秒前犯傻的自己”开刀 → 天然 100% 安全（Benign），且零距离放大轻度破格</div>
  </div>
  <div class="card card-gold" style="padding:16px 20px">
    <div style="font-size:17px;font-weight:700;margin-bottom:6px">2. 🚀 重度题材加“夸张假想垫”</div>
    <div style="font-size:14.5px;color:#c8d4e8;line-height:1.5">写危机用“AI统治人类别在周五五点半开周会” → 假想距离拉满安全感</div>
  </div>
  <div class="card card-blue" style="padding:16px 20px">
    <div style="font-size:17px;font-weight:700;margin-bottom:6px">3. 🤖 怼死板规矩与物件，不伤弱者</div>
    <div style="font-size:14.5px;color:#c8d4e8;line-height:1.5">吐槽闹钟、智能锁断网“赛博坐牢”、职场黑话 → 破格锋利且零真实伤害</div>
  </div>
</div>
</div></body></html>
"""


L03_CARD1_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.vs-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 26px; width: 100%; }}
.sec-title {{ font-size: 22px; font-weight: 700; margin-bottom: 14px; line-height: 1.4; }}
.row-box {{
  margin-top: 12px; padding: 14px 18px; border-radius: 14px;
  background: rgba(255,255,255,0.045); border: 1px solid rgba(186,208,255,0.16);
  font-size: 16px; color: #dbe5f5; line-height: 1.58;
}}
.deadlock {{
  margin-top: 14px; padding: 14px 18px; border-radius: 14px;
  background: rgba(255,107,107,0.11); border: 1px solid rgba(255,125,125,0.45);
  font-size: 16px; color: #ffd4d4; line-height: 1.55;
}}
.bridge-bar {{
  margin-top: 24px; padding: 18px 26px; border-radius: 18px;
  background: linear-gradient(145deg, rgba(46,215,189,0.14), rgba(91,140,255,0.12));
  border: 1.5px solid rgba(46,215,189,0.55);
  font-size: 17.5px; color: #f1f7ff; line-height: 1.6;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">⚖️ 两千年旧理论死结：为什么“优越论”太刻薄、“释压论”太偏科？</div>
<div class="subtitle">Hobbes (1651)《利维坦》与 Freud (1905)《诙谐及其与无意识的关系》的贡献与各自缺失的那把锁</div>

<div class="vs-grid">
  <div class="card card-orange">
    <span class="badge b-orange">古典优越论 · Thomas Hobbes (1651)</span>
    <div class="sec-title">👑 “突然的荣耀感”（Sudden Glory）</div>
    <div class="row-box">
      <strong>核心机制：</strong>看到他人体面破功，或回望“两小时前犯傻的自己” → 瞬间产生比较优势，引爆笑声。
    </div>
    <div class="row-box">
      <strong>解释成功处：</strong>说清了为何精妙几何辅助线不笑（三角形不会出丑），而“26岁拍颈椎片医生核对出生年份”会笑。
    </div>
    <div class="deadlock">
      <strong>❌ 致命死结（缺安全锁）：</strong>街上看见老人真摔断腿，身体优越感更强，但正常人只会心疼救援，绝不会笑。
    </div>
  </div>

  <div class="card card-blue">
    <span class="badge b-blue">心理经济学释压论 · Sigmund Freud (1905)</span>
    <div class="sec-title">🎭 “节省压抑能量”（Saved Inhibition）</div>
    <div class="row-box">
      <strong>核心机制：</strong>用严密逻辑外壳骗睡脑内“道德审查官” 0.5 秒 → 平时压抑真心话的心理能量省下来化作大笑。
    </div>
    <div class="row-box">
      <strong>原著双案例：</strong>① <em>三文鱼配蛋黄酱</em>（借来的救急钱偷换成“我有钱”）；② <em>媒人漏嘴</em>（护住银餐具却抖出信用破产）。
    </div>
    <div class="deadlock">
      <strong>❌ 致命死结（偏科潜意识）：</strong>猫咪跳空进纸箱、买跑步机挂衣服等全年龄日常好梗，毫无阴暗压抑却照样爆笑。
    </div>
  </div>
</div>

<div class="bridge-bar">
  🔑 <strong>统合破局点 → McGraw &amp; Warren (2010)：</strong>霍布斯和弗洛伊德抓住了<strong>“破格 / 越界（Violation）”</strong>，却漏掉了必须同时亮起的<strong>“安全无损绿灯（Benign）”</strong>——两者取交集（<strong>破格 ∩ 安全</strong>），三大古典流派瞬间合龙。
</div>
</div></body></html>
"""

L03_CARD2_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.engine-grid {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 22px; width: 100%; }}
.e-title {{ font-size: 20.5px; font-weight: 700; margin-bottom: 10px; line-height: 1.4; }}
.e-body {{ font-size: 15.8px; color: #d6e2f5; line-height: 1.6; }}
.e-miss {{
  margin-top: 12px; padding: 10px 14px; border-radius: 12px;
  background: rgba(255,255,255,0.055); font-size: 14.8px; color: #ffe08a; line-height: 1.5;
}}
.next-unit {{
  margin-top: 24px; padding: 20px 26px; border-radius: 18px;
  background: linear-gradient(145deg, rgba(255,212,59,0.13), rgba(91,140,255,0.12));
  border: 1.5px solid rgba(255,212,59,0.65);
  display: grid; grid-template-columns: 1.05fr 1.2fr; gap: 24px; align-items: center;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">⚙️ 第一单元收官总咬合：三把认知锁 × 第二单元语言学图纸预告</div>
<div class="subtitle">HUMOR-301 Unit 1 Synthesis (L01 + L02 + L03) → Unit 2 Formal Linguistics Bridge (L04)</div>

<div class="engine-grid">
  <div class="card card-blue">
    <span class="badge b-blue">第一把锁 · L01 心智排错</span>
    <div class="e-title">🕵️ 暗中潜入假设 H₀ 翻转</div>
    <div class="e-body">铺垫诱导工作记忆偷偷脑补默认画面 H₀，包袱词迫使大脑瞬间抓出并删掉那个脑补 bug。</div>
    <div class="e-miss">⚠️ 缺了这把锁 → 变成“查清空调漏水”的普通现实排障，无反转惊喜。</div>
  </div>

  <div class="card card-teal">
    <span class="badge b-teal">第二把锁 · L02 脉冲导数</span>
    <div class="e-title">⚡ 倒 U 甜点与 ΔC ÷ Δt 剃刀</div>
    <div class="e-body">难度卡在 0.8 秒秒懂甜点区；引爆词死死钉在句尾最后一个词，把脑内小剧场留白还给听众。</div>
    <div class="e-miss">⚠️ 缺了这把锁 → 句尾多解释 5 个字或自配“哈哈哈”，分母 Δt 暴涨踩灭笑意。</div>
  </div>

  <div class="card card-orange">
    <span class="badge b-orange">第三把锁 · L03 良性冒犯</span>
    <div class="e-title">🛡️ 破格 ∩ 安全 + 距离调音</div>
    <div class="e-body">既要体面/规矩破功（红灯），又要零实质伤害（绿灯）；小糗事拉到零距离自嘲，大危机拉远假想距离。</div>
    <div class="e-miss">⚠️ 缺了这把锁 → 几何辅助线（无破格不笑）或刻薄霸凌（无安全翻车）。</div>
  </div>
</div>

<div class="next-unit">
  <div>
    <div style="font-size:18.5px;font-weight:700;color:#ffe066;margin-bottom:6px">🧐 BVT 的学术软肋：概念泛化陷阱</div>
    <div style="font-size:15.5px;color:#dbe5f5;line-height:1.58">把纯语言双关也硬叫“冒犯语言规范”，会让 BVT 退化为“事后裁判”——能打分安不安全，却没给写作者一张<strong>造梗零件组装图纸</strong>。</div>
  </div>
  <div style="border-left:1.5px solid rgba(255,212,59,0.35);padding-left:22px">
    <div style="font-size:18.5px;font-weight:700;color:#63f5df;margin-bottom:6px">📐 下一讲预告 → 第四讲 (L04) 形式语言学双璧</div>
    <div style="font-size:15.5px;color:#dbe5f5;line-height:1.58">精读 <strong>Raskin (1985) SSTH 双脚本对立</strong> 与 <strong>Attardo &amp; Raskin (1991) GTVH 六层知识资源模型</strong>（SO → LM → SI → TA → NS → LA）。</div>
  </div>
</div>
</div></body></html>
"""


def launch_browser(p):
    for ch in ("msedge", "chrome", None):
        try:
            if ch:
                return p.chromium.launch(channel=ch, headless=True)
            return p.chromium.launch(headless=True)
        except Exception:
            continue
    raise RuntimeError("No Chromium/Edge browser available for Playwright")


def render_card(browser, html_str: str, out_path: Path, width: int = 1280) -> None:
    page = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=2)
    page.set_content(html_str, wait_until="load")
    box = page.locator(".canvas").bounding_box()
    height = int(box["height"])
    page.set_viewport_size({"width": width, "height": height})
    page.locator(".canvas").screenshot(path=str(out_path))
    page.close()
    print(f"[OK] Rendered {out_path} ({width}x{height} @2x)")


L02_CARD1_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.path-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 26px; width: 100%; }}
.p-title {{ font-size: 22px; font-weight: 700; margin-bottom: 12px; line-height: 1.4; }}
.p-box {{
  margin-top: 10px; padding: 14px 18px; border-radius: 14px;
  background: rgba(255,255,255,0.045); border: 1px solid rgba(186,208,255,0.16);
  font-size: 16px; color: #dbe5f5; line-height: 1.58;
}}
.arrow-merge {{
  text-align: center; font-size: 22px; font-weight: 700; color: #63f5df;
  margin: 18px 0 14px 0; letter-spacing: 0.5px;
}}
.vmpfc-gate {{
  padding: 22px 28px; border-radius: 20px;
  background: linear-gradient(145deg, rgba(46,215,189,0.17), rgba(91,140,255,0.13));
  border: 1.8px solid rgba(46,215,189,0.78);
  display: grid; grid-template-columns: 1.15fr 1fr; gap: 26px; align-items: center;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🧠 活体大脑幽默硬件图：解谜电路与“好笑总阀门”是两套独立装置</div>
<div class="subtitle">Goel &amp; Dolan (2001, Nature Neuroscience) 事件相关 fMRI 核磁相减剥离实验</div>

<div class="path-grid">
  <div class="card card-blue">
    <span class="badge b-blue">认知解谜支路 A · 表层语音通道</span>
    <div class="p-title">🔤 语音双关（谐音梗）</div>
    <div class="p-box"><strong>激活脑区：</strong>左脑后颞下回 + 左额下回（紧邻负责发音与拼写外壳的<strong>布洛卡区</strong>）。</div>
    <div class="p-box"><strong>硬件真相：</strong>只在语言的声音表皮打了个转，未调动深层生活常识库 → 所以硬拗谐音梗天然显得单薄廉价。</div>
  </div>

  <div class="card card-gold">
    <span class="badge b-gold">认知解谜支路 B · 深层语义通道</span>
    <div class="p-title">🌐 概念与动机反转（真幽默主力）</div>
    <div class="p-box"><strong>激活脑区：</strong>双侧后颞中回（<strong>Bilateral Posterior MTG</strong>，跨界调取世界常识的核心枢纽）。</div>
    <div class="p-box"><strong>硬件真相：</strong>如“26岁拍颈椎片 → 医生转头核对挂号单出生年份”，迫使左右脑同步重整年龄与体检常识，信息落差极高。</div>
  </div>
</div>

<div class="arrow-merge">↓ 两条解谜支路汇流冲击唯一的情绪奖赏总阀门 ↓</div>

<div class="vmpfc-gate">
  <div>
    <div style="font-size:22px;font-weight:700;color:#63f5df;margin-bottom:8px">🔥 腹内侧前额叶（VmPFC · 多巴胺价值总阀门）</div>
    <div style="font-size:16px;color:#e6efff;line-height:1.62">核磁减法铁证：受试者<strong>“听懂了梗但觉得不好笑（冷笑话）”</strong>时，上面两条额颞叶解谜区照样亮，唯独 <strong>VmPFC 不亮</strong>！</div>
  </div>
  <div style="border-left:1.5px solid rgba(99,245,223,0.35);padding-left:24px;font-size:15.8px;color:#dbe5f5;line-height:1.6">
    ⚡ <strong>瞬时脉冲点火定律：</strong><br>VmPFC 像打火石，只对<strong>短时间集中猛敲的瞬时脉冲</strong>点火；多写半句解释把信号摊平到 2 秒，永远擦不出笑声火花。
  </div>
</div>
</div></body></html>
"""

L02_CARD2_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.u-grid {{ display: grid; grid-template-columns: 1.12fr 0.88fr; gap: 26px; align-items: stretch; width: 100%; }}
.sec-title {{ font-size: 21px; font-weight: 700; margin-bottom: 12px; }}
.t-step {{
  padding: 14px 18px; border-radius: 14px; margin-bottom: 12px;
  background: rgba(255,255,255,0.045); border: 1px solid rgba(186,208,255,0.16);
  font-size: 15.5px; color: #dbe5f5; line-height: 1.58;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">📈 理解难度倒 U 型曲线 × 1.5 秒脑内小剧场黄金留白</div>
<div class="subtitle">Wyer &amp; Collins (1992, Psychological Review) 理解-详述双阶段模型 · 26岁拍颈椎片四版本落点</div>

<div class="u-grid">
  <div class="card" style="padding:22px 24px">
    <div class="sec-title">🎯 第一阶段：太直白不笑，太烧脑也不笑</div>
    <svg viewBox="0 0 640 325" width="100%" height="310" style="display:block">
      <defs>
        <linearGradient id="uGrad2" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#ff9b52"/>
          <stop offset="46%" stop-color="#2ed7bd"/>
          <stop offset="100%" stop-color="#a66bff"/>
        </linearGradient>
        <linearGradient id="uArea2" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#2ed7bd" stop-opacity="0.26"/>
          <stop offset="100%" stop-color="#2ed7bd" stop-opacity="0.0"/>
        </linearGradient>
      </defs>
      <text x="18" y="22" fill="#c8d4e8" font-size="14" font-weight="600">▲ 好笑强度 (VmPFC 脉冲)</text>
      <line x1="44" y1="266" x2="612" y2="266" stroke="#5c7099" stroke-width="2"/>
      <line x1="44" y1="266" x2="44" y2="36" stroke="#5c7099" stroke-width="2"/>

      <line x1="44" y1="162" x2="608" y2="162" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="6,6" opacity="0.75"/>
      <rect x="468" y="138" width="134" height="22" rx="5" fill="#071018" fill-opacity="0.9"/>
      <text x="475" y="154" fill="#ffd43b" font-size="13" font-weight="600">VmPFC 点火阈值线</text>

      <path d="M 68 250 C 155 242, 215 84, 292 84 C 368 84, 455 238, 574 250 L 574 266 L 68 266 Z" fill="url(#uArea2)"/>
      <path d="M 68 250 C 155 242, 215 84, 292 84 C 368 84, 455 238, 574 250" fill="none" stroke="url(#uGrad2)" stroke-width="4.5" stroke-linecap="round"/>

      <rect x="152" y="38" width="284" height="32" rx="8" fill="#091a22" stroke="#2ed7bd" stroke-opacity="0.6" stroke-width="1.3"/>
      <text x="294" y="59" text-anchor="middle" fill="#63f5df" font-size="14" font-weight="700">★ 版本 D：0.8s 核对出生年份（句末剃刀）</text>
      <circle cx="292" cy="84" r="8.5" fill="#2ed7bd" stroke="#ffffff" stroke-width="2.5"/>

      <rect x="54" y="202" width="146" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="60" y="220" fill="#ffc18a" font-size="13.5" font-weight="700">版本 A (0.1s 全说破)</text>
      <circle cx="84" cy="248" r="6.5" fill="#ff9b52"/>
      <text x="54" y="289" fill="#9fb0cc" font-size="12.5">直接写“像60岁老人”</text>

      <circle cx="380" cy="176" r="6.5" fill="#ffd43b"/>
      <rect x="394" y="166" width="192" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="400" y="184" fill="#ffe066" font-size="13" font-weight="700">版本 B (后拖18字解释尾巴)</text>

      <rect x="438" y="212" width="166" height="26" rx="6" fill="#071018" fill-opacity="0.9"/>
      <text x="444" y="230" fill="#d0bfff" font-size="13.5" font-weight="700">版本 C (4.0s 医学谜语)</text>
      <circle cx="548" cy="248" r="6.5" fill="#a66bff"/>
      <text x="448" y="289" fill="#9fb0cc" font-size="12.5">C4–C6 钩椎关节骨赘</text>

      <text x="325" y="318" text-anchor="middle" fill="#c8d4e8" font-size="14" font-weight="600">读者跨过推理鸿沟所需耗时 Δt →</text>
    </svg>
  </div>

  <div class="card card-teal" style="padding:22px 24px">
    <div class="sec-title">🎬 第二阶段：句号后 1.5 秒“脑内小剧场”</div>
    <div class="t-step">
      <strong>⏱️ 0.0s → 0.8s（瞬时接通）：</strong><br>读完最后四个字<strong>“出生年份”</strong>，读者自己拼出潜台词：“完了，26岁的脖子拍出了退休老大爷的包浆感！”
    </div>
    <div class="t-step" style="border-color:rgba(46,215,189,0.55)">
      <strong>✨ 0.8s → 2.3s（黄金延展期 Elaboration）：</strong><br>句号停笔后，读者大脑自动刷出衍生画面（医生推眼镜怀疑人生的眼神、自己工位上乌龟伸脖的坐姿），<strong>笑意在此刻达到最高峰</strong>。
    </div>
    <div class="t-step" style="background:rgba(255,107,107,0.12);border-color:rgba(255,125,125,0.45);color:#ffd8d8;margin-bottom:0">
      <strong>🚫 致命打断（版本 B / 自配“哈哈哈”）：</strong><br>句尾多补一句<em>“因为他怀疑拿错老大爷片子了”</em>或<em>“哈哈哈笑死”</em>，直接抢占工作记忆带宽，把读者刚启动的脑内小剧场一脚踩灭！
    </div>
  </div>
</div>
</div></body></html>
"""


SYLLABUS_MAP_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.rule-banner {{
  margin-bottom: 22px; padding: 16px 22px; border-radius: 16px;
  background: linear-gradient(145deg, rgba(255,212,59,0.14), rgba(46,215,189,0.11));
  border: 1.5px solid rgba(255,212,59,0.65);
  display: grid; grid-template-columns: 1fr 1fr; gap: 22px;
  font-size: 15.2px; color: #eef4ff; line-height: 1.55;
}}
.u-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; width: 100%; }}
.u-head {{ font-size: 20px; font-weight: 700; margin-bottom: 12px; line-height: 1.35; }}
.lec-list {{ display: flex; flex-direction: column; gap: 9px; }}
.lec-row {{
  padding: 10px 14px; border-radius: 12px;
  background: rgba(255,255,255,0.048); border: 1px solid rgba(186,208,255,0.15);
  font-size: 14.5px; color: #dbe6f7; line-height: 1.48;
}}
.lec-id {{ font-weight: 800; color: #63f5df; margin-right: 6px; }}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🗺️ HUMOR-301 全学期 16 讲跨学科深水区课表（4 单元 × 4 讲 · 38 部一手原典）</div>
<div class="subtitle">从动物超声波笑声、临床脑损伤奇案、长剧作人物死磕、宫廷弄臣史到南加大 AI 双盲实证</div>

<div class="rule-banner">
  <div>📚 <strong>教材铁律（正面标本零 AI 伪造）：</strong>100% 采用《围城》、《是，大臣》、《洋葱新闻》、马克·吐温、王尔德、弗洛伊德原著与弱智吧原生真迹 + 1:1 微创去幽默对照。</div>
  <div style="border-left:1.5px solid rgba(255,212,59,0.4);padding-left:20px">🤖 <strong>AI 实战边界（Gorenz 2024 双盲胜出区）：</strong>禁编假第一人称故事；锁定<strong>① 寄生式顺竿爬锐评</strong>、<strong>② 冷面制度公文反讽</strong>、<strong>③ 真迹逻辑骨架 RAG 迁移</strong>。</div>
</div>

<div class="u-grid">
  <div class="card card-blue">
    <span class="badge b-blue">第一单元 · 演化、脑损伤与认知机制</span>
    <div class="u-head">🧠 笑是怎么在哺乳动物和人脑里长出来的？</div>
    <div class="lec-list">
      <div class="lec-row"><span class="lec-id">L01</span>失谐与 MIT《Inside Jokes》暗中假设排错（✅ 已结课）</div>
      <div class="lec-row"><span class="lec-id">L02</span>Panksepp 50-kHz 会笑的老鼠、右额叶“讲烂梗癖 Witzelsucht”与 fMRI 阀门</div>
      <div class="lec-row"><span class="lec-id">L03</span>0.8 秒倒 U 曲线、1.5 秒脑内小剧场与 Schmidhuber 压缩率导数</div>
      <div class="lec-row"><span class="lec-id">L04</span>霍布斯、弗洛伊德、McGraw 良性冒犯与集中营/急诊室绞刑架幽默</div>
    </div>
  </div>

  <div class="card card-gold">
    <span class="badge b-gold">第二单元 · 从单句机关到长剧作手艺</span>
    <div class="u-head">🎭 喜剧大师是怎么搭暗桥、立人物、推高潮的？</div>
    <div class="lec-list">
      <div class="lec-row"><span class="lec-id">L05</span>Raskin 双脚本重叠与 Attardo 六层语言拆解手术刀（GTVH）</div>
      <div class="lec-row"><span class="lec-id">L06</span>超越单句小机灵：柏格森机械论、人物执念盲区与荒谬升级（《围城》）</div>
      <div class="lec-row"><span class="lec-id">L07</span>回声提及反讽（Echoic Mention）、Grice 违背与汉语“弱智吧”字面短路</div>
      <div class="lec-row"><span class="lec-id">L08</span>中西舞台节奏：英美单口、传统相声“三翻四抖”与日式漫才捧逗分工</div>
    </div>
  </div>

  <div class="card card-orange">
    <span class="badge b-orange">第三单元 · 权力、社交、择偶与心理暗面</span>
    <div class="u-head">👑 走出段子，笑在真实人类社会里干什么活？</div>
    <div class="lec-list">
      <div class="lec-row"><span class="lec-id">L09</span>街头窃听 1200 次发笑（80% 无关笑话）、真假笑双神经通路与地位微政治</div>
      <div class="lec-row"><span class="lec-id">L10</span>择偶中的智力昂贵信号 × Martin 四种幽默风格（为何讨好型自嘲反致郁）</div>
      <div class="lec-row"><span class="lec-id">L11</span>巴赫金狂欢节去冕、《史记·滑稽列传》宫廷弄臣史与“讽刺消解行动悖论”</div>
      <div class="lec-row"><span class="lec-id">L12</span>Zillmann 情感处置理论（好恶乘算笑声）、圈层暗号与中西幽默水土不服</div>
    </div>
  </div>

  <div class="card card-teal">
    <span class="badge b-teal">第四单元 · 计算幽默学与 AI 实战封顶</span>
    <div class="u-head">🤖 为什么 AI 默认不好笑，怎么榨出它的真本事？</div>
    <div class="lec-list">
      <div class="lec-row"><span class="lec-id">L13</span>大模型的“右额叶失抑症”、25 老梗坍缩与无肉身编个人故事的塑料感</div>
      <div class="lec-row"><span class="lec-id">L14</span>南加大双盲实验（Gorenz 2024）：寄生锐评、《洋葱》公文体与真迹 RAG</div>
      <div class="lec-row"><span class="lec-id">L15</span>ACL 2024 计算不对称性：Unfunning 微创去幽默、遮尾猜词探针与盲测场</div>
      <div class="lec-row"><span class="lec-id">L16</span>全学期总合龙：可插拔尺度围栏（童趣 / 职场反讽 / 制度锐评）生产级封装</div>
    </div>
  </div>
</div>
</div></body></html>
"""


def main() -> None:
    with sync_playwright() as p:
        browser = launch_browser(p)
        try:
            render_card(browser, L01_HTML, ASSETS_DIR / "L01_suls_vs_inside_jokes.png")
            render_card(browser, SYLLABUS_MAP_HTML, ASSETS_DIR / "HUMOR301_16_lecture_syllabus_map.png", width=1456)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
