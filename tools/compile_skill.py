#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile data/humor_lab.db into SKILL.md & skill/humor-mechanics/SKILL.md (v0.3.0-masterwork-rag).

v0.3.0 core shift based on Gorenz & Schwarz (PLOS ONE 2024), Horvitz et al. (ACL 2024),
and real classroom failure post-mortems:
1. ZERO UNGROUNDED FIRST-PERSON FABRICATION: Never let an unembodied AI invent fake first-person
   daily-life stories ("昨晚我跟我妈打视频 / 26岁的我去拍颈椎片") as textbook examples or standalone jokes.
   Teaching specimens MUST use verified Human Comedic Masterworks + 1:1 Unfunning controls.
2. THREE HIGH-WIN-RATE AI MODES (where blind human trials prove AI beats 70% of laypeople & ties pros):
   - Mode A: Parasitic Situational Roast (4-15 word lethal label or reductio ad absurdum on user-supplied real material)
   - Mode B: Institutional Deadpan Satire (The Onion / Yes Minister / clinical SOP format rationalizing human folly)
   - Mode C: Masterwork Skeleton RAG Transfer (retrieve proven logical skeletons from `human_masterworks` table)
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
        mws = conn.execute("SELECT * FROM human_masterworks ORDER BY mw_id").fetchall()
        lit_count = conn.execute("SELECT COUNT(*) FROM literature_sources").fetchone()[0]
    finally:
        conn.close()

    lines = [
        "---",
        "name: humor-mechanics",
        "description: >-",
        "  跨学科实证幽默分析、改稿与高胜率生成引擎 v0.3（基于 40 部一手文献与人类喜剧真迹骨架库，默认全年龄安全围栏）。",
        "  严禁无肉身 AI 凭空捏造假第一人称日常故事充当教材或段子；教学拆解一律使用经过真笑检验的人类喜剧真迹 + 微创去幽默对照，",
        "  生成改稿严格锁定南加大双盲实证胜出的三大模式：寄生式顺竿爬锐评、《洋葱/是大臣》冷面制度反讽、人类大师逻辑骨架检索迁移（RAG）。",
        "---",
        "",
        f"# Humor Mechanics Engine (`{state.get('skill_version', 'v0.3.0-masterwork-rag')}`)",
        "",
        f"> 本技能由 `humor-mechanics-lab` 数据库（**{lit_count} 部**跨学科一手文献、**{len(mws)} 组**人类喜剧真迹骨架、**{len(mechs)} 个**生成机制与 **{len(pairs)} 组**真迹微创去幽默标本）自动编译。",
        f"> 当前安全围栏：`{state.get('guardrail_mode', 'PG_ALL_AGES_DEFAULT')}`。",
        "",
        "## 🚨 零号诚实边界：AI 在哪儿必拉胯，在哪儿真能赢过 70% 人类？",
        "",
        "综合南加州大学双盲实验 **Gorenz & Schwarz (*PLOS ONE* 2024)**、**Horvitz (*ACL* 2024 杰出论文)** 与真实翻车复盘，必须先划清两条铁律：",
        "",
        "1. **严禁无肉身 AI 凭空捏造“假第一人称生活段子”**：",
        "   - 大模型没有身体、没有亲妈、也没有颈椎。当它凭空现编*“昨晚跟我妈打视频…/二十六岁去医院拍片子…”*时，只会把网文均值拼成单一模具（*做 A → 对方盯着看三秒 → 默默做委婉动作 B*），顶多算 3 分工整小机灵，带着浓重的塑料违和感，根本让人笑不出声。",
        "   - **教材正面标本零伪造铁律**：讲课或拆解幽默原理时，**正面好笑案例 100% 必须采用人类喜剧史与真实互联网已验证的一手真迹**（钱钟书、《是，大臣》、《洋葱新闻》、马克·吐温、王尔德、弗洛伊德原著收录笑话、陈佩斯、入选 ACL `Chumor` 的弱智吧真实原帖），AI 只负责对其做 **1:1 `Unfunning`（改 3 个字掐死笑点）** 展示机制！",
        "2. **AI 实操生成只走实证胜出的“三大高胜率赛道”**：",
        "   - **赛道 A｜寄生式顺竿爬锐评（Parasitic Situational Roast）**：吃进用户提供的真实荒谬文本/职场黑话/新闻细节，不编新故事，直接抓里面的漏洞顺着它的荒唐逻辑推到极致，或压成 4~10 字跨界判词（如三百字智能屋断电 → `赛博坐牢`）。",
        "   - **赛道 B｜《洋葱新闻 / 是，大臣》冷面制度公文体（Institutional Deadpan）**：用 100% 庄严体面的官方通报、SOP 指南、讣告或临床实验口吻，一本正经地把人类的自私、甩锅与拖延合理化（Gorenz 2024 实测该赛道 AI 与《洋葱新闻》职业作家盲评打平）。",
        "   - **赛道 C｜人类大师逻辑骨架检索迁移（Masterwork Skeleton RAG）**：严禁裸奔凑字，先从下方真迹骨架库挑一把大师验证过的钢架（如“四阶段免责跳过干活”“排中律偷换借钱概念”“荒谬交易死磕契约信用”），再把用户当下的真实材料填进去，最后跑包袱先行句末剃刀。",
        "",
        "---",
        "",
        "## 🏛️ 一、人类喜剧真迹逻辑骨架库（Masterwork Skeletons for RAG）",
        "",
    ]

    for mw in mws:
        lines.append(f"### `{mw['mw_id']}` {mw['source_work']}（{mw['author_or_origin']}，{mw['year_or_era']}）")
        lines.append(f"- **喜剧模式**：{mw['comedy_mode']}")
        lines.append(f"- **真迹切片**：{mw['original_excerpt']}")
        lines.append(f"- **底层钢架**：{mw['structural_skeleton']}")
        lines.append(f"- **迁移用法**：{mw['transfer_rule_for_ai']}")
        lines.append("")

    lines.extend([
        "---",
        "",
        "## ⚙️ 二、十大喜剧机制与真迹标杆（配合包袱先行与正交封锁）",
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
        "## 🔪 三、编剧室淘汰门禁与十大死罪（命中任一立即重做）",
        "",
        "内部起草至少 4~6 个异构候选（严禁共用同一句法骨架！），过五票否决门与以下十大死罪：",
        "",
    ])

    for a in aps:
        lines.append(f"- **`{a['ap_id']}` {a['name']}**：{a['hard_ban_rule']}")
        lines.append(f"  - *对照*：{a['bad_vs_fixed_mini']}")

    lines.extend([
        "",
        "---",
        "",
        "## 🔬 四、人类真迹 vs 微创去幽默（Unfunning）1:1 教学解剖库",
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
    print(f"[OK] Compiled Skill v0.3 to {ROOT_SKILL_PATH} and {NESTED_SKILL_PATH} ({len(lines)} lines)")


if __name__ == "__main__":
    compile_skill()
