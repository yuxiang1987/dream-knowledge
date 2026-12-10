---
title: 沉默王二Gemini四大官方Skill同题对照实测文章拆解
type: source
tags: [公众号, 对标拆解, 沉默王二, Gemini, Skill, Antigravity]
status: 稳定
sources: ["raw/article/chenmowanger/雷达-2026-12-10/官方点名，Gemini 的 4 个神级 Skill。-f0ebe159f5.md"]
created: 2026-12-10
updated: 2026-12-10
---

# 沉默王二Gemini四大官方Skill同题对照实测文章拆解

## 主问题与证据身份

- 原题《官方点名，Gemini 的 4 个神级 Skill。》，raw 署名为“沉默王二”，账号沉默王二（`gh_f0ee5948865f`），发布时间 `2026-12-08 15:12`，[微信原文](https://mp.weixin.qq.com/s?__biz=MzIxNzQwNjM3NA%3D%3D&mid=2247552575&idx=1&sn=8a21e69e0d1d8b54ec18034c45f4c2bf)。核对原链接、原题与正文，为作者同题 A/B 实测 Google 官方推荐的 4 个核心 Skill（`gemini-frontend-design`、`deep-research`、`modern-web-guidance`、`gemini-api-dev`）并逐项记录耗时与非缓存 Token 代价的测评教程，独立新建 source 页（区别于小林coding 仅测前两个的 `demolab` 篇）。
- 实际阅读范围：通读 raw 全部可提取正文文字及 1 处图 `alt` 描述（`左边是没有 gemini-frontend-design Skill 情况下的产物，右边有`）；原文含 21 张图片，**全部 21 张图片均未核看**，未访问 GitHub 仓库或运行文中安装/扫描命令。
- 读者：以 `Antigravity`（`Gemini 4 Neon`）、`Claude Code`、`Codex` 或 `Qoder` 作为主力开发环境的工程师与 AI 应用玩家。主问题：大模型不断迭代之后，官方开源的这四个 Skill 各自到底还能帮模型改掉什么老毛病，又会带来多少耗时与 Token 成本代价？
- 主分类：实操测评；主研究对象：Google 官方开源的 4 个 Skill（`google-gemini/demolab` 的 `gemini-frontend-design` 与 `deep-research`、`GoogleChrome/modern-web-guidance`、`google-gemini/gemini-skills` 的 `gemini-api-dev`）。
- 逐项证据身份：
  - **作者亲测无/有 Skill 同题对照**（21 图未核）：①`gemini-frontend-design`：做 3 个风格迥异页面（含洛阳人文单页），纯 HTML/CSS/JS 且提示词不提 Skill 名；②`deep-research`：调研“Google Gemini（应用、CLI、AI Studio）与 Antigravity 的区别”，无 Skill（`8 分多钟` / `~20 万` 非缓存 Token / 46 链接）vs 有 Skill（`~14 分钟` / `~28 万` Token / 61 链接，拉 3 并行 Sub-agent 并真的止损取消了 1 个卡住的子 Agent，且查出文档 512K vs 1M 矛盾）；③`modern-web-guidance`：静态页加 3 个零第三方库交互（弹窗/抽屉/浮层），`legacy-scan` 扫出无 Skill 组漏检 `closedBy` 浏览器支持检测，有 Skill 组查 7 次指南 38 项全过，代价 `3 分半 / ~8.5 万` → `~8 分钟 / ~18 万` Token；④`gemini-api-dev`：写《洛阳旅游攻略》PDF 摘要＋多轮流式 Python 脚本，无 Skill 搜 9 次用旧式拼接历史 vs 有 Skill 查 27 次文档用新版 `Interactions API` 锁依赖（均 3 分钟出头），且测试了 `gemini-frontend-design` + `modern-web-guidance` 并用不冲突。
  - **官方基准、Star 数与源码特征转述**（未独立核实）：`demolab` 5113 Star、`modern-web-guidance` 29593 Star（常驻上下文约 205 Token，收录 280 特性/210 指南；229 真实任务 `antigravity_cli` 55%→98% 等）、`gemini-skills` 5148 Star（96% 准确率）；`gemini-frontend-design` 盲测偏好 67%/75%、`deep-research` 盲测 >90% 等。

## 标题与开头

标题“官方点名，Gemini 的 4 个神级 Skill。”复用作者高识别度固定句式（见此前《官方点名，DeepSeek Harness 的 4 个神级插件。》）。开头不卖关子，先亮明自己主力已是 `Gemini 4 Neon + Antigravity`，随后直击一个很真实的读者疑虑——“模型越来越强不断内化 Skill，现在还要装吗”，用“这四个官方点名的仍然值得”引出四行功能清单。

标题兑现情况：四节严格一一对应四个 Skill，每节均给“官方数据/定位 → 自己设计的同题对照任务 → 耗时与 Token 代价 → 原理拆解 → 多平台安装命令”，兑现极其规整扎实；且在结尾主动给四者做了明确取舍排序。

## 结构推进

主力配置与“还需不需要 Skill”引子 → 4 项功能一句话导览 → `01 gemini-frontend-design`（3 页面盲对比＋洛阳生图＋双端截图验收＋安装） → `02 deep-research`（Gemini vs Antigravity 调研对照＋发现 512K/1M 矛盾＋止损实测＋耗时 Token 账＋区别云端 API） → `03 modern-web-guidance`（三交互 `legacy-scan` 检出漏 `closedBy`＋按需检索 205 Token 设计＋官方 229 任务数据＋代价＋关遥测提示） → `04 gemini-api-dev`（PDF 多轮脚本对照 `Interactions API`＋防过时写法＋`store=False` 合规提示＋组合用法） → `ending`（源码“克制”启发＋明确推荐只装 `gemini-frontend-design` 最关键）。

## 案例、解释与观察

| 材料与步骤 | 逐项证据身份 | 输入、操作与观察 | 限度与未核项 |
| --- | --- | --- | --- |
| 1. `gemini-frontend-design` 3 页面对比 | 作者亲测对照（图未核） | 3 个不同风格页面仅 HTML/CSS/JS、不提 Skill 名；无 Skill 统一暗褐＋圆角胶囊＋简笔画；有 Skill 洛阳页铺满蓝调夜景＋调 `Nano Banana 2` 生 8 图＋自启服务截 390×844 手机端验收 | 未给该组具体耗时与 Token 账单；效果图均在未核截图内 |
| 2. `deep-research` 产品对比调研 | 作者亲测定量对照（图未核） | 查 Gemini 应用/CLI/AI Studio vs Antigravity；无 Skill `8m+` / `~20万` Token / 46 链；有 Skill `~14m` / `~28万` Token / 61 链，止损取消 1 个卡慢 Sub-agent，并抓出 512K vs 1M 上下文文档矛盾 | 61 条链接未逐条验证零死链/零幻觉 |
| 3. `modern-web-guidance` 静态页 3 交互 | 作者亲测＋工具扫描对照（图未核） | 加弹窗/窄屏抽屉/浮层禁第三方库；`legacy-scan` 检出无 Skill 漏检 `closedBy` 兼容性；有 Skill 查 7 次指南过 38 规则；代价 `3.5m / ~8.5万` → `~8m / ~18万` Token；提醒关遥测 `--telemetry=false` 及避开旧插件源 | 仅单页 3 交互样本，未测复杂 React/Vue 工程 |
| 4. `gemini-api-dev` 旅游攻略脚本 | 作者亲测对照（图未核） | 读《洛阳旅游攻略》PDF 出 JSON 摘要＋流式多轮追问；无 Skill 搜 9 次用旧拼接；有 Skill 查 27 次文档用 `Interactions API` 锁依赖（均 `3m+`）；另实测可与前端 Skill 并开不冲突 | 未交代两组非缓存 Token 差额，也未跑长压测；提醒 `store=False` 合规 |
| 5. 官方基准与 Star 数整理 | 官方文档转述（未核仓库） | Star 数（5113/29593/5148）、229 任务通过率（55%→98% 等）、API 准确率 96%、67%/75%/>90% 盲测偏好 | 属第三方/官方发布数据，未独立复现 |

商业披露：仅指向 GitHub 开源仓库（Google Gemini 与 GoogleChrome 官方仓库）及开源安装命令；**未见任何付费推广、赞助或合作披露**，商业合作状态记为未知。

## 原文定位锚点

- `我选了三个风格完全不同的页面，都要求只用 HTML、CSS 和 JavaScript，提示词里也不提 Skill 的名字。`（第 01 节隐式触发测试控制变量做法）
- `最后的报告收集了 61 条官方一手链接（没装的是 46 条），还发现了一处文档矛盾，Antigravity 文档给 Gemini 4 Neon 标的是 512K 上下文窗口，API 文档标的却是 1M。没装的那组没有发现这个问题。`（第 02 节装与不装在信息深度上的具体差异实例）
- `没装 Skill 跑了 8 分多钟，消耗约 20 万非缓存 Token；装了之后跑了将近 14 分钟，消耗了约 28 万。所以简单的事实查询还是不要用，官方也是这么建议的。`（第 02 节量化耗时与 Token 代价及反推荐边界）
- `用官方的 legacy-scan 命令一扫，没装的那组还是被扫出 1 处过时写法，它在实现点击弹窗外部关闭时，没有先检测浏览器是否支持原生的 closedBy 属性。`（第 03 节用自动化扫描器替代纯肉眼验收）
- `代价同样是更慢。我这组任务的耗时从 3 分半延长到 8 分钟左右，非缓存 Token 从约 8.5 万涨到约 18 万。`（第 03 节正面量化 Skill 带来的翻倍延时与 Token 开销）
- `没装 Skill 的那组搜了 9 次网页，也选对了新包和模型，但还在用旧的对话写法，自己拼接历史消息。装了 Skill 的那组直接查了 27 次官方文档，用上了新一代的 Interactions API，对话上下文交给服务端保存，依赖版本也锁定了。`（第 04 节新旧 SDK 写法差异对照）

## 结尾怎样收束

从四款 Skill 源码提炼“克制”原则（`21 行` 与 `205 Token` 常驻＋按需拉文档），强调“自己写 Skill 也应随模型升级更新”，然后给出一刀切的清晰取舍：“其他三个装不装无所谓，但 `gemini-frontend-design` 必须装上”，最后顺手预告下一步测代码 Vibe 做视频。

## 失败、限制与不宜照搬处

- **时间与 Token 成本翻倍必须讲明**：`deep-research` 耗时从 8m+ 增至 ~14m（Token 20w→28w），`modern-web-guidance` 从 3.5m 增至 ~8m（Token 8.5w→18w），且需 Node.js 22+ 与外网拉取；并不是无代价免费午餐。
- **隐私与老插件源踩坑**：文中主动点出两项实操坑——`modern-web-guidance` 默认开匿名遥测（须 `--telemetry=false`），Claude Code 内置市场停在旧版 `v0.0.194`；`Interactions API` 默认服务端存会话（须设 `store=False`）。
- **分析对象声明与样本边界**：文中安装与扫描命令行仅作分析记录，不代表本库直接执行；本轮采集互动快照阅读 `12816`、点赞 `126`、在看 `193`、转发 `1362`、收藏 `366`、评论 `11`（占本号本批 2 篇中位数 10538 的 `1.22×`），不作传播因果结论；21 张图未核看。

## 可迁移写法与自己的待测方向

- 可迁移动作：①测任何 Skill 时采用“隐式不提 Skill 名同题对照 + 记录具体耗时与非缓存 Token 涨幅 + 用客观扫描命令（如 `legacy-scan`）或抓出具体事实矛盾作为差异证据”；②四项测完不和稀泥说“全都要装”，结尾明确给出“哪 3 个看需求、哪 1 个必装”的决策拍板；③把每个 Skill 的“克制写法”（如按需检索保持 `205 Token` 常驻、在文档底部列在线链接防参数过时）抽出来供自己做 Skill 时复用。
- **待实操**：面向打算给自己写或精简项目 Skill 的开发者，先只读审阅 `google-gemini/demolab` 与 `GoogleChrome/modern-web-guidance` 公开仓库中的 `SKILL.md` 结构，再以本工作区 1 个真实静态单页（需加 1 个原生弹窗与 1 个抽屉交互）为输入。第一步在隔离分支分别记录“未挂载 vs 挂载（加 `--telemetry=false`）”的生成耗时、实际 Token 消耗与 `legacy-scan` 规则通过数。观察两版代码体积、过时 API 残留、浏览器视觉截图差异及翻倍耗时是否可接受，留存两版输出源码、扫描报告与耗时日志；尚未执行，未验证本账号读者效果。

## 相关页面

- [[topics/沉默王二文章写法拆解]] · [[topics/AI写作案例库]] · [[sources/小林Google开源demolab双Skill实测文章拆解]] · [[sources/沉默王二NanoBanana3多轮编辑图层拆分与原理实测文章拆解]]
