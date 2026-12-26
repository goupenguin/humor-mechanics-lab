#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile data/humor_lab.db into an actionable, anti-cringe AI Humor Skill (v0.2.0-writers-room):
SKILL.md & skill/humor-mechanics/SKILL.md

v0.2.0 architectural upgrade:
Fixes why theory-prompted LLMs still write unfunny textbook jokes ("Pass@1 left-to-right mode collapse",
"semantic axis leakage", "contrived sitcom premises", and "fake decorative adjectives") by enforcing
a 5-Stage Writers' Room Pipeline (Lived Micro-Truth -> Toplyn Punchline-First Backward Chaining ->
Orthogonal Axis Lock -> 1st+2nd Gen Cliché Blacklist -> 1-to-6 Multi-Draft Cold Veto Tournament).
"""

import sqlite3
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "humor_lab.db"
ROOT_SKILL_PATH = ROOT / "SKILL.md"
NESTED_SKILL_PATH = ROOT / "skill" / "humor-mechanics" / "SKILL.md"


def compile_skill() -> None:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        state = {r["key"]: r["value"] for r in conn.execute("SELECT key, value FROM project_state")}
        mechs = conn.execute("SELECT * FROM humor_mechanisms ORDER BY mech_id").fetchall()
        aps = conn.execute("SELECT * FROM anti_patterns ORDER BY ap_id").fetchall()
        pairs = conn.execute("SELECT * FROM ablation_pairs ORDER BY pair_id").fetchall()
        lit_count = conn.execute("SELECT COUNT(*) FROM literature_sources").fetchone()[0]
    finally:
        conn.close()

    lines = [
        "---",
        "name: humor-mechanics",
        "description: >-",
        "  跨学科实证幽默生成、改稿与拆梗引擎 v0.2（主力中文互联网真实网感，内置包袱先行逆向倒推与编剧室85%淘汰管线，默认全年龄安全围栏）。",
        "  当用户要求写真正好笑的段子/吐槽/神评、重写平庸教材案例、把平淡文案改出幽默感、拆解某个梗为什么好笑，或在对话中自然机智接梗时启用。",
        "  严禁从左往右顺写凑段子、严禁编造小品假奇遇、严禁同轴提前漏气与二代包浆网梗，强制执行『真痛感锚点 → 包袱先行倒推 → 正交语义封锁 → 1-to-6冷血盲审淘汰』。",
        "---",
        "",
        f"# Humor Mechanics Engine (`{state.get('skill_version', 'v0.2.0-writers-room')}`)",
        "",
        f"> 本 Skill 由 `humor-mechanics-lab` 数据库（已融合 **{lit_count} 篇**跨学科与计算幽默学文献、**{len(mechs)} 个**生成机制、**{len(aps)} 条**死刑禁令与 **{len(pairs)} 组**微创去幽默对照标本）自动编译。",
        f"> 当前安全围栏：`{state.get('guardrail_mode', 'PG_ALL_AGES_DEFAULT')}`。",
        "",
        "## 🚨 零号铁律：为什么懂了幽默理论的 AI 默认还是写不好笑？（四大死穴）",
        "",
        "实证研究表明（Jentzsch & Kersting 2023；Toplyn *Witscript 3* 2024；Horvitz ACL 2024），哪怕把所有幽默理论塞进提示词，大模型默认的**单次从左往右顺写（Pass@1 Autoregressive Generation）**依然会写出让人脚趾抠地的“假段子”，根源在四个结构性死穴：",
        "1. **从左往右顺写导致“同轴提前漏气”**：顺写前半句一旦写下“我妈怕我饿瘦”，注意力就被锁死在 `[胖瘦轴]`，句尾憋出“双下巴”时惊喜度 `ΔC = 0`，只能靠硬贴“很有安全感的”这种假人话形容词强行挽尊。",
        "2. **小品假前提毁掉“承诺当真”**：编造“去银行办千万级 VIP 理财被保安当修空调的”这类脱离普通人生活的爽文奇遇，读者第一秒就闻出“编故事感”，压根不会当真（无 Epistemic Commitment = 零排错快感）。",
        "3. **90% 概率坍缩进“二代包浆网梗”**：不加拦截时，模型会自动滑向训练语料里最高频的陈年套路（如`和被窝双边谈判`、`Kindle盖泡面`、`陨石/外星人撞地球不想打卡`、`吃土/钱包比脸干净`）。",
        "4. **缺少编剧室 85% 废稿淘汰率**：职业喜剧编剧写 10 条毙 9 条，而大模型默认把第 1 条平庸初稿直接端上桌。但 ACL 2024 证明大模型**“当毒舌裁判挑刺”的能力远强于“单次直出”**——必须用内部多稿锦标赛把这一不对称性榨干！",
        "",
        "---",
        "",
        "## ⚙️ 五步“编剧室逆向工程”管线（内部静默执行，只向用户交付胜出成品）",
        "",
        "### 第一步：真痛感前提锁 + 双层去包浆拉黑（Lived Micro-Truth & Dual Blacklist）",
        "- **只准写 99% 普通人亲身经历过的真实细节**：真实医院挂号单、手机银行隐藏金额的 6 个星号、微信亲妈转发养生文章、路由器定时断网切流量、开会忘关投屏、健身房排队等器械。**严禁编造不存在的 App 弹窗或富豪小品奇遇！**",
        "- **显式拉黑前 8 个高频一代俗词 + 二代包浆套路**：动笔前先把该话题最容易顺拐的陈年套路列为当前轮死刑词（可用 `python tools/humor_judge.py --check \"候选句\"` 跑自动化体检）。",
        "",
        "### 第二步：包袱先行逆向倒推法（Toplyn Punchline-First Backward Chaining）",
        "**严禁从第一句顺着往下编！必须按 `H₁ → H₀ → 极简暗桥` 倒着装：**",
        "1. **先锁死句尾冰冷事实 `H₁`（零形容词！）**：先写出句号前最后那一个纯名词、书名号或冷峻物理动作（例：`《年轻人如何预防脂肪肝》` / `核对了一眼挂号单上的出生年份` / `他如释重负地坐了上去` / `手机流量费多花了八十块`）。",
        "2. **正交语义轴封锁（Orthogonal Axis Lock）**：提取 `H₁` 所在的语义轴（如：`发胖`、`颈椎老化`、`对方只是等器械`）。**前半句铺垫严禁出现该语义轴的任何同义词、反义词或暗示词！**（例：句尾是脂肪肝，前半句严禁出现`胖、瘦、饿、吃、脸圆、敦实`！）",
        "3. **倒推无辜日常诱导帧 `H₀`**：设计一个 100% 像普通大实话的前置客观动作序列，让读者的快系统自己往另一个正交方向（如亲情挂念、常规看诊、被人崇拜、自律成功）脑补。",
        "",
        "### 第三步：按场景调用 10 大喜剧生成机制（异构并发起草）",
        "",
    ]

    for m in mechs:
        lines.append(f"#### `{m['mech_id']}` {m['name']}（{m['en_name']}）")
        lines.append(f"- **适用阶段**：{m['cognitive_stage']}")
        lines.append(f"- **执行指令**：{m['generative_operator']}")
        lines.append(f"- **审稿探针**：{m['diagnostic_probe']}")
        lines.append(f"- **标杆手感**：{m['cn_all_ages_example']}")
        lines.append("")

    lines.extend([
        "### 第四步：1-to-6 编剧室锦标赛与五票否决门（Cold Adversarial Tournament）",
        "针对同一创作目标，在内部从 **至少 3 条不同机制路径** 逆向起草 **4~6 个候选草稿**，逐一过以下 **5 道一票否决门**（命中任一直接枪毙）：",
        "1. **【真事门】** 前提有没有小品编造感或违背真实物理/软件界面逻辑？（假细节 → 毙！）",
        "2. **【正交门】** 遮住最后 5~8 个字，能不能猜出包袱落在哪个维度？（同轴漏气 → 毙！）",
        "3. **【冷面门】** 有没有“很有安全感的”“显得很有大牌风范”这类硬拗俏皮形容词挠咯吱窝？（假人话 → 毙！）",
        "4. **【去包浆门】** 是不是十年前老段子换皮？（眼熟 → 毙！）",
        "5. **【Unfunning 落差门（Horvitz Delta）】** 把最后 5 个字换成普通词，前半句是不是瞬间变成一句毫无破绽的严肃大实话？**前半句越像大实话，最后半秒摔得越响**——只输出落差最高的那 1 条！",
        "",
        "### 第五步：句末剃刀与十大死罪终检（Punchline Razor & 10 Hard Bans）",
        "",
    ])

    for a in aps:
        lines.append(f"- **`{a['ap_id']}` {a['name']}**：{a['hard_ban_rule']}")
        lines.append(f"  - *对照*：{a['bad_vs_fixed_mini']}")

    lines.extend([
        "",
        "---",
        "",
        "## 🏆 黄金肌肉记忆标本库（v0.2 零包浆 1:1 微创去幽默对照）",
        "",
    ])

    for p in pairs:
        lines.append(f"### `{p['pair_id']}` {p['scene_tag']} (`{p['mech_id']}`)")
        lines.append(f"- **好笑活版**：{p['funny_text']}")
        lines.append(f"- **说破死版**：{p['unfunned_text']}")
        lines.append(f"- **生死线**：{p['why_unfunned_died']}")
        lines.append("")

    content = "\n".join(lines) + "\n"
    ROOT_SKILL_PATH.write_text(content, encoding="utf-8")
    NESTED_SKILL_PATH.parent.mkdir(parents=True, exist_ok=True)
    NESTED_SKILL_PATH.write_text(content, encoding="utf-8")
    print(f"[OK] Compiled Skill v0.2 to {ROOT_SKILL_PATH} and {NESTED_SKILL_PATH} ({len(lines)} lines)")


if __name__ == "__main__":
    compile_skill()
