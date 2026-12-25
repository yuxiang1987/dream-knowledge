# 日志

只保留当月记录，每条一两行。上个月的记录移到 `archive/log/YYYY-MM.md`；2026-12-09 之前的完整历史在 `archive/wiki/log.md`。

## [2026-12-25] skill | gzh-webchat-cover 重构为梦哥 IP 漫画封面体系

- 按用户要求废弃原路人甲式封面规范及旧样本，重构 `gzh-webchat-cover`：仅固定梦哥头像 IP 主角（`assets/mengge-avatar.png`），背景、穿着、姿势、道具与文字样式均按文章内容自由多变，保留 `2.35:1` / `1:1` 防切字门槛；单测与体检全通过，已同步提交推送 `dream-skills`（`e3cc955`）并更新 `scripts/installed_skills.json`。

## [2026-12-25] cover | 主动学习 Skill 文章封面

- 按封面 Skill 生成「AI带你主动学习」横版及方图，保存在 `output/active-learning-cover/`，已检查横版和裁剪预览。

## [2026-12-21] skill | md-wechat-layout 晴蓝手记高亮改晴蓝下划虚线并增加自动加粗规则

- 按用户要求将 `md-wechat-layout` 晴蓝手记 `==高亮==` 从浅蓝底色改为透明底晴蓝下划虚线（`1.5px dashed #46b7ff`），并在临时排版副本规则中增加自动双层强调（关键短词/操作入口补 `**加粗**`、核心结论/金句补 `==下划虚线==`）；36 项单测与仓库规则测试全部通过，已同步提交推送至 `dream-skills`（`eca5691`）并更新 `scripts/installed_skills.json`。

## [2026-12-19] benchmark-radar | 雷达日报 9 号采 20 篇并完成增量入库

- 跑一轮 `ingest.py daily --limit 5`：路人甲TM 4、摸鱼小李 1、小林coding 4、卡尔的AI沃茨 3、苍何 3、沉默王二 2、洛洛AI说 1、郭震AI 0、西羊石AI视频 2（共 20 篇，互动 11/20 成功、9 篇 `HTTP 400` 未重试，有效 11 篇无 `≥2.0×` 异常样本）；产物在 `output/ai-wechat-methodology/雷达-2026-12-19/`。
- 按 `gzh-benchmark-deconstruct` 默认增量路径完成 19 篇深拆建 source 页、1 篇小林coding 薪资招生广告（`月薪35-50k*16薪`）题材排除并复用 `[[sources/小林Agent就业保薪课程推广文章拆解]]`，向 `archive/wiki/topics/AI写作案例库.md` 补 17 张案例卡（角度与步骤留空，剔除 2 篇解读与 1 篇排除复用），更新 8 个作者页、`archive/wiki/index.md`、`archive/wiki/log.md` 与 `memory/选题池.md`。

## [2026-12-16] skill | 安装第三方合规审查技能 wechat-content-review

- 从 `https://github.com/otakuminami/wechat-content-review`（`e2cf362`）安装到 `.agents/skills/wechat-content-review/`（含 `SKILL.md`、`references/wechat-guidelines.md`、`LICENSE`），用于公众号文章发布前合规审查；属外部第三方 Skill，不同步 `dream-skills`。

## [2026-12-16] skill | gzh-svg-intro 大幅精简约束

- 按用户要求移除 `gzh-svg-intro` 的色板、微立体、8 种手法、零字幕、周期分档及 30 个标签数/spline 硬阈值，删除 `references/storyboard-dna.md`；仅保留固定品牌前奏（像素梦哥、点阵字口号与粒子消散衔接）、微信禁用标签/SMIL 语法底线，明确「生成前先给 3 个创意方案」以及「提取文章要点设计元素动画，发挥创意做出最高级效果」。已同步 `dream-skills`（`b8fe9ac`）与工作区副本并更新 `scripts/installed_skills.json`。

## [2026-12-16] benchmark-radar | 雷达日报 9 号采 26 篇并完成增量入库

- 跑一轮 `ingest.py daily --limit 5`：路人甲TM 3、摸鱼小李 3、小林coding 5、卡尔的AI沃茨 3、苍何 3、沉默王二 3、洛洛AI说 1、郭震AI 3、西羊石AI视频 2（共 26 篇，互动 26/26 成功，摸鱼小李 1 篇 `read_num: null` 未重试，小林 `GPT6.3-Astra` 阅读 35431 为 2.81× 异常候选）；产物在 `output/ai-wechat-methodology/雷达-2026-12-16/`。
- 按 `gzh-benchmark-deconstruct` 默认增量路径完成 26 篇深拆建 source 页（0 排除、0 复用），向 `archive/wiki/topics/AI写作案例库.md` 补 24 张案例卡（角度与步骤留空，剔除无自测案例的 2 篇 `LibTV Arena` 榜单解读），更新 9 个作者页、`archive/wiki/index.md`、`archive/wiki/log.md` 与 `memory/选题池.md`。

## [2026-12-16] skill | md-wechat-layout 去掉英文下划虚线与行内代码虚线边框

- 按用户要求去掉 `md-wechat-layout` 正文英文淡蓝下划虚线和行内代码虚线边框（只留加粗与浅蓝高亮），36 项单测全部通过并同步 `dream-skills` 与工作区副本；完成 C盘清理 Skill 文章「晴蓝手记 + B片头」排版与 2.35:1 / 1:1 双封面。

## [2026-12-15] preference | 记录盘符与文件大小不加空格偏好

- 用户明确写作与排版时盘符（如 `C盘`）和文件大小（如 `123G`、`24.85GB`）中间不加空格；已写入 `memory/偏好与禁区.md`。

## [2026-12-12] benchmark-radar | 雷达日报 9 号采 8 篇并完成增量入库

- 跑一轮 `ingest.py daily --limit 5`：路人甲TM 1、摸鱼小李 0、小林coding 2、卡尔的AI沃茨 2、苍何 1、沉默王二 1、洛洛AI说 0、郭震AI 0、西羊石AI视频 1（共 8 篇，互动 8 篇全部 `HTTP 400` 未重试）；产物在 `output/ai-wechat-methodology/雷达-2026-12-12/`。
- 按 `gzh-benchmark-deconstruct` 默认增量路径完成 8 篇深拆建 source 页（0 排除、0 复用），向 `archive/wiki/topics/AI写作案例库.md` 补 7 张案例卡（角度与步骤留空，剔除无实测的 `CodeBuddy Security` 解读篇），更新 6 个作者页、`archive/wiki/index.md`、`archive/wiki/log.md` 与 `memory/选题池.md`。

## [2026-12-12] draft | TwiceTodo 开头与大纲草稿

- 合并作者自写开头与开发流程笔记，生成 `output/twicetodo/开头与大纲草稿.md`；作者用 Antigravity + Gemini 4 Neon 开发，流程出处待补。
- 续写并优化作者草稿，生成 `output/twicetodo/正文初稿.md`（含待补占位，脚本计 2594 字）。

## [2026-12-11] research | 分析段老湿「开物」工具箱文为什么火

- 只分析未入库；经用户同意用 TikHub 评论接口取全 63 条精选留言（共 121，4 次计费请求），数据在对话 scratch；在选题池 TwiceTodo 条目补该对标。

## [2026-12-11] topic | 评估自研工具 TwiceTodo 选题

- 用户告知自研 TwiceTodo，助手试用官网后评估选题，加入 `memory/选题池.md` 常青区，待用户确认角度与开发过程素材。

## [2026-12-10] benchmark-radar | 雷达日报 9 号采 11 篇并完成增量入库

- 跑一轮 `ingest.py daily --limit 5`：路人甲TM 2、摸鱼小李 2、小林coding 2、卡尔的AI沃茨 1、苍何 0、沉默王二 2、洛洛AI说 1、郭震AI 1、西羊石AI视频 0（共 11 篇，互动 10 有效 / 1 空值未重试）；产物在 `output/ai-wechat-methodology/雷达-2026-12-10/`。
- 按 `gzh-benchmark-deconstruct` 默认增量路径完成 11 篇深拆建 source 页（0 排除、0 复用），向 `archive/wiki/topics/AI写作案例库.md` 补 10 张案例卡（角度与步骤留空），更新 7 个作者页、`archive/wiki/index.md`、`archive/wiki/log.md` 与 `memory/选题池.md`。

## [2026-12-09] refactor | 知识库改为「薄记忆 + 冷档案」

- 原 `wiki/`、`templates/` 整体移到 `archive/`；23 个一次性脚本移到 `archive/scripts/`（21 个写死 wiki 路径，2 个重构前就已失败的历史产物测试）；新建 `memory/` 五个状态文件；视频素材加入 Git 忽略。
- `AGENTS.md` 改为先读 memory、规则准入和体积上限；`wiki_lint.py` 改为检查记忆层和 Skill 体积；新增 `scripts/monthly_checkup.md`。
- 4 个 Skill 适配新结构并同步 dream-skills（`e89828a`）：雷达不再自动深拆，只更新选题池。
