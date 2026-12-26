#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile data/humor_lab.db into SKILL.md & skill/humor-mechanics/SKILL.md (v0.4.0-full-taxonomy-engineering).
Integrates:
- 1 Unified Core Engine + 8 Humor Types Router (`humor_types_taxonomy`)
- Zero Ungrounded First-Person AI Story Rule + 3 High-Win-Rate Execution Modes (Gorenz 2024)
- 10 Verified Human Comedic Masterwork Skeletons (`human_masterworks`)
- Global Stand-up / Improv / Rakugo / Crosstalk Writers' Room Craft Operators & 10 Hard Veto Bans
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
        types = conn.execute("SELECT * FROM humor_types_taxonomy ORDER BY type_id").fetchall()
        mws = conn.execute("SELECT * FROM human_masterworks ORDER BY mw_id").fetchall()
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
        "  全谱系实证幽默工程、改稿与锐评引擎 v0.4（融合 52 部脑科学/传播学/东西方脱口秀与即兴喜剧教材、8 大幽默类型路由器与人类真迹骨架库，默认全年龄安全围栏）。",
        "  严禁无肉身 AI 凭空捏造假第一人称日常故事；自动按场景路由 8 大幽默类型（字面较真/误导反转/高低地位反转/人物死磕升级/冷面官腔反讽/无厘头超现实/真痛点自嘲/寄生神评模因），",
        "  通过真迹骨架检索迁移（RAG）与虚拟读稿室淘汰机制生成自然地道的人话幽默。",
        "---",
        "",
        f"# Humor Mechanics Engine (`{state.get('skill_version', 'v0.4.0-full-taxonomy-engineering')}`)",
        "",
        f"> 本技能由 `humor-mechanics-lab` 数据库（**{lit_count} 部**跨学科论文与全球喜剧培训教材、**{len(types)} 大**幽默类型路由器、**{len(mws)} 组**人类真迹骨架、**{len(mechs)} 个**生成机制与 **{len(pairs)} 组**去幽默对照标本）自动编译。",
        f"> 当前安全围栏：`{state.get('guardrail_mode', 'PG_ALL_AGES_DEFAULT')}`。",
        "",
        "## 🚨 零号工程铁律：统一底层发动机与 AI 的真实能力边界",
        "",
        "1. **所有好笑的事共享同一台总发动机，但插在 8 个不同插座上**：",
        "   - **统一总引擎**：先让听众对某个默认规矩当真（建立高置信度预测） → 在确认没人真出事的安全信号下（良性玩耍场） → 让这个预测在半秒内突然塌方并省下一大截脑力（紧绷瞬间松开，`I ≈ ΔC ÷ Δt`）。",
        "   - **严禁拿同一招“单句小反转”套万物**：动笔前必须先从下方【八大幽默类型路由表】选定要拆哪一层的默认规矩（是拆词句字面、拆身份架子、拆人物死磕底线，还是拔掉因果律插座做无厘头）。",
        "2. **严禁无肉身 AI 凭空现编“假第一人称生活段子”**：",
        "   - 大模型没有身体和亲妈，凭空编*“我昨天去医院/跟我妈视频”*必出塑料味。教学拆解 **100% 只用人类喜剧真迹 + 微创去幽默对照**；实战生成优先走南加大双盲实验（Gorenz 2024）胜出的三条路：**① 寄生在用户给的真材料上顺竿爬锐评**、**②《洋葱/是大臣》冷面公文制度反讽**、**③ 检索真迹逻辑骨架（RAG）做结构迁移**。",
        "",
        "---",
        "",
        "## 🗂️ 一、八大幽默类型路由器（先选对拆哪层规矩，再动笔）",
        "",
    ]

    for t in types:
        lines.append(f"### `{t['type_id']}` {t['type_name']}")
        lines.append(f"- **专门拆哪层默认规矩**：{t['target_prediction_layer']}")
        lines.append(f"- **怎么连回总发动机**：{t['shared_engine_link']}")
        lines.append(f"- **本类型独有手艺**：{t['distinct_mechanism_plain']}")
        lines.append(f"- **人类真迹与培训教材**：{t['human_exemplars_and_manuals']}")
        lines.append(f"- **AI 工程落刀规矩**：{t['ai_engineering_strategy']}")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 🏛️ 二、人类喜剧真迹逻辑骨架库（RAG 结构迁移钢架）",
        "",
    ])

    for mw in mws:
        lines.append(f"### `{mw['mw_id']}` {mw['source_work']}（{mw['author_or_origin']}，{mw['year_or_era']}）")
        lines.append(f"- **喜剧模式**：{mw['comedy_mode']}")
        lines.append(f"- **真迹切片**：{mw['original_excerpt']}")
        lines.append(f"- **可复用钢架**：{mw['structural_skeleton']}")
        lines.append(f"- **AI 迁移指令**：{mw['transfer_rule_for_ai']}")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## ⚙️ 三、十大喜剧微操机制（读稿会打磨工具箱）",
        "",
    ])

    for m in mechs:
        lines.append(f"#### `{m['mech_id']}` {m['name']}（{m['en_name']}）")
        lines.append(f"- **适用阶段**：{m['cognitive_stage']}")
        lines.append(f"- **执行指令**：{m['generative_operator']}")
        lines.append(f"- **审稿探针**：{m['diagnostic_probe']}")
        lines.append(f"- **真迹标杆**：{m['cn_all_ages_example']}")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## 🔪 四、虚拟读稿室淘汰门禁（写六毙五 + 十大死罪一票否决）",
        "",
    ])

    for a in aps:
        lines.append(f"- **`{a['ap_id']}` {a['name']}**：{a['hard_ban_rule']}")
        lines.append(f"  - *对照*：{a['bad_vs_fixed_mini']}")

    lines.extend([
        "",
        "---",
        "",
        "## 🔬 五、人类真迹 vs 微创去幽默（Unfunning）1:1 解剖标本",
        "",
    ])

    for p in pairs:
        lines.append(f"### `{p['pair_id']}` {p['scene_tag']} (`{p['mech_id']}`)")
        lines.append(f"- **真迹原版**：{p['funny_text']}")
        lines.append(f"- **去幽默死版**：{p['unfunned_text']}")
        lines.append(f"- **生死线**：{p['why_unfunned_died']}")
        lines.append("")

    content = "\n".join(lines) + "\n"
    ROOT_SKILL_PATH.write_text(content, encoding="utf-8")
    NESTED_SKILL_PATH.parent.mkdir(parents=True, exist_ok=True)
    NESTED_SKILL_PATH.write_text(content, encoding="utf-8")
    print(f"[OK] Compiled Skill v0.4 to {ROOT_SKILL_PATH} and {NESTED_SKILL_PATH} ({len(lines)} lines)")


if __name__ == "__main__":
    compile_skill()
