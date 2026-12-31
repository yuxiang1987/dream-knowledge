# 日志

只保留当月记录，每条一两行。上个月的记录移到 `archive/log/YYYY-MM.md`；2026-12-09 之前的完整历史在 `archive/wiki/log.md`。

## [2026-12-31] skill | 删除 gzh-benchmark-radar 与 c-drive-cleaner 技能

- 删除 `gzh-benchmark-radar`（同步 `dream-skills` `b2593e4`）及未追踪技能 `c-drive-cleaner`，更新安装清单、单测及 `README.md`、`memory/对标账号.md`。

## [2026-12-30] skill | 清理旧配图技能并重构 gzh-webchat-cover 为纯净题材自适应版

- 删除三套正文配图技能与旧封面技能（`8f53c49`、`7dbba7b`），重构 `gzh-webchat-cover` 为 5 档题材自适应 + 单命题隐喻 + 字体随题材多变生图直出 + 脚本标准 900×383 与 1:1 预览（无右上角印章），已同步推送 `dream-skills` 并更新 `scripts/installed_skills.json`。

## [2026-12-29] skill | 优化 gzh-pixel-illustrations 为无外围背景透明底、细边框与无署名

- 结合期末考试文章插图重制需求，更新 `gzh-pixel-illustrations` 去掉网格底、星光与署名、收细边框，新增透明底抠图脚本及单测；已同步 `dream-skills`（`2a421ae`）与清单（该 Skill 已于 2026-12-30 删除）。

## [2026-12-26] skill | 新建晴蓝复古像素窗口配图技能 gzh-pixel-illustrations

- 从 `active-learning` 系列晴蓝像素插图抽取风格 DNA、五种版式与提示词模板，固定在每张图窗口标题栏左侧嵌入梦哥 16-bit 像素圆形头像、右下角带「程序员梦哥」克制署名，并以 `06-大脑最省力法则-晴蓝像素.jpg` 生成含头像示例图（`output/active-learning/imgs/06-大脑最省力法则-晴蓝像素-含头像示例.jpg`）；已同步 `dream-skills`（`b57f6e8`）与 `scripts/installed_skills.json`。

## [2026-12-26] skill | 优化 wechat-article-writing 与 gzh-final-check 四项内容结构标准

- 按用户要求强化「痛点或热点开头」「明确受众目标」「有依据的作者观点与 1 到 3 句自然金句」「全文与目录层层递进结构」，消除写作参考文件中与金句冲突的旧表述并补齐回归样例与自动化门禁测试；已同步提交推送至 `dream-skills`（`f910495`）并更新 `scripts/installed_skills.json`。

## [2026-12-25] skill | gzh-webchat-cover 重构为梦哥 IP 漫画封面体系

- 按用户要求废弃原路人甲式封面规范及旧样本，重构 `gzh-webchat-cover`：仅固定梦哥头像 IP 主角（`assets/mengge-avatar.png`），背景、穿着、姿势、道具与文字样式均按文章内容自由多变，保留 `2.35:1` / `1:1` 防切字门槛；单测与体检全通过，已同步提交推送 `dream-skills`（`e3cc955`）并更新 `scripts/installed_skills.json`。

## [2026-12-25] cover | 主动学习 Skill 文章封面

- 按封面 Skill 生成「AI带你主动学习」横版及方图，保存在 `output/active-learning-cover/`，已检查横版和裁剪预览。

## [2026-12-21] skill | md-wechat-layout 晴蓝手记高亮改晴蓝下划虚线并增加自动加粗规则

- 按用户要求将 `md-wechat-layout` 晴蓝手记 `==高亮==` 从浅蓝底色改为透明底晴蓝下划虚线（`1.5px dashed #46b7ff`），并在临时排版副本规则中增加自动双层强调（关键短词/操作入口补 `**加粗**`、核心结论/金句补 `==下划虚线==`）；36 项单测与仓库规则测试全部通过，已同步提交推送至 `dream-skills`（`eca5691`）并更新 `scripts/installed_skills.json`。

## [2026-12-19] benchmark-radar | 雷达日报 9 号采 20 篇并完成增量入库

- 跑 `ingest.py daily --limit 5` 共采 20 篇（互动 11/20 成功、9 篇 `HTTP 400`，无 `≥2.0×` 异常），产物在 `output/ai-wechat-methodology/雷达-2026-12-19/`；增量深拆 19 篇、排除复用 1 篇，补案例卡 17 张并更新作者页、索引、日志与 `memory/选题池.md`。

## [2026-12-16] skill | 安装第三方合规审查技能 wechat-content-review

- 从 `https://github.com/otakuminami/wechat-content-review`（`e2cf362`）安装到 `.agents/skills/wechat-content-review/`（含 `SKILL.md`、`references/wechat-guidelines.md`、`LICENSE`），用于公众号文章发布前合规审查；属外部第三方 Skill，不同步 `dream-skills`。

## [2026-12-16] skill | gzh-svg-intro 大幅精简约束

- 按用户要求移除 `gzh-svg-intro` 的色板、微立体、8 种手法、零字幕、周期分档及 30 个标签数/spline 硬阈值，删除 `references/storyboard-dna.md`；仅保留固定品牌前奏（像素梦哥、点阵字口号与粒子消散衔接）、微信禁用标签/SMIL 语法底线，明确「生成前先给 3 个创意方案」以及「提取文章要点设计元素动画，发挥创意做出最高级效果」。已同步 `dream-skills`（`b8fe9ac`）与工作区副本并更新 `scripts/installed_skills.json`。

## [2026-12-16] benchmark-radar | 雷达日报 9 号采 26 篇并完成增量入库

- 跑 `ingest.py daily --limit 5` 共采 26 篇（互动 26/26 成功，小林 `GPT6.3-Astra` 35431 为 2.81× 异常），产物在 `output/ai-wechat-methodology/雷达-2026-12-16/`；增量深拆 26 篇、补案例卡 24 张并更新作者页、索引、日志与 `memory/选题池.md`。

## [2026-12-16] skill | md-wechat-layout 去掉英文下划虚线与行内代码虚线边框

- 按用户要求去掉 `md-wechat-layout` 正文英文淡蓝下划虚线和行内代码虚线边框（只留加粗与浅蓝高亮），36 项单测全部通过并同步 `dream-skills` 与工作区副本；完成 C盘清理 Skill 文章「晴蓝手记 + B片头」排版与 2.35:1 / 1:1 双封面。

## [2026-12-15] preference | 记录盘符与文件大小不加空格偏好

- 用户明确写作与排版时盘符（如 `C盘`）和文件大小（如 `123G`、`24.85GB`）中间不加空格；已写入 `memory/偏好与禁区.md`。

## [2026-12-12] benchmark-radar | 雷达日报 9 号采 8 篇并完成增量入库

- 跑 `ingest.py daily --limit 5` 共采 8 篇（互动 8 篇 `HTTP 400`），产物在 `output/ai-wechat-methodology/雷达-2026-12-12/`；增量深拆 8 篇、补案例卡 7 张并更新作者页、索引、日志与 `memory/选题池.md`。

## [2026-12-12] draft | TwiceTodo 开头与大纲草稿

- 合并作者自写开头与开发流程笔记，生成 `output/twicetodo/开头与大纲草稿.md`；作者用 Antigravity + Gemini 4 Neon 开发，流程出处待补。
- 续写并优化作者草稿，生成 `output/twicetodo/正文初稿.md`（含待补占位，脚本计 2594 字）。

## [2026-12-11] research | 分析段老湿「开物」工具箱文为什么火

- 只分析未入库；经用户同意用 TikHub 评论接口取全 63 条精选留言（共 121，4 次计费请求），数据在对话 scratch；在选题池 TwiceTodo 条目补该对标。

## [2026-12-11] topic | 评估自研工具 TwiceTodo 选题

- 用户告知自研 TwiceTodo，助手试用官网后评估选题，加入 `memory/选题池.md` 常青区，待用户确认角度与开发过程素材。

## [2026-12-10] benchmark-radar | 雷达日报 9 号采 11 篇并完成增量入库

- 跑 `ingest.py daily --limit 5` 共采 11 篇（互动 10 有效 / 1 空值），产物在 `output/ai-wechat-methodology/雷达-2026-12-10/`；增量深拆 11 篇、补案例卡 10 张并更新作者页、索引、日志与 `memory/选题池.md`。

## [2026-12-09] refactor | 知识库改为「薄记忆 + 冷档案」

- 原 `wiki/`、`templates/` 整体移到 `archive/`；23 个一次性脚本移到 `archive/scripts/`（21 个写死 wiki 路径，2 个重构前就已失败的历史产物测试）；新建 `memory/` 五个状态文件；视频素材加入 Git 忽略。
- `AGENTS.md` 改为先读 memory、规则准入和体积上限；`wiki_lint.py` 改为检查记忆层和 Skill 体积；新增 `scripts/monthly_checkup.md`。
- 4 个 Skill 适配新结构并同步 dream-skills（`e89828a`）：雷达不再自动深拆，只更新选题池。
