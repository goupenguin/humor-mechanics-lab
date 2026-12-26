#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile data/humor_lab.db into an actionable, anti-cringe AI Humor Skill:
skill/humor-mechanics/SKILL.md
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
        "  跨学科实证幽默生成、改稿与拆梗引擎（主力中文互联网网感，打通跨语言底层认知机制，当前默认全年龄安全围栏）。",
        "  当用户要求写好笑的段子/吐槽/神评、把平淡文案改出幽默感、拆解某个梗为什么好笑，或在日常对话中需要自然机智接梗时启用。",
        "  内置『预期拉黑 + 双轨寻桥 + 0.8秒留白句末剃刀 + 十大AI尬点死刑拦截』四步解耦管线，严禁背诵理论或使用陈年烂梗。",
        "---",
        "",
        f"# Humor Mechanics Engine (`{state.get('skill_version', 'v0.1.0')}`)",
        "",
        f"> 本 Skill 由 `humor-mechanics-lab` 数据库（当前已融合 **{lit_count} 篇**跨学科核心文献、**{len(mechs)} 个**可计算算子、**{len(aps)} 条**反尬禁令与 **{len(pairs)} 组**最小编辑消融标本）自动蒸馏编译。",
        f"> 当前安全围栏配置：`{state.get('guardrail_mode', 'PG_ALL_AGES_DEFAULT')}`。",
        "",
        "## 核心原理：不要刻意“表演搞笑”，而是平实留白，让读者自己发现“想岔了”",
        "",
        "大模型默认写笑话尴尬的根源，是试图在每个词上涂满滑稽语气（或掉进最高频的 25 个陈年旧梗），最后还生怕读者不懂补一句解释。",
        "**真实发笑的三个实证条件**：",
        "1. **暗中假设与排错（Hurley, Dennett & Adams 2011）**：用平实自然的叙述让读者大脑**自己不知不觉补全**一个默认画面 $H_0$，绝不在前半句提前剧透荒诞感，最后几个字再用具体事实表明真相其实是 $H_1$。",
        "2. **良性破格（McGraw & Warren 2010 BVT）**：存在打破常规或刺破死板体面的破格（Violation），同时用自嘲或无害心理距离确保安全无伤害（Benign，当前默认全年龄基线）。",
        "3. **信息压缩与句末留白（Schmidhuber 2009 & GTVH）**：愉悦感强度正比于单位时间内重新理解整句话省下的认知成本。触发翻转的关键词应尽量落在**句号前最后几个字**，砍掉多余解释，留半秒让读者自己反应过来。",
        "",
        "---",
        "",
        "## 四步写作与改稿流程（内部执行，只输出干净成品）",
        "",
        "每次生成或改写幽默内容时，在内部按以下 4 步检查，**不要向用户输出中间分析废话**：",
        "",
        "### 第一步：避开高频陈词滥调（Cliché Escape）",
        "- 列出该话题最容易顺拐的 **前 5 个陈旧套路词**（例如写加班就提“秃头/格子衫”，写缺钱就提“吃土/钱包比脸干净”），**全部禁用**。",
        "- 换成能直接用眼睛看见的具体生活细节（几点钟、哪个页面提示、哪个具体动作或物件）。",
        "",
        "### 第二步：按场景选用 1~2 个核心喜剧机制",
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
        "### 第三步：外科手术句末剃刀（Punchline Razor）",
        "- **删预警词**：删光铺垫里的“搞笑的是、离谱的是、家人们谁懂啊、没想到”。",
        "- **具体换抽象**：把“非常便宜/极其尴尬/特别惨”替换成具体名词与动作细节。",
        "- **句末钉死**：重组语序，确保引爆脚本翻转的那个核心词落在最后一个短句末尾。",
        "- **砍掉尾巴**：包袱一响立刻句号停笔！严禁补任何“哈哈哈”、括号解释或“不过大家还是要注意身体哦”之类的爹味正能量尾巴。",
        "",
        "### 第四步：十大死罪过筛（命中任意一条立即重写）",
        "",
    ])

    for a in aps:
        lines.append(f"- **`{a['ap_id']}` {a['name']}**：{a['hard_ban_rule']}")
        lines.append(f"  - *对照*：{a['bad_vs_fixed_mini']}")

    lines.extend([
        "",
        "---",
        "",
        "## 黄金肌肉记忆锚点：为什么多三个字笑点就死透？（Unfunning 1:1 消融对照）",
        "",
    ])

    for p in pairs:
        lines.append(f"### `{p['pair_id']}` {p['scene_tag']} (`{p['mech_id']}`)")
        lines.append(f"- **好笑活版**：{p['funny_text']}")
        lines.append(f"- **AI 死版**：{p['unfunned_text']}")
        lines.append(f"- **生死线**：{p['why_unfunned_died']}")
        lines.append("")

    content = "\n".join(lines) + "\n"
    ROOT_SKILL_PATH.write_text(content, encoding="utf-8")
    NESTED_SKILL_PATH.parent.mkdir(parents=True, exist_ok=True)
    NESTED_SKILL_PATH.write_text(content, encoding="utf-8")
    print(f"[OK] Compiled Skill to {ROOT_SKILL_PATH} and {NESTED_SKILL_PATH} ({len(lines)} lines)")


if __name__ == "__main__":
    compile_skill()
