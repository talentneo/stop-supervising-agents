# 别再当 Agent 的监工 · Stop Supervising Your Agents

> 让 AI 编码团队自己干活、自己验收、自己合并 —— 从复述目标到过夜交付。
> Let your AI coding team do the work, verify it, and merge it — from restating the goal to overnight delivery. [English below](#english)

用编码 Agent 写代码的头几个星期，很多人有一种错觉：写代码的时间省下来了。再过几个星期，另一种感受追上来——省下的时间又花在了审查上。你把截图和报错贴进对话框，等它说"找到了"，再自己跑一遍——没找到。到底是我在用 Agent，还是 Agent 在用我？

这本书回答一个朴素的问题：**怎样让 Agent 自己知道"做对了"，让你不必再当它的眼睛和手。** 答案整理成一条"信任曲线"：先让 Agent 自己验证，把经验写成技能并用评测证明有效，把约束分层、硬化，再从本地走向云端，直到过夜交付、自动合并 PR。

这里是书的**公开仓库**：九份可直接套用的模板、前三章试读，以及这本书本身的写作流水线。全书（三部分 14 章，约 8.2 万字，v2.1.0）是付费电子书，见文末。

## 这个仓库里有什么

| 目录 | 内容 | 许可 |
|---|---|---|
| [`templates/`](templates/README.md) | 九份模板与清单：功能地图、技能 SKILL.md、评测任务卡与评分标准、文档审计四步卡、纠正升级清单、云端试点清单、过夜契约与决策日志、八条提示词、技能地图 | **CC BY 4.0**，可自由使用与修改 |
| [`sample/`](sample/00-前言.md) | 前言 + 第一部分与第 1–3 章试读 | 保留所有权利，仅供阅读 |
| [`pipeline/`](pipeline/) | 插图脚本：mermaid → SVG 渲染器 | MIT |

## 三分钟版本

如果你只带走一句话：**并行度的上限不是模型能力，而是你对 Agent 的信任；信任是砌出来的，不是喊出来的。** 砌法按顺序是——

1. **先让 Agent 复述你的目标**，再把目标定到"有点妄想"（100 倍快、删一半代码）。它做错，多半是读到的就是错的。
2. **给它验证的能力**：让它自己启动应用、导航、抓 trace、截图。没有验证，人就是瓶颈，并行只会批量制造垃圾。
3. **给它一张功能地图**：功能叫什么、怎么到达、代码在哪。代码库是终极记忆，地图是省 token 的压缩版。
4. **把纠正变成结构**：同一条错误犯第二次，就按"架构 > 类型 > lint/CI/测试 > 文字"的顺序让它不可能再发生。规则文档不是资产，是负债。
5. **每一站都能叫停**：分诊只读、复现两次到达坏状态、修复止于草稿 PR。早上你审的是决定日志，不是重放整夜。

每一步的模板都在 [`templates/`](templates/README.md)。

## 目录（全书）

**第一部分 个人循环：从监工到监督**
1. 监工困境：为什么用了 Agent 反而更累
2. 信任曲线：自主化的四个阶段
3. 把话说明白：复述、妄想型目标与词汇量
4. 验证：最重要的那项技能
5. 功能地图：给 Agent 一张产品导航图
6. 监督比你快的 Agent：用代码规划

**第二部分 把信任存下来：技能、代码库与流水线**
7. 技能：把经验写成 Markdown
8. 评测：给技能做单元测试
9. 文档瘦身与纠正升级
10. 从本地到云端：分诊、复现、修复的流水线
11. 绿地与棕地：代码库为谁而建
12. 面向 Agent 的架构与分层强制

**第三部分 过夜交付：契约、Bot 团队与落地**
13. 过夜运行与 Bot 团队
14. 落地：30 天路线图与 ROI

后记 · 附录 A：模板与清单（即本仓库的 `templates/`）· 参考文献

## 获取全书

- 掘金小册：（上架后更新链接）
- 微信读书出品：（上架后更新链接）
- EPUB / PDF 直营包：（上架后更新链接）

## 关于写作方式

本书写作过程使用了 AI 辅助，内容由作者审定。

## 致谢与来源

本书的方法论来源与延伸阅读见书末参考文献与致谢。

## 贡献

模板和流水线欢迎 issue 与 PR。书的正文不在此仓库，错漏请提 issue，我会在下一版修正。

---

## English

*Stop Supervising Your Agents* is a practical book for developers and tech leads who use coding agents (Cursor, Claude Code, Codex, Copilot…) and have ended up as full-time supervisors: pasting screenshots, copying errors, reviewing every diff. The core claim: **your parallelism is bounded not by the model but by your trust in the agent — and trust is engineered, not declared.** The book walks a "trust curve" in three parts and 14 chapters (~82,000 Chinese characters):

1. **The personal loop** — restate the goal before anything else, give the agent verification and a feature map, learn to supervise an agent that is faster than you.
2. **Storing trust in skills and the codebase** — skills as three layers (principles / skills / playbooks), evals as unit tests for skills, slimming prose and turning every correction into architecture, types or lint; a triage → reproduce → fix pipeline where every station can stop the line.
3. **Overnight delivery** — the four-line overnight contract, a decision log you audit instead of replaying the night, and a few good bots instead of a swarm; a 30-day roadmap and the ROI math.

### What is in this repository

| Directory | Contents | License |
|---|---|---|
| [`templates/`](templates/README.md) | Nine ready-to-use templates: feature map, SKILL.md, eval task card & rubric, four-step doc audit, correction-upgrade checklist, cloud pilot checklist, overnight contract & decision log, eight prompts, skill map | **CC BY 4.0** |
| [`sample/`](sample/00-前言.md) | Preface + Part I chapters 1–3 (Chinese) | All rights reserved, online reading only |
| [`sample-en/`](sample-en/00-Front-matter.md) | English edition (*Stop Supervising Your Agents*): front matter + Part I chapters 1–2 | All rights reserved, online reading only |
| [`pipeline/`](pipeline/) | mermaid → SVG figure scripts | MIT |

### Get the book

Paid editions: Chinese (掘金小册 / 微信读书 / direct EPUB-PDF) and English (*Stop Supervising Your Agents*, EPUB/DOCX) — purchase links will be added here once they are live. Read the English sample in [`sample-en/`](sample-en/00-Front-matter.md).

### Writing

This book was written with AI assistance; the content was reviewed and approved by the author. Methodology sources and further reading are listed in the book's references and acknowledgements.

### Contributing

Issues and PRs are welcome for the templates and scripts. The book text itself is not in this repository; please report errors via issues.
