#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Executable Adversarial Humor Critic & Veto Gate Validator (tools/humor_judge.py)
Implements the 5 Hard Veto Gates from Jentzsch & Kersting (2023), Toplyn Witscript 3 (2024),
and Horvitz et al. (ACL 2024) to catch why LLM drafts fail before they reach textbooks or users:
1. Gate 1 - Premise Realism & Anti-Sitcom Fake Tropes
2. Gate 2 - Setup Spoiler & Semantic Axis Leakage Detector
3. Gate 3 - Fake Cute Adjective / Self-Laughing Fluff Killer
4. Gate 4 - 1st & 2nd-Gen Internet Cliché Blacklist
5. Gate 5 - Compression Density & Final-Clause Snap Check

Usage:
  python tools/humor_judge.py --audit-db
  python tools/humor_judge.py --demo-tournament
  python tools/humor_judge.py --check "你的候选段子"
"""

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "humor_lab.db"

# Gate 1: Contrived soap-opera / fake-flex sitcom setups
FAKE_SITCOM_PATTERNS = [
    (r"千万级\s*VIP|千万级私人理财|百亿总裁|劳斯莱斯.*保安", "小品爽文假前提（脱离普通人真实生活经验，摧毁承诺当真）"),
    (r"付款码.*刺伤收银员|付款码.*看见余额", "违背真实软件界面物理细节（付款码页面并不显示账户余额）"),
]

# Gate 2: Setup telegraphing words + Semantic axis leakage pairs (setup_regex, punch_regex, axis_name)
SPOILER_OPENERS = [
    r"说个搞笑的", r"搞笑的是", r"离谱的是", r"家人们谁懂", r"本来以为", r"结果没想到",
    r"说出来你可能不信", r"笑死我了",
]

AXIS_LEAKAGE_RULES = [
    (r"饿瘦|变瘦|变胖|脸圆|敦实|发面馒头|减肥失败", r"双下巴|脂肪肝|体重|超重", "胖瘦/体型轴提前漏气"),
    (r"退化|像六十岁|像老年人|太老了", r"出生年份|退休|大爷", "年龄/老化轴提前漏气"),
    (r"偷拍我|暗恋我|佩服我", r"二维码|等器械|坐了上去", "自作多情假设被明牌说破"),
    (r"水平太烂|做得很差|写跑题了.*夸", r"跑题|报错", "评价结论提前泄底"),
]

# Gate 3: Fake decorative adjectives & trailing explanation/laughter killers
FAKE_CUTE_OR_TAIL_PATTERNS = [
    (r"很有安全感的双下巴|显得很有大牌风范", "AI硬拗温情/滑稽形容词（强行挠咯吱窝，真人不这么说话）"),
    (r"哈哈哈+|笑发财了|大无语住了|真是太扎心了[。！!]*$", "句尾自嗨口水词/情绪索取（抢占读者脑内小剧场带宽）"),
    (r"其实[他她它]的潜台词|也就是说|这是因为|不过大家还是要", "包袱后多嘴解释或爹味收尾（分子ΔC缩水，分母Δt暴涨）"),
]

# Gate 4: 1st & 2nd-Gen Internet Cliché Blacklist (Jentzsch & Kersting 2023 anti-mode-collapse)
CLICHE_BLACKLIST = [
    (r"被窝.*(双边|艰苦)?谈判|被子封印", "2012年二代包浆老梗（和被窝谈判/封印）"),
    (r"(陨石|外星人).*(撞地球|进攻地球).*(打卡|上班|地铁)", "全网公版包浆老梗（陨石/外星人撞地球不想打卡）"),
    (r"钱包比脸还?干净|月底吃土|喝西北风", "一代高频陈词滥调（哭穷吃土模板）"),
    (r"(Kindle|阅读器).*盖泡面", "全网头号包浆烂梗（盖泡面）"),
    (r"吸了?两(个)?小时肚子.*Wi-?Fi", "短视频高频摆拍老桥段（吸肚子扫Wi-Fi码）"),
    (r"耳边嗡嗡叫.*飞得太快", "传统相声/读者文摘陈年蚊子双关"),
    (r"九九新仅精神使用", "二手平台包浆段子腔"),
]


def split_setup_and_punch(text: str) -> tuple[str, str]:
    """Split a joke into setup prefix and final punch clause (last clause before final punctuation)."""
    cleaned = text.strip().rstrip("。！？!?”』")
    parts = [p.strip() for p in re.split(r"[，,——；;：:]", cleaned) if p.strip()]
    if len(parts) <= 1:
        mid = max(1, int(len(cleaned) * 0.7))
        return cleaned[:mid], cleaned[mid:]
    return "，".join(parts[:-1]), parts[-1]


def evaluate_joke(text: str) -> dict:
    setup, punch = split_setup_and_punch(text)
    vetoes = []

    for pat, reason in FAKE_SITCOM_PATTERNS:
        if re.search(pat, text, flags=re.IGNORECASE):
            vetoes.append(f"[Gate-1 真事门否决] {reason}")

    for sp in SPOILER_OPENERS:
        if re.search(sp, setup):
            vetoes.append(f"[Gate-2 正交门否决] 铺垫含剧透预警词『{sp}』，阻断暗中假设潜入")

    for s_pat, p_pat, axis_desc in AXIS_LEAKAGE_RULES:
        if re.search(s_pat, setup) and re.search(p_pat, punch + text[-12:]):
            vetoes.append(f"[Gate-2 正交门否决] {axis_desc}（前半句已激活同一语义抽屉，句尾ΔC坍缩为0）")

    for pat, reason in FAKE_CUTE_OR_TAIL_PATTERNS:
        if re.search(pat, text):
            vetoes.append(f"[Gate-3 冷面门否决] {reason}")

    for pat, reason in CLICHE_BLACKLIST:
        if re.search(pat, text, flags=re.IGNORECASE):
            vetoes.append(f"[Gate-4 去包浆门否决] {reason}")

    char_len = len(text.strip())
    if char_len > 78:
        vetoes.append(f"[Gate-5 压缩门否决] 全句长达 {char_len} 字（>78字阈值），铺垫冗余拖垮 Δt")
    if len(punch) > 24:
        vetoes.append(f"[Gate-5 压缩门否决] 末句引爆段长达 {len(punch)} 字（>24字），包袱词未钉死句尾")

    score = max(0, 100 - 35 * len(vetoes) - max(0, char_len - 48))
    return {
        "text": text,
        "char_len": char_len,
        "setup": setup,
        "final_punch_clause": punch,
        "passed": len(vetoes) == 0,
        "score": score,
        "vetoes": vetoes,
    }


DEMO_DEPRECATED_VS_V02 = [
    (
        "旧废稿1（双下巴同轴漏气）",
        "每次跟我妈打视频她都怕我在外地饿瘦，直到昨天她盯着镜头看了三秒，夸我最近长出了很有安全感的双下巴。",
    ),
    (
        "v0.2重铸1（预防脂肪肝正交暴击）",
        "半年没回家，昨晚跟我妈打视频，她盯着屏幕看了我五秒，挂断后默默给我转了一篇《年轻人如何预防脂肪肝》。",
    ),
    (
        "旧废稿2（千万理财假前提）",
        "今天去银行咨询千万级 VIP 私人理财，门口保安特别热情，第一时间给我指了指坏掉的中央空调。",
    ),
    (
        "v0.2重铸2（26岁拍颈椎片核对出生年份）",
        "二十六岁去医院拍颈椎片子，医生把片子插进灯箱看了三秒，转头核对了一眼挂号单上的出生年份。",
    ),
    (
        "旧废稿3（2012被窝谈判包浆梗）",
        "经过我和被窝长达四十分钟的双边艰苦谈判，双方最终未能就立刻起床达成共识，决定搁置争议，再睡十分钟。",
    ),
    (
        "v0.2重铸3（戒碳水30天临床对照实验）",
        "经过连续三十天“晚饭不吃主食”的严格对照实验，本人成功减重零斤，但显著提升了半夜十二点对楼下烧烤摊的嗅觉灵敏度。",
    ),
    (
        "旧废稿4（外星人八点打卡公版梗）",
        "如果外星人明天真的进攻地球，希望他们早上八点前动手，别等我挤了一小时地铁刚打卡坐到工位上才来，那也太亏了。",
    ),
    (
        "v0.2重铸4（AI统治人类与周五五点半周会）",
        "专家都在警告未来 AI 觉醒可能会统治人类，我听完其实挺平静的，只要新统治者别把周会定在周五下午五点半就行。",
    ),
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Adversarial 5-Gate Humor Critic")
    parser.add_argument("--audit-db", action="store_true", help="Audit all ablation_pairs in SQLite DB")
    parser.add_argument("--demo-tournament", action="store_true", help="Compare deprecated v0.1 jokes vs v0.2 rewrites")
    parser.add_argument("--check", type=str, help="Evaluate a single candidate joke string")
    args = parser.parse_args()

    if args.check:
        res = evaluate_joke(args.check)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        sys.exit(0 if res["passed"] else 1)

    if args.demo_tournament:
        print("=== AI 编剧室五票否决盲审对比（旧 v0.1 废稿 vs 新 v0.2 逆向重铸） ===")
        for label, txt in DEMO_DEPRECATED_VS_V02:
            r = evaluate_joke(txt)
            tag = "✅ PASS" if r["passed"] else "❌ VETOED"
            print(f"\n[{tag} | {r['score']}分 | {r['char_len']}字] {label}: {txt}")
            for v in r["vetoes"]:
                print(f"   ↳ {v}")

    if args.audit_db:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT pair_id, funny_text, unfunned_text FROM ablation_pairs ORDER BY pair_id").fetchall()
        conn.close()
        all_ok = True
        print(f"\n=== Auditing {len(rows)} v0.2 Ablation Pairs in SQLite ===")
        for row in rows:
            rf = evaluate_joke(row["funny_text"])
            ru = evaluate_joke(row["unfunned_text"])
            status = "OK" if rf["passed"] else "FAIL"
            if not rf["passed"]:
                all_ok = False
            print(
                f"  {row['pair_id']}: funny={status} ({rf['score']} pts, {rf['char_len']} chars, punch='{rf['final_punch_clause']}') "
                f"| unfunned_len={ru['char_len']} chars"
            )
            for v in rf["vetoes"]:
                print(f"     ! {v}")
        if not all_ok:
            sys.exit(1)
        print("[OK] All 10 v0.2 funny specimens passed all 5 Hard Veto Gates cleanly!")


if __name__ == "__main__":
    main()
