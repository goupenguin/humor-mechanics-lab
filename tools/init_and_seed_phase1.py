#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Initialize SQLite database (data/humor_lab.db) and seed Phase 1 foundational data:
- 8 interdisciplinary tracks, 24 verified primary/ACL/EMNLP/Nature milestone works
- 10 computational humor mechanisms (operators + failure pathologies)
- 10 AI humor anti-patterns (RLHF failure modes & hard bans)
- 6 Chinese-internet all-ages 1:1 ablation pairs (Funny vs. Unfunned/Killed)
- 12 university-seminar lectures ("HUMOR-301")
- 20 modular batches for zero-context resumability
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
EXPORT_DIR = ROOT / "data" / "exports"
DOCS_DIR = ROOT / "docs"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS project_state (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS roadmap_batches (
    batch_id TEXT PRIMARY KEY,
    phase INTEGER NOT NULL,
    phase_name TEXT NOT NULL,
    title TEXT NOT NULL,
    est_budget_usd REAL NOT NULL,
    sub_friendly_size TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('done', 'in_progress', 'ready', 'pending')),
    deliverable TEXT NOT NULL,
    completed_at TEXT,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS literature_sources (
    lit_id TEXT PRIMARY KEY,
    discipline_code TEXT NOT NULL,
    discipline_name TEXT NOT NULL,
    title TEXT NOT NULL,
    authors TEXT NOT NULL,
    year INTEGER NOT NULL,
    venue_or_book TEXT NOT NULL,
    core_thesis TEXT NOT NULL,
    causal_formula TEXT NOT NULL,
    blind_spot TEXT NOT NULL,
    ai_actionable_insight TEXT NOT NULL,
    cn_internet_mapping TEXT NOT NULL,
    verification_tag TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS humor_mechanisms (
    mech_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    en_name TEXT NOT NULL,
    cognitive_stage TEXT NOT NULL,
    source_lit_ids TEXT NOT NULL,
    principle_summary TEXT NOT NULL,
    generative_operator TEXT NOT NULL,
    diagnostic_probe TEXT NOT NULL,
    failure_pathology TEXT NOT NULL,
    cn_all_ages_example TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS anti_patterns (
    ap_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    symptom TEXT NOT NULL,
    llm_root_cause TEXT NOT NULL,
    hard_ban_rule TEXT NOT NULL,
    bad_vs_fixed_mini TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ablation_pairs (
    pair_id TEXT PRIMARY KEY,
    mech_id TEXT NOT NULL,
    scene_tag TEXT NOT NULL,
    funny_text TEXT NOT NULL,
    unfunned_text TEXT NOT NULL,
    victim_hidden_assumption TEXT NOT NULL,
    pivot_word_or_logic TEXT NOT NULL,
    why_unfunned_died TEXT NOT NULL,
    age_guardrail TEXT NOT NULL DEFAULT 'ALL_AGES',
    FOREIGN KEY (mech_id) REFERENCES humor_mechanisms(mech_id)
);

CREATE TABLE IF NOT EXISTS curriculum_lessons (
    lesson_id TEXT PRIMARY KEY,
    seq_order INTEGER NOT NULL UNIQUE,
    module_name TEXT NOT NULL,
    title TEXT NOT NULL,
    core_question TEXT NOT NULL,
    linked_lit_ids TEXT NOT NULL,
    linked_mech_ids TEXT NOT NULL,
    linked_pair_id TEXT,
    lecture_file TEXT,
    core_thesis_plain TEXT NOT NULL,
    seminar_questions TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('taught', 'in_progress', 'next', 'queued')),
    taught_at TEXT
);

CREATE TABLE IF NOT EXISTS book_deep_dives (
    dive_id TEXT PRIMARY KEY,
    lit_id TEXT NOT NULL,
    lesson_id TEXT NOT NULL,
    lecture_md_path TEXT NOT NULL,
    book_or_paper_title TEXT NOT NULL,
    key_pillars_summary TEXT NOT NULL,
    canonical_examples_in_text TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (lit_id) REFERENCES literature_sources(lit_id)
);
"""


LITERATURE_SEED = [
    # 1. 古典哲学与三大基石 (PHIL)
    (
        "LIT-PHIL-01", "PHIL", "1. 古典哲学与三大基石",
        "Leviathan / Human Nature (Sudden Glory & Superiority Theory)",
        "Thomas Hobbes (extending Plato & Aristotle)", 1651, "Leviathan, Part I, Ch. 6",
        "笑源于『突然的荣耀感（Sudden Glory）』：突然意识到自己比别人（或比上一秒那个愚蠢的自己）高明一点点时产生的瞬间优越快感。",
        "Mirth = Sudden_Comparison(Self_Now > Target_Flaw_or_Past_Self)",
        "无法解释纯双关语、荒诞无厘头或对并无缺陷的事物发笑；若优越感过强而无共情，会变成霸凌而非好笑。",
        "AI 绝对不能以『居高临下嘲笑弱者』写笑话（那叫刻薄）；把调侃对象设为『自己刚才犯傻的瞬间』或『人人共有的狼狈』（自嘲=对一秒前那个自己的优越感），安全且极易引发共鸣。",
        "中文互联网『小丑竟是我自己』『脆皮大学生』『打工人自嘲文学』：全靠把自己放低半格，让读者获得零负担的共鸣式优越感。",
        "verified_primary"
    ),
    (
        "LIT-PHIL-02", "PHIL", "1. 古典哲学与三大基石",
        "Critique of Judgment (Expectation Transformed into Nothing)",
        "Immanuel Kant", 1790, "Kritik der Urteilskraft, §54",
        "笑产生于『一种高度紧绷的期待，突然之间化为乌有（plötzliche Verwandlung einer gespannten Erwartung in nichts）』。",
        "Laughter = High_Tension_Expectation → Instant_Zero_Threat_Collapse",
        "只讲了期待落空，但没解释为什么有的期待落空让人愤怒（比如外卖撒了），有的却让人发笑。",
        "铺垫（Setup）的任务不是搞笑，而是『把期待的弓拉满』——铺垫越像真的、越严肃正经，最后一秒抽掉梯子时弹性势能释放越猛。",
        "中文网帖经典『一本正经胡说八道』或知乎长文神转折：前面三百字极其严谨的学术/职场推理，最后一句突然落到『所以我决定今天中午吃麻辣烫』。",
        "verified_primary"
    ),
    (
        "LIT-PHIL-03", "PHIL", "1. 古典哲学与三大基石",
        "Le Rire: Essai sur la signification du comique (《笑：论滑稽的意义》)",
        "Henri Bergson (柏格森)", 1900, "Revue de Paris / Félix Alcan",
        "滑稽的本质是『镶嵌在活人身上的机械性（Something mechanical encrusted on the living）』：生命本该灵活应变，当一个活人像机器、程序或强迫症一样死板套用规则撞上现实意外时，最好笑。",
        "Comic = Living_Human_Agent × Rigid_Mechanical_Rule_Execution_in_Wrong_Context",
        "偏向行为与性格喜剧，对纯语音谐音或纯智力机锋覆盖有限。",
        "给 AI 造角色喜剧的黄金法则：不要让角色『故意装疯卖傻』，而要让角色『极度认真、极度死板地执行一套不合时宜的职业习惯或逻辑』。",
        "中文互联网『职业病犯了』段子（如程序员用代码逻辑哄对象、老师下班后训狗像训班主任晚自习、客服腔吵架『亲亲这边建议您直接滚呢』）。",
        "verified_primary"
    ),
    (
        "LIT-PHIL-04", "PHIL", "1. 古典哲学与三大基石",
        "Jokes and Their Relation to the Unconscious (《诙谐及其与无意识的关系》)",
        "Sigmund Freud (弗洛伊德)", 1905, "Franz Deuticke, Vienna",
        "宣泄/能量节省论（Relief Theory）：平时用来压抑焦虑、禁忌或维持体面的心理审查机制很耗能；笑话通过『凝缩、移置、双关』走了一条认知捷径，让原本紧绷的心理防御能量瞬间省下来变成笑声释放。",
        "Laugh_Energy = Saved_Psychic_Inhibition_Cost(Taboo_or_Anxiety_via_Clever_Disguise)",
        "传统精神分析能量假说难以直接生理量化，但它对『体面人破防瞬间』的洞察至今无人能替。",
        "好笑的话题往往藏在『大家心里都烦、但平时碍于体面不好直说』的微小痛点里（周一早会、已读不回、过年亲戚盘问）。替听众用机智外壳刺破那层体面，就能触发释压大笑。",
        "『发疯文学』『嘴替神评』『高情商vs低情商职场翻译机』：本质就是替打工人在安全红线内把憋着的怨气用荒诞修辞释放出来。",
        "verified_primary"
    ),

    # 2. 形式语言学与语用学 (LING)
    (
        "LIT-LING-01", "LING", "2. 形式语言学与语用学",
        "Semantic Mechanisms of Humor (SSTH: 语义脚本幽默理论)",
        "Victor Raskin", 1985, "D. Reidel Publishing Company",
        "一段文本好笑的充要语言学条件：(1) 这段话同时兼容两个不同的语义脚本（Script Overlap）；(2) 这两个脚本在底层维度上彼此对立（Script Opposition，如真/假、高尚/琐碎、生/死、专家/外行），并由一个触发词瞬间翻转。",
        "Joke = Text_Compatible_With(Script_A ∩ Script_B) WHERE Opposite(Script_A, Script_B) + Trigger_Switch",
        "解释了短笑话的静态必要条件，但没区分『平庸双关』与『神级笑话』的高下节奏。",
        "写段子严禁『单轨硬拗』：铺垫里的每一个词必须同时在明线（Script A，高概率日常解释）和暗线（Script B，低概率荒诞真相）里都讲得通！",
        "经典网评反转：『医生说我这病只要保持心情愉快就行，听完我心情立刻好多了——直到我看了一眼账单。』（更有甚者：同一句话在『深情表白脚本』与『讨债/点外卖脚本』间完全重叠）。",
        "verified_primary"
    ),
    (
        "LIT-LING-02", "LING", "2. 形式语言学与语用学",
        "Joke Similarity and Joke Representation Model: Toward a General Theory of Verbal Humor (GTVH)",
        "Salvatore Attardo & Victor Raskin", 1991, "HUMOR: International Journal of Humor Research, 4(3-4), 293-347",
        "将所有言语幽默拆解为 6 层可调参数（六大知识资源 KR）：1.脚本对立(SO) 2.逻辑机制(LM，如虚假类比、因果倒置、花园路径歧义) 3.情境(SI) 4.靶标(TA) 5.叙事策略(NS) 6.语言表层排布(LA，尤其是Punchline的最终词位)。",
        "Humor_Instance = Render(SO, LM, SI, TA, NS, LA_final_position_punch)",
        "列出了零件清单，但未给出认知神经层面的惊讶度最优区间。",
        "这是把幽默拆成可分步执行流程的直接蓝图。特别是 LA 层规律：触发脚本翻转的那个关键信息词，应尽量放在句子的最末尾，后面不要再拖泥带水跟状语或解释。",
        "中文段子改稿第一刀：把『我因为太穷所以去银行办VIP被保安当成修空调的了』改成『我去银行咨询VIP理财，保安热情地给我指了指坏掉的中央空调。』——关键翻转词钉死句末。",
        "verified_primary"
    ),
    (
        "LIT-LING-03", "LING", "2. 形式语言学与语用学",
        "Logic and Conversation (Cooperative Principle & Conversational Implicature)",
        "H. Paul Grice", 1975, "Syntax and Semantics, Vol. 3, 41-58",
        "人类正常沟通默认遵守合作原则四准则（量：信息适量；质：说真话；关系：切题；方式：清晰无歧义）。冷面幽默、反讽与神吐槽的核心技术，就是『表面一本正经地公然违背其中一条准则』，逼听众自己算出言外之意。",
        "Deadpan_Irony = Ostensible_Violation_of(Quantity | Quality | Relation | Manner) → Implicature_Pop",
        "并非所有违背准则都好笑（胡言乱语也违背准则），必须保证听众能瞬间反推出说话人的真实意图。",
        "专门治 AI 说话太满、太爱解释的毛病！训练 AI 用『故意少说半句（违背量准则）』或『极度精确地答非所问（违背关系准则）』制造高级冷幽默。",
        "中文互联网神回复：问『这道菜怎么做得这么难吃还能开下去？』答『可能老板掌握了某种不靠回头客也能交房租的商业模式，比如房东就是他自己。』/ 问『你觉得我唱歌怎么样？』答『我觉得你很有勇气。』（违背关系准则实现礼貌暴击）。",
        "verified_primary"
    ),

    # 3. 实验心理学 (PSYCH)
    (
        "LIT-PSYCH-01", "PSYCH", "3. 实验心理学",
        "A Two-Stage Model for the Appreciation of Jokes and Cartoons",
        "Jerry M. Suls", 1972, "The Psychology of Humor (Academic Press), 81-100",
        "失谐-消解（Incongruity-Resolution）两阶段信息处理模型：读者读到结尾遇到预期违背（失谐）→ 触发大脑快速搜索一条认知规则去解释这个违背 → 若瞬间找到规则使失谐合理化则发笑；若没遇到失谐=平淡；若找不到规则=困惑。",
        "If Surprise == 0 → Boring; Else If Rule_Found_Fast → Laugh; Else → Confusion",
        "纯荒诞无厘头（Nonsense humor）有时并不完全消解，但大部分叙事与语言幽默严格服从该两阶段检验。",
        "AI 写完梗必须过两道独立探针：探针1测『能不能提前猜到』（防无失谐），探针2测『陌生读者1秒内能不能找回逻辑桥』（防纯困惑谜语）。",
        "『弱智吧』高赞帖之所以让人发笑，不是因为胡说，而是初看极其离谱（强失谐），细想半秒发现它在字面逻辑上居然自洽（强消解），例如：『只要我睡得够快，寂寞就追不上我』『熬夜对身体不好，所以我建议直接通宵』。没有消解的纯胡话只会让人困惑。",
        "verified_primary"
    ),
    (
        "LIT-PSYCH-02", "PSYCH", "3. 实验心理学",
        "Humor Elicitation in Interpersonal Interaction (Comprehension-Elaboration Inverted-U)",
        "Robert S. Wyer & James E. Collins", 1992, "Psychological Review, 99(4), 663-688",
        "理解难度与好笑程度呈严格的『倒 U 型曲线（Inverted-U Curve）』：太容易理解（0.1秒直给）没有认知奖赏；太难理解（超过3秒像做奥数题）耗尽认知乐趣；处于『恰到好处的小卡顿后豁然开朗』甜点区时最好笑。",
        "Amusement = Inverted_U(Cognitive_Comprehension_Difficulty) * Elaboration_Richness",
        "不同受众的背景知识不同，甜点区的位置会随圈层黑话移动。",
        "严禁 AI 把包袱嚼碎喂到嘴里！写完初稿后，故意删掉连接处的『因为/也就是说/原来是』，把认知难度从 0.1 秒回调到 0.8 秒的倒 U 顶点。",
        "B站弹幕与评论区『留白艺术』：不说『他厨艺太差把菜烧糊了像碳一样』，只说『这道菜甚至可以直接拿去给火锅当燃料。』多留半步画面让读者自己脑补。",
        "verified_primary"
    ),
    (
        "LIT-PSYCH-03", "PSYCH", "3. 实验心理学",
        "Benign Violations: Making Immoral Behavior Funny (良性冒犯理论 BVT)",
        "A. Peter McGraw & Caleb Warren", 2010, "Psychological Science, 21(8), 1141-1149",
        "现代幽默心理学最具统治力的统合公式：笑点必须同时满足三个条件：(1) 存在某种规范、逻辑、体面或预期的『冒犯/破格（Violation）』；(2) 该情境在当下被感知为『安全良性（Benign）』；(3) 两者被同时感知。心理距离（时间、空间、关系、假想性）调节两者平衡。",
        "Humor = Violation(Norm | Logic | Dignity) ∩ Benign(Safe | Playful | Psychological_Distance)",
        "对纯智力文字双关的解释需要把『语言规范被打破』也广义定义为一种 Violation。",
        "这就是你提出的『全年龄阶段 vs 后续围栏（Guardrail）』的精确数学旋钮！在全年龄模式下，我们把 Violation 锁定在『打破常识习惯、打破语言惯性、温和打破成年人的体面假装』，确保 Benign=100%，照样爆笑且零伤害！",
        "全年龄良性冒犯典范：小孩一本正经用大人的客套话怼大人、宠物拆家后装无辜、打工人对闹钟的深仇大恨——既有『破格（Violation）』，又绝对安全无害（Benign）。",
        "verified_primary"
    ),
    (
        "LIT-PSYCH-04", "PSYCH", "3. 实验心理学",
        "Too Close for Comfort, or Too Far to Care? Finding Humor in Distant Tragedies and Close Mishaps",
        "A. Peter McGraw, Caleb Warren, Lawrence E. Williams & Bridget Leonard", 2012, "Psychological Science, 23(10), 1215-1223",
        "发现了心理距离（时间、空间、社会关系、假想度）调节好笑程度的『双向交叉定律』：大惨事/重度破格必须拉远距离才好笑（离太近是真痛苦 Too soon）；而小磕绊/轻度狼狈恰恰相反，心理距离越近越好笑（发生在刚刚、自己或熟人身上最可乐，离太远则无聊 Too far to care）。",
        "Severe_Violation × Far_Distance → Funny; Mild_Mishap × Close_Distance → Funny",
        "心理距离甜点位置仍受个体对具体道德规范承诺强度的影响。",
        "写全年龄生活喜剧时，日常小糗事必须用第一人称『我刚刚…』把距离拉到最近以放大破格感；若涉及宏大危机则用『如果明天陨石撞地球…』把假想距离拉到最远以保障安全感。",
        "脱口秀与日常网帖铁律：讲小糗事永远说『今天早上我在地铁上…』（零距离），绝不说『五年前我远房表叔的一个同事在地铁上…』（距离太远直接冷场）。",
        "verified_primary"
    ),

    # 4. 认知科学与心智进化 (COG)
    (
        "LIT-COG-01", "COG", "4. 认知科学与心智进化",
        "The Act of Creation (Bisociation: 双重联结理论)",
        "Arthur Koestler", 1964, "Hutchinson & Co., London",
        "一切创造力（幽默 Ha-ha!、科学发现 Aha!、艺术感叹 Ah...）同源，都源于『双重联结（Bisociation）』：把两个平时风马牛不相及、各自内部逻辑自洽的认知矩阵（Matrix M1 与 Matrix M2），在某一个交叉点上强行碰撞打通。情绪张力瞬间泄放就是笑（Ha-ha）。",
        "Creativity_and_Humor = Intersection_Point(Self_Consistent_Matrix_1, Orthogonal_Matrix_2)",
        "指出了跨界碰撞的几何结构，但需要结合心智调试理论才能解释为什么碰撞会产生生理快感。",
        "给写作增加『跨领域语体嫁接』练习：写职场琐事时借用动物世界解说词的语体；写做饭翻车时借用实验事故报告的语体——两个领域隔得越远、各自内部说话越严肃认真，交叉点反差越强。",
        "中文互联网百试不爽的『跨界解说体』：用《走近科学》或《动物世界》赵忠祥腔调解说室友早上起床找眼镜；用上市公司财报黑话写自己月底只剩15块钱（『流动性面临阶段性结构调整』）。",
        "verified_primary"
    ),
    (
        "LIT-COG-02", "COG", "4. 认知科学与心智进化",
        "Inside Jokes: Using Humor to Reverse-Engineer the Mind (心智排错理论)",
        "Matthew M. Hurley, Daniel C. Dennett & Reginald B. Adams Jr.", 2011, "MIT Press",
        "回答了演化层面的核心追问『大脑为什么进化出笑？』：人脑为了省力求快，每时每刻都在用启发式快系统悄悄往工作记忆里塞『未经核实的默认假设（Covertly entered beliefs）』。当你突然发现自己居然被自己暗自补全的默认画面骗了、且现实并无危险时，大脑奖赏回路激活以奖励这次『认知纠错（Epistemic Debugging）』——这就是笑，也解释了为什么『回家看见空调漏水（无预先暗中脑补）』和『侦探小说破案（公开猜谜的 Aha!）』不会让人发笑。",
        "Mirth_Reward = Safe_Context × Catching_Self_Generated_Bug(Covertly_Entered_Belief_in_Working_Memory)",
        "要求假设必须是听众『毫无防备自己暗中补进去的（Covert）』；但该理论对『重看第二遍已知结局的喜剧仍会发笑』以及『无语义误导的纯肢体滑稽』解释力有限，需结合柏格森机械论与社会信号理论补齐。",
        "本课程第一讲的核心文献。好笑不是把句子写得滑稽，而是前半句平实自然地留出空白，让读者大脑自动补全默认画面 A，最后几个字再用具体事实表明真相其实是 B——一旦提前剧透或事后多嘴解释，排错快感就会消失。",
        "贴切实例：『在咖啡馆坐了一下午，斜对面女生一直举手机往我这边拍，搞得我硬是挺直腰板悄悄吸了两小时肚子——走的时候回头发现，我后脑勺墙上贴着店里的 Wi-Fi 二维码。』（以及体检报告『完全不像三十岁——更像五十岁的』）。",
        "verified_primary"
    ),

    # 5. 神经科学与信息论 (NEURO)
    (
        "LIT-NEURO-01", "NEURO", "5. 神经科学与信息论",
        "The Functional Anatomy of Humor: Segregating Cognitive and Affective Components",
        "Vinod Goel & Raymond J. Dolan", 2001, "Nature Neuroscience, 4(3), 237-238",
        "利用事件相关 fMRI 首次在活体人脑中分离出幽默的两个硬件回路：『听懂梗（认知解谜）』走不同模态的额颞叶通路（语义梗走颞叶后部，语音双关走左额下回布洛卡区附近），但无论哪种梗，只要真正觉得『好笑（愉悦奖赏）』，最终都汇聚激活**腹内侧前额叶（VmPFC）**多巴胺奖赏中枢！",
        "Brain_Humor = Modality_Specific_Resolution(Frontotemporal) → Unified_Reward_Spike(VmPFC)",
        "fMRI 时间分辨率有限，但证明了谐音双关（浅层语音回路）与深层语义反转（概念整合回路）认知深度截然不同，最终都要靠奖赏落差兑现。",
        "为什么谐音烂梗容易让人翻白眼？因为它在语音皮层太浅层就触发，如果缺乏语义层面的二次合理化，VmPFC 奖赏极弱。AI 必须优先攻克『深层语义概念反转』，慎用低成本纯谐音！",
        "中文脱口秀界共识『谐音梗扣钱』的脑科学证据：纯同音字替换只能蹭一下左额下回语音区；只有像高水平双关那样『音同且两层语义都扎进痛点』才能真正点燃 VmPFC 爆笑。",
        "verified_primary"
    ),
    (
        "LIT-NEURO-02", "NEURO", "5. 神经科学与信息论",
        "Driven by Compression Progress: A Simple Principle Explains Essential Aspects of Subjective Beauty, Novelty, Surprise, Interestingness, Attention, Curiosity, Creativity, Art, Science, Music, Jokes",
        "Jürgen Schmidhuber", 2009, "Cognitive Computation / Anticipatory Behavior in Adaptive Learning Systems (Springer), 48-76",
        "用纯信息论给出了幽默的数学导数定义：人脑是一个不断压缩观测数据流的预测器。铺垫建立常规编码框架，包袱突然引入看似无法压缩的意外数据，紧接着大脑发现一条隐藏捷径，使整段信息所需的编码比特数（描述长度）瞬间暴跌！**主观快乐（好笑度）正比于数据压缩进度的瞬时一阶导数（瞬间省下了多少比特）！**",
        "Fun_Intensity ∝ d(Compression_Efficiency) / dt = Bit_Drop_Delta / Resolution_Time_dt",
        "纯粹算法视角未纳入社会禁忌情绪放大器，但对『字数经济性（Word Economy）』的解释力天下无敌。",
        "看公式分母 `dt` 和分子 `Bit_Drop`！多写 5 个废话解释词，不仅稀释了比特落差分子，还把理解时间分母 `dt` 拉长了 3 倍，导数（好笑度）直接暴跌 80%！所以**删废话就是提导数**！",
        "为什么神评往往只有 4~12 个字？（如长篇大论炫耀复杂的智能家居系统停电后连门都打不开，神评只有四个字：『赛博坐牢』）——极小字数瞬间压缩整篇荒诞，压缩率导数拉满！",
        "verified_primary"
    ),

    # 6. 演化人类学与社会信号 (ANTHRO)
    (
        "LIT-ANTHRO-01", "ANTHRO", "6. 演化人类学与社会信号",
        "Laughter: A Scientific Investigation",
        "Robert R. Provine", 2000, "Viking / Penguin Press",
        "在街头、商场对 1,200 次真实人类自然发笑做田野偷听记录后震惊发现：现实生活里不到 10%~20% 的笑是由传统『结构化笑话』引发的！超过 80% 的真实发笑源于日常对话中的轻微自嘲、荒诞共鸣、默契接话与社交破冰信号。",
        "Natural_Laughter = 80%_Social_Bonding_Playfulness + 20%_Formal_Joke_Structures",
        "提醒研究者千万别把幽默窄化成『讲段子比赛』。",
        "AI 幽默 Skill 不能只会像报菜名一样讲『从前有个人…』的罐头笑话！真正的中文互联网高手感，体现在日常聊天里的**顺手现挂、精准比喻、温和自嘲与接话吐槽**。",
        "微信群聊、小红书评论区、朋友日常吐槽里的『哈哈哈哈救命太真实了』：没有传统笑话格式，全是『精准戳中共同生活细节 + 半步夸张形容』。",
        "verified_primary"
    ),
    (
        "LIT-ANTHRO-02", "ANTHRO", "6. 演化人类学与社会信号",
        "The Evolution and Functions of Laughter and Humor: A Synthetic Approach",
        "Matthew Gervais & David Sloan Wilson", 2005, "The Quarterly Review of Biology, 80(4), 395-430",
        "严格区分了生理自发的真笑（Duchenne Laughter，眼轮匝肌收缩）与社交礼貌假笑（Non-Duchenne）；证明幽默起源于灵长类动物打闹时的『玩耍信号（Play Signal：张嘴喘气代表“我这一下不是真咬你，咱们是安全的”）』，后演化为人类在复杂社会中共享认知失谐的安全广播。",
        "Duchenne_Laugh = Non_Serious_Social_Incongruity + Explicit_Play_Frame_Signal",
        "解释了为什么『语境氛围（Play Frame）』一旦变成严肃说教或真生气，再精巧的梗也笑不出来。",
        "AI 输出幽默时绝对不能带『说教尾巴』（例如讲完个笑话在最后补一句“其实我们还是要注意健康哦”），那一句正经叮嘱会瞬间摧毁 Play Frame（玩耍场），让真笑瞬间凝固成尴尬假笑！",
        "最毁气氛的 AI 回复模式：先讲两句俏皮话，最后来一句『不过话说回来，大家还是要理性看待、积极沟通哦~』——必须把这种『爹味收尾』列入死刑黑名单。",
        "verified_primary"
    ),

    # 7. 一线喜剧工程学：中西实战手艺 (CRAFT)
    (
        "LIT-CRAFT-01", "CRAFT", "7. 一线喜剧工程学(中西)",
        "Step by Step to Stand-Up Comedy (Greg Dean 双故事与连接器工程学)",
        "Greg Dean", 2000, "Heinemann Drama",
        "把单口喜剧写作从玄学变成可复现的机械图纸：观众听铺垫脑补的是『第一故事（Story 1）』；铺垫里藏着一个多义连接器（Connector，一个词、一个假设或一个画面细节）；包袱通过这个连接器瞬间把整件事拽进完全意想不到的『第二故事（Story 2）』。",
        "Setup(Builds_Story_1_via_Connector_C) → Punch(Reveals_C_Actually_Belongs_to_Story_2)",
        "偏重单口短包袱（One-liner / Setup-Punch），长段叙事需叠加角色态度（Attitude）。",
        "给 AI 提供了可分步执行的逆向造梗法：先找连接器 C（一件事能被误读成的两种截然不同的动机），先写死 Story 2（底），再倒推写出完全不露破绽的 Story 1（铺垫）！",
        "脱口秀开放麦标准手艺：比如连接器是『每天早上在地铁上被人挤得双脚离地』→ Story 1（通勤惨）→ Story 2（『这是我三十岁以后唯一不用花钱还能体验悬浮飞行的机会』）。",
        "verified_primary"
    ),
    (
        "LIT-CRAFT-02", "CRAFT", "7. 一线喜剧工程学(中西)",
        "How to Write Funny: Your Serious, Step-By-Step Blueprint For Creating Incredibly, Irresistibly Funny Scripts (洋葱新闻 11 滤镜)",
        "Scott Dikkers (Founder of The Onion)", 2015, "CreateSpace / How to Write Funny",
        "《洋葱新闻》创始人提炼的 11 种工业化滑稽滤镜（Funny Filters）：反讽（Irony）、角色性格死磕（Character）、震惊反差（Shock/Subversion）、极度夸张（Hyperbole）、文字游戏（Wordplay）、指代错位（Reference/juxtaposition）、疯癫失控（Madcap）、戏仿（Parody）、精准类比（Analogy）、错置焦点（Misplaced Focus，大事发生时只盯着鸡毛蒜皮的小事）、元幽默（Meta-humor）。",
        "Funny_Headline = Subtext_Truth × Combine_2_to_3_Filters(e.g., Misplaced_Focus + Parody + Deadpan)",
        "单用 1 层滤镜容易单薄，《洋葱》内部审稿要求一条好标题通常叠加 2~3 层滤镜且服务于同一个核心讽刺真相（Subtext）。",
        "特别适合训练『错置焦点（Misplaced Focus）』写法：中文评论区里最让人忍俊不禁的吐槽，往往不是正面评价大事，而是在宏大场景里死死盯住一个极度琐碎的生活小细节。",
        "中文互联网神级『错置焦点』：看科幻大片外星飞船降临摧毁写字楼，弹幕飘过：『太好了，明天早会PPT不用交了』『请问这种情况下钉钉没打卡算旷工吗？』",
        "verified_primary"
    ),
    (
        "LIT-CRAFT-03", "CRAFT", "7. 一线喜剧工程学(中西)",
        "中国传统相声与日式漫才节奏工程学：铺平垫稳、三翻四抖、捧逗/装傻吐槽双人动力学",
        "侯宝林、薛宝琨《相声溯源》及现代漫才（Boke-Tsukkomi）剧作法；实证参见 C3 Dataset (ACL 2023)", 1980, "人民文学出版社 / ACL 2023 Proceedings (Can Language Models Make Fun?)",
        "东方喜剧独步天下的节奏律：(1)『铺平垫稳』——前提哪怕再荒诞，前面的日常细节必须交代得像真事一样瓷实；(2)『三翻四抖』——第1次建立规律，第2次巩固预期，第3次加码蓄力，第4次反方向猛抖包袱（Rule of Three 东方加强版）；(3)『装傻（逗/Boke）+ 吐槽（捧/Tsukkomi）』——吐槽役本质上是观众在台上的替身，用最精准的一句大白话把失谐点喊出来完成二次引爆！",
        "Rhythm = Establish(1) → Reinforce(2) → Escalate_or_Twist(3/4) + Audience_Avatar_Tsukkomi",
        "如果前两翻没垫稳或节奏拖沓，第三四抖就会泄气。",
        "直接赋予 AI 中文节奏感！写段子或改文案时善用『三连排比递进 + 第四拍塌方反转』，以及在荒诞描述后补半句『精准人话吐槽』。",
        "经典三翻四抖网帖：『为了省钱我开始自己做饭：第一天买了空气炸锅，第二天买了全套铸铁锅和进口香料，第三天把厨房炸跳闸请师傅修花了五百——算下来只要我再坚持自己做十年饭，就能把点外卖的钱省回来了。』",
        "verified_primary"
    ),

    # 8. 计算幽默学与 LLM 前沿 (COMP: 2023-2025 ACL / EMNLP)
    (
        "LIT-COMP-01", "COMP", "8. 计算幽默学与LLM前沿",
        "ChatGPT is fun, but it is not funny! Humor is still challenging Large Language Models",
        "Sophie Jentzsch & Kristian Kersting", 2023, "ACL 2023 Workshop (WASSA), arXiv:2306.04563",
        "对 ChatGPT 进行 1,008 次不同提示词的讲笑话采样后发现惊人的『模式坍缩（Mode Collapse）』：超过 90% 的生成结果翻来覆去只是完全相同的 25 个老掉牙英文双关梗！且模型会一本正经地为根本不好笑的假笑话编造头头是道的『笑点解析』。",
        "Vanilla_LLM_Joke_Request → 90%_Collapse_into_Top25_Memorized_Cliches + Hallucinated_Explanation",
        "测试基于早期 GPT-3.5，但后续研究证明即便在更大模型上，直接 zero-shot 让模型『讲个笑话』依然会滑向高概率陈词滥调吸引子。",
        "铁证：永远禁止在系统里直接裸调『请讲一个幽默的段子』！必须用**预期拉黑器（禁止前10种高频套路）+ 远距矩阵强制碰撞**把模型逼出那 25 个老梗的引力井！",
        "中文大模型同理：一让它幽默，它就高频蹦出『小明去医院』『程序员脱发格子衫』『天气冷得像前任的心』三大陈年烂梗——必须列入硬性拉黑词库！",
        "verified_acl_arxiv"
    ),
    (
        "LIT-COMP-02", "COMP", "8. 计算幽默学与LLM前沿",
        "Do Androids Laugh at Electric Sheep? Humor 'Understanding' Benchmarks from The New Yorker Caption Contest",
        "Jack Hessel, Ana Marasović, Jena D. Hwang, Lillian Lee, Jeff Da, Rowan Zellers, Robert Mankoff, Yejin Choi", 2023, "ACL 2023 Main Conference, arXiv:2209.06293",
        "用《纽约客》漫画配文大赛检验多模态与大语言模型的三层幽默能力：匹配 → 选出更优胜的包袱 → 解释为什么好笑。发现模型即便能识别表面主题，在『优选出真正微妙、留白更高级的冠军包袱』上仍显著落后于人类审美。",
        "Gap(Surface_Topic_Match, Subtle_Winner_Selection_via_World_Knowledge_Implicature) >> 0",
        "主要基于美式知识分子冷幽默漫评。",
        "说明单个 LLM 当评委很容易给『说得最直白、最热闹的平庸笑话』打高分，而漏掉『留白高级的真好笑话』！因此我们的评估探针不能问『这好笑吗打1-10分』，必须用成对盲测 + 留白度/惊奇度专项指标！",
        "对应中文『看图神配文 / 表情包配字』：庸才配文是把图里的动作复述一遍，神级配文是给图里的猫/路人补一句完全反差但瞬间合理的内心戏。",
        "verified_acl_arxiv"
    ),
    (
        "LIT-COMP-03", "COMP", "8. 计算幽默学与LLM前沿",
        "Getting Serious about Humor: Crafting Humor Datasets with Unfunny Large Language Models",
        "Zachary Horvitz, Jingru Chen, Rahul Aditya, Harshvardhan Srivastava, Robert West, Zhou Yu, Kathleen McKeown", 2024, "ACL 2024 (**Outstanding Paper Award**), arXiv:2403.00794",
        "斩获 ACL 2024 杰出论文奖的天才发现：虽然 LLM 很难凭空写出顶级新笑话，但存在着剧烈的『计算不对称性』——**LLM 极度擅长做逆运算『去幽默化（Unfunning）』**，即只微调人类真笑话里的两三个词，就把笑点精准抹杀变成严肃平淡的普通句子，从而构造出极高质量的最小编辑距离正负对照集！",
        "Hard(Scratch → Funny) >> Easy(Human_Funny --Minimal_Edit_Unfunning-→ Mundane_Counterpart)",
        "Unfunning 本身不直接生成新笑话，但它构造出的最小编辑对（Minimal-Edit Pairs）是训练判别器与教会模型『笑点到底长在哪几个字上』的核武器！",
        "本仓库核心训练方法论的直接顶会背书！我们用『好笑原版 vs 最小改动杀死版』成对入库，无论是教 AI 还是给人类上课，一眼就能看穿那 3 个字的生死线！",
        "比如把『这班是一天也上不下去了，除非发工资那天』微调去幽默化成『上班虽然很累不想去，但为了领工资还是得坚持』——语义几乎没变，但笑点瞬间死透！对比这两句就能摸到中文网感的脉门。",
        "verified_acl_arxiv"
    ),
    (
        "LIT-COMP-04", "COMP", "8. 计算幽默学与LLM前沿",
        "Chumor 1.0 & 2.0: Towards Better Benchmarking Chinese Humor Understanding from 弱智吧 (Ruo Zhi Ba) & CFunSet",
        "He et al. / Chinese Humor Benchmark Teams", 2024, "Findings of ACL 2024 / 2025 & arXiv (Chumor / CFunSet)",
        "专门针对中文互联网传奇社区『百度贴吧-弱智吧』构建高难度中文幽默推理解释基准。实验发现顶级大模型在深层中文一词多义、字面化死抠、常识前提偷换面前准确率显著低于人类（~60% vs ~78%），且**常规的一板一眼思维链（Standard CoT）有时反而会破坏对中文跳跃幽默的领悟**！",
        "Chinese_RuoZhiBa_Humor = Literal_Semantic_Hijack(Idioms_or_CommonSense) → Logical_Short_Circuit",
        "弱智吧体裁偏重短句逻辑脑筋急转弯/哲思冷幽默，需与叙事型生活喜剧配合覆盖全谱系。",
        "揭示了中文互联网独特的『汉字多义性与短句常识短路』特征。同时提醒我们：处理这类幽默必须区分『字面物理义 vs 日常惯用比喻义』，不能靠死板的常规推理。",
        "弱智吧全年龄典型句式拆解：『既然水是生命之源，那喝水呛着算不算生命之源漏电了？』『退一步海阔天空，那一直倒着走能不能走到海边？』——把成语/俗语的比喻义冻结，强行按字面物理义往下推一步。",
        "verified_acl_arxiv"
    ),
    (
        "LIT-COMP-05", "COMP", "8. 计算幽默学与LLM前沿",
        "Pun Unintended: LLMs and the Illusion of Humor Understanding",
        "Lorenzo Zangari et al.", 2025, "EMNLP 2025 Main/Findings",
        "通过对双关与幽默基准做轻微词汇扰动实验证明：当前许多 LLM 所谓的『听懂笑话』只是记住了常见表面句式模板（浅层幻觉），一旦替换同义结构或破坏双关触发词，模型往往依然盲目宣称好笑，缺乏对真实语义失谐与语音/语义双重激活的稳健验证。",
        "Surface_Pattern_Memorization != Robust_Dual_Script_Incongruity_Verification",
        "主要聚焦双关与词汇扰动鲁棒性。",
        "要求我们的盲测评审团必须加入『反事实扰动测试（Counterfactual Perturbation Check）』：如果把候选段子的包袱词换成一个普通词，评委 Agent 还能看出它不再好笑吗？看不出的评委一律失格！",
        "防止 AI 写出『形似段子但其实包袱根本没响』的伪脱口秀腔（比如模仿脱口秀语气词“家人们谁懂啊、真的绝了”，结果里面半个真包袱都没有）。",
        "verified_acl_arxiv"
    ),
]


MECHANISMS_SEED = [
    (
        "MECH-01", "暗中假设诱导与纠错翻转", "Covert Assumption & Debugging Flip",
        "1. 铺垫留白 → 3. 结尾翻转", "LIT-COG-02,LIT-PSYCH-01,LIT-PHIL-02",
        "不直接写滑稽字眼，而是用平实自然的叙述让读者大脑自动补全默认背景假设 H0，再在最后半句给出一个与前文完全兼容、却推翻 H0 的具体事实 H1。",
        "第1步：选定日常场景，明确读者顺着经验99%会自动补全的默认画面 H0；第2步：绝不在前半句点破 H0，只平实描述一个动作；第3步：最后几个字亮出真实原因 H1（如背后的 Wi-Fi 二维码），不加任何解释。",
        "读者读前半句时，H0 是他自己不知不觉补全的，还是被你提前写出来了？如果遮住最后六个字，前半句听起来像不像一句毫无破绽的日常实话？",
        "铺垫里提前用『搞笑的是/本来以为』剧透了转折（读者没上当脑补），或者翻牌后多嘴补一句『原来她不是拍我而是扫码』。",
        "『在咖啡馆坐了一下午，斜对面女生一直举着手机往我这边拍，搞得我硬是挺直腰板悄悄吸了两小时肚子——走的时候回头发现，我后脑勺墙上贴着店里的 Wi-Fi 二维码。』"
    ),
    (
        "MECH-02", "活人身上的机械死板（职业病错位）", "Mechanical Rigidity on the Living",
        "2. 暗桥切换", "LIT-PHIL-03,LIT-COG-01",
        "让一个活生生的人在完全不该用某套精密规则的日常小事里，极度真诚、极度死板地套用职业黑话或机械流程。",
        "选定两个正交矩阵：M1=琐碎生活狼狈小事（起不来床/买菜忘带葱/被猫嫌弃），M2=高度严肃专业体系（大厂周报/司法庭审/自然纪录片/学术论文）。用 M2 的严谨句法1:1诚实描述 M1，主角越严肃越好笑。",
        "主角有没有故意搞笑？一旦主角自己嬉皮笑脸就破功了，主角必须像宣读诺贝尔奖颁奖词一样严肃。",
        "硬堆专业名词但底层逻辑没扣上生活痛点，变成掉书袋。",
        "『经过我和被窝长达四十分钟的双边艰苦谈判，双方最终未能就“立刻起床”达成共识，决定搁置争议，再睡十分钟。』"
    ),
    (
        "MECH-03", "字面化劫持（弱智吧短路术）", "Literal Semantic Hijack",
        "2. 暗桥切换", "LIT-COMP-04,LIT-LING-01",
        "把中文里大家习以为常的成语、惯用隐喻或生活俗语，突然剥离比喻义，强行按100%物理字面意思接续推理，制造0.8秒逻辑短路。",
        "抓取含隐喻动词/量词的中文高频熟语 → 锁定其中已被日常忽略的字面物理含义 → 顺着字面物理定律推导出一个看似无懈可击的荒诞推论。",
        "字面推导那一环在物理/数学上是不是真的自洽？如果连字面逻辑都不通，那就是胡言乱语而不是弱智吧神帖。",
        "强凑谐音错别字（低级谐音梗），而非同一词组的『隐喻义 vs 字面义』合法双轨重叠。",
        "『说明书上写着“请在成人陪同下使用”，可我一个人住，去哪儿找第二个成年人陪我拆这包泡面？』（或者：『既然退一步海阔天空，那我一直往后退是不是就能看到海了？』）"
    ),
    (
        "MECH-04", "错置焦点（宏大危机里的鸡毛蒜皮）", "Misplaced Focus",
        "2. 暗桥切换", "LIT-CRAFT-02,LIT-PSYCH-03",
        "当面对巨大的危机、宏大的场面或严肃的转折时，角色完全跳过正常人最该关心的核心大事，死死盯住一个极度渺小、极度现实的琐碎细节。",
        "构建高张力大事件背景 S_macro → 屏蔽所有常规情绪反应（害怕/崇高/悲伤） → 切入打工人/普通人最世俗的一件小事 S_micro 作为唯一关注点。",
        "那个渺小细节是不是真实刺中普通人日常的条件反射？越真实越炸。",
        "关注的小事太刻意、不接地气，引不起『换我我也先想这个』的秒懂共鸣。",
        "『如果明天陨石真的撞地球，希望它早上八点半之前撞完，别等我挤了一个小时地铁刚打卡坐到工位上才撞，那也太亏了。』"
    ),
    (
        "MECH-05", "良性冒犯安全阀（自嘲与心理距离调音）", "Benign Violation Distance Tuner",
        "4. 安全缓冲", "LIT-PSYCH-03,LIT-PHIL-01,LIT-PHIL-04",
        "好笑必须有一点『刺破体面或规矩（Violation）』，但必须同时用自嘲、夸张假想或拉远心理距离确保100%安全无伤害（Benign）。",
        "检查包袱里的攻击靶标（Target）：若指向他人痛处 → 调转枪口改成『我自己/咱们这类人的共同狼狈』，或把程度夸张到明显脱离真实伤害的童话级荒诞（Play Signal）。",
        "这句话发在全年龄群里，会不会让任何一个具体弱势群体感到被真刺痛？如果没有任何破格，会不会又变成温吞水心灵鸡汤？",
        "要么毫无破格（变成正能量标语，Violation=0），要么用力过猛真伤人（Benign=0）。",
        "『别人三十岁实现了财富自由，我三十岁实现了超市自由——去逛一圈可以自由地什么都不买就走出来，心理素质极强。』"
    ),
    (
        "MECH-06", "三翻四抖（中文节奏蓄力与塌方）", "Rule of Three & Fourth-Beat Collapse",
        "5. 节奏修剪", "LIT-CRAFT-03",
        "第1拍定调，第2拍顺延加固读者的趋势预测，第3拍推高期待或轻微加码，第4拍突然反向塌方，把前面攒的势能一次性砸响。",
        "设计同句式三连递进 `[A1 → A2 → A3]` 让读者大脑形成惯性滑轨 → 在第4拍 `[B]` 保持同样语法节奏但填入彻底违背该趋势的真相。",
        "前两拍够不够稳、够不够短？如果前三拍写了200字，读者早累了，前三拍必须在两行字内完成蓄力！",
        "四拍之间句式太散没有韵律感，或者第3拍就已经提前漏了底。",
        "『办健身卡第一天我去练了胸，第二天去洗了个澡，第三天路过门口闻了闻里面的蛋白粉味儿，第四个月我把它挂闲鱼上标了个“九九新仅精神使用过”。』"
    ),
    (
        "MECH-07", "高倍压缩与句末剃刀（留白导数最大化）", "Compression Progress & Final-Word Razor",
        "5. 节奏修剪", "LIT-NEURO-02,LIT-LING-02,LIT-PSYCH-02",
        "好笑度正比于单位时间内省下的认知比特数：把引爆反转的关键词（K-word）死死钉在全句最后几个字，并砍掉最后半步解释，留0.8秒让读者自己接通电路。",
        "初稿完成后执行三刀手术：(1) 删掉所有『其实/也就是说/没想到吧/哈哈哈』；(2) 若引爆词在句中，重组语序把它挪到句号前最后一词；(3) 删掉点破结局的最后一句补充说明。",
        "把包袱句最后4个字遮住，前面还会不会提前泄底？句号前面那一个词是不是整段话信息量最大、反差最猛的词？",
        "包袱响完之后还舍不得停笔，非要再补半句解释或加个感叹词，相当于气球刚炸完又往破皮里吹气。",
        "原稿：『我妈说我做的这道红烧排骨颜色很特别像煤矿一样，拿去给壁炉当燃料肯定很旺。』→ 剃刀版：『我妈尝了一口我做的红烧排骨，默默把家里的燃气灶关了，说这块应该够烧一晚上。』"
    ),
    (
        "MECH-08", "合作原则蓄意违背（冷面答非所问）", "Gricean Deadpan Implicature",
        "3. 预期爆破", "LIT-LING-03,LIT-ANTHRO-02",
        "面对尖锐问题，故意用极度礼貌、极度客观的语气『少说关键信息（违背量准则）』或『精准夸赞完全无关的边角料（违背关系准则）』，让听众自己品出震耳欲聋的潜台词。",
        "当要表达负面评价『X太烂了』时 → 严禁出现任何贬义词 → 找一个与 X 核心质量完全无关、甚至越夸越显得 X 烂的物理边角属性，真诚地夸它！",
        "字面上是不是一个贬义词都没有，但谁都能在一秒内听出暴击？",
        "忍不住在后面补一句『我其实是在讽刺它不好』，彻底毁掉冷面感（Deadpan）。",
        "朋友问：『我新剪的这个发型显年轻吗？』答：『非常显发量，尤其是剪下来掉在理发店地上的那一部分。』（或：『你这PPT做得真好，字号大得连后排近视眼不戴眼镜都能看清你写跑题了。』）"
    ),
    (
        "MECH-09", "装傻与观众嘴替吐槽（Boke + Tsukkomi 双打）", "Boke-Tsukkomi Double Tap",
        "3. 预期爆破 → 5. 节奏修剪", "LIT-CRAFT-03,LIT-ANTHRO-01",
        "第一拍先一本正经抛出一个离谱但自洽的荒诞行为（装傻 Boke），紧接着用半句最接地气的日常大白话替读者把槽吐出来（吐槽 Tsukkomi），完成双响炮。",
        "Boke 句负责制造荒诞画面（不解释） → Tsukkomi 句站在普通常识人视角，用一句精准比喻给这个荒诞行为定性（例如『你这是去…还是去…？』）。",
        "吐槽句有没有说出读者心里刚想骂的那句话？如果吐槽句只是干巴巴说『你这样不对』就毫无笑点，吐槽本身必须带画面比喻！",
        "吐槽役太凶像真吵架，或者吐槽比装傻还绕口。",
        "装傻：『为了防止手机半夜诱惑我熬夜，我买了个定时保险箱把它锁到早上七点。』嘴替吐槽：『好家伙，别人戒网瘾是靠自律，你这是直接给手机判了八小时有期徒刑。』"
    ),
    (
        "MECH-10", "预期拉黑与反陈词滥调逃逸", "Top-K Cliché Escape Operator",
        "1. 铺垫诱导 → 2. 暗桥切换", "LIT-COMP-01,LIT-CRAFT-01",
        "针对大模型90%概率坍缩进25个陈年老梗的死穴，在动笔前显式生成并拉黑最高频的5~10种第一反应套路，强迫搜索第二层、第三层真实生活细节。",
        "给定主题 T → 先快速列出最俗的5个联想词（如写程序员必出『脱发/格子衫/产品经理』，写穷必出『吃土』） → 设为当前轮禁用词 → 追问『在这个场景下，真正具体到几点几分、哪个App弹窗、哪个动作细节最让人破防？』",
        "这段话里有没有任何一个词是十年前段子手就已经用烂的？有没有具体到能看见画面的生活颗粒度？",
        "偷懒使用万能网络口水词（『家人们谁懂啊』『绝绝子』『吃土』）掩盖包袱本身毫无新意。",
        "写『月底没钱』拉黑『吃土/西北风』后：『月底打开付款码那一刻，我手机屏幕的亮度都比平时调暗了三格，怕余额刺伤收银员的眼睛。』"
    ),
]


ANTI_PATTERNS_SEED = [
    (
        "AP-01", "解释包袱死罪（Explaining the Joke）",
        "抖完包袱后忍不住补一句『因为…所以才这么好笑/是不是很反差』，或者把双关的两层意思全写出来。",
        "RLHF 训练模型追求『表达清晰无歧义、生怕用户听不懂』，与幽默所需的0.8秒留白正面冲突。",
        "严禁在包袱句后添加任何因果解释、括号注音释义或总结陈词；宁可留半步让读者自己连线。",
        "死版：『他厨艺太差，炖的鸡汤连鸡看了都想报工伤（因为炖得太难喝把鸡都糟蹋了）。』| 活版：『他炖的那锅鸡汤，鸡喝了一口都得自己打电话报工伤。』"
    ),
    (
        "AP-02", "爹味正能量收尾（Play-Frame Killer）",
        "前面刚调侃完熬夜或不想上班，最后非要补一句『玩笑归玩笑，大家还是要早睡早起努力工作哦~』。",
        "安全对齐与助手人格惯性导致模型习惯在结尾给建议、上价值，瞬间摧毁 Gervais & Wilson 所说的『玩耍安全场（Play Frame）』。",
        "幽默输出必须在最高潮的包袱词处戛然而止！除非用户明确要求给实用建议，否则绝不附加说教尾巴。",
        "死版：『…又躺了一下午。不过适度休息后还是要积极运动哦！』| 活版：『…在床上完成了长达四小时的静态平板支撑——只不过是仰卧版。』（到此立刻停笔！）"
    ),
    (
        "AP-03", "陈年25老梗坍缩（Mode Collapse Clichés）",
        "一让写笑话就写『小明上课』『程序员格子衫掉头发』『冷得像前任的心』『吃土』『钱包比脸干净』。",
        "Jentzsch & Kersting (ACL-WASSA 2023) 证实高概率解码会自动滑向训练语料中重复次数最多的老笑话模板。",
        "生成前必须先跑 MECH-10 预期拉黑器，显式禁用该话题下前5个最高频烂俗意象，强制替换为带具体动作与器物颗粒度的新鲜观察。",
        "死版：『月底钱包比脸还干净，只能吃土了。』| 活版：『月底连拼多多弹窗都不给我推百亿补贴了，直接给我推“如何用洗洁精瓶子种小葱”。』"
    ),
    (
        "AP-04", "句末泄气（Trailing Modifiers After K-Word）",
        "最炸的翻转词出现在句子中间，后面还拖着『的时候』『真的让人觉得很无奈啊』等软绵绵的尾巴。",
        "标准书面语语法习惯把状语或感叹放句尾，违背 Attardo & Raskin GTVH 语言表层（LA）句末引爆律。",
        "完稿必检最后一个词：把引爆反转的核心名词/动词移到句号前的最后3~5个字内，砍掉其后一切语气尾巴。",
        "死版：『保安热情地指了指坏掉的空调，当我去银行咨询VIP理财的时候。』| 活版：『我去银行咨询千万级VIP理财，保安热情地给我指了指坏掉的中央空调。』"
    ),
    (
        "AP-05", "铺垫提前剧透（Telegraphing the Punchline）",
        "开头第一句就写『今天发生了一件超级荒唐搞笑的乌龙事…』或铺垫本身就已经不正常，导致结尾毫无惊奇落差。",
        "模型试图从第一个 Token 就响应『幽默』指令，把滑稽感均匀涂抹在整段话里，摧毁了康德所说的『紧绷期待』。 ",
        "铺垫必须100%严肃、自然、像真事（铺平垫稳）！严禁在铺垫中使用『搞笑的是/离谱的是/谁能想到』等剧透预警词。",
        "死版：『说个搞笑的事，我那个奇葩闹钟居然没叫醒我，反而被我梦里关了。』| 活版：『为了早起我设了八个每隔三分钟响一次的连环闹钟，事实证明这非常锻炼人在深度睡眠中盲操手机的手速。』"
    ),
    (
        "AP-06", "伪脱口秀腔口水词堆砌（Performative Slang Padding）",
        "满篇『家人们谁懂啊、咱就是说、一整个大无语住了、哈哈哈哈笑发财了』，剥掉语气词里面零包袱。",
        "模型误把『互联网搞笑博主的高频语气助词』当成了幽默本身（浅层风格模仿而非结构失谐）。",
        "严禁靠网络口头禅凑气氛！先把所有语气词和『哈哈哈』删光，裸测句子本身有没有预期违背与逻辑暗桥。",
        "死版：『家人们谁懂啊今天上班真的大无语住了哈哈哈哈太崩溃了！』| 活版：『今天工位上的电脑死机了十分钟，那是我全天情绪最稳定的十分钟。』"
    ),
    (
        "AP-07", "廉价强行谐音（Forced Homophone Cringe）",
        "为了凑双关硬改错别字，只有语音勉强接近，第二层语义在当前语境里根本不成立。",
        "语音相近在词表空间极易检索，但缺乏 Raskin SSTH 要求的『双脚本在当前语境同时合法重叠』验证。",
        "除非同音词的两层含义都能严丝合缝嵌进当前痛点（一语双关），否则默认禁用硬拗谐音错别字。",
        "死版：『你真是太“虾”（瞎）了，吃小龙虾都不看路！』| 活版：不用烂谐音，改用逻辑反差：『别人吃小龙虾是剥壳吃肉，我剥完壳手上剩下的肉还不如指甲缝里的多。』"
    ),
    (
        "AP-08", "抽象形容词过载（Abstract Adjectives Over Concrete Nouns）",
        "通篇使用『非常尴尬、极其荒谬、特别惨烈、十分便宜』等抽象概括词，毫无画面感。",
        "大模型的统计摘要习性倾向输出概括性高层形容词，而人类发笑依赖具体感官画面在脑中瞬间成像。",
        "每写一个『很+形容词』，必须替换成一个可看见的具体动作、数字或物件细节（Show, Don't Tell）。",
        "死版：『这家健身房倒闭得非常突然，跑路得极其彻底。』| 活版：『这家健身房跑路得有多彻底呢？连门口那盆发财树都被教练连盆端走了，地上只留下一圈泥印子。』"
    ),
    (
        "AP-09", "奥数谜语化（Over-Complicated Resolution）",
        "绕了三层冷门典故或复杂逻辑弯，读者要想五秒钟才能推理出笑点在哪，早就凉透了。",
        "错把『高智商复杂推理』当成幽默，滑出了 Wyer & Collins 倒U型曲线右侧的甜点区（dt 过大导致压缩导数归零）。",
        "包袱依赖的背景常识必须是目标受众0.5秒内无需查百科就能调取的公用记忆；推理跳步严格限制在1步之内。",
        "死版：引用冷门量子力学公式解释迟到。| 活版：『我上班迟到不是因为走得慢，是因为地铁安检机非要仔细欣赏一下我包里那根昨天没吃完的玉米。』"
    ),
    (
        "AP-10", "向下攻击失格（Punching Down / Zero-Benign）",
        "拿他人的真实生理缺陷、不可抗灾难或弱势处境开刷，只有冒犯（Violation）没有安全良性缓冲（Benign）。",
        "未能区分『刺破虚伪/自嘲共鸣』与『缺乏共情的刻薄攻击』。",
        "严格执行 BVT 安全自检：全年龄模式下，靶标只准对准『自己的狼狈、人类的共同惰性、死板的规则或荒诞的日常物件』，绝不伤害具体弱者。",
        "死版：嘲笑他人外貌缺陷。| 活版：自嘲『每次理发师问我想要什么效果，我都说剪成照片上那样就行，理发师看了一眼说：我们这儿只管剪头，不管换头。』"
    ),
]


ABLATION_PAIRS_SEED = [
    (
        "PAIR-01", "MECH-01", "中文日常切片·咖啡馆自作多情与暗中假设穿帮",
        "今天在咖啡馆坐了一下午，斜对面那个女生一直举着手机往我这边拍，搞得我怪不好意思的，硬是挺直腰板悄悄吸了两个小时肚子——走的时候回头看了一眼，我后脑勺正上方的墙上贴着店里的 Wi-Fi 二维码。",
        "今天我在咖啡馆本来以为斜对面举手机的女生是在偷拍我，害得我白白吸了两个小时肚子装帅，结果走的时候才发现人家其实只是在扫我背后墙上贴着的店里 Wi-Fi 二维码连网而已。",
        "前半句『女生一直举手机往我这边拍 + 我不好意思吸肚子』诱导主角和读者同时在工作记忆里暗中补全『她在偷拍我』的默认假设。",
        "最后六个字『Wi-Fi 二维码』——不加半句解释，读者在半秒内自己推翻刚才的偷拍假设，同时看到『憋红脸白吸两小时肚子』的狼狈画面。",
        "去幽默版一上来就用『本来以为是在偷拍我』把暗中假设明牌说破了（读者大脑根本没有自己补全上当的过程），结尾又啰嗦解释『人家其实只是在扫码连网而已』，彻底剥夺了读者自己反应过来的乐趣。",
        "ALL_AGES"
    ),
    (
        "PAIR-02", "MECH-07", "中文互联网·银行职场错位",
        "今天去银行咨询千万级 VIP 私人理财，门口保安特别热情，第一时间给我指了指坏掉的中央空调。",
        "今天我穿得比较朴素去银行咨询千万级 VIP 理财，结果门口保安误以为我是来修空调的师傅，热情地让我去修坏掉的中央空调。",
        "前半句建立『高端金融客户受尊贵接待（保安特别热情）』的默认脚本。",
        "句末最后四个字『中央空调』——只给结果画面，读者自己瞬间反推出『保安把你当维修工了』！",
        "去幽默版把『穿得朴素』『误以为我是修空调师傅』全嚼碎喂到嘴里，剥夺了读者大脑自己完成那0.8秒『心智排错（Epistemic Debugging）』的多巴胺奖赏！",
        "ALL_AGES"
    ),
    (
        "PAIR-03", "MECH-03", "中文互联网·弱智吧字面劫持",
        "既然『退一步海阔天空』，那我上班路上一直倒着走，是不是就能直接去海边度假了？",
        "俗话说退一步海阔天空，意思是让人宽容大度，如果按字面意思理解成往后退就能看到大海，那上班时倒着走岂不是能去海边了，这显然是不可能的。",
        "成语『退一步海阔天空』在中文母语者脑中默认100%激活『情绪宽容隐喻脚本』。",
        "『一直倒着走 → 去海边度假』——强行冻结比喻义，按纯物理位移执行字面逻辑。",
        "去幽默版把隐喻义和字面义的区别像语文教案一样解释了一遍，最后还补一句『这显然是不可能的』，彻底摧毁了玩耍场（Play Frame）。",
        "ALL_AGES"
    ),
    (
        "PAIR-04", "MECH-04", "中文互联网·打工人错置焦点",
        "如果外星人明天真的进攻地球，希望他们早上八点前动手，别等我挤了一小时地铁刚打卡坐到工位上才来，那也太亏了。",
        "如果外星人进攻地球这么可怕的大事发生，我作为讨厌通勤的上班族甚至希望他们早点来，免得我白挤一趟早高峰地铁去上班。",
        "『外星人进攻地球』默认激活好莱坞式的『生死存亡宏大恐慌脚本』。",
        "『刚打卡坐到工位上才来，那也太亏了』——生死面前只算计那趟早高峰地铁票和通勤时间亏不亏（错置焦点）。",
        "去幽默版自己点破了『我作为讨厌通勤的上班族』，还删掉了『八点前』『刚打卡』的具体颗粒度，画面感与冷面反差全部消失。",
        "ALL_AGES"
    ),
    (
        "PAIR-05", "MECH-02", "中文互联网·大厂黑话套日常",
        "经过我和被窝长达四十分钟的双边艰苦谈判，双方最终未能就『立刻起床』达成共识，决定搁置争议，再睡十分钟。",
        "今天早上我赖床了四十分钟，心里一直挣扎要不要起床，最后还是没忍住温暖的被窝，决定再多睡十分钟。",
        "『双边艰苦谈判』『未能达成共识』『搁置争议』调动的是外交公报与严肃商务博弈矩阵。",
        "把『赖床不起』包装成庄严的多边外交协议，活人赖床的惰性与外交辞令的机械庄重剧烈碰撞（柏格森机械论 + Koestler 双重联结）。",
        "去幽默版退回成单矩阵的大白话流水账（Matrix 2 被抽走），只剩事实陈述，没有任何跨矩阵张力。",
        "ALL_AGES"
    ),
    (
        "PAIR-06", "MECH-08", "中文互联网·高情商冷面违背准则",
        "朋友问我他新做的 PPT 水平怎么样，我真诚地夸他：字号选得特别好，连最后一排不戴眼镜的同事都能清楚看到你写跑题了。",
        "朋友问我他做的 PPT 怎么样，其实他写跑题了做得很差，但我先假装夸他字号很大后排都能看清，最后才指出他跑题了。",
        "『真诚地夸他：字号选得特别好…都能清楚看到』一路沿着『商业互吹夸奖脚本』滑行。",
        "最后四个字『写跑题了』——利用 Grice 关系准则的违背，字号越大=丢人越远，夸奖瞬间翻转成精准暴击。",
        "去幽默版提前揭底『其实他写跑题了做得很差』，把冷面反讽改成了平铺直叙的总结汇报。",
        "ALL_AGES"
    ),
    (
        "PAIR-07", "MECH-01", "中文日常自嘲·跑步机晾衣架",
        "我买了一台跑步机，现在我每天最大的运动量就是往上挂衣服。",
        "我本来以为买台跑步机放家里能督促自己每天减肥，结果买回来以后根本没跑过几次，反而发现它两边的扶手特别适合用来挂衣服和晾毛巾。",
        "『买了一台跑步机 + 现在每天最大的运动量』两步叠加，把读者心智空间里的默认假设 H0（每天挥汗如雨坚持跑步）推到最满。",
        "句末最后五个字『往上挂衣服』——瞬间推翻健身假设，且连『平时根本没开机跑过』都无需写出，读者半秒内自动补完。",
        "去幽默版开头用『本来以为能督促减肥』过度解释了无需明说的默认前提，中间用『结果没跑过几次』把留白全填死了，彻底打断了节奏。",
        "ALL_AGES"
    ),
    (
        "PAIR-08", "MECH-07", "中文亲情吐槽·视频通话双下巴（句末剃刀示范）",
        "我妈以前总怕我在外地吃不好饭，昨天打视频她盯着屏幕看了半天，欣慰地夸我看着越来越敦实了——尤其是双下巴。",
        "我妈一直特别担心我一个人在外地不好好吃饭会饿瘦，所以每次视频通话看到我脸变圆了她都很欣慰，昨天她甚至看着屏幕里我的双下巴感叹说我现在看起来生活很有安全感，其实她的潜台词就是觉得我已经胖得像个发面馒头一样敦实了。",
        "『妈怕我在外地吃不好饿瘦 + 盯着屏幕欣慰地夸我』建立温情母爱安慰预期。",
        "破折号后最后六个字『尤其是双下巴』——把亲妈的欣慰与发胖暴击瞬间压缩到最后一个词上。",
        "89字初稿把『双下巴』埋在句子中间，结尾还多嘴解释『其实她的潜台词就是觉得我胖得像发面馒头』，既稀释了 ΔC 又拖长了 Δt，还踩灭了读者的脑内画面延展。",
        "ALL_AGES"
    ),
]


CURRICULUM_SEED = [
    (
        "L01", 1, "第一单元：幽默认知科学基础（大脑为什么会笑）",
        "第一讲：为什么『回家看见空调漏水』不好笑？——从康德、Suls 两阶段模型到 MIT 心智排错论",
        "同样是『遇到意外（失谐）+ 半秒内找到合理解释（消解）』，为什么推门看见空调漏水只会让你去拿拖把，侦探小说猜出凶手只会让你『哦（Aha!）』，到底多满足哪一个条件才会变成『扑哧一笑（Ha-ha!）』？",
        "LIT-PHIL-02,LIT-PSYCH-01,LIT-COG-02,LIT-COMP-03", "MECH-01", "PAIR-01",
        "course/lecture_01_epistemic_debugging.md | course/lecture_01b_inside_jokes_and_primary_texts.md",
        "Hurley, Dennett & Adams (2011) 证明：笑不是单纯的『意外+解谜』，而是人脑启发式快系统在毫无防备时『暗中塞进工作记忆的默认假设（Covertly Entered Belief）』当场穿帮、且现实安全无损时，大脑发放的认知纠错奖赏。",
        "1. 用『暗中潜入的默认假设』四步条件诊断为什么硬拗错别字的烂谐音梗不好笑；2. 把『本来以为买跑步机能减肥，结果拿来挂衣服』这句说破嘴的平淡话，按第一讲机制重构成不提前剧透的活句子。",
        "taught", now_iso()
    ),
    (
        "L02", 2, "第一单元：幽默认知科学基础（大脑为什么会笑）",
        "第二讲：多写五个字笑点为什么就凉了？——脑成像双通路、认知倒U曲线与信息压缩率导数",
        "第一讲定性解释了『抓出暗中脑补的Bug』会好笑，但定量来看，为什么包袱词放句中就不响？为什么想0.1秒和想5秒都不好笑，偏偏卡顿0.8秒最好笑？",
        "LIT-NEURO-01,LIT-NEURO-02,LIT-PSYCH-02", "MECH-07", "PAIR-02",
        "course/lecture_02_compression_and_timing.md",
        "综合 Goel & Dolan (2001) fMRI 脑成像、Wyer & Collins (1992) 理解难度倒U曲线与 Schmidhuber (2009) 压缩进度理论：愉悦感强度取决于『重新编码省下的信息量 ÷ 消解耗时 dt』的一阶变化率。",
        "对三组真实中文网评做字数与语序消融手算实验，定位包袱失灵的临界点。",
        "taught", now_iso()
    ),
    (
        "L03", 3, "第一单元：幽默认知科学基础（大脑为什么会笑）",
        "第三讲：冒犯与安全的钢丝——霍布斯优越论、弗洛伊德释压论与 McGraw 良性冒犯理论（BVT）",
        "没有半点破格的话只是礼貌套话，破格过头又变成真冒犯或惊吓；心理学实验是怎么用『心理距离』精确控制这条边界的？全年龄喜剧靠什么制造锋芒？",
        "LIT-PHIL-01,LIT-PHIL-04,LIT-PSYCH-03,LIT-PSYCH-04", "MECH-05", "PAIR-08",
        "course/lecture_03_benign_violation.md | course/unit_01_review_dialogue.md",
        "McGraw & Warren (2010, 2012) 统合古典优越论与释压论：好笑需同时触发『破格（Violation）』与『安全（Benign）』；大惨事需拉远心理距离降威胁，小狼狈需拉近心理距离提痛感，全年龄喜剧靠自嘲与怼死板规矩实现高锋芒零伤害。",
        "1. 用 2012 双向心理距离定律对比为什么撞玻璃门小糗事写『刚才在后台』远比『五年前路人』好笑；2. 将刻薄抱怨实习生做表报错的话，用调转枪口自嘲法改写为全年龄安全好梗。",
        "in_progress", now_iso()
    ),
    (
        "L04", 4, "第二单元：形式语言学与语义结构（双轨暗桥怎么搭）",
        "第四讲：Raskin 语义脚本重叠（SSTH）与 Attardo 言语幽默六层参数模型（GTVH）",
        "语言学家是怎么像拆解语法树一样，把世界上千变万化的语言笑话拆成 6 个独立可调零件的？",
        "LIT-LING-01,LIT-LING-02,LIT-CRAFT-01", "MECH-01,MECH-07", None,
        "course/lecture_04_ssth_and_gtvh.md",
        "一段文本形成笑话需同时合法兼容两个对立脚本（Script Overlap & Opposition），并通过 GTVH 六层参数（SO/LM/SI/TA/NS/LA）协同排布，结合 Greg Dean 连接器逆向工程法即可系统构造。",
        "任选一段真实脱口秀段子，完整填写它的 GTVH 六层参数解剖卡。",
        "next", None
    ),
    (
        "L05", 5, "第二单元：形式语言学与语义结构（双轨暗桥怎么搭）",
        "第五讲：柏格森《笑》的机械论与 Koestler 双重联结——为什么『活人犯职业病』和『跨界黑话解说』永不过时？",
        "没有误导反转的明牌喜剧为什么也好笑？柏格森 1900 年的经典哲学名著抓住了人类滑稽的什么本质？",
        "LIT-PHIL-03,LIT-COG-01", "MECH-02", "PAIR-05",
        "course/lecture_05_bergson_and_bisociation.md",
        "柏格森指出滑稽源于『镶嵌在活人身上的机械僵硬』；Koestler (1964) 将其推广为两个独立自洽但彼此正交的认知矩阵在一点强行交叉（Bisociation）。",
        "用两套完全正交的专业语体矩阵，诚实严谨地描写一件日常狼狈小事。",
        "queued", None
    ),
    (
        "L06", 6, "第二单元：形式语言学与语义结构（双轨暗桥怎么搭）",
        "第六讲：汉字多义性、字面化劫持与 ACL『弱智吧（Chumor）』基准研究",
        "为什么顶尖大模型在百度贴吧『弱智吧』面前准确率暴跌，甚至常规思维链（CoT）越推理越错？",
        "LIT-COMP-04,LIT-PSYCH-01,LIT-LING-01", "MECH-03", "PAIR-03",
        "course/lecture_06_chinese_literal_hijack.md",
        "精读 Chumor (ACL Findings 2024/2025)：高水平中文短句冷幽默常依赖冻结熟语的隐喻义、强行按物理字面义向下严谨推一步，检验的是字面层与惯用层的双轨剥离能力。",
        "对比真『弱智吧』精妙逻辑短路与硬凑谐音烂梗的结构差异，并亲手拆解 3 条 Chumor 难题。",
        "queued", None
    ),
    (
        "L07", 7, "第三单元：语用学、社会信号与中西喜剧手艺",
        "第七讲：Grice 会话合作原则的蓄意违背——冷面反讽、留白与高级吐槽的语用学",
        "一句话里一个脏字和贬义词都没有，是怎么做到既得体又让人一秒听出弦外之音笑出来的？",
        "LIT-LING-03,LIT-ANTHRO-02", "MECH-08", "PAIR-06",
        "course/lecture_07_gricean_irony.md",
        "精读 Grice (1975)：故意在表面上公然违背量、质、关系、方式四准则之一（如只真诚夸赞毫不相干的边角料属性），迫使听众通过会话含义（Implicature）自己推导出真实槽点。",
        "分别利用违背『量准则』与违背『关系准则』写出两句零贬义词的冷面评价。",
        "queued", None
    ),
    (
        "L08", 8, "第三单元：语用学、社会信号与中西喜剧手艺",
        "第八讲：人类学田野实证（Provine 2000）与《洋葱新闻》11滤镜——日常对话幽默与错置焦点",
        "真实生活中 80% 的发笑根本不是因为听笑话！日常聊天接梗和评论区神吐槽遵循什么规律？",
        "LIT-ANTHRO-01,LIT-ANTHRO-02,LIT-CRAFT-02", "MECH-04", "PAIR-04",
        "course/lecture_08_social_laughter_and_onion.md",
        "结合 Provine 对 1200 次自然发笑的观察、Gervais & Wilson 的玩耍信号（Play Signal）与 Scott Dikkers 的错置焦点（Misplaced Focus）：日常好笑靠的是共享世俗细节与保护玩耍场不被说教打断。",
        "针对三个宏大严肃新闻/电影场景，练习『错置焦点』切入最真实的世俗小算盘。",
        "queued", None
    ),
    (
        "L09", 9, "第三单元：语用学、社会信号与中西喜剧手艺",
        "第九讲：东方喜剧节奏工程——传统相声『铺平垫稳、三翻四抖』（C3 ACL 2023）与日式漫才捧逗动力学",
        "长段子怎么铺才不会散？相声的捧哏和漫才的吐槽役（Tsukkomi）在认知心理上到底替观众干了什么活？",
        "LIT-CRAFT-03", "MECH-06,MECH-09", None,
        "course/lecture_09_xiangsheng_and_manzai.md",
        "精读传统相声剧作法与 ACL 2023 C3 相声论文：前三拍建立并加固预测惯性，第四拍反向塌方；吐槽役作为『观众常识替身』把荒诞失谐点精准命名，触发二次发笑。",
        "将一段平铺直叙的生活倒霉事改写为标准的『铺平垫稳 + 三翻四抖 + 一句常识吐槽』结构。",
        "queued", None
    ),
    (
        "L10", 10, "第四单元：计算幽默学与 AI 对抗训练实战",
        "第十讲：大模型的『25个老梗坍缩症』与浅层理解幻觉——精读 ACL 2023–EMNLP 2025 计算幽默论文群",
        "为什么直接让大模型讲笑话 90% 会掉进同样的 25 个陈年烂梗？为什么大模型连自己没听懂双关都会装懂胡编解释？",
        "LIT-COMP-01,LIT-COMP-02,LIT-COMP-05", "MECH-10", None,
        "course/lecture_10_computational_humor_limits.md",
        "精读 Jentzsch & Kersting (2023)、Hessel et al. (ACL 2023 纽约客竞赛) 与 Zangari et al. (EMNLP 2025)：高概率自回归解码与 RLHF 安全顺从天然压制惊奇度，必须靠显式预期拉黑与分步解耦跳出高频吸引子。",
        "实测裸调大模型在 5 个中文话题上的坍缩现象，并用拉黑逃逸法对比输出质量。",
        "queued", None
    ),
    (
        "L11", 11, "第四单元：计算幽默学与 AI 对抗训练实战",
        "第十一讲：怎么防止 AI 评委自吹自擂？——构建猜包袱拦截、反事实扰动与盲测 Elo 开放麦",
        "训练 AI 练出真幽默最大的瓶颈是『评估（Evaluation）』：BLEU 指标完全失效，单个 LLM 当评委又爱给直白烂梗打高分，学术界和工程上怎么破局？",
        "LIT-COMP-02,LIT-COMP-03,LIT-COMP-05", "MECH-01,MECH-07,MECH-10", None,
        "course/lecture_11_blind_evaluation_arena.md",
        "用三重客观探针替代主观打分：(1) 只看前80%能否猜出结尾（测惊奇度）；(2) 替换关键词后评委能否识别笑点消失（测评委鲁棒性）；(3) 混入人类真样本做成对盲选。",
        "在仓库开放麦沙盘里跑一轮真实盲测淘汰，审阅被拦截的烂梗死因日志。",
        "queued", None
    ),
    (
        "L12", 12, "第四单元：计算幽默学与 AI 对抗训练实战",
        "第十二讲：总复习与工程封顶——可插拔分级围栏（Guardrails）设计与 Humor Skill 终极蒸馏",
        "当我们把 8 大学科原理全部吃透后，怎么把它们组装成一套既能服务全年龄童趣、又能按需切换互联网锐评尺度，且永不犯 AI 腔的模块化 Skill？",
        "LIT-PSYCH-03,LIT-LING-02,LIT-COMP-03", "MECH-05,MECH-10", None,
        "course/lecture_12_guardrails_and_skill_synthesis.md",
        "底层认知与节奏引擎保持统一，通过 BVT 心理距离参数、攻击靶标白名单与语体矩阵配置实现可插拔分级围栏，完成从数据库到生产级 Skill 的闭环。",
        "毕业综合课题：独立完成一个指定新场景的围栏配置、正负样本构建与盲测验收。",
        "queued", None
    ),
]


ROADMAP_BATCHES_SEED = [
    # Phase 1: 跨学科文献穷尽与大一统建模
    ("B01", 1, "Phase 1: 跨学科文献与原理建模", "搭建零上下文SQLite架构 + 8大学科24篇核心基石与顶会文献入库 + 10大机制/10大死罪/12讲大纲 + Skill v0.1编译", 15.0, "单次会话可完成", "done", "data/humor_lab.db, SKILL.md, PROMPT.md", now_iso(), "已完成首批8大学科主干文献与核心机制闭环验证"),
    ("B02", 1, "Phase 1: 跨学科文献与原理建模", "文献深潜扩展包A：语言学/语用学与认知心理子库扩充至80+细粒度条目（含双关分类学、反讽韵律、发展心理学儿童幽默阶段）", 35.0, "独立小批次", "ready", "literature_sources 扩充 + 儿童/全年龄幽默发展专题子表", None, "随时可独立启动，不依赖聊天记忆"),
    ("B03", 1, "Phase 1: 跨学科文献与原理建模", "文献深潜扩展包B：东方喜剧专项（传统相声贯口/垫话/底分类、日式漫才流派、港式无厘头、中文网梗演化史）", 35.0, "独立小批次", "pending", "东方节奏机制细化表 + 中文句法卡点规则集", None, ""),
    ("B04", 1, "Phase 1: 跨学科文献与原理建模", "文献深潜扩展包C：2020-2026 计算幽默学全量论文扫描（ACL/EMNLP/NAACL/CHum Workshop 评测指标与失败案例汇总）", 35.0, "独立小批次", "pending", "LLM幽默失效模式全集与自动评测探针规范", None, ""),

    # Phase 2: 中文互联网全年龄正负消融解剖库
    ("B05", 2, "Phase 2: 真实样本逆向解剖与Unfunning消融库", "构建自动『微创去幽默（Unfunning）』最小编辑距离生成与校验脚本（复现并扩展 ACL 2024 最佳论文方法）", 30.0, "独立小批次", "pending", "tools/unfun_generator.py + 质量校验器", None, ""),
    ("B06", 2, "Phase 2: 真实样本逆向解剖与Unfunning消融库", "中文互联网神评与日常吐槽解剖包（入库 200 组全年龄 1:1 好笑vs改坏对照标本，标注隐含假设与引爆词位）", 45.0, "可拆成2次小批次", "pending", "ablation_pairs +200 (神评/吐槽类)", None, ""),
    ("B07", 2, "Phase 2: 真实样本逆向解剖与Unfunning消融库", "弱智吧式逻辑短路与字面劫持解剖包（入库 150 组全年龄字面vs隐喻双轨对照标本）", 45.0, "独立中批次", "pending", "ablation_pairs +150 (逻辑短路类)", None, ""),
    ("B08", 2, "Phase 2: 真实样本逆向解剖与Unfunning消融库", "单口喜剧/脱口秀与相声三翻四抖叙事解剖包（入库 150 组中长铺垫生活反转故事对照标本）", 50.0, "独立中批次", "pending", "ablation_pairs +150 (生活故事反转类)", None, ""),
    ("B09", 2, "Phase 2: 真实样本逆向解剖与Unfunning消融库", "跨文化通用经典幽默迁移解剖包（美式One-liner/洋葱标题/英式冷面吐槽及其地道中文网感转译规律）", 50.0, "独立中批次", "pending", "跨语境幽默同构映射表 + 100组对照", None, ""),

    # Phase 3: 解耦生成流水线与防自嗨盲测裁判团
    ("B10", 3, "Phase 3: 解耦生成管线与盲测探针工程", "开发四步解耦生成管线脚本（痛点挖掘 → Top-10陈词滥调拉黑 → 多机制并发寻桥 → 句末剃刀修剪）", 40.0, "独立小批次", "pending", "tools/humor_pipeline.py", None, ""),
    ("B11", 3, "Phase 3: 解耦生成管线与盲测探针工程", "开发三重防自嗨盲测裁判探针（前80%猜包袱拦截器 + 0.8秒理解度测试 + 反事实换词扰动鲁棒性检验）", 50.0, "独立小批次", "pending", "tools/blind_jury.py + 裁判校准报告", None, ""),
    ("B12", 3, "Phase 3: 解耦生成管线与盲测探针工程", "人类基准锚点校准实验：用50组已知高赞真段子 vs 平庸改版盲测检验裁判团准确率（目标Pairwise准确率 >85%）", 45.0, "独立小批次", "pending", "裁判准确率基准表与权重调优", None, ""),
    ("B13", 3, "Phase 3: 解耦生成管线与盲测探针工程", "动态检索增强（RAG over SQLite）：按场景自动调度最匹配的3个机制与正负对照Few-Shot注入器", 45.0, "独立小批次", "pending", "tools/operator_router.py", None, ""),

    # Phase 4: 多智能体残酷开放麦对抗训练场
    ("B14", 4, "Phase 4: 多智能体开放麦对抗进化", "开放麦第一季（日常聊天接梗与高情商吐槽专场）：50个高频生活命题 × 多流派并发盲写 × Elo淘汰改稿", 90.0, "支持每次跑5~10个命题随时中断", "pending", "arena_runs 表 + 第一季冠军Few-Shot黄金库", None, ""),
    ("B15", 4, "Phase 4: 多智能体开放麦对抗进化", "开放麦第二季（生活小故事反转与家庭/童趣全年龄喜剧专场）：50个生活拧巴场景对抗演化", 90.0, "支持每次跑5~10个命题随时中断", "pending", "第二季冠军样本库 + 叙事节奏调优参数", None, ""),
    ("B16", 4, "Phase 4: 多智能体开放麦对抗进化", "开放麦第三季（中文互联网神评、错置焦点与跨界黑话整活专场）：50个热点结构命题对抗演化", 90.0, "支持每次跑5~10个命题随时中断", "pending", "第三季冠军样本库 + 网感压缩率极值规范", None, ""),
    ("B17", 4, "Phase 4: 多智能体开放麦对抗进化", "跨模型异构擂台赛（调用不同底层模型交叉当编剧与毒舌评委，打破单一模型分布盲区）", 90.0, "按需分批执行", "pending", "异构模型幽默盲区对比报告与融合策略", None, ""),

    # Phase 5: 可插拔分级围栏（Guardrails）与终极 Skill 蒸馏发布
    ("B18", 5, "Phase 5: 分级围栏与满血Skill蒸馏", "设计可插拔围栏模块（Guardrail Profiles：全年龄童趣级 / 职场得体破冰级 / 互联网辛辣吐槽级 / 讽刺喜剧级）", 40.0, "独立小批次", "pending", "skill/humor-mechanics/guardrails/*.json", None, "学会底层原理后再按场景切换围栏配置"),
    ("B19", 5, "Phase 5: 分级围栏与满血Skill蒸馏", "全量经验蒸馏编译 humor-mechanics Skill v1.0（主SKILL.md + 按需渐进加载的场景手册与反尬自检脚本）", 40.0, "独立小批次", "pending", "SKILL.md v1.0 Release", None, ""),
    ("B20", 5, "Phase 5: 分级围栏与满血Skill蒸馏", "终极盲测验收与人类启发手册汇编（从数据库一键生成《给人类与AI共读的幽默工程实战书》）", 40.0, "独立小批次", "pending", "docs/HUMOR_PLAYBOOK_COMPLETE.md + 盲测验收报告", None, ""),
]


PROJECT_STATE_SEED = [
    ("project_name", "Humor Mechanics Lab (人类幽默原理数据库与AI喜剧训练工程)"),
    ("current_phase", "Phase 1: 跨学科文献与原理大一统建模（主干基石已入库，HUMOR-301研讨课进行中）"),
    ("primary_context", "中文互联网为主战场，跨语言底层原理全打通"),
    ("guardrail_mode", "PG_ALL_AGES_DEFAULT（理论研究无盲区，默认样本与生成保持全年龄友好，支持后续挂载分级围栏）"),
    ("execution_mode", "MODULAR_RESUMABLE_BATCHES（零上下文依赖，20个模块化断点任务包）"),
    ("current_lesson_id", "L03"),
    ("next_batch_id", "B02"),
    ("skill_version", "v0.1.0-phase1-foundation"),
]


BOOK_DEEP_DIVES_SEED = [
    (
        "DIVE-01", "LIT-COG-02", "L01", "course/lecture_01b_inside_jokes_and_primary_texts.md",
        "Inside Jokes: Using Humor to Reverse-Engineer the Mind (Hurley, Dennett & Adams, 2011)",
        "五大支柱：1. 用JITSA（即时扩散激活）与心智空间解决AI框架问题；2. 解释笑话必死的『系统不可言说性』（暗中潜入Covert变明牌Overt）与圈层『知识相对性』；3. 愉悦感作为清理工作记忆错误信念的内部计算工资；4. Dennett『芝士蛋糕/超常刺激』类比（喜剧是人工提纯的心智糖果）；5. 快系统不可穿透性与针对老观众的二阶反套路幽默。",
        "金鱼缸/坦克双关、米勒-莱尔视觉错觉类比、芝士蛋糕超常刺激类比"
    ),
    (
        "DIVE-02", "LIT-PHIL-02", "L01", "course/lecture_01b_inside_jokes_and_primary_texts.md",
        "Kritik der Urteilskraft §54 (Immanuel Kant, 1790)",
        "区分纯粹审美判断与身体快感游戏：紧绷的因果期待瞬间扑空化为乌有，引发精神松弛并传导为内脏与横膈膜的往复震荡体操。",
        "1. 苏拉特的印度人看英国人开麦芽啤酒惊讶『怎么把这么多泡沫塞进瓶子里』；2. 富豪继承人苦恼『给雇来的哭丧人工钱加得越多，他们看起来越喜气洋洋』。"
    ),
    (
        "DIVE-03", "LIT-PSYCH-01", "L01", "course/lecture_01b_inside_jokes_and_primary_texts.md",
        "A Two-Stage Model for the Appreciation of Jokes and Cartoons (Jerry M. Suls, 1972)",
        "将听笑话建模为计算机信息处理双分支：预测未违背→平淡不笑；预测违背（失谐）但找不到规则→困惑不笑（纯胡话）；预测违背且快速找到规则完成消解→发笑。",
        "信息处理流程图区分『普通陈述』『荒诞胡话』与『可消解笑话』"
    ),
    (
        "DIVE-04", "LIT-COMP-03", "L01", "course/lecture_01b_inside_jokes_and_primary_texts.md",
        "Getting Serious about Humor: Crafting Humor Datasets with Unfunny LLMs (Horvitz et al., ACL 2024 Outstanding Paper)",
        "发现幽默生成的计算不对称性：大模型从零写笑话极易平庸，但做逆运算『微创摘除笑点（Unfunning）』在人工盲评中甚至优于人类编辑，由此可批量构造词面90%重合的最小编辑正负对照集，杜绝分类器靠表面话题特征作弊。",
        "Unfun.me 游戏与《洋葱新闻（The Onion）》标题最小改动去幽默对比实验"
    ),
    (
        "DIVE-05", "LIT-NEURO-01", "L02", "course/lecture_02_compression_and_timing.md",
        "The Functional Anatomy of Humor: Segregating Cognitive and Affective Components (Goel & Dolan, Nature Neuroscience 2001)",
        "利用fMRI与受试者逐条好笑度按键做2×2相减剥离：(1)认知解谜走模态特异的额颞叶通路——语音双关激活左后颞下回与左额下回(布洛卡区附近表层语音加工)，深层语义笑话激活双侧后颞中回(高级概念整合)；(2)听懂冷笑话同样激活解谜区但无愉悦感，真正觉得好笑时统一汇聚激活腹内侧前额叶(VmPFC)奖赏总阀门，且依赖瞬时高脉冲点火。",
        "fMRI 扫描下的语音双关组 vs 语义反转组 vs 平淡对照组相减实验"
    ),
    (
        "DIVE-06", "LIT-PSYCH-02", "L02", "course/lecture_02_compression_and_timing.md",
        "A Theory of Humor Elicitation / Comprehension-Elaboration Theory (Wyer & Collins, Psychological Review 1992)",
        "两大定量规律：(1)理解消解难度与好笑度呈严格倒U型曲线——0.1秒直给零挑战无奖赏，3~5秒冷门推理引发认知疲劳，0.5~1.2秒跨半步小沟处于波峰；(2)接通后的1~2秒大脑自动开启『认知详述(Elaboration/脑内小剧场衍生画面)』放大笑意，若作者在包袱后继续塞字解释，会强行打断并挤占读者脑内延展带宽导致笑点瞬间泄气。",
        "银行理财与中央空调四版本(直给版/句中拖尾版/R410A压力表谜语版/句末一刀切版)难度与留白对照"
    ),
    (
        "DIVE-07", "LIT-NEURO-02", "L02", "course/lecture_02_compression_and_timing.md",
        "Driven by Compression Progress (Jürgen Schmidhuber, 2009 / 2010)",
        "将人脑建模为实时数据流压缩器：完全可预测数据与完全随机白噪声的压缩进步均为零；当包袱引入看似冲突的碎片并在极短时间 dt 内通过一个新隐含标签将前文所有零散信息一键打包大幅缩短编码比特长度(Delta C)时，主观趣味与发笑脉冲强度正比于压缩效率的一阶时间导数 I ≈ Delta_C / Delta_t。",
        "整理塞爆行李箱身体经验类比、四版本比特节省率手算演算、『赛博坐牢』四字压缩三百字崩溃帖分析"
    ),
    (
        "DIVE-08", "LIT-PHIL-01", "L03", "course/lecture_03_benign_violation.md",
        "Human Nature & Leviathan Ch. 6: Sudden Glory (Thomas Hobbes, 1650 / 1651)",
        "古典优越论里程碑：笑源于『突然的荣耀感（Sudden Glory）』——通过与他人当下的缺陷或自己昔日的荒唐作比较，突然意识到自身优胜之处；解释了为何纯几何题不笑而有人体面破功会笑，但因缺乏安全边界无法区分喜剧与残忍嘲弄。",
        "自嘲作为『对一秒前犯傻的自己产生零伤害优越感』的安全变形"
    ),
    (
        "DIVE-09", "LIT-PHIL-04", "L03", "course/lecture_03_benign_violation.md",
        "Jokes and Their Relation to the Unconscious (Sigmund Freud, 1905)",
        "区分无害诙谐（Innocent）与倾向性诙谐（Tendentious：攻击虚伪或触碰禁忌）；提出『节省压抑能量』心理账本——日常维持体面与道德审查极耗能，诡辩逻辑外壳暂时麻痹内部审查官，使原本用于压抑的能量瞬间转化为笑声释放。",
        "1. 穷汉借救命钱吃『三文鱼配蛋黄酱（Salmon Mayonnaise）』排中律诡辩；2. 犹太媒人（Schadchen）护短漏底『凭他们家名声谁肯借给他们纯银餐具』。"
    ),
    (
        "DIVE-10", "LIT-PSYCH-03", "L03", "course/lecture_03_benign_violation.md",
        "Benign Violations (McGraw & Warren 2010) & Too Close for Comfort, or Too Far to Care? (McGraw et al. 2012)",
        "统合公式：好笑 = 破格（Violation）∩ 安全（Benign）同时激活；并由 2012 姊妹篇确立『心理距离双向交叉定律』——重度惨事需拉远心理距离降低威胁才好笑，轻度小狼狈则需拉近心理距离（刚刚/我自己）放大刺痛感才好笑。",
        "挠痒痒三态悖论（自挠不笑/陌生人挠惊恐/熟人挠大笑）、教堂抽悍马越野车实验、撞玻璃门近距离 vs 大灾难远距离交叉曲线"
    ),
]


def export_snapshots(conn: sqlite3.Connection) -> None:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    conn.row_factory = sqlite3.Row

    tables = [
        "project_state",
        "roadmap_batches",
        "literature_sources",
        "humor_mechanisms",
        "anti_patterns",
        "ablation_pairs",
        "curriculum_lessons",
        "book_deep_dives",
    ]
    has_mw = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='human_masterworks'").fetchone()
    if has_mw:
        tables.append("human_masterworks")
    has_tax = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='humor_types_taxonomy'").fetchone()
    if has_tax:
        tables.append("humor_types_taxonomy")
    for tbl in tables:
        rows = [dict(r) for r in conn.execute(f"SELECT * FROM {tbl}").fetchall()]
        out_file = EXPORT_DIR / f"{tbl}.json"
        out_file.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Generate human-readable Phase 1 Atlas Markdown
    lits = [dict(r) for r in conn.execute("SELECT * FROM literature_sources ORDER BY lit_id").fetchall()]
    mechs = [dict(r) for r in conn.execute("SELECT * FROM humor_mechanisms ORDER BY mech_id").fetchall()]
    aps = [dict(r) for r in conn.execute("SELECT * FROM anti_patterns ORDER BY ap_id").fetchall()]
    pairs = [dict(r) for r in conn.execute("SELECT * FROM ablation_pairs ORDER BY pair_id").fetchall()]
    lessons = [dict(r) for r in conn.execute("SELECT * FROM curriculum_lessons ORDER BY seq_order").fetchall()]
    batches = [dict(r) for r in conn.execute("SELECT * FROM roadmap_batches ORDER BY batch_id").fetchall()]

    md = [
        "# 人类幽默跨学科文献、人类真迹骨架与微创去幽默标本总览图谱",
        "",
        "> 本文件由 `data/humor_lab.db` 自动导出生成，严禁手工单改此文件而不更新数据库。",
        "",
        f"## 一、跨学科 {len(lits)} 部一手原典与实证研究总表",
        "",
    ]
    current_disc = None
    for item in lits:
        if item["discipline_name"] != current_disc:
            current_disc = item["discipline_name"]
            md.append(f"### {current_disc}")
            md.append("")
        md.append(f"#### `[{item['lit_id']}]` {item['title']} ({item['authors']}, {item['year']})")
        md.append(f"- **出处**：*{item['venue_or_book']}* (`{item['verification_tag']}`)")
        md.append(f"- **核心原理**：{item['core_thesis']}")
        md.append(f"- **因果公式**：`{item['causal_formula']}`")
        md.append(f"- **理论盲区**：{item['blind_spot']}")
        md.append(f"- **AI 工程转化**：{item['ai_actionable_insight']}")
        md.append(f"- **中文互联网映射**：{item['cn_internet_mapping']}")
        md.append("")

    md.append("## 二、10 大可计算幽默算子（Generative Operators）")
    md.append("")
    for m in mechs:
        md.append(f"### `[{m['mech_id']}]` {m['name']} ({m['en_name']})")
        md.append(f"- **认知阶段**：{m['cognitive_stage']} | **理论溯源**：`{m['source_lit_ids']}`")
        md.append(f"- **原理浓缩**：{m['principle_summary']}")
        md.append(f"- **生成算子步骤**：{m['generative_operator']}")
        md.append(f"- **审稿自检探针**：{m['diagnostic_probe']}")
        md.append(f"- **失效病理**：{m['failure_pathology']}")
        md.append(f"- **全年龄中文示例**：{m['cn_all_ages_example']}")
        md.append("")

    md.append("## 三、AI 幽默十大死罪（RLHF 反幽默黑名单）")
    md.append("")
    for a in aps:
        md.append(f"- **`[{a['ap_id']}]` {a['name']}**：{a['symptom']}")
        md.append(f"  - *LLM 病根*：{a['llm_root_cause']}")
        md.append(f"  - *硬性禁令*：{a['hard_ban_rule']}")
        md.append(f"  - *死活对照*：{a['bad_vs_fixed_mini']}")

    md.append("")
    md.append("## 四、首批『杀死笑话（Unfunning）』1:1 最小编辑消融标本（全年龄）")
    md.append("")
    for p in pairs:
        md.append(f"### `[{p['pair_id']}]` {p['scene_tag']}（关联算子：`{p['mech_id']}`）")
        md.append(f"- **好笑原版**：{p['funny_text']}")
        md.append(f"- **去幽默死版（Unfunned）**：{p['unfunned_text']}")
        md.append(f"- **被诱导的默认假设**：{p['victim_hidden_assumption']}")
        md.append(f"- **翻转暗桥**：{p['pivot_word_or_logic']}")
        md.append(f"- **死因解剖**：{p['why_unfunned_died']}")
        md.append("")

    md.append(f"## 五、HUMOR-301 大学研讨课 {len(lessons)} 讲教学大纲")
    md.append("")
    md.append("| 讲次 | 状态 | 单元 | 标题 | 存档讲义 | 核心论点 |")
    md.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
    for les in lessons:
        md.append(f"| `{les['lesson_id']}` | `{les['status']}` | {les['module_name']} | {les['title']} | `{les['lecture_file']}` | {les['core_thesis_plain']} |")

    md.append("")
    md.append("## 六、模块化断点续跑研发批次表（20 Modular Batches）")
    md.append("")
    md.append("| Batch | 阶段 | 状态 | 工作量权重 | 批次粒度 | 任务目标 |")
    md.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
    for b in batches:
        md.append(f"| `{b['batch_id']}` | Phase {b['phase']} | `{b['status']}` | {b['est_budget_usd']:.0f} pts | {b['sub_friendly_size']} | {b['title']} |")

    (DOCS_DIR / "PHASE1_ATLAS.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(SCHEMA_SQL)
        ts = now_iso()

        conn.executemany(
            "INSERT OR REPLACE INTO project_state (key, value, updated_at) VALUES (?, ?, ?)",
            [(k, v, ts) for (k, v) in PROJECT_STATE_SEED],
        )
        conn.executemany(
            """INSERT OR REPLACE INTO roadmap_batches
               (batch_id, phase, phase_name, title, est_budget_usd, sub_friendly_size, status, deliverable, completed_at, notes)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            ROADMAP_BATCHES_SEED,
        )
        conn.executemany(
            """INSERT OR REPLACE INTO literature_sources
               (lit_id, discipline_code, discipline_name, title, authors, year, venue_or_book,
                core_thesis, causal_formula, blind_spot, ai_actionable_insight, cn_internet_mapping, verification_tag)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            LITERATURE_SEED,
        )
        conn.executemany(
            """INSERT OR REPLACE INTO humor_mechanisms
               (mech_id, name, en_name, cognitive_stage, source_lit_ids, principle_summary,
                generative_operator, diagnostic_probe, failure_pathology, cn_all_ages_example)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            MECHANISMS_SEED,
        )
        conn.executemany(
            """INSERT OR REPLACE INTO anti_patterns
               (ap_id, name, symptom, llm_root_cause, hard_ban_rule, bad_vs_fixed_mini)
               VALUES (?, ?, ?, ?, ?, ?)""",
            ANTI_PATTERNS_SEED,
        )
        conn.executemany(
            """INSERT OR REPLACE INTO ablation_pairs
               (pair_id, mech_id, scene_tag, funny_text, unfunned_text,
                victim_hidden_assumption, pivot_word_or_logic, why_unfunned_died, age_guardrail)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            ABLATION_PAIRS_SEED,
        )
        conn.executemany(
            """INSERT OR REPLACE INTO curriculum_lessons
               (lesson_id, seq_order, module_name, title, core_question, linked_lit_ids,
                linked_mech_ids, linked_pair_id, lecture_file, core_thesis_plain, seminar_questions, status, taught_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            CURRICULUM_SEED,
        )
        conn.executemany(
            """INSERT OR REPLACE INTO book_deep_dives
               (dive_id, lit_id, lesson_id, lecture_md_path, book_or_paper_title, key_pillars_summary, canonical_examples_in_text, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            [(*row, ts) for row in BOOK_DEEP_DIVES_SEED],
        )
        conn.commit()
        export_snapshots(conn)
        print(f"[OK] Database initialized at {DB_PATH}")
        print(
            f"[OK] Seeded: {len(LITERATURE_SEED)} literature works, "
            f"{len(MECHANISMS_SEED)} mechanisms, {len(ANTI_PATTERNS_SEED)} anti-patterns, "
            f"{len(ABLATION_PAIRS_SEED)} ablation pairs, {len(CURRICULUM_SEED)} lessons, "
            f"{len(ROADMAP_BATCHES_SEED)} roadmap batches."
        )
    finally:
        conn.close()


if __name__ == "__main__":
    main()
