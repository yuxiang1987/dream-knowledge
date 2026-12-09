---
title: 沉默王二Gemini4Neon规则瘦身与Antigravity实操文章拆解
type: source
tags: [公众号, 对标拆解, 沉默王二, Gemini4Neon, Antigravity]
status: 稳定
sources: ["raw/article/chenmowanger/雷达-2026-12-02/Gemini 最新焚诀发布，快！-71734dc9fb.md"]
created: 2026-12-02
updated: 2026-12-02
---

# 沉默王二Gemini4Neon规则瘦身与Antigravity实操文章拆解

## 主问题与证据身份

- 原题《Gemini 最新焚诀发布，快！》，raw 署名为“沉默王二”，账号沉默王二（`gh_f0ee5948865f`），发布时间 `2026-11-30 14:13`，[微信原文](https://mp.weixin.qq.com/s?__biz=MzIxNzQwNjM3NA%3D%3D&mid=2247552285&idx=1&sn=294df09040b49e91b81ac72d2be02db8)。核对原链接、原题与正文，为该号两周全量迁移至 `Gemini 4 Neon` 与 `Antigravity` 后的上下文工程规范与 CLI 实践汇总，独立新建 source 页（不同于此前聚焦 `gemini-api` CLI 与四新功能实测的两篇，也不同于旧 `Claude Opus 5.5` / `Codex` 焚诀）。
- 实际阅读范围：通读 raw 全部可提取正文文字及 4 段提示词/规则代码块（`GEMINI.md` 审查/精简提示词、作者本人全局 `GEMINI.md` 全文、`HANDOFF.md` 交接提示词、`/learn` 单行命令）；原文含 19 张图片，**全部图片未核看**，未访问文内博客或运行文中提示词/命令。
- 读者：已经把主力切换到 `Gemini 4 Neon` 与 `Antigravity`（APP / `agy` CLI）、觉得规则越写越多反而变笨变慢的开发者。主问题：切换强推理模型 `Gemini 4 Neon` 后，旧模型时代堆积的 `GEMINI.md`、过多 Skill 与长会话中途压缩为什么会拖慢表现，如何系统瘦身并配合 Antigravity 特性（阶段交接、`/learn`、Hooks、CLI 模式、思考档位）重整工作流？
- 主分类：整合型（作者重度迁移经验复盘兼官方文档规则梳理）；主研究对象：`Gemini 4 Neon` 上下文工程与 `Antigravity`（APP / `agy` CLI）。
- 逐项证据身份：
  - **作者本人迁移实操与经验自述**（图未核看）：①受 Google DeepMind Philipp Schmid 11 月 25 日博客启发，针对 `Gemini 4 Neon` 调整全部工作流与 Skill，总结两周经验；②公开自用全局 `GEMINI.md` 完整规则文本，称实测发现规则冲突会让 Neon 多花思考 Token 权衡且经常优先服从旧规则；③披露自身 Skill 清理数据——有效 Skill 总数从 `212` 个精简到 `41` 个（用户与项目独立 Skill 从 `108` 减至 `28` 个，启用插件自带 Skill 从 `104` 减至 `13` 个），并记录旧规则太多触发上下文裁剪；④总结“阶段交接”习惯（贴出 `HANDOFF.md` 四部分交接提示词，建议多 `/clear` / new thread 与 `/fork`）；⑤结合自身 100 刀订阅给出思考档位主观建议（选 `High` 不用 `xhigh`）。
  - **外部博客、开源仓库与官方文档转述**（未独立核实）：Philipp Schmid 博客（`https://www.philschmid.de/gemini-4-neon-context-engineering`）；`google/adk-python`（30 行 `AGENTS.md`）、`google-gemini/gemini-cli`、`GoogleCloudPlatform/cloud-foundation-fabric`、`adk-samples`、`google-gemini/demolab` 等官方仓库做法；官方宣称停止针对 Gemini 4 及后续模型调优 Gemini CLI、转向推荐 Antigravity CLI；Gemini CLI 与 Antigravity 的文件查找、24 KB 单文件上限、20000 Token 总预算、`.agents/rules/*.md` 必须合法 YAML frontmatter 且 `trigger` 仅认 `always_on`/`model_decision`/`glob`/`manual`（写错驼峰直接静默丢弃）等机制；`/learn` 生成 `learning_proposal.md` 提案机制；Lifecycle Hooks（`.agents/hooks.json` / `~/.gemini/config/hooks.json`、`PreToolUse`/`PostToolUse`）、权限优先级 `Deny > Ask > Allow` 与分系统 Sandbox；`agy` CLI `Shift+Tab` 四模式及 `Esc`/`!`/`@` 快捷键；官方 Gemini 4 思考档位与 Orchestrator 分工图。
  - **作者主观比较评价**（无对照实测数据）：结尾自述在自己工作流中，除生成图片比 `GPT-6.2 Astra` 差且没有 Computer Use 外，其余可平替 Claude，并主观认为蜂群模式下编码已比 `GPT-6.2 Astra` 强。

## 标题与开头

标题沿用作者固定高辨识度系列标签“……最新焚诀发布，快！”，用紧迫感吸引正在或准备使用 Gemini 的开发者。开头直接亮明个人全量迁移身份（模型 `Gemini 4 Neon`、CLI `Antigravity CLI`、APP `Antigravity`、两周重度经验）并隐晦吐槽另外两家（“之一不敢敞开用、之二最近犯病厉害”），用 Philipp Schmid 最新博客引出核心命题“模型变强后旧规则反而在拖慢它”，随即甩出两段可直接运行的审查与精简提示词。

标题兑现情况：全文四节围绕规则瘦身、Skill 清理、阶段交接与 Antigravity 实战机制展开，信息密度高、配置细节完整；但不同于任务交付型测评，文中未给出同一编码任务在规则瘦身前后的耗时/Token/通过率实测数据对照（作者 `212→41` 仅说明清理规模与体感）。

## 结构推进

全量迁移现状与博客启发 → 起手两步体检/精简提示词 → 01 瘦身 GEMINI.md（规则打架多耗 Token 实测发现＋完整自用全局规则＋官方极简仓库参考） → 02 清理 Skill（删 few-shot 误导＋212→41 清理实数＋Gemini CLI 与 Antigravity 加载兼容/24KB/frontmatter 陷阱对照＋自查三问） → 03 减少中途压缩（多模态截图验收＋中途压缩丢前缀缓存教训＋`HANDOFF.md` 交接＋`/fork`/`/clear`） → 04 Antigravity 实战心得（`/learn` 提案机制＋Hooks 硬约束与 Sandbox＋`Shift+Tab` 执行模式与快捷键＋思考档位建议） → 个人平替结论收尾。

## 案例、解释与观察

| 材料与步骤 | 逐项证据身份 | 输入、操作与观察 | 限度与未核项 |
| --- | --- | --- | --- |
| 1. `GEMINI.md` 体检与全局规则 | 作者经验与规则原文 | 贴出审查/精简两步提示词与自用全局 `GEMINI.md`（沟通、禁AI腔、证据、改动、排版）；称指令冲突时 Neon 多花思考 Token 且服从旧规则 | 缺冲突前后的真实 Token 耗量或任务失败对照样本；全局规则中部分条款偏个人风格 |
| 2. Skill 清单清理与兼容差异 | 作者实数＋官方机制梳理 | 将有效 Skill 从 212 减到 41（用户/项目 108→28，插件 104→13），避开列表超预算裁剪；拆清 Gemini CLI vs Antigravity 文件查找与 24KB/20k Token 限制 | 裁剪后哪些旧 Skill 被删及触发准确率前后对比未提供；官方文档机制未在本库逐项运行复核 |
| 3. 阶段交接替代中途压缩 | 作者经验＋提示词模板 | 解释中途压缩丢细节且令前缀缓存失效，建议渲染图/网页自查后用 `HANDOFF.md` 提示词切新会话，并行用 `/fork` | 未给实测前缀缓存命中率或长任务续接通过率对比 |
| 4. `/learn`、Hooks 与 CLI 模式 | 官方机制整理＋个人配置建议 | 介绍 `/learn` 生成提案机制、`.agents/hooks.json` 拦截、系统 Sandbox、`Shift+Tab` 四模式与 `High` 思考档建议 | `/hooks` 与各系统 Sandbox 行为未在本库实机运行验证 |

商业披露：文中提及作者使用的 `$100` 订阅档位，介绍 Google Gemini 4 Neon 与 Antigravity 工具链及多个官方开源仓库；全文**未披露收取 Google 或任何第三方赞助或付费推广**，商业合作状态记为未知。

## 原文定位锚点

- `实测中发现，一旦指令出现冲突，Gemini 4 Neon 会多花不少思考 Token 去权衡该听谁的，最后还经常优先服从旧规则。`（01 瘦身核心动因）
- `有效 Skill 总数从 212 个精简到 41 个（用户与项目独立 Skill 从 108 个减至 28 个，启用插件自带 Skill 从 104 个减至 13 个），新开会话不会再因为 Skill 列表超预算而被裁掉常用 Skill。`（02 个人清理量化实录）
- `另外，在任务中途做摘要压缩，还会让前缀缓存失效，一些细节也会丢掉，下一轮模型还得重新读一遍之前的 Skill 或者规范。`（03 拒绝中途压缩的工程解释）
- `如果漏写 frontmatter，或者把下划线写错成驼峰的 alwaysOn、modelDecision，这条规则会被直接丢弃，界面上也不会报错。`（02 隐蔽配置陷阱提醒）

## 结尾怎样收束

在给出 `High` 思考档位与 Orchestrator 分工建议后，用“ending”做一段口语化总结：肯定 `Gemini 4 Neon` 在成本、指令遵守、编码和视频上的综合实力，同时坦承生成图片不如 `GPT-6.2 Astra` 且无 Computer Use，最后以“蜂群模式编码主观强于 Astra”收束。

## 失败、限制与不宜照搬处

- **踩坑与保留的局限**：作者主动暴露过往经验误区——不断往 `GEMINI.md` 追加禁令导致冲突和额外思考消耗、堆叠 `212` 个 Skill 触发上下文裁剪、few-shot 例子在边界场景反而诱导模型照抄多余字段、中途压缩毁掉前缀缓存；同时坦承 Neon 缺 Computer Use 且生图弱于 Astra。
- **不宜直接照搬之处**：①文中两步精简提示词、`/learn` 与 Hooks 命令只作拆解观察对象，不可直接对他人工作区自动改写规则文件（作者全局规则里也自留“改文件前先说要改什么”）；②因未附同一编码任务在“精简前后”或“vs GPT-6.2 Astra”的对照组实验数据，不立单独的实测案例设计参考卡，也不把“可平替 Claude”记为通用实证结论；③19 张图未核看。
- **互动快照**：阅读 27196、赞 154、老赞 349、转发 1665、收藏 403、评论 75（n=1，不作日常基线或传播因果）。

## 可迁移写法与自己的待测方向

- 可迁移动作：①写模型“实战使用指南/焚诀”时，不堆砌零散快捷键，而是紧扣一条工程原理主轴（强模型时代的上下文减法：删冲突规则→删冗余 Skill→防中途压缩→把硬红线从提示词移到确定性 Hooks）；②明确写出工具静默丢弃配置的坑（如 camelCase `alwaysOn` 不报错直接丢弃）和真实清理前后数字（`212→41`），让建议立刻可核查。
- **待实操**：面向准备精简项目级 `AGENTS.md` / `.agents/skills/` 的开发者，以自己手头 1 个存在规则冗余的练习仓库副本与 3 道固定代码/检查回归任务为输入。第一步在不改主分支的隔离分支下，先人工记录精简前的任务首轮通过率、Token 消耗与耗时，再只执行一次只读审查与最小规则去重（不让 AI 擅自删掉业务红线）。观察规则减重与剔除 few-shot 后，模型在边界测试题上的遵守率是否上升或出现意外遗漏、前缀缓存是否稳定以及是否存在配置静默失效。需保留精简前后 `git diff`、两次任务的完整 CLI 日志、Token 计费账单与回归测试结果，尚未执行，未验证本账号读者效果。

## 相关页面

- [[topics/沉默王二文章写法拆解]] · [[topics/AI写作案例库]] · [[sources/公众号定位与写作风格规范]]
