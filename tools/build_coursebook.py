#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile all HUMOR-301 syllabus progress, primary-source reading guides, and completed
lecture manuscripts into a single unified master coursebook:
1. Inside repo (clean relative paths for GitHub): course/HUMOR-301_COMPLETE_COURSEBOOK.md
2. Workspace root (convenient single-click reading in T3 Code / Codex):
   ../HUMOR-301_幽默原理大学研讨课总讲义.md
"""

import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "humor_lab.db"
COURSE_DIR = ROOT / "course"
REPO_BOOK_PATH = COURSE_DIR / "HUMOR-301_COMPLETE_COURSEBOOK.md"
WORKSPACE_BOOK_PATH = ROOT.parent / "HUMOR-301_幽默原理大学研讨课总讲义.md"
STATE_JSON_PATH = ROOT / "STATE.json"

LECTURE_ORDER = [
    ("L01", "L01 · 正篇", COURSE_DIR / "lecture_01_epistemic_debugging.md"),
    ("L01", "L01 · 原典精读专章", COURSE_DIR / "lecture_01b_inside_jokes_and_primary_texts.md"),
    ("L02", "L02 · 正篇", COURSE_DIR / "lecture_02_compression_and_timing.md"),
    ("L03", "L03 · 正篇", COURSE_DIR / "lecture_03_benign_violation.md"),
    ("L03_DONE", "第一单元 · 8分钟散步复盘对话稿", COURSE_DIR / "unit_01_review_dialogue.md"),
]


def discover_active_lectures(active_ids: set[str], taught_ids: set[str]) -> list[tuple[str, Path]]:
    selected = []
    for req_id, label, path in LECTURE_ORDER:
        if req_id in active_ids or (req_id == "L03_DONE" and "L03" in taught_ids):
            selected.append((label, path))
    return selected


def build_master_markdown(asset_prefix: str) -> str:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        lessons = conn.execute("SELECT * FROM curriculum_lessons ORDER BY seq_order").fetchall()
        dives = conn.execute("SELECT * FROM book_deep_dives ORDER BY dive_id").fetchall()
        pairs = conn.execute("SELECT * FROM ablation_pairs ORDER BY pair_id").fetchall()
    finally:
        conn.close()

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    status_icon = {
        "taught": "✅ 已结课",
        "in_progress": "🟢 进行中",
        "next": "🔜 下一讲",
        "queued": "⏳ 待开启",
    }

    out = [
        "# 🎓 HUMOR-301：人类幽默原理、跨学科原典与喜剧工程大学研讨课（总讲义合订本）",
        "",
        f"> 🔄 **自动同步总册**（最近同步：`{ts}`）  ",
        "> 本总讲义由 `tools/build_coursebook.py` 从数据库与分讲讲义自动汇编生成。每次完成新课、原典加餐或思考题复盘后均自动合并至此文档。",
        "",
        "---",
        "",
        "## 🗺️ 一、全课程 12 讲总大纲与实时进度",
        "",
        "| 讲次 | 当前进度 | 所属单元 | 课题名称 | 核心精读文献编号 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in lessons:
        st = status_icon.get(r["status"], r["status"])
        out.append(f"| `{r['lesson_id']}` | {st} | {r['module_name']} | {r['title']} | `{r['linked_lit_ids']}` |")

    out.extend([
        "",
        "---",
        "",
        "## 📚 二、已精读原典文献档案卡（Primary Texts Deep-Dive Index）",
        "",
    ])
    active_ids = {r["lesson_id"] for r in lessons if r["status"] in ("taught", "in_progress")}
    taught_ids = {r["lesson_id"] for r in lessons if r["status"] == "taught"}
    active_dives = [d for d in dives if d["lesson_id"] in active_ids]

    for idx, d in enumerate(active_dives, 1):
        out.append(f"{idx}. **`[{d['dive_id']}]` {d['book_or_paper_title']}**（所属讲次：`{d['lesson_id']}`）")
        out.append(f"   - **核心理论支柱**：{d['key_pillars_summary']}")
        out.append(f"   - **原著经典案例**：{d['canonical_examples_in_text']}")

    out.extend([
        "",
        "---",
        "",
        "## 🔬 三、课堂共创与 1:1 微创去幽默（Unfunning）标本速查",
        "",
    ])
    for p in pairs:
        out.append(f"- **`[{p['pair_id']}]` {p['scene_tag']}**（机制：`{p['mech_id']}`）")
        out.append(f"  1. 😂 **好笑活版**：{p['funny_text']}")
        out.append(f"  2. 😐 **说破死版**：{p['unfunned_text']}")
        out.append(f"  3. 🩺 **生死线诊断**：{p['why_unfunned_died']}")

    out.extend([
        "",
        "---",
        "",
        "## 📖 四、已讲授课程完整讲义正文（按讲次顺序合订）",
        "",
    ])

    for label, path in discover_active_lectures(active_ids, taught_ids):
        if not path.exists():
            continue
        raw = path.read_text(encoding="utf-8").strip()
        # Adjust relative asset paths if writing outside course/
        if asset_prefix != "assets/":
            raw = raw.replace("](assets/", f"]({asset_prefix}")
            raw = raw.replace("](lecture_", f"]({COURSE_DIR.name}/lecture_")
        out.append(f"<!-- ==================== {label}: {path.name} ==================== -->")
        out.append("")
        out.append(raw)
        out.append("")
        out.append("---")
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def sync_seminar_state_json() -> None:
    """Keep root STATE.json 100% coordinated with deep-seminar-skill specification."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        lessons = conn.execute("SELECT lesson_id, status FROM curriculum_lessons ORDER BY seq_order").fetchall()
    finally:
        conn.close()
    completed = [r["lesson_id"] for r in lessons if r["status"] == "taught"]
    active = next((r["lesson_id"] for r in lessons if r["status"] in ("in_progress", "next")), "L12")
    unit_reviews = ["course/unit_01_review_dialogue.md"] if "L03" in completed else []
    state_obj = {
        "course_title": "HUMOR-301：人类幽默原理、跨学科原典与喜剧工程大学研讨课",
        "pedagogy_standard": "deep-seminar-skill (v1.1 3-layer progressive + Scheme C) + humor-mechanics (v0.2.0-writers-room)",
        "current_lecture_id": active,
        "branch_stack": [],
        "completed_lectures": completed,
        "review_queue": [
            {"lesson_id": "L01", "concept": "Covertly Entered Belief (暗中潜入假设 H0 vs 公开解谜 Aha)", "status": "active_spaced_review"}
        ],
        "unit_reviews_generated": unit_reviews,
        "master_coursebook_path": "course/HUMOR-301_COMPLETE_COURSEBOOK.md",
        "auto_sync_after_every_turn": True,
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    STATE_JSON_PATH.write_text(json.dumps(state_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Coordinated STATE.json updated: current={active}, completed={completed}")


def main() -> None:
    sync_seminar_state_json()
    repo_md = build_master_markdown(asset_prefix="assets/")
    REPO_BOOK_PATH.write_text(repo_md, encoding="utf-8")
    print(f"[OK] Built repo master coursebook: {REPO_BOOK_PATH}")

    ws_md = build_master_markdown(asset_prefix="humor-mechanics-lab/course/assets/")
    ws_md = ws_md.replace("](course/lecture_", "](humor-mechanics-lab/course/lecture_")
    WORKSPACE_BOOK_PATH.write_text(ws_md, encoding="utf-8")
    print(f"[OK] Synced workspace single-file coursebook: {WORKSPACE_BOOK_PATH}")


if __name__ == "__main__":
    main()
