#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-Context CLI Manager for Humor Mechanics Lab.
Allows any future AI session (or human) to instantly inspect state, advance lectures,
pick the next modular research batch, query literature, and export JSON snapshots.
"""

import argparse
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "humor_lab.db"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def get_conn() -> sqlite3.Connection:
    if not DB_PATH.exists():
        print(f"[ERROR] Database not found at {DB_PATH}. Run tools/init_and_seed_phase1.py first.")
        sys.exit(1)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def cmd_status(conn: sqlite3.Connection) -> None:
    state = {r["key"]: r["value"] for r in conn.execute("SELECT key, value FROM project_state")}
    counts = {
        "literature_sources": conn.execute("SELECT COUNT(*) FROM literature_sources").fetchone()[0],
        "humor_mechanisms": conn.execute("SELECT COUNT(*) FROM humor_mechanisms").fetchone()[0],
        "anti_patterns": conn.execute("SELECT COUNT(*) FROM anti_patterns").fetchone()[0],
        "ablation_pairs": conn.execute("SELECT COUNT(*) FROM ablation_pairs").fetchone()[0],
        "lessons_taught_or_active": conn.execute(
            "SELECT COUNT(*) FROM curriculum_lessons WHERE status IN ('taught', 'in_progress')"
        ).fetchone()[0],
        "lessons_total": conn.execute("SELECT COUNT(*) FROM curriculum_lessons").fetchone()[0],
        "batches_done": conn.execute("SELECT COUNT(*) FROM roadmap_batches WHERE status = 'done'").fetchone()[0],
        "batches_total": conn.execute("SELECT COUNT(*) FROM roadmap_batches").fetchone()[0],
    }
    total_usd = conn.execute("SELECT SUM(est_budget_usd) FROM roadmap_batches").fetchone()[0] or 0.0
    done_usd = conn.execute("SELECT SUM(est_budget_usd) FROM roadmap_batches WHERE status='done'").fetchone()[0] or 0.0

    cur_lesson = conn.execute(
        "SELECT lesson_id, title, status FROM curriculum_lessons WHERE status IN ('in_progress', 'next') ORDER BY seq_order LIMIT 2"
    ).fetchall()
    next_batch = conn.execute(
        "SELECT batch_id, phase, title, est_budget_usd, sub_friendly_size FROM roadmap_batches WHERE status IN ('in_progress', 'ready', 'pending') ORDER BY batch_id LIMIT 1"
    ).fetchone()

    print("=== Humor Mechanics Lab | 零上下文全局状态面板 ===")
    print(f"当前阶段     : {state.get('current_phase')}")
    print(f"主力语境     : {state.get('primary_context')}")
    print(f"安全围栏模式 : {state.get('guardrail_mode')}")
    print(f"Skill 版本   : {state.get('skill_version')}")
    print("--------------------------------------------------")
    print(
        f"数据库资产   : 文献 {counts['literature_sources']} 篇 | 算子 {counts['humor_mechanisms']} 个 | "
        f"反尬死罪 {counts['anti_patterns']} 条 | 消融对照 {counts['ablation_pairs']} 组"
    )
    print(
        f"研发批次进度 : 已完成 {counts['batches_done']}/{counts['batches_total']} Batches "
        f"(工作量权重进度: {done_usd:.0f} / {total_usd:.0f} pts)"
    )
    if next_batch:
        print(
            f"下一待跑批次 : [{next_batch['batch_id']}] (Phase {next_batch['phase']}, {next_batch['est_budget_usd']:.0f} pts, "
            f"{next_batch['sub_friendly_size']}) -> {next_batch['title']}"
        )
    print("--------------------------------------------------")
    print(f"微课教学进度 : 已开启/完成 {counts['lessons_taught_or_active']}/{counts['lessons_total']} 课")
    for row in cur_lesson:
        print(f"  -> [{row['lesson_id']}] ({row['status']}) {row['title']}")


def cmd_lesson(conn: sqlite3.Connection, action: str, lesson_id: str | None) -> None:
    if action == "list":
        rows = conn.execute("SELECT lesson_id, status, module_name, title FROM curriculum_lessons ORDER BY seq_order").fetchall()
        for r in rows:
            print(f"[{r['lesson_id']}] ({r['status']:11s}) {r['title']}  -- {r['module_name']}")
    elif action in ("next", "show"):
        if action == "next":
            row = conn.execute(
                "SELECT * FROM curriculum_lessons WHERE status IN ('in_progress', 'next', 'queued') ORDER BY seq_order LIMIT 1"
            ).fetchone()
        else:
            row = conn.execute("SELECT * FROM curriculum_lessons WHERE lesson_id = ?", (lesson_id,)).fetchone()
        if not row:
            print("没有待讲微课或未找到指定课号。")
            return
        print(f"=== [{row['lesson_id']}] {row['title']} (状态: {row['status']}) ===")
        print(f"所属单元   : {row['module_name']}")
        print(f"讲义路径   : {row['lecture_file']}")
        print(f"核心追问   : {row['core_question']}")
        print(f"精读文献   : {row['linked_lit_ids']} | 关联机制: {row['linked_mech_ids']} | 对照标本: {row['linked_pair_id']}")
        print(f"核心论点   : {row['core_thesis_plain']}")
        print(f"课后研讨题 : {row['seminar_questions']}")
        if row["linked_pair_id"]:
            pair = conn.execute("SELECT * FROM ablation_pairs WHERE pair_id = ?", (row["linked_pair_id"],)).fetchone()
            if pair:
                print("--- 配套 1:1 消融教具 ---")
                print(f"  [好笑原版] {pair['funny_text']}")
                print(f"  [改坏死版] {pair['unfunned_text']}")
                print(f"  [死因解剖] {pair['why_unfunned_died']}")
    elif action == "complete":
        if not lesson_id:
            print("[ERROR] 请提供要标记完成的课号，例如 L01")
            sys.exit(1)
        ts = now_iso()
        cur = conn.execute("SELECT seq_order FROM curriculum_lessons WHERE lesson_id = ?", (lesson_id,)).fetchone()
        if not cur:
            print(f"[ERROR] 未找到课号 {lesson_id}")
            sys.exit(1)
        conn.execute(
            "UPDATE curriculum_lessons SET status = 'taught', taught_at = ? WHERE lesson_id = ?",
            (ts, lesson_id),
        )
        nxt = conn.execute(
            "SELECT lesson_id FROM curriculum_lessons WHERE seq_order > ? ORDER BY seq_order LIMIT 1",
            (cur["seq_order"],),
        ).fetchone()
        if nxt:
            conn.execute(
                "UPDATE curriculum_lessons SET status = 'next' WHERE lesson_id = ? AND status = 'queued'",
                (nxt["lesson_id"],),
            )
            conn.execute(
                "UPDATE project_state SET value = ?, updated_at = ? WHERE key = 'current_lesson_id'",
                (nxt["lesson_id"], ts),
            )
        conn.commit()
        from init_and_seed_phase1 import export_snapshots
        export_snapshots(conn)
        print(f"[OK] {lesson_id} 已标记为 taught，快照已同步更新。下一课: {nxt['lesson_id'] if nxt else '全部结课！'}")


def cmd_batch(conn: sqlite3.Connection, action: str) -> None:
    if action == "list":
        rows = conn.execute("SELECT * FROM roadmap_batches ORDER BY batch_id").fetchall()
        for r in rows:
            print(
                f"[{r['batch_id']}] Phase {r['phase']} | {r['status']:11s} | {r['est_budget_usd']:4.0f} pts | "
                f"{r['sub_friendly_size']:18s} | {r['title']}"
            )
    elif action == "next":
        r = conn.execute(
            "SELECT * FROM roadmap_batches WHERE status IN ('in_progress', 'ready', 'pending') ORDER BY batch_id LIMIT 1"
        ).fetchone()
        if not r:
            print("所有 20 个研发 Batch 已全部完成！")
            return
        print(f"=== 下一个待执行批次: [{r['batch_id']}] ===")
        print(f"阶段       : {r['phase_name']}")
        print(f"任务目标   : {r['title']}")
        print(f"权重与粒度 : {r['est_budget_usd']:.0f} pts ({r['sub_friendly_size']})")
        print(f"预期交付物 : {r['deliverable']}")


def cmd_lit(conn: sqlite3.Connection, action: str, query: str | None) -> None:
    if action == "list":
        rows = conn.execute(
            "SELECT lit_id, discipline_name, year, authors, title FROM literature_sources ORDER BY lit_id"
        ).fetchall()
        for r in rows:
            print(f"[{r['lit_id']}] ({r['year']}) {r['title']} — {r['authors']} [{r['discipline_name']}]")
    elif action == "search":
        q = f"%{query or ''}%"
        rows = conn.execute(
            """SELECT * FROM literature_sources
               WHERE title LIKE ? OR authors LIKE ? OR core_thesis LIKE ?
                  OR cn_internet_mapping LIKE ? OR ai_actionable_insight LIKE ?
               ORDER BY lit_id""",
            (q, q, q, q, q),
        ).fetchall()
        print(f"匹配 '{query}' 共 {len(rows)} 条文献：")
        for r in rows:
            print(f"\n[{r['lit_id']}] {r['title']} ({r['authors']}, {r['year']})")
            print(f"  核心原理: {r['core_thesis']}")
            print(f"  AI 转化 : {r['ai_actionable_insight']}")
            print(f"  中文映射: {r['cn_internet_mapping']}")


def cmd_export(conn: sqlite3.Connection) -> None:
    from init_and_seed_phase1 import export_snapshots
    export_snapshots(conn)
    print("[OK] 已将 SQLite 全表同步导出至 data/exports/*.json 与 docs/PHASE1_ATLAS.md")


def main() -> None:
    parser = argparse.ArgumentParser(description="Humor Mechanics Lab CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show zero-context project dashboard")

    p_les = sub.add_parser("lesson", help="Manage bite-sized lessons")
    p_les.add_argument("action", choices=["list", "next", "show", "complete"])
    p_les.add_argument("lesson_id", nargs="?", default=None)

    p_bat = sub.add_parser("batch", help="Inspect modular resumable research batches")
    p_bat.add_argument("action", choices=["list", "next"])

    p_lit = sub.add_parser("lit", help="Query interdisciplinary literature")
    p_lit.add_argument("action", choices=["list", "search"])
    p_lit.add_argument("query", nargs="?", default=None)

    sub.add_parser("export", help="Export DB tables to JSON & Markdown snapshots")

    args = parser.parse_args()
    conn = get_conn()
    try:
        if args.cmd == "status":
            cmd_status(conn)
        elif args.cmd == "lesson":
            cmd_lesson(conn, args.action, args.lesson_id)
        elif args.cmd == "batch":
            cmd_batch(conn, args.action)
        elif args.cmd == "lit":
            cmd_lit(conn, args.action, args.query)
        elif args.cmd == "export":
            cmd_export(conn)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
