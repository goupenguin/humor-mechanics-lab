# Open-Source Credits & Pedagogical Acknowledgments (`CREDITS.md`)

本仓库的「HUMOR-301 大学原典研讨课」教学架构、内嵌交互图示设计及零上下文状态持久化工程，在研发过程中参考并吸收了以下优秀开源项目与认知科学文献的核心理念。特此向原作者与开源社区致谢（所有代码与讲义均为独立编写，未复制任何受限许可源码）：

## 1. 开源教学与 Agent Skill 项目致谢

1. **[`walkinglabs/university-skill`](https://github.com/walkinglabs/university-skill)**（《大学.skill》）
   - 借鉴理念：章节因果咬合叙事链（异常现象 → 旧模型崩盘 → 新范式突破）、“类比必须落回身体经验而非另一个抽象概念”铁律、以及所有手算数值须先经 Python 实算核验的数据纪律。
2. **[`alchaincyf/feynman-skill`](https://github.com/alchaincyf/feynman-skill)** (MIT) & **[`guicortei/feynman-technique`](https://github.com/guicortei/feynman-technique)**
   - 借鉴理念：费曼“先讲清运作机制，再给术语起名字（Mechanism Before Name）”，以及“给出一个诚实的类比，并主动指出该类比在何处失效（Honest Analogy With Its Limits）”。
3. **[`Li-Evan/BloomTutor`](https://github.com/Li-Evan/BloomTutor)** (MIT)
   - 借鉴理念：基于 Benjamin Bloom “2 Sigma” 一对一辅导研究的持久化讲义机制、`???` 行内疑问批注协议，以及续讲开头强制先复盘上一讲思考题与疑问的衔接闭环。
4. **[`tt-a1i/archify`](https://github.com/tt-a1i/archify)** (Apache-2.0) & **[`julianoczkowski/html`](https://github.com/julianoczkowski/html)** (MIT)
   - 借鉴理念：“有结构的知识不应堆成纯文字墙（HTML-Effectiveness Thesis）”，淘汰简陋的 ASCII 字符框图，在对话流与讲义中采用零依赖自包含的 SVG/HTML 可视化图示与对比卡片。
5. **[`molly554/whiteboard-ai-tutor`](https://github.com/molly554/whiteboard-ai-tutor)** (MIT)
   - 借鉴理念：边讲边画的视觉同步节奏，以及支持学习者中途随时就感兴趣的书目打断并展开支线专章（如 `L01b`）、随后无缝合流回主课表的交互协议。
6. **[`cskwork/supertutor-skill`](https://github.com/cskwork/supertutor-skill)** (MIT) & **[`read2017/learn-anything-with-AI`](https://github.com/read2017/learn-anything-with-AI)** (MIT)
   - 借鉴理念：优先锚定权威一手原典文献（拒绝无源二手洗稿），以及不以“我看懂了”为过关标准、必须通过真实辨析与改写实操验证掌握度。
7. **[`jakedahn/pomodoro`](https://github.com/jakedahn/pomodoro)** (MIT)
   - 借鉴理念：System Skill Pattern（`SKILL.md + CLI + SQLite Database`），让技能状态完全持久化并脱离聊天窗口上下文限制。
8. **[`nagisanzenin/engram`](https://github.com/nagisanzenin/engram)**（仅致谢其公开文档梳理的认知科学文献体系）
   - 借鉴教育心理学原理：对比先行（Contrast-First）、破除流畅度错觉（Fluency Illusion, Bjork 1994）、反讨好反馈准则（Deci, Koestner & Ryan 1999）与主讲/盲审职责分离思想。
9. **[`goupenguin/zpd-daily-reading-skill`](https://github.com/goupenguin/zpd-daily-reading-skill)** (MIT) & **[`goupenguin/gemini-art-standards`](https://github.com/goupenguin/gemini-art-standards)**
   - 同系列开源项目：维果茨基最近发展区（ZPD）起点校准、去 AI 腔语言红线，以及深空蓝磨砂玻璃高对比零重叠制图标准。

## 2. 多媒体学习与教育认知科学基础文献

- **Lev Vygotsky (1978)**, *Mind in Society*（最近发展区 Zone of Proximal Development）
- **Benjamin S. Bloom (1984)**, *"The 2 Sigma Problem"*, *Educational Researcher*
- **Robert A. Bjork (1994)**, *"Memory and Metamemory Considerations in the Training of Human Beings"*（必要难度与流畅度错觉）
- **Allan Paivio (1986)** & **Richard E. Mayer (2001)**, *Multimedia Learning*（双重编码与空间邻近原则，消除注意力分裂）
- **Bret Victor (2011)**, *Explorable Explanations* ([`explorableexplanations`](https://github.com/explorableexplanations/explorableexplanations.github.io), CC0)
