---
title: 沉默王二Antigravity九份无人机与四新功能文章拆解
type: source
tags: [公众号, 对标拆解, 沉默王二, Antigravity, Gemini-4-Neon]
status: 稳定
sources: ["raw/article/chenmowanger/雷达-2026-11-30/自从吸上了Gemini，根本停不下来。-0d39f594d4.md"]
created: 2026-11-30
updated: 2026-11-30
---

# 沉默王二Antigravity九份无人机与四新功能文章拆解

## 主问题与证据身份

- 原题《自从吸上了Gemini，根本停不下来。》，raw 署名为“沉默王二”，账号沉默王二（`gh_f0ee5948865f`），发布时间 `2026-11-27 15:39`，[微信原文](https://mp.weixin.qq.com/s?__biz=MzIxNzQwNjM3NA%3D%3D&mid=2247552262&idx=1&sn=fbb298efc558508ff05e556273091ba4)。核对原链、原题与正文，区别于 `2026-11-21` Antigravity 入门篇与 `2026-11-25` Neon 第三方案例篇，本篇为作者亲测 GTA 6 + 九份无人机多轮迭代 + 11 月 24–26 日 Antigravity 四大新功能（WebMCP、Progress Checklist、MCP Apps、Marketplace）实测，独立新建 source 页。
- 实际阅读范围：通读 raw 全部可提取正文文字 P1—P124（含 `/plan`、`/swarm`、WebMCP、MCP Apps、Marketplace 提示词与代码片段）；原文含 21 张图片与 2 段内嵌视频（`wxv_4801157274327154689`、`wxv_4801158346927865857`），**图片与 2 段视频未核看**，未运行作者九份项目或 `agy plugin validate`。
- 读者：想了解 Antigravity（反重力）11 月下旬连续更新的 WebMCP、Progress Checklist、MCP Apps 与开放插件市场怎么落地，以及如何用 `/plan` + `/swarm` + 本地 Blender + Seedance 2.5 把网页原型升级成写实视频的开发者。主问题：Gemini 4 Neon 配合 Antigravity 的多轮工程指令与 11 月四项新特性在实际项目里如何串联，Three.js 实时渲染与 Blender+Seedance 2.5 增强各自边界在哪？
- 主分类：实操测评；主研究对象：Antigravity（含 WebMCP、Progress Checklist、MCP Apps、Plugin Marketplace）+ Gemini 4 Neon。
- 逐项证据身份：
  - **作者亲测自述与本机校验**（21 图 2 视频未核看）：（1）用 `/grill-me` + `/plan` + `/swarm` 无外部素材生成可玩/可切换双主角（Lucia/Jason）+ Web Audio 车载电台的 GTA 6 网页版；（2）用 `/plan` + `/swarm`（地形/建筑/海洋列车/验收员 4 组并行）历经 v1（棕色方块）→ v2（飞檐红灯笼但有穿模与反光瑕疵）→ v3（5 处电影感修复 + Web Audio 雨夜风铃 + 导演控制台）完成《千与千寻》九份雨夜 30 秒无人机 Three.js 网页；（3）在 Apple M3 Max（128GB、40 核 GPU）+ Blender 5.2.1 LTS + `arkcli +gen`（Seedance 2.5 `--generate-audio`）+ ffmpeg 将九份 Blender 预演升级为写实视频；（4）本机终端实跑 `agy plugin list` 与 `agy plugin validate` 检查 `modern-web-guidance-plugin`（输出 `skills 2 · agents 0 · rules 0 · hooks 0 · mcpServers 0 · sidecars 0` 及 `skills/chrome-extensions/SKILL.md` 25,528 字节超 24,000 字节上限告警）。
  - **官方更新规范整理与改造提示词**：梳理 11 月 25 日 WebMCP（声明式 `toolname`/`tooldescription`/`toolautosubmit` 与命令式 `registerTool()`，只支持 Tools 不支持 Resources/Prompts）、11 月 24 日 Progress Checklist（默认开启）、11 月 25 日 MCP Apps（`io.modelcontextprotocol/ui`、`ui://`、`postMessage` JSON-RPC 2.0、默认拒绝外网的 CSP 及与 `/generative_ui` 区别）、11 月 26 日官方插件市场（`Agent Plugins Specification`，`agent-plugins.org`）；提供可直接复制的四条改造/验证提示词及本人账户额度频繁重置体验。

## 标题与开头

标题延续作者个人口癖系列（对比旧作《自从吸上了 Grok bot》），用“吸上了Gemini，根本停不下来”表达高频粘性。开头 P1—P6 用“某社区 feed 流清一色 Antigravity”与“电影级最终 Case 效果先看”勾住读者，随后从零素材 GTA 6 起手过渡到三轮迭代的九份无人机案例。

标题兑现情况：正文通过 GTA 6、九份 Three.js 三轮迭代、Blender+Seedance 2.5 跨工具升级以及 4 项新功能的协议级拆解加 `agy plugin validate` 终端输出，支撑了“深度高频使用”的叙事。

## 结构推进

社区氛围与最终成片先行 → GTA 6（`/grill-me`→`/plan`→`/swarm`） → 额度频繁重置提醒 → 九份雨夜无人机 v1 丑陋原型 → v2 `/swarm` 四组并行 + 截图暴露 5 问题 → v3 修复穿模/海面/泛光/运镜导出 → 本地 Blender + `arkcli` Seedance 2.5 + ffmpeg 电影级升级 → 四大新功能（01 WebMCP → 02 Progress Checklist → 03 MCP Apps vs `/generative_ui` → 04 插件市场与 `agy plugin validate` 实测） → 九天高频迭代感慨收尾。

## 案例、解释与观察

| 材料与步骤 | 逐项证据身份 | 输入、操作与观察 | 限度与未核项 |
| --- | --- | --- | --- |
| GTA 6 零素材复刻 | 作者亲测自述（视频/截图未核） | `/grill-me` 反问澄清需求 + `/plan` + `/swarm`；实现 F 键上车、Tab 切主角、Canvas 路面与 Web Audio 车载电台 | 未说明耗时长短、分了几轮修改与是否存在碰撞穿模 |
| 九份 30s 无人机 Three.js（v1→v3） | 作者亲测自述（截图未核看） | v1 基础原型仅棕色方块；v2 `/swarm` 4 组并行建构，验收员截茶楼/海面图查出 5 个穿模与泛白瑕疵；v3 修复并补 Bloom/雨雾/导演控制台 | 明确展示 v1→v2→v3 逐轮演进，但未公布三轮各自的 Token 消耗与耗时 |
| Blender + Seedance 2.5 电影级升级 | 作者亲测自述（视频未核看） | M3 Max + Blender 5.2.1 LTS 渲染预演视频，再由 `arkcli +gen` 调 Seedance 2.5 写实增强并加环境音，最后 ffmpeg 合成 | 属于多工具链协同成果，不归功 Gemini 4 Neon 单模型；未披露 Seedance 费用 |
| 四大更新与 `agy plugin validate` | 官方规范整理 + 本机终端实测 | 精确拆解 WebMCP、Progress Checklist、MCP Apps 安全沙箱与插件规范；实跑 `agy plugin validate` 报出 `25528 > 24000` 字节截断告警 | 四条改造提示词为作者给出的模板，未展示四条提示词在项目里全部跑通的截图；MCP Apps 与 WebMCP 仅给导演表单片段示意 |

商业披露：正文提及使用 Antigravity、Gemini 4 Neon、火山方舟 Seedance 2.5（`arkcli`）及 CodeRabbit 插件；**未披露本篇是否收取谷歌、字节/火山方舟或任何插件方广告费/推广费**，商业合作状态记为未知。

## 原文定位锚点

- P29—P30，毫不遮掩初版丑陋原型：`按照计划，Gemini 4 Neon 先做出了第一轮原型。打开 http://localhost:8765/ 后，画面是这样的。` / `是不是很 low？`
- P51—P53，坦承网页实时渲染上限并切换到混合管线：`不过对比一下，Three.js 网页版受限于浏览器实时渲染，画面还是不够真实。于是我在 Antigravity 里又做了一版升级，换成电影级质感，先看最终效果。` / `确认这台 Apple M3 Max 配了 128 GB 统一内存和 40 核 Metal GPU，还装了 Blender 5.2.1 LTS。视频增强这块，我选了火山方舟的 Seedance 2.5，用本机已安装的命令行工具 arkcli 就能发起调用。`
- P100，精准辨析概念边界：`/generative_ui 是模型临时写出来的一次性小组件，运行在 Sandbox 里，所有逻辑都在前端执行，适合画原理演示图；MCP Apps 背后连着真实的 MCP 服务器，可以访问你的代码库、数据库或线上工单`
- P115，终端校验命令真实告警证据：`我用本机的 modern-web-guidance-plugin 运行了一次 agy plugin validate。它先输出了组件统计 skills 2 · agents 0 · rules 0 · hooks 0 · mcpServers 0 · sidecars 0，然后发现了一条告警，skills/chrome-extensions/SKILL.md 的正文有 25528 字节，超过了单个文件 24000 字节的上限，加载时超出的部分会被截断。`

## 结尾怎样收束

P121—P124 回顾 11 月 18 日 Gemini 4 Neon 发布以来 9 天内 Antigravity 几乎天天有大更新（Progress Checklist、MCP Apps、WebMCP、插件市场），感慨生态进展并告别读者。

## 失败、限制与不宜照搬处

- 锚点精确修正：P100 原文完整句子为 `/generative_ui 是模型临时写出来的一次性小组件，运行在 Sandbox 里，所有逻辑都在前端执行，适合画原理演示图；MCP Apps 背后连着真实的 MCP 服务器，可以访问你的代码库、数据库或线上工单，用户在界面里的每一次点击，都能触发一次真实的 tools/call 调用。`
- 工程成果必须拆分归因：九份最终“电影级”成片依赖 Apple M3 Max 128GB、本机 Blender 5.2.1 LTS 预演渲染与火山方舟 Seedance 2.5 视频重绘 + ffmpeg 合成，不能写成 Gemini 4 Neon 单模型输出；作者也坦承 Three.js v1 原型很 low、v2 截图查出 5 个穿模/反光缺陷。
- 额度重置属个人账号体验：P20“用了不到 10% 就重置”仅是作者当前窗口观察，不可当成永久或所有账号权益。
- 本轮互动快照：阅读 16274、赞 43、老赞 127、转发 556、收藏 119、评论 54（n=3 之中位数 1.00×，不构成日常基线或传播因果）。

## 可迁移写法与自己的待测方向

- 可迁移动作：写多轮工程迭代时，故意保留丑陋的 v1 截图和 v2 截图找出的具体 5 条视觉/着色器 bug 清单，并在浏览器实时渲染到达质感天花板时，用“3×2 对比图”交代切入 Blender + 视频模型增强的接力链路；介绍平台新特性时，用真实终端跑 `validate` 拿回一条具体字节超限告警当证据。
- **待实操**：面向使用多 Agent 工程工具构建 3D 可视化或自定义插件的开发者，以自己新建的 1 个 2 模块 Three.js 场景（设明确 3 项镜头与穿模检查点）和 1 个最小本地 `plugin.json` 示例包为输入。第一步按 `/plan` → `/swarm`（含独立验收员截图检查）跑两轮并记录控制台报错与每轮修复耗时，同时用 `agy plugin validate --strict` 校验插件包字节与清单格式。观察并行分工是否真能隔离穿模故障、两轮迭代总耗时与 Token 消耗及校验命令的实际报错定位效果。需保留各轮源码 commit、截图、终端输出与耗时日志，未验证本账号读者效果。

## 相关页面

- [[topics/沉默王二文章写法拆解]] · [[topics/AI写作案例库]] · [[sources/公众号定位与写作风格规范]]
