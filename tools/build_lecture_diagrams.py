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


TYPES_ENGINE_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.core-engine {{
  padding: 20px 26px; border-radius: 18px; margin-bottom: 22px;
  background: linear-gradient(145deg, rgba(46,215,189,0.16), rgba(91,140,255,0.13));
  border: 1.8px solid rgba(46,215,189,0.72);
}}
.core-steps {{
  display: grid; grid-template-columns: 1fr 34px 1fr 34px 1.08fr;
  align-items: center; gap: 10px; margin-top: 12px;
}}
.c-step {{
  padding: 12px 16px; border-radius: 13px; background: rgba(7,16,24,0.72);
  border: 1px solid rgba(186,208,255,0.22); font-size: 15px; line-height: 1.5; color: #e8f0ff;
}}
.c-arr {{ text-align: center; font-size: 22px; font-weight: 800; color: #63f5df; }}
.t-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; width: 100%; }}
.t-card {{
  padding: 16px 18px; border-radius: 16px;
  background: rgba(255,255,255,0.052); border: 1.3px solid rgba(186,208,255,0.2);
  display: flex; flex-direction: column; gap: 8px;
}}
.t-head {{ font-size: 17.5px; font-weight: 700; color: #ffffff; line-height: 1.35; }}
.t-layer {{ font-size: 13.8px; color: #9ec0ff; font-weight: 600; line-height: 1.45; }}
.t-desc {{ font-size: 13.8px; color: #d5e1f5; line-height: 1.5; }}
.t-ai {{
  margin-top: auto; padding-top: 8px; border-top: 1px solid rgba(186,208,255,0.14);
  font-size: 13px; color: #ffe082; line-height: 1.45;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🧩 幽默的统一底层与八大分型：同一台总发动机，插在 8 个不同插座上</div>
<div class="subtitle">整合 Friston 大脑预测编码 × Willibald Ruch 3WD 实证分类 × Buijzen 41 种喜剧技法 × AI 工程路由策略</div>

<div class="core-engine">
  <div style="font-size:20px;font-weight:700;color:#63f5df">⚙️ 所有好笑的事共用的「底层总发动机」（三步同时踩中才通电发笑）</div>
  <div class="core-steps">
    <div class="c-step"><strong>1. 先让你当真（建预测）</strong><br>大脑顺着平时经验，自动预测“接下来肯定按常规走”。</div>
    <div class="c-arr">→</div>
    <div class="c-step"><strong>2. 突然塌方但没人真受伤</strong><br>常规瞬间塌了，同时安全信号亮绿灯：“没事，这是在玩”。</div>
    <div class="c-arr">→</div>
    <div class="c-step"><strong>3. 半秒内省力松一口气</strong><br>桂枝雀“紧绷突然松开”（0.8 秒内误差清零，撞开 VmPFC 阀门）。</div>
  </div>
</div>

<div class="t-grid">
  <div class="t-card" style="border-color:rgba(91,140,255,0.55)">
    <div class="t-head">1. 🔤 字面较真与双关</div>
    <div class="t-layer">拆：词句套话的习惯意思</div>
    <div class="t-desc">冻住客套话比喻，只按字面较真算账（弱智吧“没耐心是不是不用等” / 大喜利）。</div>
    <div class="t-ai">🤖 AI 工程：禁硬凑烂谐音；专挑公文客服套话做字面条件反问。</div>
  </div>

  <div class="t-card" style="border-color:rgba(91,140,255,0.55)">
    <div class="t-head">2. 🪤 误导反转包袱</div>
    <div class="t-layer">拆：你自己脑补的故事情节</div>
    <div class="t-desc">前半句故意留白哄你脑补画面 A，最后四字翻出真相 B（马克·吐温戒烟上千次）。</div>
    <div class="t-ai">🤖 AI 工程：禁顺写；必须包袱先行倒推 + 前半句封锁同维词。</div>
  </div>

  <div class="t-card" style="border-color:rgba(255,212,59,0.6)">
    <div class="t-head">3. ⚖️ 高低地位跷跷板</div>
    <div class="t-layer">拆：谁高贵谁卑微的身份架子</div>
    <div class="t-desc">Keith Johnstone 核心法则：高地位者端架子突然露怯，或小人物一句话反将一军。</div>
    <div class="t-ai">🤖 AI 工程：先标双方地位分(1~10)，专拿实在细节戳破高地位排场。</div>
  </div>

  <div class="t-card" style="border-color:rgba(255,212,59,0.6)">
    <div class="t-head">4. 🎭 人物盲区死磕升级</div>
    <div class="t-layer">拆：正常人早该认怂的底线</div>
    <div class="t-desc">角色拿 100% 严肃道德感死磕荒唐事，绝不认怂一路加码（《围城》买假文凭讲信用）。</div>
    <div class="t-ai">🤖 AI 工程：加装“绝不认怂执念锁”，分三阶把荒谬一步步推高。</div>
  </div>

  <div class="t-card" style="border-color:rgba(46,215,189,0.75)">
    <div class="t-head">5. 📜 冷面官腔反讽恶搞</div>
    <div class="t-layer">拆：权威公文口号的庄严感</div>
    <div class="t-desc">零脏字，用庄严通报/悼词装自私烂事，或原话复读打脸（《洋葱新闻》《是，首相》）。</div>
    <div class="t-ai">🤖 AI 最强王牌：南加大双盲实测此赛道直接打平人类职业作家。</div>
  </div>

  <div class="t-card" style="border-color:rgba(255,155,82,0.65)">
    <div class="t-head">6. 🤪 无厘头超现实</div>
    <div class="t-layer">直接拔掉：现实因果律插座</div>
    <div class="t-desc">Ruch 3WD 证实无需讲通逻辑！生死关头一脸凝重掏出吹风机谈发型（周星驰/蒙提派森）。</div>
    <div class="t-ai">🤖 AI 工程：禁随机吐乱码；锁死“100% 严肃表情 + 置换单一跨界道具”。</div>
  </div>

  <div class="t-card" style="border-color:rgba(255,155,82,0.65)">
    <div class="t-head">7. 🩹 真痛点自嘲与黑幽默</div>
    <div class="t-layer">拆：体面禁忌与恐惧压迫</div>
    <div class="t-desc">Vorhaus“喜剧=真相+痛苦”；轻伤拉近自嘲，绝境拉远当心理防弹衣（急诊室/集中营）。</div>
    <div class="t-ai">🤖 AI 工程：禁无肉身编假惨事；必须吃用户真痛点 + 守健康自嘲线。</div>
  </div>

  <div class="t-card" style="border-color:rgba(46,215,189,0.75)">
    <div class="t-head">8. 🌐 肢体小丑与网络模因</div>
    <div class="t-layer">拆：动作控制与社交距离墙</div>
    <div class="t-desc">勒考克小丑坦白搞砸的笨拙（The Flop）；网上留出填空槽位触发全网接龙二创。</div>
    <div class="t-ai">🤖 AI 高胜率：主攻寄生式 4~8 字神评（如“赛博坐牢”）与填空热梗。</div>
  </div>
</div>
</div></body></html>
"""

SYLLABUS_20_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.mod-stack {{ display: flex; flex-direction: column; gap: 15px; width: 100%; }}
.mod-card {{
  padding: 16px 22px; border-radius: 18px;
  background: rgba(255,255,255,0.05); border: 1.5px solid rgba(186,208,255,0.22);
}}
.mod-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }}
.mod-title {{ font-size: 19.5px; font-weight: 700; color: #ffffff; }}
.mod-gear {{
  font-size: 13.5px; font-weight: 700; padding: 4px 12px; border-radius: 999px;
  background: rgba(46,215,189,0.18); color: #63f5df; border: 1px solid rgba(46,215,189,0.45);
}}
.lec-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.l-box {{
  padding: 11px 13px; border-radius: 12px;
  background: rgba(7,16,24,0.68); border: 1px solid rgba(186,208,255,0.15);
  font-size: 13.6px; color: #dce7f7; line-height: 1.48;
}}
.l-num {{ font-weight: 800; color: #ffd43b; margin-right: 5px; }}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🏗️ HUMOR-301 人与 AI 共学 20 讲全景工程课表（51 部文献与全球实战教材）</div>
<div class="subtitle">人每学透一块脑科学、喜剧培训手艺与传播学，AI 同步往引擎里装齐一块工程零件</div>

<div class="mod-stack">
  <div class="mod-card" style="border-color:rgba(91,140,255,0.65)">
    <div class="mod-top">
      <div class="mod-title">🧬 第一模块（L01–L04）｜大脑硬件与统一总引擎：笑这台机器是怎么长出来的？</div>
      <div class="mod-gear">🤖 AI 装入：预测留白锁 + 烂梗刹车片 + 0.8s 句末剃刀 + 距离调音器</div>
    </div>
    <div class="lec-4">
      <div class="l-box"><span class="l-num">L01</span>康德、Suls 与 MIT《Inside Jokes》暗中假设排错（✅ 已结课）</div>
      <div class="l-box"><span class="l-num">L02</span>50-kHz 会笑的老鼠、Dunbar 内啡肽止痛与右额叶“讲烂梗病”三大奇案</div>
      <div class="l-box"><span class="l-num">L03</span>日本落语《紧张与缓和》、倒 U 曲线、1.5 秒脑内小剧场与压缩率公式</div>
      <div class="l-box"><span class="l-num">L04</span>霍布斯、弗洛伊德、“真相+痛苦”、良性冒犯与生死线上的黑色幽默</div>
    </div>
  </div>

  <div class="mod-card" style="border-color:rgba(255,212,59,0.68)">
    <div class="mod-top">
      <div class="mod-title">🗂️ 第二模块（L05–L08）｜八大幽默类型全解剖：不同路数各自拆哪层规矩？</div>
      <div class="mod-gear">🤖 AI 装入：八大幽默类型全谱系路由器 + 地位标尺 + 死磕升级锁</div>
    </div>
    <div class="lec-4">
      <div class="l-box"><span class="l-num">L05</span>GTVH 六层语言零件表、汉语“弱智吧”套话字面短路与日本“大喜利”</div>
      <div class="l-box"><span class="l-num">L06</span>Keith Johnstone 高低地位跷跷板与《围城》式人物盲区死磕升级</div>
      <div class="l-box"><span class="l-num">L07</span>回声提及反讽（原话复读打脸）vs 周星驰/蒙提派森“无厘头不消解幽默”</div>
      <div class="l-box"><span class="l-num">L08</span>卓别林视觉喜剧、勒考克红鼻子小丑“搞砸坦诚学”与视听喜剧 41 招</div>
    </div>
  </div>

  <div class="mod-card" style="border-color:rgba(255,155,82,0.68)">
    <div class="mod-top">
      <div class="mod-title">🎤 第三模块（L09–L12）｜人类喜剧演员怎么练？全球脱口秀与曲艺培训手册拆解</div>
      <div class="mod-gear">🤖 AI 装入：态度演出来(Act-Out) + 中文读稿会追打 + 11滤镜 + 即兴接梗</div>
    </div>
    <div class="lec-4">
      <div class="l-box"><span class="l-num">L09</span>英美单口三大圣经：Judy Carter 怪/怕/难/蠢四态度与 Greg Dean 连接器</div>
      <div class="l-box"><span class="l-num">L10</span>《李诞工作手册》、单立人讲义口语逐字稿与传统相声“铺平垫稳三翻四抖”</div>
      <div class="l-box"><span class="l-num">L11</span>晚间秀量产流水线：Toplyn 双把手倒推算法与《洋葱新闻》11 道滤镜</div>
      <div class="l-box"><span class="l-num">L12</span>无剧本 1 秒接梗：Second City“Yes, And”、日式漫才捧逗与现场现挂</div>
    </div>
  </div>

  <div class="mod-card" style="border-color:rgba(182,128,255,0.65)">
    <div class="mod-top">
      <div class="mod-title">📡 第四模块（L13–L16）｜传播学、网络热梗（Meme）与权力：笑声怎么疯传与翻车？</div>
      <div class="mod-gear">🤖 AI 装入：健康自嘲网 + 观点说服尾钩 + 模因填空槽 + 公关防雷矩阵</div>
    </div>
    <div class="lec-4">
      <div class="l-box"><span class="l-num">L13</span>街头 1200 次发笑实证、择偶智力信号与 Martin 四风格（讨好自嘲致郁）</div>
      <div class="l-box"><span class="l-num">L14</span>《史记·滑稽列传》弄臣顺竿爬谏言 × Nabi 传播学“幽默说服双刃剑”</div>
      <div class="l-box"><span class="l-num">L15</span>MIT 模因学（Shifman）与《疯传》高唤醒实证：4 字神评怎么裂变全网</div>
      <div class="l-box"><span class="l-num">L16</span>Zillmann 情感处置理论（好恶乘算笑声）、高低语境与品牌玩梗翻车尸检</div>
    </div>
  </div>

  <div class="mod-card" style="border-color:rgba(46,215,189,0.8)">
    <div class="mod-top">
      <div class="mod-title">🤖 第五模块（L17–L20）｜把幽默彻底拆成大模型工程：从真迹 RAG 到 DPO 微调封顶</div>
      <div class="mod-gear">🤖 AI 终极合龙：真迹 RAG + 多智能体虚拟读稿室 + DPO 训练集 + 分级围栏</div>
    </div>
    <div class="lec-4">
      <div class="l-box"><span class="l-num">L17</span>大模型幽默残障诊断书：25 老梗坍缩、RLHF 讨好税与无肉身编故事塑料味</div>
      <div class="l-box"><span class="l-num">L18</span>南加大双盲胜出三赛道（寄生锐评/制度冷讽）与人类真迹骨架库 RAG</div>
      <div class="l-box"><span class="l-num">L19</span>多智能体虚拟读稿室：多流派并发起草 + 遮尾猜词探针 + 去幽默落差淘汰</div>
      <div class="l-box"><span class="l-num">L20</span>构造高纯度正负消融 DPO 偏好对齐数据集 + 三档可插拔尺度围栏毕业联调</div>
    </div>
  </div>
</div>
</div></body></html>
"""


BOOK_8_WAYS_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.switch-bar {{
  padding: 20px 26px; border-radius: 18px; margin-bottom: 22px;
  background: linear-gradient(145deg, rgba(46,215,189,0.15), rgba(91,140,255,0.12));
  border: 1.8px solid rgba(46,215,189,0.68);
}}
.sw-row {{
  display: grid; grid-template-columns: 1fr 34px 1fr 34px 1.08fr;
  align-items: center; gap: 10px; margin-top: 12px;
}}
.sw-step {{
  padding: 12px 16px; border-radius: 13px; background: rgba(7,16,24,0.72);
  border: 1px solid rgba(186,208,255,0.22); font-size: 15px; line-height: 1.52; color: #ebf2ff;
}}
.sw-arr {{ text-align: center; font-size: 22px; font-weight: 800; color: #63f5df; }}
.w-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; width: 100%; }}
.w-card {{
  padding: 17px 19px; border-radius: 16px;
  background: rgba(255,255,255,0.052); border: 1.3px solid rgba(186,208,255,0.2);
  display: flex; flex-direction: column; gap: 9px;
}}
.w-head {{ font-size: 17px; font-weight: 700; color: #ffffff; line-height: 1.38; }}
.w-body {{ font-size: 14.2px; color: #d8e4f7; line-height: 1.55; }}
.w-ex {{
  margin-top: auto; padding-top: 9px; border-top: 1px solid rgba(186,208,255,0.14);
  font-size: 13.2px; color: #ffe082; line-height: 1.48;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🧭 好笑的事有那么多种，底下到底有没有共同点？</div>
<div class="subtitle">《人为什么会笑》开篇导览 · 触发发笑的三个共同步骤，以及八种完全不同的打破常规方式</div>

<div class="switch-bar">
  <div style="font-size:19px;font-weight:700;color:#63f5df">💡 放到大脑里看，所有发笑其实都踩中了这三个步骤：</div>
  <div class="sw-row">
    <div class="sw-step"><strong>1. 🧠 先顺着平时经验当真了</strong><br>你脑子里默认接下来肯定会按平时的常规发展。</div>
    <div class="sw-arr">→</div>
    <div class="sw-step"><strong>2. ⚡ 突然没按常规走，但没人真出事</strong><br>一下偏离了预想，同时你马上看出来大家只是在开玩笑。</div>
    <div class="sw-arr">→</div>
    <div class="sw-step"><strong>3. 😮‍💨 半秒钟反应过来，一口气松开</strong><br>要是有人慢吞吞给你解释三秒钟，这口气散慢了就笑不出了。</div>
  </div>
</div>

<div class="w-grid">
  <div class="w-card" style="border-color:rgba(91,140,255,0.55)">
    <div class="w-head">1. 🔤 只认字面，跟套话较真</div>
    <div class="w-body">平时别人说句客套话大家都听个大概，有人偏要按字面意思跟你算账，让客套话一下子接不住。</div>
    <div class="w-ex">📞 弱智吧：“客服说请耐心等待，没耐心是不是不用等了？”</div>
  </div>

  <div class="w-card" style="border-color:rgba(91,140,255,0.55)">
    <div class="w-head">2. 🪤 话留一半，等你自己想歪</div>
    <div class="w-body">前半句没撒谎，只是故意省掉最关键的前提让你顺着习惯想偏，到最后几个字再把实话补齐。</div>
    <div class="w-ex">🚬 马克·吐温：“戒烟最容易了，我起码戒过上千次。”</div>
  </div>

  <div class="w-card" style="border-color:rgba(255,212,59,0.6)">
    <div class="w-head">3. 👑 有身份的人出丑与高低反转</div>
    <div class="w-body">平时很讲派头的大人物突然绊了一跤，或者小人物老老实实顺着领导荒唐话往下算账，让领导下不来台。</div>
    <div class="w-ex">🎭 约翰斯顿即兴表演课、《史记·滑稽列传》优孟。</div>
  </div>

  <div class="w-card" style="border-color:rgba(255,212,59,0.6)">
    <div class="w-head">4. 🎩 为面子死扛，认真干荒唐事</div>
    <div class="w-body">不靠句尾藏谜底，靠人物不肯认输。明明两个人都在造假，谈起生意来却都在讲诚信和道德。</div>
    <div class="w-ex">📜 钱钟书《围城》买假文凭讨价还价、情景喜剧。</div>
  </div>

  <div class="w-card" style="border-color:rgba(46,215,189,0.72)">
    <div class="w-head">5. 📋 借正经公文说小事与原话复读</div>
    <div class="w-body">一句重话不说，拿讣告或官方通报的严肃格式去装不起眼的日常拖延，或把对方吹过的牛原样贴出来。</div>
    <div class="w-ex">📰 《洋葱新闻》：“等忙完就开始健身，享年七十八岁。”</div>
  </div>

  <div class="w-card" style="border-color:rgba(255,155,82,0.65)">
    <div class="w-head">6. 🤪 压根不打算圆逻辑的无厘头</div>
    <div class="w-body">心理学测试证实这一类笑料不需要讲通道理。只要演的人自己一脸严肃当真，毫无逻辑观众也开心。</div>
    <div class="w-ex">🎬 周星驰《国产凌凌漆》吹风机、《蒙提·派森》傻步部。</div>
  </div>

  <div class="w-card" style="border-color:rgba(255,155,82,0.65)">
    <div class="w-head">7. 🩹 拿真疼的地方开涮与苦中作乐</div>
    <div class="w-body">“实话加上疼”：办了蠢事大方拿自己开句玩笑最没负担。到了医院急诊室生死线上，黑玩笑帮人撑住别垮。</div>
    <div class="w-ex">🚑 沃豪斯《喜剧工具箱》、弗洛伊德《三文鱼配蛋黄酱》。</div>
  </div>

  <div class="w-card" style="border-color:rgba(46,215,189,0.72)">
    <div class="w-head">8. 🤡 藏不住的笨拙与网上改词接龙</div>
    <div class="w-body">想耍帅搞砸之后不掩饰，老老实实看着观众发呆。放到网上就是四个字或一张图，大家换个词接着套用。</div>
    <div class="w-ex">📱 卓别林、勒考克红鼻子小丑课、热评“赛博坐牢”。</div>
  </div>
</div>
</div></body></html>
"""

BOOK_16_CH_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.vol-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; width: 100%; }}
.v-title {{ font-size: 20px; font-weight: 700; margin-bottom: 12px; color: #ffffff; line-height: 1.38; }}
.ch-list {{ display: flex; flex-direction: column; gap: 9px; }}
.ch-item {{
  padding: 11px 14px; border-radius: 12px;
  background: rgba(7,16,24,0.66); border: 1px solid rgba(186,208,255,0.16);
  font-size: 14.3px; color: #dde7f7; line-height: 1.5;
}}
.ch-no {{ font-weight: 800; color: #63f5df; margin-right: 6px; }}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">📖 《人为什么会笑》四卷十六章全书目录</div>
<div class="subtitle">从老鼠的超声波笑声、神经科古怪病例、职业喜剧人的内部训练册，一直聊到皇宫弄臣与今天的热梗</div>

<div class="vol-grid">
  <div class="card card-blue">
    <span class="badge b-blue">第一卷 · 身体与大脑里的笑</span>
    <div class="v-title">🧠 这件怪事是怎么在动物和人脑里长出来的？</div>
    <div class="ch-list">
      <div class="ch-item"><span class="ch-no">🕵️ 第 1 章</span>被自己骗到才好笑：空调漏水、侦探破案与《Inside Jokes》（✅ 已讲）</div>
      <div class="ch-item"><span class="ch-no">🐁 第 2 章</span>怕痒的老鼠、止痛的内啡肽，与停不下来讲冷笑话的脑瘤病人</div>
      <div class="ch-item"><span class="ch-no">⏱️ 第 3 章</span>紧绷与松开的那半秒钟：落语大师桂枝雀、倒 U 曲线与句后留白</div>
      <div class="ch-item"><span class="ch-no">🛡️ 第 4 章</span>实话、痛处与安全线：从弗洛伊德、良性冒犯到急诊室里的黑色玩笑</div>
    </div>
  </div>

  <div class="card card-gold">
    <span class="badge b-gold">第二卷 · 好笑的八种路数</span>
    <div class="v-title">🎭 喜剧大师们各自挑哪根筋下手？</div>
    <div class="ch-list">
      <div class="ch-item"><span class="ch-no">🧩 第 5 章</span>只认字面意思的人：笑话的六层零件、汉字歧义与“弱智吧”</div>
      <div class="ch-item"><span class="ch-no">🪑 第 6 章</span>身份高低与不肯认输：《围城》和情景喜剧为什么能连笑半小时？</div>
      <div class="ch-item"><span class="ch-no">🪞 第 7 章</span>不带脏字的原话复读讽刺，与周星驰、《蒙提·派森》的无厘头</div>
      <div class="ch-item"><span class="ch-no">🔴 第 8 章</span>手脚失控的笨拙与红鼻子小丑的坦诚：不说话怎么逗乐全世界？</div>
    </div>
  </div>

  <div class="card card-orange">
    <span class="badge b-orange">第三卷 · 职业喜剧人的后台手艺</span>
    <div class="v-title">🎤 幽默感是天生的，还是练出来的？</div>
    <div class="ch-list">
      <div class="ch-item"><span class="ch-no">📝 第 9 章</span>把日常烦心事改成段子：欧美单口喜剧夜校是怎么教新手的？</div>
      <div class="ch-item"><span class="ch-no">🏮 第 10 章</span>中文口语的气口与曲艺老手艺：从相声“三翻四抖”到脱口秀读稿会</div>
      <div class="ch-item"><span class="ch-no">🗞️ 第 11 章</span>每天交出五十条新梗的编辑部：晚间秀和《洋葱新闻》怎么量产笑料？</div>
      <div class="ch-item"><span class="ch-no">⚡ 第 12 章</span>没剧本怎么一秒接住话茬：即兴剧团、日式漫才与台上现挂</div>
    </div>
  </div>

  <div class="card card-teal">
    <span class="badge b-teal">第四卷 · 走出剧场之后</span>
    <div class="v-title">🌍 笑声在人情、权力与网络里干什么活？</div>
    <div class="ch-list">
      <div class="ch-item"><span class="ch-no">👂 第 13 章</span>街头偷录的一千两百次笑声：真假笑怎么分，为何讨好型自嘲反致郁？</div>
      <div class="ch-item"><span class="ch-no">🏯 第 14 章</span>皇宫里保命的玩笑（《史记·滑稽列传》），与搞笑演讲被当耳旁风的代价</div>
      <div class="ch-item"><span class="ch-no">🌐 第 15 章</span>一句热梗是怎么传遍全网的，大公司玩梗为什么十次有八次翻车？</div>
      <div class="ch-item"><span class="ch-no">🤖 第 16 章</span>【全书尾声】没有身体的机器，有一天真能懂幽默吗？</div>
    </div>
  </div>
</div>
</div></body></html>
"""


L02_BOOK_CARD1_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.evo-grid {{ display: grid; grid-template-columns: 1fr 1.06fr; gap: 24px; width: 100%; align-items: stretch; }}
.sec-h {{ font-size: 21.5px; font-weight: 700; margin-bottom: 14px; color: #ffffff; line-height: 1.38; }}
.sub-box {{
  padding: 14px 18px; border-radius: 14px; margin-bottom: 12px;
  background: rgba(7,16,24,0.68); border: 1px solid rgba(186,208,255,0.18);
  font-size: 15.2px; color: #e2ecfb; line-height: 1.58;
}}
.freq-compare {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 12px; }}
.freq-pill {{
  padding: 13px 15px; border-radius: 14px; font-size: 14.5px; line-height: 1.52;
}}
.bar-group {{ margin-top: 14px; display: flex; flex-direction: column; gap: 13px; }}
.b-item {{ background: rgba(7,16,24,0.68); border: 1px solid rgba(186,208,255,0.16); border-radius: 13px; padding: 12px 16px; }}
.b-top {{ display: flex; justify-content: space-between; font-size: 14.8px; font-weight: 700; margin-bottom: 8px; color: #eef4ff; }}
.b-track {{ width: 100%; height: 16px; background: rgba(255,255,255,0.08); border-radius: 999px; overflow: hidden; }}
.b-fill {{ height: 100%; border-radius: 999px; }}
.bottom-banner {{
  margin-top: 20px; padding: 16px 24px; border-radius: 16px;
  background: rgba(255,255,255,0.048); border: 1px solid rgba(186,208,255,0.2);
  font-size: 15.5px; color: #dce7f9; line-height: 1.58;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🐁 人类还没学会说话，笑声就已经干了两件大事</div>
<div class="subtitle">Panksepp &amp; Burgdorf (2003) 大鼠超声波挠痒实验 × Robin Dunbar (2012) 剧场大笑内啡肽抗痛实验</div>

<div class="evo-grid">
  <div class="card card-blue">
    <span class="badge b-blue">第一层演化 · 几千万年前的哺乳动物</span>
    <div class="sec-h">📻 打闹摔跤时的“安全对讲机”</div>

    <div class="freq-compare">
      <div class="freq-pill" style="background:rgba(255,107,107,0.13);border:1px solid rgba(255,125,125,0.42);color:#ffdada">
        <strong>🚨 22-kHz 长低频声</strong><br>闻到猫尿味或受惊吓时的求救警报，同伴立刻躲藏。
      </div>
      <div class="freq-pill" style="background:rgba(46,215,189,0.15);border:1px solid rgba(46,215,189,0.55);color:#d7fff8">
        <strong>😂 50-kHz 短促啾鸣</strong><br>被挠后颈与肚皮时炸开（超人耳 20-kHz 上限，需超声波麦录）。
      </div>
    </div>

    <div class="sub-box">
      <strong>🏃 怎么证明大鼠真是开心？</strong><br>实验员一停手，大鼠非但不躲进角落，反而一路小跑追着实验员的手指蹭，主动讨着继续挠。
    </div>

    <div class="sub-box" style="margin-bottom:0">
      <strong>🧠 老零件的新用途：</strong><br>这套发声开关长在古老的皮层下<strong>玩耍回路（PLAY）与中脑导水管周围灰质</strong>里。后来人类演化出语言反转，直接借用了这只老喇叭。
    </div>
  </div>

  <div class="card card-teal">
    <span class="badge b-teal">第二层演化 · 150 人的古人类熟人部落</span>
    <div class="sec-h">🧊 隔空多人同时“抓虱子”的止痛剂</div>

    <div class="sub-box">
      <strong>😮‍💨 为什么人类大笑这么累？</strong><br>猴子靠一对一抓虱子分泌<strong>内啡肽</strong>拉近感情，但 150 人部落抓不过来。人类靠横膈膜剧烈抽动大笑，几分钟就给整桌人同时发一遍内啡肽。
    </div>

    <div style="font-size:14.6px;color:#b8cae8;font-weight:600;margin-top:4px">
      ❄️ 牛津大学 −16°C 冰镇酒套与加压袖带实测（观看 15 分钟前后的抗痛耐受变化）：
    </div>

    <div class="bar-group">
      <div class="b-item" style="border-color:rgba(46,215,189,0.55)">
        <div class="b-top">
          <span>😂 结伴看喜剧并真笑到腹肌抽动（剧场 / 喜剧片）</span>
          <span style="color:#63f5df">抗痛时间 +10% ▲</span>
        </div>
        <div class="b-track"><div class="b-fill" style="width:88%;background:linear-gradient(90deg,#2ed7bd,#5b8cff)"></div></div>
      </div>

      <div class="b-item">
        <div class="b-top">
          <span>🙂 看暖心视频觉得心情愉快，但只有礼貌微笑没真笑</span>
          <span style="color:#ffe066">几乎无变化 (~0%)</span>
        </div>
        <div class="b-track"><div class="b-fill" style="width:14%;background:#ffd43b"></div></div>
      </div>

      <div class="b-item" style="margin-bottom:0">
        <div class="b-top">
          <span>😐 看高尔夫教学片、自然风光或严肃话剧对照组</span>
          <span style="color:#9fb0cc">略降或不变 (−1% ~ 0%)</span>
        </div>
        <div class="b-track"><div class="b-fill" style="width:8%;background:#6c7e9c"></div></div>
      </div>
    </div>
  </div>
</div>

<div class="bottom-banner">
  💡 <strong>顺手解释了两个日常体验：</strong> ① 自己挠自己不笑，因为小脑提前算准了手指路线，毫无意外偷袭感。 ② 一个人关屋里看喜剧片发笑次数只有结伴看的约 1/30，因为笑声原本就是发给同伴听的社交广播。
</div>
</div></body></html>
"""


L02_BOOK_CARD2_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.cases-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; width: 100%; }}
.c-title {{ font-size: 19.5px; font-weight: 700; margin-bottom: 10px; color: #ffffff; line-height: 1.38; }}
.c-line {{ font-size: 14.6px; color: #dde7f8; line-height: 1.56; margin-bottom: 9px; }}
.c-proof {{
  margin-top: auto; padding: 10px 13px; border-radius: 12px;
  background: rgba(7,16,24,0.72); border: 1px solid rgba(186,208,255,0.18);
  font-size: 13.8px; color: #ffe082; line-height: 1.5;
}}
.fmri-wrap {{
  margin-top: 22px; padding: 22px 26px; border-radius: 20px;
  background: linear-gradient(145deg, rgba(91,140,255,0.13), rgba(46,215,189,0.13));
  border: 1.6px solid rgba(46,215,189,0.68);
}}
.fmri-flow {{
  display: grid; grid-template-columns: 1fr 42px 1.08fr; gap: 14px; align-items: center; margin-top: 14px;
}}
.in-stack {{ display: flex; flex-direction: column; gap: 12px; }}
.in-card {{
  padding: 13px 17px; border-radius: 14px; background: rgba(7,16,24,0.78);
  border: 1px solid rgba(186,208,255,0.22); font-size: 14.6px; line-height: 1.54; color: #e4edfc;
}}
.vmpfc-box {{
  padding: 18px 22px; border-radius: 16px; background: rgba(7,16,24,0.84);
  border: 1.8px solid rgba(46,215,189,0.82); font-size: 15.2px; line-height: 1.6; color: #eef6ff;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🏥 神经科三桩奇案与核磁共振：把“笑”拆成四个独立脑区</div>
<div class="subtitle">Wild (2003) · Shammi &amp; Stuss (1999) · Granadillo &amp; Mendez (2016) 临床病例 × Goel &amp; Dolan (2001) fMRI</div>

<div class="cases-3">
  <div class="card card-orange" style="display:flex;flex-direction:column">
    <span class="badge b-orange">奇案 1 · 下丘脑错构瘤 (Wild 2003)</span>
    <div class="c-title">⚙️ 痴笑性癫痫：狂笑却毫无笑意</div>
    <div class="c-line">肿瘤或微电流碰触下丘脑—脑干通路，病人突然爆发洪亮逼真的哈哈大笑。</div>
    <div class="c-line">神志清醒的病人事后说：<strong>“心里半点不快乐，反而很害怕，像脸和胸口被外人按了开关。”</strong></div>
    <div class="c-proof">🔍 拆出零件 ①：<strong>发笑肌肉马达</strong>与“觉得好笑”完全分开。</div>
  </div>

  <div class="card card-blue" style="display:flex;flex-direction:column">
    <span class="badge b-blue">奇案 2 · 右前额叶极区受损 (1999)</span>
    <div class="c-title">🧩 幽默失认：逻辑正常却不懂包袱</div>
    <div class="c-line">病人词汇量与字面推理题全部正常，唯独在“给笑话选结尾”测试里彻底抓瞎。</div>
    <div class="c-line">他们总挑“付钱回家”的普通结尾，或“突然栽进鱼缸”的无关联胡闹结尾。</div>
    <div class="c-proof">🔍 拆出零件 ②：左脑只认字面，<strong>把反转扣回前文</strong>靠右前额叶装配。</div>
  </div>

  <div class="card card-gold" style="display:flex;flex-direction:column">
    <span class="badge b-gold">奇案 3 · 右眼眶额叶受损 (2016)</span>
    <div class="c-title">🤪 诙谐癖 (Witzelsucht)：烂梗成瘾</div>
    <div class="c-line">凌晨三点摇醒妻子讲小学生水平的同音冷双关，自己拍腿狂笑；严肃查房也不停插嘴抖烂谐音。</div>
    <div class="c-line">反过来医生给他讲精妙的故事笑话，他却一脸木然没反应。</div>
    <div class="c-proof">🔍 拆出零件 ③：眼眶额叶是<strong>“烂梗刹车片”</strong>，坏掉后五分钱同音字直冲快感区。</div>
  </div>
</div>

<div class="fmri-wrap">
  <div style="font-size:20px;font-weight:700;color:#63f5df">
    🧠 Goel &amp; Dolan (2001, Nature Neuroscience) 健康人脑核磁共振两步相减结果：
  </div>
  <div class="fmri-flow">
    <div class="in-stack">
      <div class="in-card" style="border-color:rgba(91,140,255,0.55)">
        <strong>🔤 支路 A · 表层语音双关</strong>（例：“太虾/瞎了”）<br>
        只点亮<strong>左后颞下回 + 左额下回</strong>（发音外壳比对），没真意思就会被刹车片拦下。
      </div>
      <div class="in-card" style="border-color:rgba(255,212,59,0.6)">
        <strong>💡 支路 B · 深层语义反转</strong>（例：弱智吧“没耐心不用等” / 王尔德送客）<br>
        点亮<strong>双侧后颞中回</strong>，调动生活常识库，刺破客套话背后的真矛盾。
      </div>
    </div>

    <div style="text-align:center;font-size:28px;font-weight:800;color:#63f5df">→</div>

    <div class="vmpfc-box">
      <div style="font-size:18px;font-weight:700;color:#63f5df;margin-bottom:8px">
        🔥 零件 ④ · 腹内侧前额叶（VmPFC）奖赏总阀门
      </div>
      • <strong>光“听懂梗”绝不发笑：</strong>听懂冷笑话时左边两条解谜区照常亮灯，但 VmPFC 一片漆黑。<br>
      • <strong>真好笑才开闸：</strong>只有过掉烂梗刹车片、半秒内翻出真反转时，两条路才汇合撞开 VmPFC 发放多巴胺快感（好笑打分越高，信号越强）。
    </div>
  </div>
</div>
</div></body></html>
"""


L03_BOOK_CARD1_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.u-two {{ display: grid; grid-template-columns: 1.08fr 0.92fr; gap: 24px; width: 100%; align-items: stretch; }}
.sec-t {{ font-size: 21px; font-weight: 700; margin-bottom: 12px; color: #ffffff; line-height: 1.38; }}
.film-step {{
  padding: 13px 16px; border-radius: 14px; margin-bottom: 12px;
  background: rgba(7,16,24,0.72); border: 1px solid rgba(186,208,255,0.18);
  font-size: 14.8px; color: #e3edfc; line-height: 1.56;
}}
.rubber-bar {{
  margin-top: 20px; padding: 16px 24px; border-radius: 16px;
  background: rgba(255,255,255,0.048); border: 1px solid rgba(186,208,255,0.2);
  font-size: 15.2px; color: #dde7f8; line-height: 1.56;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">⏱️ 紧绷松开的那半秒，与句号后面最金贵的 1.5 秒</div>
<div class="subtitle">二代目桂枝雀《紧张与缓和》 × Wyer &amp; Collins (1992, Psychological Review) 理解与脑补双阶段实验</div>

<div class="u-two">
  <div class="card card-blue" style="padding:22px 24px">
    <span class="badge b-blue">第一阶段 · 想通要花多少力气</span>
    <div class="sec-t">📈 理解耗时“倒 U 型山峰”（《洋葱新闻》三版本对比）</div>
    <svg viewBox="0 0 640 320" width="100%" height="306" style="display:block">
      <defs>
        <linearGradient id="u3Grad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#ff9b52"/>
          <stop offset="46%" stop-color="#2ed7bd"/>
          <stop offset="100%" stop-color="#a66bff"/>
        </linearGradient>
        <linearGradient id="u3Area" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="#2ed7bd" stop-opacity="0.26"/>
          <stop offset="100%" stop-color="#2ed7bd" stop-opacity="0.0"/>
        </linearGradient>
      </defs>
      <text x="18" y="22" fill="#c8d4e8" font-size="14" font-weight="600">▲ 发笑强度</text>
      <line x1="42" y1="262" x2="614" y2="262" stroke="#5c7099" stroke-width="2"/>
      <line x1="42" y1="262" x2="42" y2="36" stroke="#5c7099" stroke-width="2"/>

      <line x1="42" y1="158" x2="608" y2="158" stroke="#ffd43b" stroke-width="1.5" stroke-dasharray="6,6" opacity="0.75"/>
      <rect x="472" y="134" width="132" height="22" rx="5" fill="#071018" fill-opacity="0.9"/>
      <text x="480" y="150" fill="#ffd43b" font-size="13" font-weight="600">发笑起跳门槛线</text>

      <path d="M 68 246 C 155 238, 215 82, 294 82 C 370 82, 455 236, 574 246 L 574 262 L 68 262 Z" fill="url(#u3Area)"/>
      <path d="M 68 246 C 155 238, 215 82, 294 82 C 370 82, 455 236, 574 246" fill="none" stroke="url(#u3Grad)" stroke-width="4.5" stroke-linecap="round"/>

      <rect x="142" y="34" width="306" height="34" rx="8" fill="#091a22" stroke="#2ed7bd" stroke-opacity="0.68" stroke-width="1.4"/>
      <text x="295" y="56" text-anchor="middle" fill="#63f5df" font-size="14" font-weight="700">★ 0.7s 跨半步原版：“等忙完就健身，享年78岁”</text>
      <circle cx="294" cy="82" r="8.5" fill="#2ed7bd" stroke="#ffffff" stroke-width="2.5"/>

      <rect x="52" y="198" width="166" height="26" rx="6" fill="#071018" fill-opacity="0.92"/>
      <text x="58" y="216" fill="#ffc18a" font-size="13.2" font-weight="700">0.1s 太直白（没拉紧）</text>
      <circle cx="84" cy="244" r="6.5" fill="#ff9b52"/>
      <text x="52" y="286" fill="#9fb0cc" font-size="12.5">“一辈子拖延到去世也没运动”</text>

      <rect x="424" y="198" width="184" height="26" rx="6" fill="#071018" fill-opacity="0.92"/>
      <text x="430" y="216" fill="#d0bfff" font-size="13.2" font-weight="700">4.0s 绕成谜语（想累了）</text>
      <circle cx="552" cy="244" r="6.5" fill="#a66bff"/>
      <text x="432" y="286" fill="#9fb0cc" font-size="12.5">“主线程终止后的异步回调”</text>

      <text x="326" y="313" text-anchor="middle" fill="#c8d4e8" font-size="13.8" font-weight="600">听众反应过来所需的思考时间 →</text>
    </svg>
  </div>

  <div class="card card-teal" style="padding:22px 24px">
    <span class="badge b-teal">第二阶段 · 为什么多解释五个字必死</span>
    <div class="sec-t">🎬 句号后面那 1.5 秒“脑内小电影”</div>

    <div class="film-step">
      <strong>⚡ 0.0s → 0.7s（啪地松手接通）：</strong><br>
      听见最后几个字（<strong>“往上挂衣服”</strong> / <strong>“给犯人剪头的那个？”</strong>），听众自己跨出半步把反转拼上了。
    </div>

    <div class="film-step" style="border-color:rgba(46,215,189,0.62);background:rgba(46,215,189,0.1)">
      <strong>✨ 0.7s → 2.2s（1.5 秒黄金留白期 ★）：</strong><br>
      说话的人已经闭嘴，听众大脑自动放起无声小电影（跑步机扶手挂满秋裤毛巾 / 围着理发布顶着青皮寸头盯镜子），<strong>笑意在这 1.5 秒冲上最高峰</strong>。
    </div>

    <div class="film-step" style="border-color:rgba(255,125,125,0.48);background:rgba(255,107,107,0.11);color:#ffdede;margin-bottom:0">
      <strong>🚫 三种当场掐黑银幕的操作：</strong><br>
      ① 句尾多补五个字解释（“因为剪太丑”）<br>
      ② 讲的人自己紧跟一串“哈哈哈哈笑死”<br>
      ③ 刚落地 0.1 秒就炸开刺耳的综艺罐头假笑声<br>
      → 强占听众注意力，刚开演的脑内画面当场碎掉。
    </div>
  </div>
</div>

<div class="rubber-bar">
  🪃 <strong>桂枝雀的“橡皮筋松手”手艺：</strong> 一上来先喊“我讲个特搞笑的事”等于皮筋没拉紧就撒手；讲完包袱不闭嘴、追在后面解释，等于捏着拉紧的皮筋一毫米一毫米往回慢放，弹力全在半路磨光了。
</div>
</div></body></html>
"""


L03_BOOK_CARD2_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.comp-two {{ display: grid; grid-template-columns: 1.08fr 0.92fr; gap: 24px; width: 100%; align-items: stretch; }}
.sec-t {{ font-size: 21px; font-weight: 700; margin-bottom: 12px; color: #ffffff; line-height: 1.38; }}
.case-blk {{
  padding: 15px 18px; border-radius: 15px; margin-bottom: 14px;
  background: rgba(7,16,24,0.72); border: 1px solid rgba(186,208,255,0.18);
}}
.case-head {{ font-size: 15.5px; font-weight: 700; color: #ffe082; margin-bottom: 10px; }}
.meter-row {{ margin-bottom: 10px; }}
.meter-top {{ display: flex; justify-content: space-between; font-size: 14px; margin-bottom: 5px; color: #eaf2ff; }}
.meter-bg {{ width: 100%; height: 14px; background: rgba(255,255,255,0.08); border-radius: 999px; overflow: hidden; }}
.meter-fg {{ height: 100%; border-radius: 999px; }}
.knife-item {{
  padding: 14px 17px; border-radius: 14px; margin-bottom: 12px;
  background: rgba(7,16,24,0.72); border: 1px solid rgba(186,208,255,0.18);
  font-size: 14.8px; color: #e4edfc; line-height: 1.56;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">📦 像按平塞爆的行李箱：信息折叠速度与改稿三刀</div>
<div class="subtitle">Jürgen Schmidhuber (2009) 信息压缩进步理论 · 冲击力 ≈ 替听众省掉的啰嗦字 ÷ 想通花的秒数</div>

<div class="comp-two">
  <div class="card card-blue">
    <span class="badge b-blue">折叠速度算账 · 为什么短标签比长抱怨响十倍</span>
    <div class="sec-t">🧳 两组真实标本的“折箱子速度”对比</div>

    <div class="case-blk">
      <div class="case-head">🏠 标本 1：屋主 300 字哭诉重金装全屋智能，停电后门打不开困在屋内</div>
      <div class="meter-row">
        <div class="meter-top">
          <span>😂 <strong>原版四字热评：“赛博坐牢。”</strong>（4 字折 300 字 · 0.5 秒懂）</span>
          <span style="color:#63f5df;font-weight:700">折叠极快 ▲</span>
        </div>
        <div class="meter-bg"><div class="meter-fg" style="width:94%;background:linear-gradient(90deg,#2ed7bd,#5b8cff)"></div></div>
      </div>
      <div class="meter-row" style="margin-bottom:0">
        <div class="meter-top">
          <span>😐 <strong>40 字直白版：</strong>“搞高科技智能家居结果停电像坐牢一样”（2.5 秒）</span>
          <span style="color:#9fb0cc">慢十倍 · 变普通感叹</span>
        </div>
        <div class="meter-bg"><div class="meter-fg" style="width:14%;background:#6c7e9c"></div></div>
      </div>
    </div>

    <div class="case-blk" style="margin-bottom:0">
      <div class="case-head">💈 标本 2：吐槽理发师推得又秃又糙、毫无审美、坐在椅子上还不敢吭声</div>
      <div class="meter-row">
        <div class="meter-top">
          <span>😂 <strong>19 字原版：</strong>“你是不是以前在监狱里负责给犯人剪头的那个？”（0.8 秒）</span>
          <span style="color:#63f5df;font-weight:700">一次折三层 ▲</span>
        </div>
        <div class="meter-bg"><div class="meter-fg" style="width:84%;background:linear-gradient(90deg,#ffd43b,#2ed7bd)"></div></div>
      </div>
      <div class="meter-row" style="margin-bottom:0">
        <div class="meter-top">
          <span>😐 <strong>39 字多嘴版：</strong>句尾追补“因为你推得又秃又难看我都不敢说话”</span>
          <span style="color:#ffc18a">拉开箱子重摊一地</span>
        </div>
        <div class="meter-bg"><div class="meter-fg" style="width:10%;background:#ff9b52"></div></div>
      </div>
    </div>
  </div>

  <div class="card card-gold">
    <span class="badge b-gold">随手能用的改稿手艺</span>
    <div class="sec-t">✂️ 把啰嗦苦水削成响包袱的“三刀剪裁法”</div>

    <div class="knife-item">
      <strong>第一刀 · 砍掉提前漏气的铺垫</strong><br>
      删掉“我讲个特搞笑的事”、“我本来以为买来能减肥”，一上来直接摆正经动作，先把橡皮筋悄悄绷紧。
    </div>

    <div class="knife-item">
      <strong>第二刀 · 借现成标签替你骂人</strong><br>
      别写“丑、烂、拖延”这些直白形容词，换成一个自带画面的身份或固定格式（如讣告“享年七十八岁”、“监狱剪头”、“赛博坐牢”）。
    </div>

    <div class="knife-item" style="border-color:rgba(255,212,59,0.55);margin-bottom:0">
      <strong>第三刀 · 反转词钉在最后四到六个字即停</strong><br>
      把挑明真相的那个词挪到全句最末尾，落字立刻打句号闭嘴，把句号后面那 <strong>1.5 秒</strong>干干净净留给听众自己放小电影。
    </div>
  </div>
</div>
</div></body></html>
"""


L04_BOOK_CARD1_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.old-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px; width: 100%; align-items: stretch; }}
.sec-t {{ font-size: 21px; font-weight: 700; margin-bottom: 12px; color: #ffffff; line-height: 1.38; }}
.p-blk {{
  padding: 13px 16px; border-radius: 13px; margin-bottom: 11px;
  background: rgba(7,16,24,0.72); border: 1px solid rgba(186,208,255,0.18);
  font-size: 14.8px; color: #e3edfc; line-height: 1.56;
}}
.stuck-blk {{
  margin-top: auto; padding: 12px 16px; border-radius: 13px;
  background: rgba(255,107,107,0.11); border: 1px solid rgba(255,125,125,0.45);
  font-size: 14.4px; color: #ffdada; line-height: 1.54;
}}
.bvt-banner {{
  margin-top: 22px; padding: 20px 26px; border-radius: 20px;
  background: linear-gradient(145deg, rgba(46,215,189,0.15), rgba(91,140,255,0.13));
  border: 1.6px solid rgba(46,215,189,0.72);
}}
.lights-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 12px; }}
.light-card {{
  padding: 13px 17px; border-radius: 14px; background: rgba(7,16,24,0.8);
  border: 1px solid rgba(186,208,255,0.2); font-size: 14.6px; color: #e8f1ff; line-height: 1.55;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">🛡️ 为什么解开几何题没人笑？从霍布斯、弗洛伊德到红绿灯法则</div>
<div class="subtitle">Hobbes (1651)《利维坦》 × Freud (1905)《诙谐》 × McGraw &amp; Warren (2010) 良性冒犯实验</div>

<div class="old-grid">
  <div class="card card-orange" style="display:flex;flex-direction:column">
    <span class="badge b-orange">古典优越论 · Thomas Hobbes (1651)</span>
    <div class="sec-t">👑 “突然涌起的得意”（Sudden Glory）</div>
    <div class="p-blk">
      <strong>抓准了哪半边：</strong>几何三角形不会丢脸。看端架子的领导扣错衬衫扣子，或回头笑话买跑步机挂秋裤的自己，总得有人体面塌了一角才好笑。
    </div>
    <div class="stuck-blk">
      🧱 <strong>卡在哪一步：</strong>街上看见老人真摔断腿、恶霸欺负弱小，你处境也比受害者强，却只会心疼和愤怒。光有痛处与优越感，分不清<strong>幽默</strong>和<strong>残忍</strong>。
    </div>
  </div>

  <div class="card card-blue" style="display:flex;flex-direction:column">
    <span class="badge b-blue">心理省力账 · Sigmund Freud (1905)</span>
    <div class="sec-t">🍣 用一句歪理晃晕“体面警察”</div>
    <div class="p-blk">
      <strong>原书真迹：</strong>《借救命钱吃三文鱼配蛋黄酱》（“没钱吃不起 + 有钱不许吃 = 永远吃不上”）、《媒人护短说漏嘴》。用严密歪理晃晕脑子里的管教警察，把平时憋着守规矩的精神力气放出来。
    </div>
    <div class="stuck-blk">
      🧱 <strong>卡在哪一步：</strong>把耍小无赖和戳穿虚伪讲透了，却解释不了六个月婴儿玩躲猫猫和小老鼠被挠痒痒为什么也会笑。
    </div>
  </div>
</div>

<div class="bvt-banner">
  <div style="font-size:20px;font-weight:700;color:#63f5df">
    🚦 McGraw &amp; Warren (2010) 良性冒犯统合规则：红灯（破格痛处）+ 绿灯（安全无害）必须同一秒亮起
  </div>
  <div class="lights-row">
    <div class="light-card" style="border-color:rgba(255,125,125,0.48)">
      <strong>🔴 缺了红灯（全规矩无痛处）→ 不笑：</strong><br>
      数学老师画几何辅助线、自己挠自己腋窝（只有赞叹或无感）。<br>
      <strong>⚫ 缺了绿灯（真危险真受伤）→ 不笑：</strong><br>
      黑巷陌生人抓你肋骨、虔诚老教友看教堂抽奖送悍马（惊恐或反感）。
    </div>
    <div class="light-card" style="border-color:rgba(46,215,189,0.65)">
      <strong>🔴 + 🟢 红绿双灯同时亮 → 发笑：</strong><br>
      • <strong>路人看教堂抽奖送悍马：</strong>看出神圣配豪车很违和 + 觉得没害人。<br>
      • <strong>拿自己小狼狈自嘲：</strong>既有实话加痛处（红灯），又是自己打自己零伤害（绿灯天然满格）。
    </div>
  </div>
</div>
</div></body></html>
"""


L04_BOOK_CARD2_HTML = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><style>
{COMMON_CSS}
html, body, .canvas {{ width: 1456px; }}
.v1-grid {{ display: grid; grid-template-columns: 1.06fr 0.94fr; gap: 24px; width: 100%; align-items: stretch; }}
.sec-t {{ font-size: 21px; font-weight: 700; margin-bottom: 12px; color: #ffffff; line-height: 1.38; }}
.er-note {{
  margin-top: 12px; padding: 13px 16px; border-radius: 14px;
  background: rgba(7,16,24,0.75); border: 1px solid rgba(255,212,59,0.42);
  font-size: 14.3px; color: #e9f0ff; line-height: 1.54;
}}
.key-item {{
  padding: 12px 16px; border-radius: 13px; margin-bottom: 10px;
  background: rgba(7,16,24,0.74); border: 1px solid rgba(186,208,255,0.18);
  font-size: 14.5px; color: #e4edfc; line-height: 1.54;
}}
</style></head><body><div class="canvas">
<div class="bg-glow-tl"></div><div class="bg-glow-tr"></div>
<div class="title">✂️ 远近心理距离“双向交叉线” × 第一卷四把钥匙总合拢</div>
<div class="subtitle">McGraw et al. (2012) 五组距离实验 · Katie Watson (2011) 急诊科黑色幽默底线 · 第一卷收官总图</div>

<div class="v1-grid">
  <div class="card card-blue" style="padding:22px 24px;display:flex;flex-direction:column">
    <span class="badge b-blue">McGraw et al. (2012) · “悲剧加时间”只说对了一半</span>
    <div class="sec-t">📈 小狼狈拉近才够味，大麻烦拉远才脱险</div>

    <svg viewBox="0 0 620 268" width="100%" height="252" style="display:block">
      <text x="16" y="20" fill="#c8d4e8" font-size="13.5" font-weight="600">▲ 好笑程度</text>
      <line x1="40" y1="216" x2="594" y2="216" stroke="#5c7099" stroke-width="2"/>
      <line x1="40" y1="216" x2="40" y2="32" stroke="#5c7099" stroke-width="2"/>

      <!-- Mild mishap: close = high, far = low -->
      <path d="M 74 66 C 215 92, 365 182, 542 198" fill="none" stroke="#2ed7bd" stroke-width="4.2" stroke-linecap="round"/>
      <circle cx="74" cy="66" r="7" fill="#2ed7bd" stroke="#fff" stroke-width="2"/>
      <circle cx="542" cy="198" r="5.5" fill="#6c7e9c"/>
      <rect x="56" y="28" width="224" height="27" rx="7" fill="#091f24" stroke="#2ed7bd" stroke-opacity="0.6"/>
      <text x="168" y="46" text-anchor="middle" fill="#63f5df" font-size="13.2" font-weight="700">🩹 轻度小狼狈：越近越好笑</text>

      <rect x="364" y="136" width="222" height="26" rx="6" fill="#071018" stroke="#5c7099" stroke-opacity="0.45"/>
      <text x="475" y="154" text-anchor="middle" fill="#9fb0cc" font-size="12.3">↓ 太远无聊：“十年前外地人撞门”</text>

      <!-- Severe tragedy: close = low, far = high -->
      <path d="M 74 198 C 225 178, 375 94, 542 66" fill="none" stroke="#ffd43b" stroke-width="4.2" stroke-linecap="round"/>
      <circle cx="542" cy="66" r="7" fill="#ffd43b" stroke="#fff" stroke-width="2"/>
      <circle cx="74" cy="198" r="5.5" fill="#ff9b52"/>
      <rect x="334" y="28" width="244" height="27" rx="7" fill="#211c08" stroke="#ffd43b" stroke-opacity="0.6"/>
      <text x="456" y="46" text-anchor="middle" fill="#ffe066" font-size="13.2" font-weight="700">🌪️ 重度大麻烦：拉远才变笑谈</text>

      <rect x="52" y="136" width="198" height="26" rx="6" fill="#071018" stroke="#ff9b52" stroke-opacity="0.45"/>
      <text x="151" y="154" text-anchor="middle" fill="#ffc18a" font-size="12.3">↓ 太近扎心：“刚被裁 / 真摔伤”</text>

      <text x="108" y="238" text-anchor="middle" fill="#9fb0cc" font-size="12.5">近（五分钟前 · 我自己 · 真事）</text>
      <text x="496" y="238" text-anchor="middle" fill="#9fb0cc" font-size="12.5">远（多年后 · 他人 · 夸张假想“跨年”）</text>
      <text x="316" y="262" text-anchor="middle" fill="#c8d4e8" font-size="13.5" font-weight="600">心理距离（时间 · 空间 · 亲疏 · 假想度） →</text>
    </svg>

    <div class="er-note">
      🚑 <strong>急诊室黑色幽默人伦底线（Watson 2011）：</strong> 只许火线上受煎熬的一线人员退回<strong>后台休息室</strong>冲着死神与荒唐流程抱团喘气；严禁安全高位者站在前台拿弱者的真伤口找乐子。
    </div>
  </div>

  <div class="card card-teal" style="padding:22px 24px;display:flex;flex-direction:column">
    <span class="badge b-teal">第一卷收官 · 身体与大脑里的四把钥匙</span>
    <div class="sec-t">🗝️ 触发人类发笑的完整链条（零术语版）</div>

    <div class="key-item">
      <strong>① 第 1 章 · 被自己骗到才好笑</strong><br>
      前半句故意留白，哄你顺着习惯暗中补进默认画面，结尾突然穿帮（抓错奖赏）。
    </div>

    <div class="key-item">
      <strong>② 第 2 章 · 老喇叭与发奖员</strong><br>
      信号越过烂梗刹车，触发多巴胺发奖员，借用哺乳动物古老打闹喇叭拉动横膈膜挤出内啡肽止痛。
    </div>

    <div class="key-item">
      <strong>③ 第 3 章 · 半秒松开与 1.5 秒留白</strong><br>
      卡在 <strong>0.5～1.2 秒</strong>跨半步高速折叠信息，包袱钉在句末即停，留 <strong>1.5 秒</strong>放脑内电影。
    </div>

    <div class="key-item" style="border-color:rgba(46,215,189,0.65);margin-bottom:0">
      <strong>④ 第 4 章 · 红绿双灯同亮与远近调距</strong><br>
      既要有实话加痛处（红灯），又要安全无害（绿灯）→ 下一卷正式进厨房拆<strong>八种喜剧招式</strong>！
    </div>
  </div>
</div>
</div></body></html>
"""


def main() -> None:
    with sync_playwright() as p:
        browser = launch_browser(p)
        try:
            render_card(browser, BOOK_8_WAYS_HTML, ASSETS_DIR / "HUMOR_8_ways_we_laugh.png", width=1456)
            render_card(browser, BOOK_16_CH_HTML, ASSETS_DIR / "HUMOR301_book_16_chapters.png", width=1456)
            render_card(browser, L02_BOOK_CARD1_HTML, ASSETS_DIR / "L02_book_card1_rats_and_endorphins.png", width=1456)
            render_card(browser, L02_BOOK_CARD2_HTML, ASSETS_DIR / "L02_book_card2_brain_lesions_and_fmri.png", width=1456)
            render_card(browser, L03_BOOK_CARD1_HTML, ASSETS_DIR / "L03_book_card1_inverted_u_and_15s_blank.png", width=1456)
            render_card(browser, L03_BOOK_CARD2_HTML, ASSETS_DIR / "L03_book_card2_compression_and_cutting.png", width=1456)
            render_card(browser, L04_BOOK_CARD1_HTML, ASSETS_DIR / "L04_book_card1_hobbes_freud_and_bvt.png", width=1456)
            render_card(browser, L04_BOOK_CARD2_HTML, ASSETS_DIR / "L04_book_card2_distance_cross_and_vol1_map.png", width=1456)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
