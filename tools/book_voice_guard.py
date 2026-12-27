#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
book_voice_guard.py — Deep Human-Voice ("说人话") & Reader-Purity Guard for Book Manuscripts.
Catches subtle 2nd & 3rd-generation AI Chinese writing habits that standard humanizers miss:
1. Backstage AI / engineering leaks in reader-facing text (RAG, DPO, 路由器, 算子, 提示词, etc.).
2. Synthetic PPT compound metaphors ("因果律插座", "总发动机", "高低地位跷跷板", "填空槽位", etc.).
3. Paragraph-ending "越 X 越 Y" moralizing punchline crutch (> 1 per 2000 chars).
4. Semicolon balanced-couplet addiction ("A……；B……", > 2.0 per 1000 chars).
5. Translated literary abstract wrappers ("那份……的笨拙", "那种……的疯劲").
6. Fake folksy storyteller slang & overused 4-char idiom padding ("你一瞅", "往最底下扒", "逗闷子",
   "十万八千里", "威风八面", "彻头彻尾", "义正词严", "鸡毛蒜皮", "豪言壮语", "前仰后合").
7. Emoji variety floor (ensures lively visual landmarks instead of gray text walls).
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

FAKE_FOLKSY_AND_IDIOM_CLICHES = [
    "你一瞅", "往最底下扒", "逗闷子", "扒个精光", "扒得干干净净", "轴劲儿", "疯劲儿",
    "一肚子苦水", "十万八千里", "威风八面", "彻头彻尾", "义正词严", "鸡毛蒜皮",
    "豪言壮语", "滚雪球一样", "前仰后合", "谁端着、谁趴着", "虚荣破了产", "拿自己开一刀",
]

RE_YUE_YUE = re.compile(r"越[^。！？\n]{1,16}越")
RE_NA_FEN_DE = re.compile(r"那(?:份|种|股)[^，。！？\n]{2,16}的[\u4e00-\u9fff]{2,4}")
RE_EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def check_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    zh_chars = max(500, len(re.findall(r"[\u4e00-\u9fff]", text)))
    k_units = zh_chars / 1000.0
    errors = []

    yue_hits = []
    for idx, line in enumerate(lines, 1):
        for kw in BACKSTAGE_AI_LEAKS:
            if kw in line:
                errors.append(f"L{idx} [后台AI工程词泄漏] '{kw}' -> {line.strip()[:72]}")
        for kw in SYNTHETIC_PPT_COMPOUNDS:
            if kw in line:
                errors.append(f"L{idx} [生造PPT概念腔] '{kw}' -> {line.strip()[:72]}")
        for kw in FAKE_FOLKSY_AND_IDIOM_CLICHES:
            if kw in line:
                errors.append(f"L{idx} [假俗语/成语套话腔] '{kw}' -> {line.strip()[:72]}")
        for m in RE_NA_FEN_DE.finditer(line):
            errors.append(f"L{idx} [文艺翻译腔包裹] '{m.group(0)}' -> {line.strip()[:72]}")
        for m in RE_YUE_YUE.finditer(line):
            yue_hits.append((idx, m.group(0)))

    if len(yue_hits) > max(1, int(k_units * 0.4)):
        locs = ", ".join(f"L{i}({tok})" for i, tok in yue_hits[:6])
        errors.append(f"[段尾金句癖] 全文出现 {len(yue_hits)} 次『越…越…』句式: {locs}")

    semicolons = text.count("；")
    semi_per_k = semicolons / k_units
    if semi_per_k > 2.0:
        errors.append(f"[分号工整对仗癖] 分号密度高达 {semi_per_k:.2f}/千字（共 {semicolons} 处，上限 2.0/千字），请拆成自然短句")

    robotic_chai = sum(1 for l in lines if re.search(r"[:：]\s*拆的是", l))
    if robotic_chai >= 3:
        errors.append(f"[机械排比填表腔] 连续出现 {robotic_chai} 次『：拆的是…』句式")

    distinct_emojis = set(RE_EMOJI.findall(text))
    if len(distinct_emojis) < 20:
        errors.append(f"[Emoji多样性不足] 当前仅 {len(distinct_emojis)} 种不同 Emoji（建议 ≥ 25 种丰富场景图标）")

    return errors


def main() -> None:
    targets = [Path(p) for p in sys.argv[1:]]
    if not targets:
        print("Usage: python tools/book_voice_guard.py <markdown_files...>")
        sys.exit(1)

    failed = False
    for t in targets:
        errs = check_file(t)
        distinct_emojis = len(set(RE_EMOJI.findall(t.read_text(encoding="utf-8"))))
        semi_cnt = t.read_text(encoding="utf-8").count("；")
        if errs:
            failed = True
            print(f"[FAIL] {t.name}: 检出 {len(errs)} 处隐性 AI 语言问题")
            for e in errs:
                print("  ↳", e)
        else:
            print(
                f"[PASS] {t.name}: 干净现代人话通过（0 假俗语成语腔，0 金句癖，分号仅 {semi_cnt} 处，含 {distinct_emojis} 种不同 Emoji）"
            )

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
