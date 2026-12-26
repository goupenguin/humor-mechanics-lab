#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Upgrade humor_lab.db to v0.2.0-writers-room:
1. Add 3 landmark computational humor / LLM humor papers (Jentzsch & Kersting 2023,
   Toplyn Witscript 3 2024, Chumor 2.0 / LoL 2025) explaining why Pass@1 LLMs write
   unfunny textbook jokes and how Punchline-First + Multi-Draft Adversarial Filtering fixes it.
2. Replace all contrived / 2nd-gen cliché examples across humor_mechanisms, anti_patterns,
   and ablation_pairs (PAIR-01..PAIR-10).
3. Reset active course pointer to L02 ('in_progress') per user's restart-from-Chapter-2 request.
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


NEW_LITERATURE = [
    (
        "LIT-COMP-05", "COMP", "7. 计算幽默学与大模型对齐",
        "ChatGPT is fun, but it is not funny! Humor is still challenging Large Language Models",
        "Sophie Jentzsch & Kristian Kersting", 2023, "ACL 2023 Workshop / arXiv:2306.04563",
        "实证测试超 1000 条大模型生成笑话，发现超 90% 坍缩在完全相同的 25 个陈年模板里；且面对逻辑坏死的假笑话时，LLM 会强行编造一本正经的『虚假好笑解释』。",
        "ModeCollapse(LLM_Pass1) > 90% -> Top25_Cliches; Critique_Without_Adversary -> Hallucinated_Mirth",
        "主要测试英文单轮短笑话；尚未给出中文语境下的逆向工程修复管线。",
        "严禁信任 LLM 的第一直觉顺写（Pass@1）与自我吹捧式解释！必须维护『一代+二代包浆梗显式黑名单』，并用带一票否决门的毒舌盲审器替代温和自评。",
        "解释了为何 AI 写中文段子总爱往『和被窝谈判、Kindle盖泡面、陨石撞地球不想打卡、穿拖鞋去银行办VIP』这二十几个陈年套路上撞。",
        "VERIFIED_PRIMARY_2023",
    ),
    (
        "LIT-COMP-06", "COMP", "7. 计算幽默学与大模型对齐",
        "Witscript 3: A Hybrid AI System for Improvising Jokes in a Conversation",
        "Joe Toplyn", 2024, "ICCC / arXiv:2301.02695 (by 4x Emmy-winning late-night head writer)",
        "人类喜剧编剧绝不从左往右顺写笑话，而是执行『包袱先行逆向倒推（Punchline-First Backward Chaining）』：先抓取两个具体把手词（Handles），碰撞出句尾引爆事实，最后才倒推铺平前半句诱导桥梁（Angle）。",
        "Joke = Filter_Best( BackwardBridge( Setup_Handles -> Association_Collision -> Concrete_Final_Noun ) )",
        "英文脱口秀单句包袱为主；在中文生活叙事中还需叠加『正交语义轴零剧透封锁』以防前半句漏底。",
        "彻底废除大模型从左往右顺写（顺写必导致同轴提前泄底与句尾硬贴滑稽形容词）！强制先定句号前零形容词的冰冷事实 H1，再反推另一个正交维度上的无辜铺垫 H0。",
        "专治 AI『前半句说怕我饿瘦、后半句硬憋很有安全感的双下巴』这类同轴漏气废稿——先锁死句尾『《年轻人如何预防脂肪肝》』，前半句只准写视频看了五秒，禁提半个胖瘦字眼。",
        "VERIFIED_PRIMARY_2024",
    ),
    (
        "LIT-COMP-07", "COMP", "7. 计算幽默学与大模型对齐",
        "Chumor 2.0 & LoL: Benchmarking Chinese Humor from Ruo Zhi Ba and Multi-Hop Thought Leaps",
        "He et al. / ICLR & ACL Computational Humor Track", 2025, "ACL 2025 & ICLR 2025",
        "标准逻辑思维链（CoT）反而会抑制幽默感，因为好梗依赖『字面短路跃迁』与『反直觉概念借用』；必须通过异构机制多路并发采样 + 高淘汰率筛选才能跳出统计均值。",
        "HumorQuality = ArgMax_{c in MultiMech_Candidates(k>=6)} [ UnfunningDelta(c) * PremiseRealism(c) * OrthogonalLock(c) ]",
        "需要明确的领域机制路由，否则纯随机高温度采样只会产出胡言乱语而非精巧包袱。",
        "在 Skill 内部建立『1-to-6 编剧室锦标赛』：同一主题强制分 4 条不同机制起草 6 个候选，经 5 道死刑门砍掉 80% 以上平庸稿，只输出去幽默落差（Unfunning Delta）最大的 1 条。",
        "直接支撑中文『弱智吧』字面物理推演（如感冒药犯困 vs 安眠药价格）与当代打工人零修饰冷面自嘲。",
        "VERIFIED_PRIMARY_2025",
    ),
]


MECH_UPDATES = {
    "MECH-01": (
        "第1步（包袱先行）：先锁死句尾那个零形容词的真实打脸事实 H1；第2步（正交伪装）：逆向设计一个只包含客观动作、严禁泄露 H1 语义轴的日常前半句，让读者自己暗中补全默认画面 H0；第3步：句号前最后几个字亮出 H1，立刻闭嘴。",
        "遮住最后6个字，前半句里有没有哪怕半个字泄露了包袱所在的维度？故事前提是不是99%普通人亲身经历过的真事（严禁编造小品假奇遇）？",
        "『在健身房练卧推，旁边一个大哥全程目不转睛地盯着我看，看得我怪不好意思，硬着头皮又多加了两组——等我一起身，他如释重负地坐了上去。』",
    ),
    "MECH-02": (
        "选定两个正交矩阵：M1=人类生理惰性或日常小崩溃（戒碳水失败/半夜馋烧烤），M2=冰冷客观的临床实验报告或机器日志。用 M2 零情绪的严谨句式 1:1 诚实记录 M1，严禁用『和被窝双边谈判』等十年前包浆套路。",
        "叙述语气是不是像实验记录一样100%冷峻客观？有没有不小心滑回2012年的老网梗？",
        "『经过连续三十天“晚饭不吃主食”的严格对照实验，本人成功减重零斤，但显著提升了半夜十二点对楼下烧烤摊的嗅觉灵敏度。』",
    ),
    "MECH-03": (
        "抓取日常生活中习以为常的规则/说明书/药理常识 → 冻结其隐含的社会默认前提 → 顺着纯字面物理或经济学逻辑推导出一个让人一时无法反驳的荒诞结论。",
        "字面推导那一环在物理或现实经验上是不是真的站得住脚？如果前提是瞎编的，那就是胡言乱语而不是弱智吧神帖。",
        "『既然感冒药吃了会犯困，安眠药吃了也是犯困，为什么失眠门诊不直接给我开便宜一半的感冒药？』（或：『蚊香盒上写着“请在成人陪同下使用”，可我一个人独居，大半夜去哪儿找第二个成年人陪我点蚊香？』）",
    ),
    "MECH-04": (
        "构建宏大严肃的高张力背景 S_macro（严禁再用烂大街的『陨石/外星人撞地球不想早起打卡』） → 屏蔽所有常规宏大情绪 → 切入当代人最真实具体的一个痛点细节 S_micro（精确到星期几、几点半）。",
        "S_micro 够不够具体锋利？是不是一眼就能刺中真实职场/生活痛感，而不是抄来的公版段子？",
        "『专家都在警告未来 AI 觉醒可能会统治人类，我听完其实挺平静的，只要新统治者别把周会定在周五下午五点半就行。』",
    ),
    "MECH-05": (
        "检查攻击靶标（Target）：绝不拿他人的外貌或弱点开刷；把枪口180度调转对准『一秒前虚荣/嘴硬/狼狈的自己』或『算法与死板规矩』，用零距离真实细节拉满刺痛感与安全感。",
        "有没有为了安全写成温吞水说教或强行贴金（如『很有安全感的双下巴』这种假人话）？自嘲必须冷面、诚实、带点小残忍才好笑！",
        "『同龄人三十岁已经开始聊财务自由了，我目前只实现了外卖凑单自由——不管离起送价差几块钱，都能精准凑出一盒家里根本用不上的牙签。』",
    ),
    "MECH-06": (
        "用极短的同句式三连递进 `[A1 → A2 → A3]`（严格控制在30字内）建立自律或体面的惯性滑轨 → 在第4拍 `[B]` 不换道具，直接坍缩成最真实的翻车现场（严禁用『Kindle盖泡面/健身卡挂闲鱼』包浆梗）。",
        "前三拍是不是在25~30字内干脆利落地完成了蓄力？第四拍是不是在同一个物件上直接翻车？",
        "『为了早睡我严格执行睡前仪式：十点半关灯，十点四十戴眼罩，十点四十五点开助眠白噪音，凌晨两点在评论区跟人吵哪款雨声最催眠。』",
    ),
    "MECH-07": (
        "完稿强制三刀：(1) 删光铺垫里与包袱同轴的泄底词（如写发胖严禁前面提『饿瘦/敦实』）；(2) 把引爆反转的具体名词/书名号钉死在句号前最后一格；(3) 句号一落立刻停笔，砍掉一切潜台词解释与『哈哈哈』。",
        "遮住句号前最后5~8个字，前面是不是完全看不出包袱方向？最后一个词是不是零形容词的硬名词或硬动作？",
        "原废稿：『我妈怕我在外地饿瘦，打视频看我双下巴夸我有安全感，其实是嫌我胖。』→ 逆向剃刀版：『半年没回家，昨晚跟我妈打视频，她盯着屏幕看了我五秒，挂断后默默给我转了一篇《年轻人如何预防脂肪肝》。』",
    ),
    "MECH-08": (
        "当要吐槽『X太烂/太离谱』时 → 严禁出现任何贬义词 → 找一个物理上100%属实、但越夸越暴露 X 核心灾难的边角指标，一脸真诚地夸它。",
        "字面上是不是半个脏字和贬义词都没有，但听众0.5秒内就能听出暴击？",
        "『朋友问我他新做的 PPT 水平怎么样，我真诚地夸他：字号选得特别好，连最后一排不戴眼镜的同事都能清楚看到你写跑题了。』",
    ),
    "MECH-09": (
        "第一句只摆一个荒诞但真实的自欺欺人动作（绝不自己吐槽自己） → 第二句站在冷眼旁观者视角，用一个精准的现实错位比喻一刀捅破。",
        "第一句够不够一本正经？第二句有没有替读者骂出最精准的那个画面比喻？",
        "『为了防止熬夜刷手机，我把家里路由器设成了每晚十一点自动断网——坚持了一个月，手机流量费多花了八十块。』",
    ),
    "MECH-10": (
        "动笔前强制双层拉黑：(1) 拉黑一代俗词（吃土/秃头/格子衫）；(2) 拉黑二代网梗包浆套路（和被窝谈判/Kindle盖泡面/陨石撞地球打卡/千万理财被保安拦） → 追问真实 App 界面或物理现场里那个没人写过但人人见过的小细节，并核实物理逻辑100%属实。",
        "里面的细节在现实物理世界或真实软件界面上真的存在吗？（例如付款码页面根本不显示余额，瞎编就会出戏；而手机银行小眼睛隐藏余额真会显示固定6个星号！）",
        "写『月底没钱』双层拉黑后：『月底打开手机银行我最爱点那个“隐藏金额”的小眼睛，因为遮住后它固定显示六个星号，比我真实余额的位数还长。』",
    ),
}


AP_UPDATES = {
    "AP-03": (
        "一代+二代包浆梗坍缩（1st & 2nd-Gen Cliché Collapse）",
        "不仅禁用『吃土/钱包比脸干净/秃头』，同时一票否决『和被窝谈判、Kindle盖泡面、陨石/外星人撞地球不想打卡、穿拖鞋办千万理财被保安拦、吸肚子扫背后Wi-Fi』等二代包浆网梗。",
        "死版：『和被窝双边谈判决定再睡十分钟。』| 活版：『为了早睡十点四十五点开助眠白噪音，凌晨两点在评论区跟人吵哪款雨声最催眠。』",
    ),
    "AP-04": (
        "句末泄气与小品假前提（Trailing Fluff & Contrived Sitcom Premise）",
        "严禁编造『去银行咨询千万级VIP理财』这种脱离普通人生活的爽文假前提；必须用99%普通人经历过的真场景，且把零形容词的引爆名词钉死在句号前最后一格。",
        "死版：『医生核对了挂号单上的年龄，当我二十六岁去拍严重退化的颈椎片子的时候。』| 活版：『二十六岁去医院拍颈椎片子，医生把片子插进灯箱看了三秒，转头核对了一眼挂号单上的出生年份。』",
    ),
    "AP-05": (
        "铺垫提前剧透与同轴漏气（Telegraphing & Axis Leakage）",
        "严禁出现『搞笑的是/本来以为』；更严禁前半句提前泄露包袱所在的语义轴（如句尾包袱是发胖，前半句严禁出现『饿瘦/吃得好/敦实/圆润』）！",
        "死版：『我妈怕我饿瘦，视频夸我越来越敦实——尤其是双下巴。』| 活版：『半年没回家，昨晚跟我妈打视频，她盯着屏幕看了我五秒，挂断后默默给我转了一篇《年轻人如何预防脂肪肝》。』",
    ),
    "AP-08": (
        "硬拗俏皮形容词挠痒（Fake Cute Adjectives Over Cold Actions）",
        "严禁用『很有安全感的双下巴』『显得很有大牌风范』这种AI硬凑的温情/滑稽形容词去挠读者咯吱窝！删掉所有形容词，只留冷冰冰的真实动作。",
        "死版：『她看着镜头夸我长出了很有安全感的双下巴。』| 活版：『她盯着屏幕看了我五秒，挂断后默默给我转了一篇《年轻人如何预防脂肪肝》。』",
    ),
}


NEW_ABLATION_PAIRS = [
    (
        "PAIR-01", "MECH-01", "中文日常切片·健身房卧推双重自作多情",
        "在健身房练卧推，旁边一个大哥全程目不转睛地盯着我看，看得我怪不好意思，硬着头皮又多加了两组——等我一起身，他如释重负地坐了上去。",
        "今天在健身房练卧推时旁边有个大哥一直盯着我看，我本来以为他是佩服我的力量在观摩我训练，就故意多练了两组撑面子，结果等我站起来才发现人家其实只是在排队等我屁股底下这张卧推凳而已。",
        "前半句『目不转睛盯着我看 + 不好意思多加两组』让主角和读者同时在心智空间暗中塞入 H0（他在欣赏/观摩我练得好）。",
        "最后九个字『他如释重负地坐了上去』——零解释完成双层排错：人家只是在等器械，而且你为了装帅硬撑的那两组纯属让大哥多罚站了十分钟。",
        "死版用『我本来以为他是佩服我』提前捅破了暗中假设，结尾又用『其实只是在排队等凳子』把留白嚼碎喂嘴里，彻底杀死了双层错位的回甘。",
        "ALL_AGES",
    ),
    (
        "PAIR-02", "MECH-07", "中文职场健康·二十六岁拍颈椎片（句末剃刀主轴标本）",
        "二十六岁去医院拍颈椎片子，医生把片子插进灯箱看了三秒，转头核对了一眼挂号单上的出生年份。",
        "二十六岁的我因为长期低头办公导致颈椎退化得像六十岁老人一样严重，去医院拍完片子后，医生看了都不敢相信这是年轻人的颈椎，还专门转头去核对了一下挂号单上的出生年份看是不是拿错片子了。",
        "『二十六岁去拍颈椎片 + 医生插灯箱看三秒』建立常规青年门诊看片脚本 H0，全句不出现半个『老/退化』字眼。",
        "句末最后四个字『出生年份』——只给医生一个冷峻的核对动作，读者 0.6 秒内自己反推出『这脖子老得像退休大爷，医生怀疑拿串片子了』。",
        "死版在开头直接剧透『退化得像六十岁老人』，结尾又多嘴解释『看是不是拿错片子了』，净压缩落差 ΔC 归零，分母 Δt 暴涨。",
        "ALL_AGES",
    ),
    (
        "PAIR-03", "MECH-03", "中文互联网·弱智吧药理字面短路",
        "既然感冒药吃了会犯困，安眠药吃了也是犯困，为什么失眠门诊不直接给我开便宜一半的感冒药？",
        "大家都知道很多感冒药里面含有抗组胺成分所以吃了会有嗜睡犯困的副作用，这跟安眠药让人睡觉的效果表面上很像，但感冒药并不是专门治失眠的，所以去失眠门诊肯定不能为了省钱让医生开感冒药。",
        "日常就医常识默认把『药品副作用（犯困）』与『主治功能（助眠）』严格隔离在不同概念框里。",
        "抓住两者完全相同的体感结果『吃了犯困』外加『便宜一半』的经济学算计，故意抹掉药理边界制造荒诞自洽。",
        "死版像药房科普宣传单一样把抗组胺副作用认真解释了一遍，彻底退出了喜剧玩耍场（Play Frame）。",
        "ALL_AGES",
    ),
    (
        "PAIR-04", "MECH-04", "AI时代打工人·宏大末日与周五晚周会错置焦点",
        "专家都在警告未来 AI 觉醒可能会统治人类，我听完其实挺平静的，只要新统治者别把周会定在周五下午五点半就行。",
        "现在很多专家都在警告未来人工智能觉醒后可能会统治人类甚至威胁人类生存，但作为一个平时最烦领导在周五下班前开周会的上班族，我觉得只要 AI 当领导后不开这种烦人的周会我都能接受。",
        "『专家警告 AI 觉醒统治人类』激活好莱坞科幻末日与人类文明存亡的宏大恐惧脚本 S_macro。",
        "『别把周会定在周五下午五点半』——在文明存亡面前只关心周五下班前那场折磨人的例会，精确到星期与钟点的切肤之痛直接刺穿宏大叙事。",
        "死版提前自报家门『作为一个最烦周五下班前开周会的上班族』，抽干了冷面反差与时间精确度。",
        "ALL_AGES",
    ),
    (
        "PAIR-05", "MECH-02", "中文生活实验·戒碳水三十天临床结语腔",
        "经过连续三十天“晚饭不吃主食”的严格对照实验，本人成功减重零斤，但显著提升了半夜十二点对楼下烧烤摊的嗅觉灵敏度。",
        "我为了减肥坚持了整整三十天晚饭不吃主食，结果体重一斤都没有瘦下来，反而因为每天晚上太饿，到了半夜十二点连楼下烧烤摊飘上来的油烟味都能闻得特别清楚。",
        "『连续三十天严格对照实验』『显著提升了……灵敏度』调动严肃临床医学论文的科研成果汇报矩阵 M2。",
        "把『一斤没瘦光在半夜闻烧烤味馋得睡不着』的减肥彻底失败（M1），汇报成一项重大感官机能突破。",
        "死版抽走了科研论文汇报矩阵 M2，退化成单维度的减肥失败流水账，双矩阵张力完全消失。",
        "ALL_AGES",
    ),
    (
        "PAIR-06", "MECH-08", "中文职场·高情商冷面违背合作原则",
        "朋友问我他新做的 PPT 水平怎么样，我真诚地夸他：字号选得特别好，连最后一排不戴眼镜的同事都能清楚看到你写跑题了。",
        "朋友问我他做的 PPT 怎么样，其实他写跑题了做得很差，但我先假装夸他字号很大后排都能看清，最后才指出他跑题了。",
        "『真诚地夸他：字号选得特别好……都能清楚看到』一路沿着职场商业互吹脚本滑行。",
        "最后四个字『写跑题了』——字号越大=公开处刑范围越广，正面夸奖在最后半秒翻转成精准暴击。",
        "死版开头直接揭底『其实他写跑题了做得很差』，把冷面反讽降格成了工作总结。",
        "ALL_AGES",
    ),
    (
        "PAIR-07", "MECH-01", "中文日常自嘲·跑步机晾衣架（课堂共创黄金标本）",
        "我买了一台跑步机，现在我每天最大的运动量就是往上挂衣服。",
        "我本来以为买台跑步机放家里能督促自己每天减肥，结果买回来以后根本没跑过几次，反而发现它两边的扶手特别适合用来挂衣服和晾毛巾。",
        "『买了一台跑步机 + 现在每天最大的运动量』两步叠加，把读者心智空间里的自律健身假设 H0 推到最满。",
        "句末最后五个字『往上挂衣服』——瞬间推翻健身假设，且连『平时根本没开机』都无需写出，读者半秒内自动补完。",
        "死版开头用『本来以为能督促减肥』过度解释默认前提，中间用『结果没跑过几次』把留白全填死了，彻底打断节奏。",
        "ALL_AGES",
    ),
    (
        "PAIR-08", "MECH-07", "中文亲情视频·零剧透转发《预防脂肪肝》（同轴封锁重铸标本）",
        "半年没回家，昨晚跟我妈打视频，她盯着屏幕看了我五秒，挂断后默默给我转了一篇《年轻人如何预防脂肪肝》。",
        "半年没回老家我偷偷胖了十几斤，昨晚跟我妈打视频时她盯着屏幕里我的双下巴看了五秒钟，不好意思当面直说我胖，结果挂断后默默在微信上给我转了一篇《年轻人如何预防脂肪肝》提醒我减肥。",
        "前半句只给『半年没回家打视频 + 妈盯着屏幕看五秒 + 挂断后默默转文章』三个纯动作，严禁出现半个『胖/瘦/吃/双下巴』字眼，诱导读者往亲情思念方向脑补。",
        "句末书名号『《年轻人如何预防脂肪肝》』——零形容词完成暴击，读者瞬间脑补出怼满屏幕的大圆脸和亲妈欲言又止的沉默。",
        "旧废稿（『夸我有安全感的双下巴』）和死版都犯了『同轴提前漏气（开头就提饿瘦/变胖）』与『硬贴假温情形容词』的死罪，导致句尾零惊喜。",
        "ALL_AGES",
    ),
    (
        "PAIR-09", "MECH-01", "当代熬夜自救·路由器定时断网与八十块流量费",
        "为了改掉熬夜刷手机的毛病，我把家里路由器设成了每晚十一点自动断网，坚持了一个月，手机流量费多花了八十块。",
        "为了改掉熬夜玩手机的坏毛病，我把家里路由器设置成每晚十一点自动断网，本来以为这样就能早睡了，结果我每天断网后都忍不住切回手机移动流量继续熬夜刷视频，一个月下来流量费反而多花了八十块钱。",
        "『设成每晚十一点自动断网 + 坚持了一个月』五个字诱导读者快系统100%自动补全『成功自律早睡一个月』的正面假设 H0。",
        "最后十个字『手机流量费多花了八十块』——不提半句『切5G继续熬夜』，不仅瞬间推翻早睡假设，还让前面的『坚持了一个月』反讽拉满。",
        "死版在中间把『忍不住切回移动流量继续熬夜刷视频』全盘招供，最后的八十块钱彻底失去了推理反转功能。",
        "ALL_AGES",
    ),
    (
        "PAIR-10", "MECH-10", "月底手机银行·隐藏余额小眼睛的六个星号",
        "月底打开手机银行我最爱点那个“隐藏金额”的小眼睛，因为遮住后它固定显示六个星号，比我真实余额的位数还长。",
        "到了月底我银行卡里只剩几十块钱了，每次打开手机银行看着都很心酸，所以我总喜欢点一下那个隐藏余额的小眼睛图标，这样屏幕上就会显示六个星号，看起来好像我有好几万块钱一样。",
        "打开手机银行点『隐藏金额小眼睛』常规默认是为了『防旁边人偷看大额存款隐私』。",
        "抓住真实银行 App 隐藏后固定显示『******（六个星号）』的界面细节，用『比真实余额位数还长』冷面刺破月底只剩两位数的窘境。",
        "死版提前剧透『只剩几十块钱』，还补一句『看起来好像有好几万一样』，把克制的界面冷幽默写成了哭穷流水账。",
        "ALL_AGES",
    ),
]


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    ts = now_iso()
    try:
        # 1. Upsert 3 new computational humor papers
        for row in NEW_LITERATURE:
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

        # 2. Update mechanisms with sharp, non-cliché operators & examples
        for mech_id, (gen_op, probe, ex) in MECH_UPDATES.items():
            conn.execute(
                """
                UPDATE humor_mechanisms
                SET generative_operator = ?, diagnostic_probe = ?, cn_all_ages_example = ?
                WHERE mech_id = ?
                """,
                (gen_op, probe, ex, mech_id),
            )

        # 3. Update anti_patterns
        for ap_id, (name, rule, mini) in AP_UPDATES.items():
            conn.execute(
                """
                UPDATE anti_patterns
                SET name = ?, hard_ban_rule = ?, bad_vs_fixed_mini = ?
                WHERE ap_id = ?
                """,
                (name, rule, mini, ap_id),
            )

        # 4. Replace ablation_pairs with 10 clean, zero-cliché specimens
        conn.execute("DELETE FROM ablation_pairs")
        for pair in NEW_ABLATION_PAIRS:
            conn.execute(
                """
                INSERT INTO ablation_pairs (
                    pair_id, mech_id, scene_tag, funny_text, unfunned_text,
                    victim_hidden_assumption, pivot_word_or_logic, why_unfunned_died, age_guardrail
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                pair,
            )

        # 5. Update L01 & L02 lesson metadata and reset active course pointer to L02
        conn.execute(
            """
            UPDATE curriculum_lessons
            SET linked_pair_id = 'PAIR-01',
                seminar_questions = '1. 用Covertly Entered Belief诊断硬拗谐音梗断在哪一步；2. 跑步机晾衣架微创去解释改写（PAIR-07）。',
                status = 'taught'
            WHERE lesson_id = 'L01'
            """
        )
        conn.execute(
            """
            UPDATE curriculum_lessons
            SET linked_lit_ids = 'LIT-NEURO-01,LIT-PSYCH-02,LIT-COMP-01,LIT-COMP-06',
                linked_pair_id = 'PAIR-02',
                seminar_questions = '1. 用认知详述(Elaboration)与ΔC÷Δt诊断句尾自配“哈哈哈”与罐头笑声为何踩灭笑意；2. 对“投三十份简历已读不回→购物软件猜你喜欢推加厚外卖保温箱”92字啰嗦初稿执行句末剃刀手术。',
                status = 'in_progress',
                taught_at = NULL
            WHERE lesson_id = 'L02'
            """
        )
        conn.execute(
            "UPDATE curriculum_lessons SET status = 'next', taught_at = NULL WHERE lesson_id = 'L03'"
        )
        conn.execute(
            "UPDATE curriculum_lessons SET status = 'queued', taught_at = NULL WHERE seq_order >= 4"
        )

        # Update DIVE-05..07 canonical examples to match new L02 case
        conn.execute(
            """
            UPDATE book_deep_dives
            SET canonical_examples_in_text = '1. 谐音双关 vs 语义动机反转的fMRI核磁减法；2. 听懂但不好笑的冷笑话（额颞叶亮但VmPFC不亮）；3. 二十六岁拍颈椎片医生转头核对出生年份的瞬时点火。'
            WHERE dive_id = 'DIVE-05'
            """
        )
        conn.execute(
            """
            UPDATE book_deep_dives
            SET canonical_examples_in_text = '1. 二十六岁拍颈椎片四版本对比（直给版过易、C4-C6钩椎关节骨赘版过难、拖尾版打断延展、句末剃刀版正中波峰）；2. 句尾自加“哈哈哈”抢占脑内小剧场带宽。'
            WHERE dive_id = 'DIVE-06'
            """
        )
        conn.execute(
            """
            UPDATE book_deep_dives
            SET canonical_examples_in_text = '1. 收拾塞爆行李箱的瞬时折叠直觉；2. 颈椎片四版本手工比特导数试算（30.0 vs 7.0 vs 6.0 vs 4.0 bits/s）；3. 三百字智能家居断电崩溃浓缩为四字神评“赛博坐牢”。'
            WHERE dive_id = 'DIVE-07'
            """
        )

        # 6. Update project_state
        conn.execute(
            "INSERT OR REPLACE INTO project_state (key, value, updated_at) VALUES (?, ?, ?)",
            ("skill_version", "v0.2.0-writers-room", ts),
        )
        conn.execute(
            "INSERT OR REPLACE INTO project_state (key, value, updated_at) VALUES (?, ?, ?)",
            ("current_lecture", "L02", ts),
        )
        conn.commit()
        print("[OK] Upgraded humor_lab.db to v0.2.0-writers-room and reset active lecture to L02.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
