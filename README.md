# 《人为什么会笑》开源书稿课程 & Humor Mechanics Lab

> **前台是一本纯粹给人读的开源书 / 大学通识课，后台藏着一套跨学科幽默数据库与 AI 研发引擎**：
> - **给人读的部分（[《人为什么会笑》四卷十六章大纲](docs/SYLLABUS.md) & [书稿总合订本](course/HUMOR-301_COMPLETE_COURSEBOOK.md)）**：全程用坐桌对面跟朋友聊天的大白话，把老鼠的超声波笑声、神经科病房奇案、好笑的八种路数、中外脱口秀与相声老手艺、《史记·滑稽列传》与网络热梗讲透。**只拿真人经典作品和原生神帖拆解，正文里零 AI 工程黑话**，可直接开源共读或整理成书。
> - **隐含在幕后的 AI 部分（[SKILL.md](SKILL.md) & `data/humor_lab.db`）**：把全书 51 部脑科学、传播学与全球喜剧培训手册沉淀在后台数据库里，供以后逐步探索如何让机器真正理解并涌现出幽默感。

[《人为什么会笑》十六章大纲](docs/SYLLABUS.md) · [单文件书稿合订本](course/HUMOR-301_COMPLETE_COURSEBOOK.md) · [第 1 章正篇](course/lecture_01_epistemic_debugging.md) · [《Inside Jokes》精读专章](course/lecture_01b_inside_jokes_and_primary_texts.md) · [幕后 Agent Skill](SKILL.md) · [开源致谢](CREDITS.md)

---

## 为什么大模型默认讲笑话会尬？这套工程怎么破局？

直接让大语言模型“讲个笑话”或“写段幽默文案”，通常会撞上三个有顶会论文实证的死穴：
1. **模式坍缩（Mode Collapse）**：Jentzsch & Kersting (ACL-WASSA 2023) 对大模型采样上千次后发现，超过 90% 的输出翻来覆去只是完全相同的 25 个陈年旧梗。
2. **RLHF 对齐天然反幽默**：常规训练教模型“把话说满、逻辑顺滑、没有歧义、温和劝导”，而真实发笑恰恰依赖**平实留白、诱导读者自己暗中脑补默认假设，并在句号前最后一刻翻转**。多解释五个字，或者结尾补一句“玩笑归玩笑，大家还是要注意身体哦”，笑意当场归零。
3. **懂理论口号不等于会写**：只往提示词里塞“三大幽默理论摘要”，模型只会像做阅读理解一样背书。

本项目把“理解幽默”与“生成幽默”拆成了一套可验证、零上下文断点续跑的双轨架构：

| 维度 | 常规 AI 搞笑提示词 | 通俗幽默科普文章 | **Humor Mechanics Lab** |
| :--- | :--- | :--- | :--- |
| **理论与教材覆盖** | 泛泛要求“风趣幽默有网感” | 停留在“意料之外情理之中”表面 | **51 部核实文献与全球喜剧培训手册**（Panksepp 大鼠超声波笑声、Dunbar 内啡肽实验、Witzelsucht 讲烂梗脑病、Keith Johnstone 高低地位、Judy Carter / 李诞 / 单立人 / 桂枝雀落语 / 日本大喜利、Shifman 网络模因学到 2026 DPO 幽默对齐） |
| **类型区分度** | 拿同一种单句小反转套万物 | 混为一谈 | **1 台统一预测落空总引擎 × 8 大幽默类型路由器**（字面较真、误导反转、地位跷跷板、人物死磕升级、冷面官腔反讽、无厘头不消解、真痛点自嘲、寄生模因） |
| **正面案例铁律** | AI 现编假第一人称塑料故事 | 拿陈年网梗硬套概念 | **正面标本零 AI 伪造**：教学拆解一律用《围城》、《是，大臣》、《洋葱新闻》、马克·吐温、王尔德、周星驰与弱智吧原生真迹 + **1:1 微创去幽默对照** |
| **人 + AI 共学工程** | 无系统深度 | 三分钟快餐总结 | **HUMOR-301 二十讲人与 AI 共学工程课**（[完整课表](docs/SYLLABUS.md)）：人每学透一块原理，AI 同步往引擎里装上一块工程零件 |
| **状态持久化** | 依赖长聊天窗口，关掉即忘 | 静态死文档 | **SQLite 主库 + JSON 镜像 + CLI 管家**：任意新会话一行命令找回课程指针与下一个研发任务包 |

---

## 整体架构工作流

```mermaid
flowchart LR
    A["8 大学科核实文献库<br/>(SQLite: literature_sources)"] --> B["10 大可执行喜剧机制 + 10 条反尬禁令<br/>(humor_mechanisms / anti_patterns)"]
    A --> C["Unfunning 1:1 微创消融对照标本<br/>(ablation_pairs)"]
    B --> D["自动蒸馏编译<br/>(SKILL.md & PROMPT.md)"]
    C --> D
    A --> E["HUMOR-301 十二讲大学研讨课<br/>(course/lecture_*.md + 思考题复盘)"]
    C --> E
```

---

## 怎么使用

### 方式一：作为 Agent Skill 安装（推荐，适用于 Codex / Claude Code / Antigravity / T3 Code 等）

1. 将本仓库根目录的 [SKILL.md](SKILL.md) 复制到你的 Agent Skills 目录（例如 `~/.codex/skills/humor-mechanics/SKILL.md`、`~/.claude/skills/humor-mechanics/SKILL.md` 或 `~/.gemini/config/skills/humor-mechanics/SKILL.md`）。
2. 在需要写幽默文案、改掉死板初稿或拆解笑点时直接调用 `humor-mechanics` 技能。

### 方式二：直接复制提示词（适用于 ChatGPT / Claude / Gemini 网页或客户端）

无需克隆代码，直接打开 [PROMPT.md](PROMPT.md) 复制对应提示词即可：
- **提示词 1**：去 AI 腔幽默创作与微创改稿引擎（日常写文案、改段子、接梗）
- **提示词 2**：HUMOR-301 幽默原理大学研讨课导师（让 AI 带你把所有核心文献一篇篇学深学透）

### 方式三：先读公开研讨课讲义样章，或本地运行零上下文实验室

可以直接在线阅读已发布的研讨课讲义：
- [第一讲｜为什么“回家看见空调漏水”不好笑？——从康德、Suls 两阶段模型到 MIT 心智排错论](course/lecture_01_epistemic_debugging.md)
- [第一讲原典专章｜《Inside Jokes》五大支柱及康德、Suls、ACL 2024 最佳论文深度拆读](course/lecture_01b_inside_jokes_and_primary_texts.md)
- [第二讲｜多写五个字，笑点为什么就凉了？——脑成像双通路、理解难度倒 U 曲线与信息压缩进度理论](course/lecture_02_compression_and_timing.md)

如需在本地跟进完整 12 讲课程或继续扩充数据库与对抗训练批次（仅依赖 Python 3 标准库自带的 `sqlite3`）：

```bash
# 查看全局状态面板、当前讲次与下一个待跑研发批次
python tools/lab_cli.py status

# 查看研讨课大纲或当前讲次详情
python tools/lab_cli.py lesson list
python tools/lab_cli.py lesson next

# 检索跨学科文献库
python tools/lab_cli.py lit list
python tools/lab_cli.py lit search 弱智吧

# 从 SQLite 数据库重新编译 SKILL.md 并导出 JSON/Markdown 快照
python tools/compile_skill.py
python tools/lab_cli.py export
```

---

## 内置的两条硬红线

1. **良性破格安全基线（All-Ages Benign Violation Baseline）**：学术文献层完整客观拆解包括“良性冒犯（Benign Violation）”在内的所有底层原理；但默认生成与演练标本严格锁定**全年龄安全友好**——把锋芒对准自己的狼狈、人类的共同惰性与死板规则，绝不向下攻击具体弱者或他人真实缺陷。
2. **彻底去 AI 腔红线**：严格遵守 [docs/PEDAGOGY_STANDARD.md](docs/PEDAGOGY_STANDARD.md)，禁用“赋能、颗粒度、算子、唯一真传、终极密码、封神、多巴胺爆鸣、家人们谁懂啊”等黑话与口水词；类比必须落回具体身体经验，绝不用一个抽象词解释另一个抽象词。

---

## 仓库目录

- [docs/SYLLABUS.md](docs/SYLLABUS.md)：HUMOR-301 人与 AI 共学完整 20 讲工程课表（5 模块 × 4 讲 + 8 大幽默类型统一图谱）
- [SKILL.md](SKILL.md)：从数据库自动编译的标准 Agent Skill v0.4（含 8 类型路由器、真迹骨架库与虚拟读稿室门禁）
- [PROMPT.md](PROMPT.md)：可直接复制的双模式提示词（创作改稿引擎 + 大学研讨课导师）
- [AGENTS.md](AGENTS.md)：面向 AI Agent 的零上下文断点续跑与研讨课教学协议
- [course/](course/)：HUMOR-301 大学研讨课各讲完整讲义、原典专章及自动归并的 [单文件总讲义合订本](course/HUMOR-301_COMPLETE_COURSEBOOK.md)
- [CREDITS.md](CREDITS.md)：开源教学与可视化项目署名致谢及学术文献溯源
- [docs/PHASE1_ATLAS.md](docs/PHASE1_ATLAS.md)：自动导出的 8 大学科文献、10 大喜剧机制与消融标本总览
- [docs/PEDAGOGY_STANDARD.md](docs/PEDAGOGY_STANDARD.md)：融合开源深度学习教学法的研讨课写作与去 AI 腔准则
- [data/](data/)：SQLite 核心数据库（`humor_lab.db`）及便于 Git Diff 审阅的 JSON 镜像（`data/exports/`）
- [tools/](tools/)：数据库初始化、零上下文 CLI 管家与 Skill 编译器
- [LICENSE](LICENSE)：MIT License

---

## English Overview

**Humor Mechanics Lab** is a zero-context-dependency research database, university-level seminar course (`HUMOR-301`), and anti-cringe AI Humor Skill grounded in primary literature across philosophy, cognitive science, fMRI neuroscience, linguistics, comedy craft, and ACL/EMNLP computational humor research.

- **For AI Agents ([SKILL.md](SKILL.md) & [PROMPT.md](PROMPT.md))**: Replaces cliché-prone vanilla joke generation with a decoupled four-step pipeline—cliché blocking, cognitive mechanism routing, final-word compression trimming (ΔC ÷ Δt), and a 10-rule anti-cringe filter—paired with minimal-edit *Unfunning* ablation examples (Horvitz et al., ACL 2024).
- **For Human Learners ([course/](course/))**: A 12-lecture primary-source seminar adopting contrast-first pedagogy, concrete bodily analogies, hand-calculated compression trade-offs, and explicit theoretical blind-spot critiques, persisted in SQLite (`data/humor_lab.db`) and JSON snapshots (`data/exports/`) for seamless cross-session continuity.
