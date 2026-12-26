#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Upgrade humor_lab.db to v0.3.0-masterwork-rag & 16-Lecture Full-Semester Deep Syllabus:
1. Ban AI-invented synthetic first-person textbook jokes; create `human_masterworks` table
   and replace `ablation_pairs` with 10 battle-tested Human Comedic Masterworks + 1:1 Unfunning controls.
2. Expand `literature_sources` from 28 -> 40 verified primary works across Evolutionary Neurobiology
   (Panksepp 50-kHz rat laughter), Clinical Neurology (Witzelsucht right-frontal pun addiction,
   Shammi & Stuss Brain 1999), Dramaturgy (Steve Kaplan & UCB Game of the Scene),
   Personality & Dark Coping (Rod Martin HSQ, Frankl & Obrdlik Gallows Humor),
   Power & Carnival Sociology (Bakhtin, Sima Qian / Otto Court Jesters, Greengross & Miller costly signaling,
   Zillmann Disposition), Echoic Irony (Sperber & Wilson), and Empirical AI Blind Trials (Gorenz & Schwarz 2024).
3. Expand HUMOR-301 from 12 -> 16 full-semester university seminar lectures (4 Units x 4 Lectures).
"""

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


MASTERWORKS_SCHEMA = """
CREATE TABLE IF NOT EXISTS human_masterworks (
    mw_id TEXT PRIMARY KEY,
    source_work TEXT NOT NULL,
    author_or_origin TEXT NOT NULL,
    year_or_era TEXT NOT NULL,
    comedy_mode TEXT NOT NULL,
    original_excerpt TEXT NOT NULL,
    structural_skeleton TEXT NOT NULL,
    transfer_rule_for_ai TEXT NOT NULL
);
"""

HUMAN_MASTERWORKS_SEED = [
    (
        "MW-01",
        "《是，首相》（Yes, Prime Minister）官僚标准危机四阶段",
        "Jonathan Lynn & Antony Jay",
        "1986",
        "制度公文冷面自洽（Institutional Deadpan）",
        "外交部危机应对标准四阶段——第一阶段：我们宣称什么事都没发生；第二阶段：也许有事发生，但我们什么也不该做；第三阶段：也许我们该做点什么，但很遗憾我们什么也做不了；第四阶段：也许当初本来能做点什么，但现在已经太晚了。",
        "用 [第1步..第4步标准流程SOP] 的庄严外壳，包裹『从否认→拒绝行动→推说无能为力→宣布为时已晚』的完整甩锅闭环，中间跳过‘真正干活’那一步。",
        "写职场/机构甩锅或个人拖延时，禁写第一人称抱怨；直接列出一份看似严谨的『四阶段标准响应指南』，让第1阶段（为时尚早）无缝跳接第4阶段（为时已晚）。",
    ),
    (
        "MW-02",
        "《是，首相》汉弗莱爵士的『双向诱导民调术』",
        "Jonathan Lynn & Antony Jay",
        "1986",
        "暗中假设操控与框架劫持（Frame Manipulation）",
        "同一位受访者——问卷A前四题连问『年轻人游手好闲、犯罪率上升、学校缺乏纪律、青少年需要权威引导』，第5题问『是否赞成恢复义务兵役』→ 答赞成；问卷B前四题连问『战争危险、军备竞赛、违背意愿强迫拿枪』，第5题问『是否赞成恢复征兵』→ 答坚决反对。",
        "利用连续 4 个无可反驳的定向前提激活单一心智框架 H0，使同一个人在 30 秒内对同一事实做出 180 度相反的道德表态。",
        "拆解话术操控或设计反讽问答时，先连摆 3 条对方必点头的常识台阶，第 4 步顺势推导出荒谬结论。",
    ),
    (
        "MW-03",
        "《围城》方鸿渐买克莱登大学假博士文凭讨价还价",
        "钱钟书",
        "1947",
        "荒谬前提下的严肃道德死磕（Game of the Scene）",
        "爱尔兰骗子开价五百美金卖假博士文凭，方鸿渐回信只肯出三十美金，还要求对方先寄证书验看纸张印刷再付款；骗子竟回信义正词严痛骂他：『你是个骗子，休想骗我！』最后三十美金成交，方鸿渐还感慨此人讲信用，真是盗亦有道。",
        "在一个 100% 虚假荒唐的底座上（买卖假文凭），让双方都拿出 100% 较真的商业契约精神与道德优越感互相指责。",
        "把荒谬行为写好笑的关键不是人物自己嬉皮笑脸，而是让人物在干荒唐事时比任何人都讲究规矩、信用与仪式感。",
    ),
    (
        "MW-04",
        "《诙谐及其与无意识的关系》原著案例：三文鱼配蛋黄酱",
        "Sigmund Freud 收录传统犹太笑话",
        "1905",
        "排中律无耻诡辩（Shameless Syllogism）",
        "穷人管朋友借了一笔救急钱，转头在高档餐厅吃三文鱼配蛋黄酱被债主撞见质问；欠债人委屈反问：『我没钱的时候吃不起三文鱼配蛋黄酱；现在我有钱了你又不许我吃——那请问我这辈子到底什么时候才能吃上三文鱼配蛋黄酱？』",
        "用形式逻辑上无懈可击的穷举排中律（非A不能做 + A也不能做 = 永远不能做），暗中把『借来救急的别人的钱』偷换概念为『我有钱』。",
        "回应别人指责某件放纵小事（如熬夜/乱买东西）时，构造『状态A做不了 + 状态B你不让做 = 人生永远没机会做』的严密委屈反问。",
    ),
    (
        "MW-05",
        "《洋葱新闻》（The Onion）经典悼词体标题",
        "The Onion Editors",
        "2010s",
        "时间跨度一刀切坍缩（Extreme Temporal Compression）",
        "本地男子决定等手头这阵子忙完了就开始规律健身，享年七十八岁。",
        "前半句采用『普通人立下日常Flag』的新闻导语，逗号后省去中间五十年全部过程，直接并置讣告固定尾缀『享年XX岁』。",
        "按 Gorenz & Schwarz (2024) 实证高分模式：用冷面新闻简讯体写人类拖延症，把『等X结束就做Y』与极远时间终局直接贴在同一个逗号两边。",
    ),
    (
        "MW-06",
        "马克·吐温谈戒烟",
        "Mark Twain",
        "1890s",
        "频次数字自爆（Quantified Self-Contradiction）",
        "戒烟是世界上最容易的事了，我这辈子起码戒过上千次。",
        "前半句给出极端自信的『某自律行为极容易』断言（诱导 H0=一次永逸），后半句用『成功执行过 N 千次』的精确数字自证每次都复发。",
        "写自律/立志类吐槽时，不写『我总是失败』，改写『我在这件事上经验极其丰富，今年已经成功启动过四十多次了』。",
    ),
    (
        "MW-07",
        "王尔德式社交告别双关",
        "Oscar Wilde / 19世纪英式讽刺传统",
        "1890s",
        "最小词素翻转冷面毒舌（Minimal-Edit Gricean Barbs）",
        "有些人无论走到哪里都能给大家带来快乐，而有些人只要一走就能给大家带来快乐。",
        "前后两分句复用 90% 完全相同的褒义礼貌词汇，仅将『走到哪里（arrival）』微创替换为『只要一走（departure）』。",
        "执行冷面锐评时，先借用正面夸奖的完整句壳，只在后半句改动一个动作方向词完成零脏字暴击。",
    ),
    (
        "MW-08",
        "百度贴吧『弱智吧』原生神帖（ACL Chumor 基准收录类型）",
        "弱智吧真实高赞原帖",
        "2019–2024",
        "冻结礼貌隐喻·强执字面契约（Literal Contract Hijack）",
        "客服总对我说『请您耐心等待』，那如果我确实没有耐心，是不是就可以不用等了？",
        "把日常早已被磨平为纯礼貌噪音的套话（含隐含修饰语『耐心』），强行按法律合同的充分必要条件做字面逆否推导。",
        "专用于拆解职场黑话、客服套话与广告免责声明：挑出套话里的修饰词，按纯字面物理/合同条件反问一句。",
    ),
    (
        "MW-09",
        "全屋智能停电事件真实四字最高赞神评",
        "中文互联网真实评论区高赞原帖",
        "2023",
        "寄生式四字跨界定性（Parasitic 4-Char Compression）",
        "【原帖：屋主三百字哭诉花重金装全屋智能，停电断网后智能锁打不开、窗帘拉不动、马桶冲不了水】→ 最高赞评论：『赛博坐牢。』",
        "不编任何新故事，直接寄生在他人冗长荒谬的真实材料上，抽取 [高科技修饰词] × [最原始狼狈处境词] 压成 4 字判词。",
        "AI 最强实战模式（寄生式锐评）：面对用户发来的长段槽点，禁止复述剧情，直接提炼一对最高反差的『高大上定语 + 原始惨状名词』4~8 字定性。",
    ),
    (
        "MW-10",
        "《吃面条》舞台行动升级结构",
        "陈佩斯 · 朱时茂",
        "1984",
        "体面承诺锁死与痛苦升级（Escalation under Commitment）",
        "龙套演员为了向导演证明自己『真馋这碗面』，第一桶吃完撑得直翻白眼；导演每喊一次『没拍上再来一条』，他都得一边打饱嗝一边演得比上一条更狼吞虎咽。",
        "角色早期为了面子撒了一个小谎（我很爱吃），随后外部压力连跳三级，角色被自己的初版人设锁死无法认怂，只能硬演到底。",
        "写多轮对话或长段喜剧时，先让角色立一个死要面子的人设，然后连续三次加大物理代价，绝对不准角色中途认怂退场。",
    ),
]


NEW_DEEP_LITERATURE = [
    (
        "LIT-NEURO-02", "NEURO", "3. 演化神经生物学与临床脑科学",
        "'Laughing' rats and the evolutionary antecedents of human joy?",
        "Jaak Panksepp & Jeffrey Burgdorf", 2003, "Physiology & Behavior, 79(3), 533–547",
        "给大鼠挠痒痒时，超声波麦克风录到 50-kHz 高频『笑声』（USVs），大鼠会主动追逐实验员的手求挠痒；定位出哺乳动物中脑导水管周围灰质（PAG）与皮层下古老 PLAY 神经回路。",
        "Playful_Tickle + Safe_Bond -> Subcortical_PLAY_Circuit(PAG) -> 50kHz_USV_Mirth (predates language by >10^7 yrs)",
        "皮层下 PLAY 回路只能解释玩耍打闹的原始快感，无法单独解释人类额颞叶参与的语言语义反讽。",
        "彻底打破『幽默纯属高等语言产物』的误区：语言包袱只是现代人类用来远程挠动古老皮层下 PLAY 安全玩耍开关的『认知手指』。",
        "解释了为何哪怕没有文字反转，看小动物打闹跳空或真人狼狈憋笑的传染性笑声依然具有跨文化生理穿透力。",
        "VERIFIED_PRIMARY_2003",
    ),
    (
        "LIT-NEURO-03", "NEURO", "3. 演化神经生物学与临床脑科学",
        "Pathological Joking or Witzelsucht Revisited (Right Orbitofrontal Lesion Syndrome)",
        "Elias D. Granadillo & Mario F. Mendez (extending Hermann Oppenheim 1890)", 2016, "J. Neuropsychiatry Clin. Neurosci., 28(3), 162–167",
        "右侧眼眶额叶（OFC）肿瘤或脑卒中患者会出现『病理性诙谐癖（Witzelsucht）』：昼夜不停讲极浅薄的冷双关与傻笑话并为之狂喜，却听不懂别人真正精妙的语义笑话。",
        "Right_OFC_Inhibition_Loss -> Unfiltered_Shallow_Associative_Punning + Blindness_to_Global_Context_Humor",
        "临床病例样本量有限，常伴随其他额叶脱抑制症状。",
        "与大语言模型裸写烂谐音梗的病理惊人同构！右眼眶额叶本质上是大脑的『烂梗刹车片』——没有强抑制门禁的纯联想扩散，必然退化成 Witzelsucht 式的浅层谐音污染。",
        "直接对应网上让人翻白眼的『强行谐音病』与大模型失控时的『冷笑话复读癖』。",
        "VERIFIED_PRIMARY_2016",
    ),
    (
        "LIT-NEURO-04", "NEURO", "3. 演化神经生物学与临床脑科学",
        "Humour appreciation: a role of the right frontal lobe & Neural correlates of laughter and mirth",
        "Prathiba Shammi & Donald T. Stuss (1999) / Barbara Wild et al. (2003)", 1999, "Brain, 122(4), 657–666 & Brain, 126(10), 2121–2138",
        "右前额叶极区受损患者字面逻辑推理完好，却丧失把结尾反转重新整合回全局语境的能力（幽默失认）；而下丘脑错构瘤引发的『痴笑性癫痫（Gelastic Seizures）』证明机械发笑动作与主观好笑感（Mirth）可彻底剥离。",
        "Motor_Laughter(Hypothalamus/ACC/PAG) != Cognitive_Integration(Right_PFC) != Affective_Mirth(VmPFC)",
        "早期病灶定位分辨率受限于传统 CT/MRI，后由事件相关 fMRI 进一步细化。",
        "把『笑的肌肉动作』『听懂局部逻辑』『全局语境重整』与『真正觉得好笑』在解剖学上劈成了四块独立零件。",
        "解释了为什么在文本末尾强行加『哈哈哈哈』纯属假装触发运动外壳，没点亮右前额叶重整与 VmPFC 奖赏时只会引发读者生理性尴尬。",
        "VERIFIED_PRIMARY_1999",
    ),
    (
        "LIT-CRAFT-04", "CRAFT", "6. 喜剧剧作法、人物执念与手艺",
        "The Hidden Tools of Comedy & The Upright Citizens Brigade Comedy Improvisation Manual (Game of the Scene)",
        "Steve Kaplan (2013) & Matt Besser, Ian Roberts, Matt Walsh (UCB, 2013)", 2013, "Michael Wiese Productions & Comedy Council of Nicea",
        "单句『铺垫→反转』只是最低阶的贺卡小机灵；真正能持续爆笑半小时的叙事喜剧靠的是『非英雄（Non-Hero）的盲区执念』与『场景游戏升级（Game of the Scene = 发现第一个异常点 Unusual Thing → 用 100% 严肃逻辑反复加码 If this is true, what else is true?）』。",
        "Sustained_Comedy = Serious_Rational_Defense(Absurd_Premise) * Escalation_Steps(1 -> 2 -> 3)",
        "更适用于多轮对话、小品、情景喜剧与讽刺小说，而非4字极短评。",
        "彻底治好 AI 只会写『盯着看三秒→委婉小暗示』的寡淡毛病：让角色带着100%真诚的职业操守去捍卫一个荒唐透顶的规矩，越认真越爆笑。",
        "《围城》方鸿渐跟卖假文凭骗子谈契约信用、《是，大臣》四阶段免责SOP、陈佩斯《吃面条》死撑面子连吃三桶的共同底层引擎。",
        "VERIFIED_PRIMARY_2013",
    ),
    (
        "LIT-PSYCH-05", "PSYCH", "2. 认知、人格与临床心理学",
        "Individual differences in uses of humor and their relation to psychological well-being: The Humor Styles Questionnaire (HSQ)",
        "Rod A. Martin, Patricia Puhlik-Doris, Gwen Larsen, Jeanette Gray & Kelly Weir", 2003, "Journal of Research in Personality, 37(1), 48–75",
        "幽默并非总是积极健康的！实证构建 2×2 四象限幽默风格：亲和型（Affiliative）、自我增强型（Self-Enhancing）、攻击型（Aggressive）与自我贬损讨好型（Self-Defeating）；发现靠不断作践自己博取他人欢心的『讨好型自嘲』与抑郁、焦虑和低自尊显著正相关。",
        "WellBeing(+) ~ SelfEnhancing_Humor; Depression_Anxiety(+) ~ SelfDefeating_Ingratiating_Humor",
        "跨文化测量发现东亚集体主义语境下谦逊自嘲与病态自贬的边界需重新校准。",
        "给 AI 的『自嘲安全阀』划下心理健康红线：自嘲应针对『人类共有的荒诞小虚荣/动作乌龙（自我增强/亲和型）』，严禁写成卑微讨好、贬低人格尊严的病态自贱。",
        "区分了清爽的『跑步机挂衣服』式生活自嘲与让人看了心酸压抑的『小丑讨好文学』。",
        "VERIFIED_PRIMARY_2003",
    ),
    (
        "LIT-PSYCH-06", "PSYCH", "2. 认知、人格与临床心理学",
        "Gallows Humor—A Sociological Phenomenon & Humor as Soul's Weapon in Camp / ER Dark Humor",
        "Antonin J. Obrdlik (1942) / Viktor E. Frankl (1946) / Katie Watson (2011)", 1942, "American Journal of Sociology, 47(5), 709–716 & Hastings Center Report, 41(5), 37–45",
        "在纳粹占领区、集中营与急诊抢救室等无法逃离的高死亡威胁下，『绞刑架幽默（Gallows Humor）』通过强制在创伤与自我之间劈出0.5秒认知抽离缝隙，充当防止精神崩溃的紧急防弹衣；但其伦理合法性严格取决于『谁在笑（受害者/一线救援者自救 vs 旁观上位者嘲弄）』。",
        "Gallows_Ethics = Valid_Coping IF Speaker == Victim_or_Frontline_Responder ELSE Cruel_Punching_Down",
        "极度依赖在场者的身份边界，一旦脱离受苦共同体传播到外部公域极易引发次生伤害。",
        "为第四单元可插拔伦理围栏提供硬判据：黑色幽默只能『身处坑里的人自己讲给自己听』，外部无痛旁观者（含 AI 助手对真实受灾用户）严禁主动使用。",
        "当代打工人面对行业寒冬时的『自救式地狱笑话』与急诊科医护内部减压黑话的伦理边界标尺。",
        "VERIFIED_PRIMARY_1942_2011",
    ),
    (
        "LIT-SOC-01", "ANTHRO", "5. 演化人类学、权力与社会学",
        "Rabelais and His World (Carnivalesque, Grotesque Body & Uncrowning)",
        "Mikhail Bakhtin (米哈伊尔·巴赫金)", 1965, "MIT Press (orig. Russian 1965)",
        "中世纪狂欢节诙谐文化的核心是『去冕（Uncrowning）』与『怪诞身体降格』：暂时悬置一切森严等级，把高高在上的神圣教条与国王拉回吃喝拉撒的肉身地面，用笑声消解对绝对权威的恐惧。",
        "Carnival_Laugh = Temporary_Suspension(Hierarchy) + Bodily_Downgrading(Sacred_Authority -> Earthly_Flesh)",
        "被后世学者（如 Terry Eagleton）批评：受官方许可的定时狂欢也可能只是帮统治秩序泄压维稳的『安全阀』，未必带来真实制度变革。",
        "揭示了互联网鬼畜与解构梗的生命力源泉：把装腔作势的宏大黑话拉回最接地气的吃喝日常（去冕降格），一秒刺破权威滤镜。",
        "B站鬼畜区解构严肃名场面、用买菜记账大白话翻译傲慢公关声明的狂欢节基因。",
        "VERIFIED_PRIMARY_1965",
    ),
    (
        "LIT-SOC-02", "ANTHRO", "5. 演化人类学、权力与社会学",
        "Fools Are Everywhere: The Court Jester Around the World × 《史记·滑稽列传》",
        "Beatrice K. Otto (2001) & 司马迁 (约前91年)", 2001, "University of Chicago Press & 《史记》卷一二六",
        "跨文明比较中国优孟、淳于髡、东方朔与欧洲宫廷弄臣（及莎士比亚《李尔王》弄臣）：在直言进谏必遭杀头的绝对皇权下，滑稽优人靠『装疯卖傻的免死牌 + 顺着君主荒唐逻辑推到极致的归谬法』成为唯一合法的纠错反馈通道。",
        "Jester_Immunity = Low_Status_Play_Mask + Reductio_Ad_Absurdum(Ruler_Folly) -> Safe_Truth_Delivery",
        "高度依赖当权者容忍『玩耍框架』的底线，一旦玩耍契约撕毁仍会招致杀身之祸。",
        "提炼出中国古典最高级的劝谏与吐槽术『微言顺竿爬』：不正面顶撞，而是无比虔诚地顺着对方的荒谬要求往下算细账（如优孟劝楚庄王以大夫礼葬马）。",
        "当代职场高情商反杀不合理需求：『老板这个想法太棒了，按这个逻辑我们只要把一天延长到48小时就能准时上线』。",
        "VERIFIED_PRIMARY_2001",
    ),
    (
        "LIT-SOC-03", "ANTHRO", "5. 演化人类学、权力与社会学",
        "Humor ability reveals intelligence, predicts mating success, and is higher in males",
        "Gil Greengross & Geoffrey Miller", 2011, "Intelligence, 39(4), 188–195",
        "对 400 名受试者实测言语/抽象智力（g 因子）、现场漫画配文盲评得分与择偶史：发现高质量幽默产出能力与一般智力显著正相关，在演化性选择中充当无法靠背诵伪造的『昂贵心智适应度信号（Costly Fitness Indicator）』。",
        "Improvised_Wit -> Honest_Signal(General_Intelligence_g + Social_MindReading) -> Mating_&_Status_Attractiveness",
        "实验室漫画配文任务偏向言语智商，未完全覆盖肢体喜剧与长期伴侣关系中的亲和型幽默。",
        "解释了为什么『背陈年老段子的人』在社交中反而掉分——老梗相当于假名牌，只有针对当下语境即兴生成的精准接梗才是无法作弊的智力信号。",
        "为什么评论区针对原帖细节『现挂』的4字神评比复制粘贴长段子受追捧一百倍。",
        "VERIFIED_PRIMARY_2011",
    ),
    (
        "LIT-SOC-04", "ANTHRO", "5. 演化人类学、权力与社会学",
        "A Disposition Theory of Humour and Mirth",
        "Dolf Zillmann & Joanne R. Cantor", 1976, "in Humor and Laughter: Theory, Research and Applications (Wiley)",
        "同一个贬损笑话在不同人群中好笑度天差地别：发笑强度连续取决于听众对『被嘲笑靶标』的厌恶度以及对『占上风者』的好感度——我们最爱看『平时装腔作势的讨厌鬼吃瘪』，最恨看『无辜讨喜的人受辱』。",
        "Mirth_Intensity ~ Negative_Affective_Disposition(Target) * Positive_Disposition(Protagonist)",
        "主要适用于带有人物胜负或立场冲突的叙事与讽刺幽默，对纯无厘头字面梗解释力有限。",
        "为 AI 讽刺靶标选择提供精确导航：把靶标瞄准『人人讨厌的形式主义、傲慢机构、诈骗话术或自身惰性』，好笑度自动获最大情感乘数。",
        "为什么吐槽『周五下午五点半的废话周会』或『傲慢客服套话』能瞬间获得全网立场共鸣。",
        "VERIFIED_PRIMARY_1976",
    ),
    (
        "LIT-LING-04", "LING", "4. 语言学与语用学机制",
        "Irony and the Use-Mention Distinction (Echoic Mention Theory of Irony)",
        "Dan Sperber & Deirdre Wilson", 1981, "Radical Pragmatics (Academic Press), pp. 295–318",
        "推翻传统修辞学『反讽就是把字面意思倒过来说』的肤浅定义，提出『回声提及理论（Echoic Mention）』：高级反讽不是说反话，而是不动声色地『加引号复读/模仿』对方曾吹过的牛、官方套话或荒谬社会期望，同时用眼前残酷现实展示这句原话有多可笑。",
        "Irony = Deadpan_Echo(Target_Pompous_Claim_or_Norm) + Stark_Juxtaposition( Miserable_Reality )",
        "后续与 Clark & Gerrig (1984) 的『假装理论（Pretense Theory）』发生精彩学理交锋，两者实为互补双翼。",
        "教你写出绝不低级的『高级阴阳怪气』：根本不用骂人，只要把对方PPT或广告里最漂亮的那句口号原封不动搬进翻车现场当标题。",
        "新闻/热评最杀招式：在烂尾或翻车现场底下，一字不改原样复读当初宣传稿里的豪言壮语。",
        "VERIFIED_PRIMARY_1981",
    ),
    (
        "LIT-COMP-08", "COMP", "7. 计算幽默学与大模型对齐",
        "How funny is ChatGPT? A comparison of human- and AI-produced jokes",
        "Drew Gorenz & Norbert Schwarz", 2024, "PLOS ONE, 19(7), e0305364 (USC Psychology)",
        "南加州大学双盲对照实验发现：当把任务限定在『给定尴尬情境填空接梗（Quiplash）』与『仿《洋葱新闻》冷面制度讽刺标题』时，人类盲评员认为 AI 比 70% 普通人类更好笑，且与《洋葱新闻》职业讽刺作家打成平手！",
        "LLM_Humor_WinRate: Ungrounded_Personal_Anecdote(Low) << Situational_Parasitic_Roast & Onion_Institutional_Satire(>=70%)",
        "测试集中于短文本单发任务；长篇单口个人生命经验叙事仍是人类专属高地。",
        "确立 AI 幽默生成的战略分水岭：彻底砍掉无肉身 AI 最拉胯的『现编假第一人称亲妈/看病小故事』，把算力 100% 押在『寄生式情境锐评』『冷面公文制度讽刺』与『大师真迹骨架迁移』三大实证优势区！",
        "直接回答了『AI 举例子不够好笑怎么办』：教材正面标本一律用人类真迹，AI 实操一律走寄生锐评与制度冷讽。",
        "VERIFIED_PRIMARY_2024",
    ),
]


NEW_ABLATION_PAIRS_V03 = [
    (
        "PAIR-01", "MECH-02", "人类喜剧真迹·《是，首相》标准危机公关四阶段",
        "外交部标准危机应对四阶段——第一阶段：我们宣称什么事都没发生；第二阶段：也许有事发生，但我们什么也不该做；第三阶段：也许我们该做点什么，但很遗憾我们什么也做不了；第四阶段：也许当初本来能做点什么，但现在已经太晚了。",
        "官僚机构面对危机时往往消极拖延，一开始先否认问题存在，后来又找借口说时机不成熟不愿采取行动，最后拖到错过解决时机才推卸责任说已经太晚了。",
        "『标准危机应对四阶段』激活严谨专业的现代行政管理 SOP 预期。",
        "从『什么也没发生』无缝滑向『现在已经太晚了』，中间唯独跳过了『真正干活解决问题』那一步，用100%庄严的公文程序把懒政甩锅合理化。",
        "去幽默版改成了局外人的道德总结批评，抽干了汉弗莱爵士一本正经把无耻当制度宣读的双矩阵荒诞感。",
        "ALL_AGES",
    ),
    (
        "PAIR-02", "MECH-02", "人类喜剧真迹·钱钟书《围城》买克莱登假文凭讲武德",
        "爱尔兰骗子开价五百美金卖假博士文凭，方鸿渐写信去还价，只肯寄三十美金并要求先寄证书验货；骗子竟回信痛骂他：“你是个骗子，休想骗我！”最后三十美金成交，鸿渐还感慨此人讲信用，真是盗亦有道。",
        "方鸿渐明知爱尔兰人卖的是假博士文凭，为了回乡应付家人还是讨价还价花三十美金买了一张，买卖双方互相提防的过程十分讽刺。",
        "『买卖克莱登假博士文凭』原本是一桩彻头彻尾的造假骗局。",
        "卖假证的骗子义正词严痛骂买假证的人『不讲诚信想骗他』，买假证的人反过来敬佩骗子『盗亦有道』——双方在荒谬底座上拿出了100%严肃的商业契约道德感。",
        "去幽默版概括掉了双方在假文凭交易里死磕商业信誉的对话细节，把『人物执念升级（Game of the Scene）』压成了干瘪摘要。",
        "ALL_AGES",
    ),
    (
        "PAIR-03", "MECH-05", "人类喜剧真迹·弗洛伊德原著《三文鱼配蛋黄酱》排中律诡辩",
        "穷人管朋友借了一笔救急钱，转头在高档餐厅吃三文鱼配蛋黄酱被债主撞见质问；欠债人一脸委屈反问：“我没钱的时候吃不起三文鱼配蛋黄酱；现在我有钱了你又不许我吃——那请问我这辈子到底什么时候才能吃上三文鱼配蛋黄酱？”",
        "穷人借了朋友救急的钱却跑去高级餐厅吃昂贵的三文鱼配蛋黄酱，被债主撞见后还强词夺理，把借来的钱当成自己的钱来狡辩。",
        "债主质问激活常规道德账本：借来救命的钱等于背负债务，绝不等于可以挥霍的盈余。",
        "欠债人构造出形式逻辑上无懈可击的排中律（没钱不能吃 + 有钱也不能吃 = 永远不能吃），半秒内把『借来的钱』偷换成『我有钱』骗过大脑审查官。",
        "去幽默版直接点破『把借来的钱当自己的钱狡辩』，拆掉了那层迷惑道德审查官的严密三段论伪装外壳。",
        "ALL_AGES",
    ),
    (
        "PAIR-04", "MECH-07", "人类喜剧真迹·《洋葱新闻》悼词级时间压缩（L03定量主轴标本）",
        "本地男子决定等手头这阵子忙完了就开始规律健身，享年七十八岁。",
        "本地一位男子年轻时总说等手头工作不忙了就开始规律健身，结果一辈子都在找借口拖延，一直到七十八岁去世也没能养成运动习惯。",
        "前半句『决定等这阵子忙完就开始规律健身』激活每个人耳熟能详的日常立Flag脚本 H0。",
        "逗号后直接跳接讣告专用词『享年七十八岁』（仅六个字）——中间五十年的自我欺骗一个字不写，全由读者大脑在 0.6 秒内瞬间折叠补完。",
        "去幽默版把中间五十年『一辈子找借口拖延直到去世也没运动』全写了出来，净压缩落差 ΔC 泄光，分母 Δt 拉长三倍，脉冲彻底归零。",
        "ALL_AGES",
    ),
    (
        "PAIR-05", "MECH-01", "人类喜剧真迹·马克·吐温谈戒烟（暗中假设自爆）",
        "戒烟是世界上最容易的事了，我这辈子起码戒过上千次。",
        "每次下决心开始戒烟都很容易，但每次都坚持不了几天就会复吸，所以我这辈子前前后后戒烟失败了上千次。",
        "前半句『戒烟是世界上最容易的事』诱使读者快系统自动补全默认假设 H0：『他一次就彻底戒断成功了』。",
        "句末最后四个字『戒过上千次』——用极端骄傲的成功频次数字，0.5秒内自证前999次全部复吸。",
        "去幽默版提前说破『坚持不了几天就会复吸、失败了上千次』，读者大脑从未产生『他戒成功了』的暗中假设，零排错奖赏。",
        "ALL_AGES",
    ),
    (
        "PAIR-06", "MECH-08", "人类喜剧真迹·王尔德式最小词素翻转冷面毒舌",
        "有些人无论走到哪里都能给大家带来快乐，而有些人只要一走就能给大家带来快乐。",
        "有些人很受欢迎，走到哪里大家都开心；而另一些人非常招人讨厌，只有等他们离开之后大家才会觉得轻松开心。",
        "前半句建立温暖体面的社交赞美句式惯性，且全句不出现任何一个贬义词。",
        "后半句复用一模一样的『就能给大家带来快乐』，仅把『走到哪里』微创改成『只要一走』四个字完成零脏字绝杀。",
        "去幽默版直接写出了『非常招人讨厌、离开后大家才轻松』，破坏了语用合作原则蓄意留白的冷面张力。",
        "ALL_AGES",
    ),
    (
        "PAIR-07", "MECH-01", "课堂共创标本·跑步机晾衣架（极简日常留白）",
        "我买了一台跑步机，现在我每天最大的运动量就是往上挂衣服。",
        "我本来以为买台跑步机放家里能督促自己每天减肥，结果买回来以后根本没跑过几次，反而发现它两边的扶手特别适合用来挂衣服和晾毛巾。",
        "『买了一台跑步机 + 现在每天最大的运动量』两步叠加，把自律跑步假设 H0 推到最满。",
        "句末最后五个字『往上挂衣服』——瞬间推翻健身假设，连『平时根本没开机』都留给读者半秒内自动补完。",
        "去幽默版开头用『本来以为能督促减肥』过度解释默认前提，中间用『结果没跑过几次』填死留白，彻底打断节奏。",
        "ALL_AGES",
    ),
    (
        "PAIR-08", "MECH-03", "中文互联网原生真迹·弱智吧『耐心等待』字面契约劫持",
        "客服总对我说“请您耐心等待”，那如果我确实没有耐心，是不是就可以不用等了？",
        "客服说“请您耐心等待”只是一句安抚顾客情绪的礼貌客套话，并不是说只要顾客没有耐心就可以获得特权不用排队等待了。",
        "日常语境里『请您耐心等待』早已被当成不可拆解的固定礼貌噪音（核心命令就是『老实等着』）。",
        "故意把状语『耐心』拆成合同生效的前置条件（有耐心→等；没耐心→免等），一针刺破客套话粉饰强制排队的虚伪。",
        "去幽默版像居委会调解员一样严肃解释『这只是客套话不是特权』，直接毁灭了字面短路的荒诞玩耍场。",
        "ALL_AGES",
    ),
    (
        "PAIR-09", "MECH-10", "中文互联网原生真迹·全屋智能断电四字寄生神评",
        "【原帖：屋主三百字哭诉重金改造全屋智能，停电断网后智能门锁打不开、电动窗帘拉不动、智能马桶冲不了水】→ 最高赞神评：“赛博坐牢。”",
        "花那么多钱搞高科技全屋智能家居，结果一停电断网连门都出不去、马桶也冲不了，简直就像把自己关在家里坐牢一样狼狈。",
        "无需自己编故事，直接寄生在楼主三百字的高科技装修与原始受困冲突材料之上。",
        "仅用『赛博（高科技全屋）』+『坐牢（断电被困屋内）』四个字，0.5秒把三百字零散狼狈一键折叠到底。",
        "去幽默版用36个字把原帖复述解释了一遍，耗时拖长且抢占了读者自己脑补『穿睡衣喊破喉咙出不去屋』的画面空间。",
        "ALL_AGES",
    ),
    (
        "PAIR-10", "MECH-06", "人类喜剧真迹·陈佩斯《吃面条》体面承诺锁死升级",
        "龙套演员为了向导演证明自己“真馋这碗面”，第一桶吃完撑得直翻白眼；导演一喊“没拍上再来一条”，他一边打着饱嗝一边还得演得比上一条更狼吞虎咽。",
        "龙套演员拍吃面条的戏NG了很多次，第一桶吃完就已经很撑了，实在吃不下只好跟导演商量先休息一会儿再拍。",
        "演员开头为了争角色夸下海口立住『我特馋这口面』的人设承诺。",
        "外部NG压力连升三级，角色被自己的虚荣话柄焊死在轨道上无法认怂，肉体越痛苦、表情越得装幸福。",
        "去幽默版让角色按正常人逻辑『吃不下就商量休息』，一旦认怂退出死磕，喜剧升级链条当场断裂。",
        "ALL_AGES",
    ),
]


CURRICULUM_16_LECTURES = [
    # 第一单元：演化、脑损伤与认知底座（第 1-4 讲）
    (
        "L01", 1, "第一单元：演化、脑损伤与认知机制（笑是怎么在哺乳动物和人脑里长出来的）",
        "第 1 讲｜失谐、心智排错与“自己骗自己”：为什么空调漏水不好笑，侦探破案只是 Aha，抓出暗中脑补的 Bug 才是 Ha-ha？",
        "同样是『遇到意外 + 半秒内找到合理解释』，为什么推门见空调漏水只会拿拖把，看推理小说猜出凶手只会感叹『哦』，到底多踩中哪一个机关才会触发笑声？",
        "LIT-PHIL-02,LIT-PSYCH-01,LIT-COG-02,LIT-COMP-03",
        "MECH-01", "PAIR-05",
        "course/lecture_01_epistemic_debugging.md | course/lecture_01b_inside_jokes_and_primary_texts.md",
        "康德、Suls 两阶段流程图到 MIT《Inside Jokes》：只有当听众快系统在毫无防备时『暗中塞进工作记忆的默认假设 H0』当场穿帮且安全无损时，大脑才会发放排错快感。",
        "1. 用暗中潜入假设诊断烂谐音梗断在哪一步；2. 跑步机晾衣架微创去解释改写（PAIR-07）。",
        "taught", "2026-12-26T11:10:11Z",
    ),
    (
        "L02", 2, "第一单元：演化、脑损伤与认知机制（笑是怎么在哺乳动物和人脑里长出来的）",
        "第 2 讲｜会笑的老鼠、右额叶“讲烂梗成瘾症”与大脑核磁总阀门：笑比人类语言早几千万年，脑子坏掉一块会发生什么奇案？",
        "在人类发明语言之前哺乳动物就会笑吗？为什么右眼眶额叶长肿瘤的病人会昼夜不停讲冷笑话（恰如失控的AI谐音梗），而右脑前额叶受损的病人逻辑满分却彻底听不懂反转？",
        "LIT-NEURO-02,LIT-NEURO-03,LIT-NEURO-04,LIT-NEURO-01",
        "MECH-01,MECH-07", "PAIR-08",
        "course/lecture_02_rats_lesions_and_brain_circuits.md",
        "从 Panksepp 大鼠 50-kHz 超声波笑声与皮层下 PLAY 回路，到临床三大脑损伤分离奇案（Witzelsucht 病理性诙谐癖、下丘脑无笑意痴笑癫痫、右额叶幽默失认），再到 Goel & Dolan fMRI 拍到的额颞叶解谜通路与 VmPFC 多巴胺点火总阀门。",
        "1. 对比右眼眶额叶损伤（Witzelsucht）与大模型裸写谐音烂梗的同构机制；2. 区分『痴笑运动外壳』『听懂冷笑话』与『VmPFC真发笑』在改稿上的启示。",
        "next", None,
    ),
    (
        "L03", 3, "第一单元：演化、脑损伤与认知机制（笑是怎么在哺乳动物和人脑里长出来的）",
        "第 3 讲｜0.8 秒甜点曲线、1.5 秒脑内小剧场与信息压缩率：为什么把《洋葱新闻》神标题多加十个字就死透了？",
        "就算底层的反转完全一样，为什么想 0.1 秒和想 4 秒都不笑？为什么包袱响完之后多补一句解释或罐头笑声，会把已经到嘴边的笑意硬生生憋回去？",
        "LIT-PSYCH-02,LIT-COMP-01,LIT-COMP-06",
        "MECH-07", "PAIR-04",
        "course/lecture_03_compression_and_timing.md",
        "精读 Wyer & Collins (1992) 理解难度倒 U 曲线与第二阶段认知详述（脑内小剧场留白），结合 Schmidhuber (2009) I ≈ ΔC ÷ Δt 压缩进度导数，用《洋葱新闻》与马克·吐温真迹做一步不跳微创消融手算。",
        "1. 用认知详述与 ΔC ÷ Δt 解释罐头笑声为何毁灭冷幽默；2. 对一条被改坏的名人讽刺真迹做微创复原手术。",
        "queued", None,
    ),
    (
        "L04", 4, "第一单元：演化、脑损伤与认知机制（笑是怎么在哺乳动物和人脑里长出来的）",
        "第 4 讲｜优越、释压、良性冒犯与绞刑架下的黑色幽默：人类是怎么在冒犯、创伤与安全感之间走钢丝的？",
        "一条几何辅助线也能在 0.5 秒压缩十几个条件，为什么没人对着几何题大笑？从霍布斯、弗洛伊德到纳粹集中营与急诊室的黑色幽默，破格与安全的边界到底怎么随心理距离移动？",
        "LIT-PHIL-01,LIT-PHIL-04,LIT-PSYCH-03,LIT-PSYCH-04,LIT-PSYCH-06",
        "MECH-05", "PAIR-03",
        "course/lecture_04_benign_violation_and_gallows_humor.md",
        "串讲霍布斯《利维坦》突然荣耀感、弗洛伊德《三文鱼配蛋黄酱》压抑能量账本、McGraw (2010/2012) 破格∩安全交集与双向心理距离交叉定律，并深挖 Frankl 与 Obrdlik 的绝境绞刑架幽默伦理红线（坑里人自救 vs 旁观者霸凌）。",
        "1. 用双向心理距离定律分析轻度社死与重度灾难的距离旋钮反差；2. 辨析急诊室医护内部黑色幽默与外部公众调侃灾难的伦理分界。",
        "queued", None,
    ),

    # 第二单元：从单句机关到长剧作（第 5-8 讲）
    (
        "L05", 5, "第二单元：从单句机关到长剧作（喜剧大师是怎么搭暗桥、立人物、推高潮的）",
        "第 5 讲｜语言学家的六层拆解手术刀（SSTH & GTVH）：世界上所有语言笑话到底只有哪二十几种逻辑开关？",
        "认知科学只当了『事后裁判』，如果要像拆机械表一样画出一张造梗零件图纸，一段文本必须满足哪两个语义条件、由哪 6 层独立参数组装而成？",
        "LIT-LING-01,LIT-LING-02,LIT-CRAFT-01",
        "MECH-01,MECH-07", "PAIR-01",
        "course/lecture_05_ssth_and_gtvh_blueprint.md",
        "精读 Raskin (1985) 双脚本重叠与对立公理（SSTH）及 Attardo & Raskin (1991/2001) 六层知识资源等级（SO → LM → SI → TA → NS → LA），拿《是，首相》与王尔德真迹逐层拆零件。",
        "用 GTVH 六层零件表完整解剖两则经典讽刺真迹，并做换靶不换骨的结构迁移练习。",
        "queued", None,
    ),
    (
        "L06", 6, "第二单元：从单句机关到长剧作（喜剧大师是怎么搭暗桥、立人物、推高潮的）",
        "第 6 讲｜超越“单句小机灵”：人物执念盲区、活人机械论与荒谬死磕升级（Game of the Scene）",
        "为什么网上的单句反转段子刷三条就腻，而钱钟书《围城》、《是，大臣》、莫里哀与陈佩斯《吃面条》明明没有藏谜底，却能让人连笑半小时停不下来？",
        "LIT-PHIL-03,LIT-COG-01,LIT-CRAFT-04",
        "MECH-02,MECH-06", "PAIR-02",
        "course/lecture_06_character_blindness_and_escalation.md",
        "精读柏格森 (1900)《笑》的活人机械僵硬论、Koestler (1964) 正交双矩阵碰撞，以及 Steve Kaplan 与 UCB 即兴喜剧核心法则『Game of the Scene』：让非英雄角色用100%严肃虔诚的理性手段去捍卫一个荒唐前提，并在外部压力下死不认怂一路加码。",
        "拆解《围城》买克莱登假文凭与《是，首相》四阶段危机公关的『荒谬升级阶梯』，设计一个三轮死磕不认怂的喜剧场景。",
        "queued", None,
    ),
    (
        "L07", 7, "第二单元：从单句机关到长剧作（喜剧大师是怎么搭暗桥、立人物、推高潮的）",
        "第 7 讲｜高级阴阳怪气的语用学与汉字特有的语义短路：回声提及反讽、Grice 违背与 ACL“弱智吧”基准",
        "为什么最高级的讽刺一个脏字都不带，只是把对方的原话原封不动念一遍就能杀人诛心？为什么孤立语形态的汉字成了『弱智吧』字面劫持并考崩大模型的天然温床？",
        "LIT-LING-03,LIT-LING-04,LIT-COMP-04,LIT-COMP-07",
        "MECH-03,MECH-08", "PAIR-06",
        "course/lecture_07_echoic_irony_and_chinese_hijack.md",
        "精读 Grice (1975) 合作原则公然违背、Sperber & Wilson (1981) 反讽的『回声提及理论（Echoic Mention）』，结合 ACL Chumor 1.0/2.0 论文深剖汉语零形态屈折带来的高密度多义挂载与契约字面短路。",
        "1. 对比『直接说反话』与『回声原样复读口号』的高下；2. 解剖 3 道让顶尖大模型推理翻车的弱智吧真实原帖。",
        "queued", None,
    ),
    (
        "L08", 8, "第二单元：从单句机关到长剧作（喜剧大师是怎么搭暗桥、立人物、推高潮的）",
        "第 8 讲｜中西舞台节奏工程：英美单口、传统相声“铺平垫稳三翻四抖”与日式漫才捧逗动力学",
        "舞台喜剧是怎么控制几百人同时呼吸和爆笑的？传统相声的捧哏与日式漫才的吐槽役（Tsukkomi）在观众大脑里到底替谁干了什么活？",
        "LIT-CRAFT-01,LIT-CRAFT-03,LIT-CRAFT-02",
        "MECH-06,MECH-09", "PAIR-10",
        "course/lecture_08_standup_xiangsheng_and_manzai.md",
        "横向打通 Greg Dean 单口连接器、中国传统相声『铺平垫稳、三翻四抖、迟疾顿挫』（ACL 2023 C3 相声研究）与漫才『装傻失谐 + 观众常识嘴替二次引爆』的跨文化舞台时序控制。",
        "把同一件荒唐事分别写成『美式单口冷面独白』与『相声三翻四抖+捧哏嘴替』两种舞台结构。",
        "queued", None,
    ),

    # 第三单元：权力、社交、择偶与心理暗面（第 9-12 讲）
    (
        "L09", 9, "第三单元：权力、社交、择偶与心理暗面（走出段子，笑在真实人类社会里干什么活）",
        "第 9 讲｜街头窃听 1200 次自然发笑：真假笑双神经通路、会话微政治与“为什么说话的人比听众笑得更多”？",
        "如果笑是为了听笑话，为什么人类学家在街头商场偷录 1200 次真实发笑，发现超过 80% 的笑声前面根本没有笑话，而且说话的人自己反而比听众笑得多出 46%？",
        "LIT-ANTHRO-01,LIT-ANTHRO-02,LIT-NEURO-04",
        "MECH-08", "PAIR-09",
        "course/lecture_09_social_laughter_and_hierarchy.md",
        "精读 Provine (2000)《笑的科学调查》、Gervais & Wilson (2005) 杜兴真笑（眼轮匝肌皮层下通路）与社交假笑（运动皮层通路）演化分野，以及职场高低权力位中的笑声顺从与破冰信号。",
        "观察一段真实多人访谈或职场会议记录，定位其中作为『缓和威胁信号』『地位确认』与『真失谐爆发』的三类不同笑声。",
        "queued", None,
    ),
    (
        "L10", 10, "第三单元：权力、社交、择偶与心理暗面（走出段子，笑在真实人类社会里干什么活）",
        "第 10 讲｜孔雀尾巴还是讨好陷阱？——择偶中的智力昂贵信号与四种幽默风格（为什么讨好型自嘲反而致郁）",
        "为什么全世界征婚简介里都在写『喜欢有幽默感的人』？心理学实测为什么又警告：有一类看似人缘极好的『自嘲达人』，私下抑郁与焦虑水平反而最高？",
        "LIT-SOC-03,LIT-PSYCH-05",
        "MECH-05", "PAIR-07",
        "course/lecture_10_mating_signal_and_humor_styles.md",
        "精读 Greengross & Miller (2011) 幽默产出能力作为一般智力 g 因子昂贵诚实信号的演化择偶实证，以及 Rod Martin (2003) 幽默风格量表（HSQ）四象限——划清『从容自我接纳（Self-Enhancing）』与『卑微作践讨好（Self-Defeating）』的生死线。",
        "用 Martin HSQ 四象限标尺诊断 4 段网络热门自嘲文案，区分清爽自嘲与病态讨好型自贬。",
        "queued", None,
    ),
    (
        "L11", 11, "第三单元：权力、社交、择偶与心理暗面（走出段子，笑在真实人类社会里干什么活）",
        "第 11 讲｜狂欢节去冕、宫廷弄臣与政治讽刺悖论：从《史记·滑稽列传》、莎士比亚到现代讽刺喜剧",
        "在说错一句话就会掉脑袋的古代皇宫里，为什么中外帝王身边都养着一个合法拿皇帝开涮的优人或弄臣？现代政治与职场讽刺到底是推翻荒谬的武器，还是帮人泄完火继续忍受现实的止痛药？",
        "LIT-SOC-01,LIT-SOC-02,LIT-CRAFT-02",
        "MECH-04,MECH-08", "PAIR-01",
        "course/lecture_11_carnival_jesters_and_satire_paradox.md",
        "精读巴赫金《拉伯雷研究》狂欢节去冕降格理论，跨文明对读司马迁《史记·滑稽列传》（优孟葬马、东方朔）与 Beatrice Otto 全球宫廷弄臣史，并探讨现代传播学著名的『讽刺消解行动悖论（The Satire Paradox）』。",
        "精拆《史记·滑稽列传》优孟劝楚庄王以大夫礼葬爱马的『顺竿爬归谬术』，迁移写一段现代职场反杀不合理指标的高情商谏言。",
        "queued", None,
    ),
    (
        "L12", 12, "第三单元：权力、社交、择偶与心理暗面（走出段子，笑在真实人类社会里干什么活）",
        "第 12 讲｜立场决定笑声与跨文化水土不服：处置理论（Disposition）、圈层黑话与中西幽默鸿沟",
        "为什么一模一样的一句讽刺，在 A 群里炸翻全场，转到 B 群里却鸦雀无声甚至翻脸？英式冷面自黑、美式单口攻击与中式留白面子文化在底层参数上差在哪？",
        "LIT-SOC-04,LIT-PSYCH-04,LIT-LING-02",
        "MECH-05,MECH-08", "PAIR-06",
        "course/lecture_12_disposition_and_cross_cultural_humor.md",
        "精读 Zillmann & Cantor (1976) 情感处置连续统模型（你对靶标的讨厌度直接乘算发笑强度）、群体内外边界（In-group / Out-group），以及高低语境文化对反讽显隐度与等级靶标的不同容忍阈值。",
        "拿同一则英美经典讽刺段子做本土化重构，分析哪些文化预设必须重搭、哪些认知骨架全球通用。",
        "queued", None,
    ),

    # 第四单元：计算幽默学与 AI 实战封顶（第 13-16 讲）
    (
        "L13", 13, "第四单元：计算幽默学与 AI 实战（为什么 AI 默认不好笑，怎么榨出它的真本事）",
        "第 13 讲｜大模型的“右额叶失抑症”与 25 老梗坍缩：为什么没有肉身的 AI 硬编第一人称生活段子必出塑料味？",
        "把前面 12 讲的人类幽默理论全塞进提示词，为什么大模型自己现编『我昨天去医院/跟我妈视频』依然只有工整的微博流水线味，让人笑不出声？",
        "LIT-COMP-05,LIT-COMP-02,LIT-NEURO-03",
        "MECH-10", "PAIR-09",
        "course/lecture_13_llm_collapse_and_embodiment_gap.md",
        "精读 Jentzsch & Kersting (2023) 90%坍缩实证、Hessel (ACL 2023 纽约客漫画配文赛) 与 EMNLP 2025 幽默幻觉研究：剖析自回归条件概率均值化、RLHF 讨好磨牙、单一句式模具重复，以及无肉身模型伪造个人生命痛感时的信度崩塌。",
        "审计 5 条典型 AI 自编生活段子的句法模具同质化与同轴漏气病灶。",
        "queued", None,
    ),
    (
        "L14", 14, "第四单元：计算幽默学与 AI 实战（为什么 AI 默认不好笑，怎么榨出它的真本事）",
        "第 14 讲｜AI 到底在哪儿打赢了 70% 人类？——南加大双盲实验、寄生式锐评、《洋葱》公文体与真迹骨架 RAG",
        "既然裸编个人故事是 AI 的死穴，为什么 2024 年南加州大学的双盲真人测试却发现 AI 在特定幽默赛道上击败了 70% 普通人、打平了《洋葱新闻》职业作家？",
        "LIT-COMP-08,LIT-COMP-06,LIT-CRAFT-02",
        "MECH-02,MECH-04,MECH-10", "PAIR-04",
        "course/lecture_14_where_ai_beats_humans_and_masterwork_rag.md",
        "精读 Gorenz & Schwarz (PLOS ONE 2024) 与 Toplyn Witscript 3：砍掉无根假故事，把 AI 严格锁定在三大实证高胜率战场——(1) 寄生在真实荒谬材料上的顺竿爬锐评；(2) 《洋葱新闻》/《是，大臣》冷面制度公文讽刺；(3) 从 `human_masterworks` 检索大师逻辑钢架做结构迁移。",
        "给定三段真实离谱的职场黑话通告与新闻素材，实测『裸调AI讲笑话』vs『寄生锐评+真迹骨架RAG』的盲评胜率差。",
        "queued", None,
    ),
    (
        "L15", 15, "第四单元：计算幽默学与 AI 实战（为什么 AI 默认不好笑，怎么榨出它的真本事）",
        "第 15 讲｜怎么治好 AI 评委的“商业互吹”？——微创去幽默（Unfunning）、遮尾猜词探针与盲测淘汰场",
        "大模型最擅长给不好笑的烂梗编造五百字『好笑理由』。不靠人工逐条盯，工程上怎么搭一套冷血客观的自动筛梗流水线？",
        "LIT-COMP-03,LIT-COMP-07,LIT-COMP-05",
        "MECH-07,MECH-10", "PAIR-08",
        "course/lecture_15_unfunning_and_adversarial_evaluation.md",
        "精读 Horvitz et al. (ACL 2024 杰出论文) 生成-判别计算不对称性：用三道客观探针替代主观打分——(1) 遮住末尾 20% 测可预测性（猜中即零惊奇淘汰）；(2) Unfunning 微创改词前后落差检验；(3) 混入人类真迹做成对盲选淘汰。",
        "在仓库里跑通一轮 1-to-8 候选起草与三探针自动淘汰实验，复盘被枪毙草稿的失败模式。",
        "queued", None,
    ),
    (
        "L16", 16, "第四单元：计算幽默学与 AI 实战（为什么 AI 默认不好笑，怎么榨出它的真本事）",
        "第 16 讲｜全课程总合龙与工程封顶：可插拔伦理尺度围栏（Guardrails）与生产级 `humor-mechanics` 终极系统",
        "走完演化脑科学、剧作升级、权力社会学与计算真迹 RAG 十六讲，怎么把整套学问封装成既能在童书绘本里温和俏皮、又能在评论区一针见血的生产级幽默系统？",
        "LIT-PSYCH-03,LIT-PSYCH-05,LIT-COMP-08",
        "MECH-05,MECH-07,MECH-10", "PAIR-01",
        "course/lecture_16_pluggable_guardrails_and_capstone.md",
        "底层统一采用『真迹骨架 RAG + 包袱先行压缩引擎』，上层挂载可插拔尺度配置文件（ALL_AGES 童趣温和档 / WORKPLACE 冷面高情商档 / SATIRE 制度锐评档），按心理距离、靶标处置度与 Martin HSQ 健康红线动态路由，完成全学期收官。",
        "毕业综合设计：针对三个截然不同尺度场景输出完整幽默改写方案并通过盲审门禁验收。",
        "queued", None,
    ),
]


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    ts = now_iso()
    try:
        conn.executescript(MASTERWORKS_SCHEMA)

        conn.execute("DELETE FROM human_masterworks")
        conn.executemany(
            """
            INSERT INTO human_masterworks (
                mw_id, source_work, author_or_origin, year_or_era, comedy_mode,
                original_excerpt, structural_skeleton, transfer_rule_for_ai
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            HUMAN_MASTERWORKS_SEED,
        )

        for row in NEW_DEEP_LITERATURE:
            conn.execute(
                """
                INSERT OR REPLACE INTO literature_sources (
                    lit_id, discipline_code, discipline_name, title, authors, year,
                    venue_or_book, core_thesis, causal_formula, blind_spot,
                    ai_actionable_insight, cn_internet_mapping, verification_tag
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                row,
            )

        # Update mechanisms examples to verified human masterworks / sharp situational modes
        mech_masterwork_examples = {
            "MECH-01": "马克·吐温真迹：『戒烟是世界上最容易的事了，我这辈子起码戒过上千次。』（或课堂共创：『我买了一台跑步机，现在我每天最大的运动量就是往上挂衣服。』）",
            "MECH-02": "《是，首相》真迹：『危机应对四阶段——第一阶段：我们宣称什么事都没发生……第四阶段：也许当初本来能做点什么，但现在已经太晚了。』",
            "MECH-03": "弱智吧原生神帖（ACL Chumor 题型）：『客服总对我说“请您耐心等待”，那如果我确实没有耐心，是不是就可以不用等了？』",
            "MECH-04": "《洋葱新闻》真迹：『本地男子决定等手头这阵子忙完了就开始规律健身，享年七十八岁。』",
            "MECH-05": "弗洛伊德原著真迹《三文鱼配蛋黄酱》：『我没钱时吃不起；现在借了你的钱我有钱了你又不许我吃——那我这辈子到底什么时候才能吃上三文鱼配蛋黄酱？』",
            "MECH-06": "陈佩斯《吃面条》真迹升级链：为了圆『我特馋这碗面』一句场面话，NG一次比一次撑到翻白眼，嘴上还得演得一次比一次香。",
            "MECH-07": "《洋葱新闻》6字悼词剃刀：前半句立日常健身Flag，逗号后省掉五十年借口，直接落『享年七十八岁』。",
            "MECH-08": "王尔德式冷面毒舌真迹：『有些人无论走到哪里都能给大家带来快乐，而有些人只要一走就能给大家带来快乐。』",
            "MECH-09": "《围城》真迹：买假博士文凭的方鸿渐要求先寄假证验货再付三十美金，卖假证的爱尔兰骗子竟回信义正词严骂他：『你是个骗子，休想骗我！』",
            "MECH-10": "寄生式四字神评真迹：面对三百字全屋智能断电锁门哭诉帖，不编故事不复述，四字定性『赛博坐牢。』",
        }
        for mid, ex in mech_masterwork_examples.items():
            conn.execute("UPDATE humor_mechanisms SET cn_all_ages_example = ? WHERE mech_id = ?", (ex, mid))

        conn.execute("DELETE FROM ablation_pairs")
        conn.executemany(
            """
            INSERT INTO ablation_pairs (
                pair_id, mech_id, scene_tag, funny_text, unfunned_text,
                victim_hidden_assumption, pivot_word_or_logic, why_unfunned_died, age_guardrail
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            NEW_ABLATION_PAIRS_V03,
        )

        conn.execute("DELETE FROM curriculum_lessons")
        conn.executemany(
            """
            INSERT INTO curriculum_lessons (
                lesson_id, seq_order, module_name, title, core_question, linked_lit_ids,
                linked_mech_ids, linked_pair_id, lecture_file, core_thesis_plain,
                seminar_questions, status, taught_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            CURRICULUM_16_LECTURES,
        )

        conn.execute(
            "INSERT OR REPLACE INTO project_state (key, value, updated_at) VALUES (?, ?, ?)",
            ("skill_version", "v0.3.0-masterwork-rag", ts),
        )
        conn.execute(
            "INSERT OR REPLACE INTO project_state (key, value, updated_at) VALUES (?, ?, ?)",
            ("current_lecture", "L02", ts),
        )
        conn.execute(
            "INSERT OR REPLACE INTO project_state (key, value, updated_at) VALUES (?, ?, ?)",
            ("syllabus_version", "HUMOR-301 Full-Semester 16 Lectures (4x4 Deep Interdisciplinary)", ts),
        )
        conn.commit()
        lit_cnt = conn.execute("SELECT COUNT(*) FROM literature_sources").fetchone()[0]
        mw_cnt = conn.execute("SELECT COUNT(*) FROM human_masterworks").fetchone()[0]
        les_cnt = conn.execute("SELECT COUNT(*) FROM curriculum_lessons").fetchone()[0]
        print(f"[OK] Upgraded DB to v0.3.0-masterwork-rag: {lit_cnt} primary works, {mw_cnt} human masterworks, {les_cnt} deep lectures.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
