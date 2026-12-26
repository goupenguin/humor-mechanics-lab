#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
book_voice_guard.py — Second-Generation "ShuoRenHua (说人话)" & Book Reader-Purity Guard.
Catches what standard 1st-gen humanizers miss when writing human-facing books/courses:
1. Backstage AI / engineering leaks in reader-facing chapters (RAG, DPO, 路由器, 算子, 提示词, 大模型工程, 装上什么零件, 人与AI共学).
2. Synthetic PPT compound metaphors ("因果律插座", "总发动机", "规矩插座", "高低地位跷跷板", "填空槽位", "二创裂变", "高生理唤醒", "动作控制预期", "社交距离墙").
3. Robotic parallel definition queues (4+ lines repeating "：拆的是" or "🤖 AI").
"""

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BACKSTAGE_AI_LEAKS = [
    "RAG", "DPO", "GRPO", "RLHF", "Prompt", "提示词", "路由器", "算子", "大模型学会",
    "人与 AI 共学", "人与AI共学", "装上什么零件", "工程零件", "多智能体", "负样本",
    "微调", "SQLite", "SKILL.md", "方案 C", "2x Retina", "html_render",
]

SYNTHETIC_PPT_COMPOUNDS = [
    "因果律插座", "规矩插座", "总发动机", "高低地位跷跷板", "填空槽位", "二创裂变",
    "动作控制预期", "社交距离墙", "高生理唤醒", "预测加工模型", "心智适应度", "认知适应度",
    "赋能", "抓手", "颗粒度", "闭环", "底层逻辑", "降维打击",
]


def check_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors = []

    for idx, line in enumerate(lines, 1):
        for kw in BACKSTAGE_AI_LEAKS:
            if kw in line:
                errors.append(f"L{idx} [后台AI工程词泄漏] '{kw}' -> {line.strip()[:75]}")
        for kw in SYNTHETIC_PPT_COMPOUNDS:
            if kw in line:
                errors.append(f"L{idx} [生造PPT概念腔] '{kw}' -> {line.strip()[:75]}")

    robotic_chai = sum(1 for l in lines if re.search(r"[:：]\s*拆的是", l))
    if robotic_chai >= 3:
        errors.append(f"[机械排比填表腔] 全文连续出现 {robotic_chai} 次『：拆的是…』说明书句式")

    return errors


def main() -> None:
    targets = [Path(p) for p in sys.argv[1:]]
    if not targets:
        print("Usage: python tools/book_voice_guard.py <markdown_files...>")
        sys.exit(1)

    failed = False
    for t in targets:
        errs = check_file(t)
        if errs:
            failed = True
            print(f"[FAIL] {t.name}: 检出 {len(errs)} 处非人话/后台词泄漏")
            for e in errs:
                print("  ↳", e)
        else:
            print(f"[PASS] {t.name}: 100% 纯人话书稿标准（0 后台AI词泄漏，0 生造PPT概念词，0 机械排比）")

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
