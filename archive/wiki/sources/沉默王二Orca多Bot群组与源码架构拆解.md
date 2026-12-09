---
title: 沉默王二Orca多Bot群组与源码架构拆解
type: source
tags: [公众号, 对标拆解, 沉默王二, Orca, 多Agent协作, 源码分析]
status: 稳定
sources: ["raw/article/chenmowanger/雷达-2026-12-08/又一个 Agent 工作台火了：统一管理 Antigravity、Codex，DeepSeek Harness 也能接入。-70ac766f92.md"]
created: 2026-12-08
updated: 2026-12-08
---

# 沉默王二Orca多Bot群组与源码架构拆解

## 主问题与证据身份

- 原题《又一个 Agent 工作台火了：统一管理 Antigravity、Codex，DeepSeek Harness 也能接入。》，raw 署名为“沉默王二”，账号沉默王二（`gh_f0ee5948865f`），发布时间 `2026-12-07 15:04`，[微信原文](https://mp.weixin.qq.com/s?__biz=MzIxNzQwNjM3NA%3D%3D&mid=2247552550&idx=1&sn=6a09f3d944c6cfb31d5efe53e624698b)。核对原链接、原题与正文，为作者实测开源多 Agent 协同工作台 `Orca`（Bot 群组自动做一分钟项目口播视频＋源码底层协议与持久化拆解），独立新建 source 页。
- 实际阅读范围：通读 raw 全部可提取正文文字；正文含 14 张图片（均无 `alt` 描述）及 1 条一分钟视频成片，**全部图片与内嵌视频均未核看/核听**，未运行 `Orca` 或自行翻阅其 GitHub 仓库源码。
- 读者：同时订阅/使用多种编程与创作 Agent（Antigravity、Codex、Claude Code、DeepSeek Harness、Pi 等），频繁在窗口间当“传话筒”的开发者。主问题：跨 Agent 工作台 `Orca` 如何在不另买订阅的前提下用 Bot 群组跑通多模型协同生产，其兼容 30+ Agent 与重启不断线的底层架构是怎么实现的？
- 主分类：实操测评；主研究对象：`Orca`（运行载体含 `Antigravity` / `Gemini 4 Neon`、`Codex` / `GPT-6.2 Astra`、`Pi` / `DeepSeek-V4.1-Flash-1017`）。
- 逐项证据身份：
  - **作者亲测自述**（14 图与 1 视频均未核看/核听）：①在 Orca 新建 4 个 Bot（二哥视频创作/生成文稿/视频生成跑 Antigravity `Gemini 4 Neon`，图片生成跑 Codex `GPT-6.2 Astra`）拉入“视频创作”群组；②1 句提示词派发给 `https://github.com/hypit-ai/hypit` 做 1 分钟口播视频，观察群内自动派任务、写口播稿、生像素风图传 CDN、做封面并交 Gemini 视频 Skill 出预览，再用 Orca 内置浏览器分屏预览；③临时新建第 5 个 Bot（Pi Agent + `DeepSeek-V4.1-Flash-1017` 跑固定出片步骤）直接拉进已有群组并 `@出片 出片吧`，自称“零干预零抽卡就一句提示词”。
  - **源码与官方文档拆解**（基于作者自行翻阅源码与文档，未在本库独立验证）：GitHub 16 万 Star；支持 Win/macOS/Linux/iOS/Android；自动识别 30+ Agent；不另外收订阅；底部状态栏看各 Agent 剩余额度与重置倒计时；`Steer`/`Rewind`/`/fork`/`/btw`；每并行任务独立 Git Worktree；内置浏览器 Design Mode；`orca serve` 远程组网运行；后端适配层 `src/main/acp/`、`src/main/native-chat/` 含 `antigravity-dialect`、`dsh-dialect`（`dsh --profile acp`）、`kimi-dialect` 及兜底 `node-pty` 伪终端；Bot 文件夹存 `SOUL.md` 与 `MEMORY.md`，群聊状态与派发存在本地 SQLite。

## 标题与开头

标题“又一个 Agent 工作台火了：统一管理 Antigravity、Codex，DeepSeek Harness 也能接入。”用“火了 + 三大热门工具统一管理”直接命中多 Agent 切换痛点。开头先用一句“我发现很多小伙伴都在寻找这样一个 Agent 工作台…”拉共鸣，甩出 Orca“GitHub 16 万 Star＋全端支持”定位，随后马上先放 1 分钟零抽卡视频成品和清爽界面截图，把“能不能真干活”立在最前面。

标题兑现情况：正文实操了 Antigravity＋Codex＋Pi 群组协作，并在功能/源码章列出 DeepSeek Harness（`dsh --profile acp`）等 30+ Agent 接入方式，但 DeepSeek Harness 本身在作者演示的 5 个 Bot 群组里并未实际跑单（Pi 用的是 DeepSeek-V4.1-Flash-1017，非 DeepSeek Harness 客户端），需注意区分“实测接入了哪些”和“源码支持哪些”。

## 结构推进

多 Agent 需求痛点＋1 分钟视频先导 → 01、Orca 的 Bot 群组（4 Bot 分工＋公开提示词＋群内自动流转＋内置浏览器分屏预览＋中途拉第 5 个 Pi 出片 Bot 进群＋坦白缺 Claude Code 虚拟机与暂不支持 Grok 两点） → 02、Orca 的核心功能（不收二次套餐、30+ Agent、额度倒计时、GUI/终端双向无缝切换、Git Worktree 隔离、Design Mode、远程 `orca serve`） → 03、Orca 的底层原理（`src/main/acp/` + `dialect` 适配器 vs `node-pty` 伪终端、`SOUL.md`/`MEMORY.md`＋本地 SQLite 群聊存储） → ending（不当“传话筒”的体验总结）。结构遵循“先看成品 → 亲手群组演练 → 盘点核心特性 → 翻源码看原理”，极符合技术博主胃口。

## 案例、解释与观察

| 材料与步骤 | 逐项证据身份 | 输入、操作与观察 | 限度与未核项 |
| --- | --- | --- | --- |
| 1. 4+1 Bot 视频创作群组 | 作者亲测自述（图与视频未核） | 贴出完整群组指令：让 @二哥视频创作 统筹 @生成文稿 @图片生成 @视频生成 为 `hypit-ai/hypit` 做 1 分钟口播；中途新增 Pi（DeepSeek-V4.1-Flash-1017）@出片；报告“零干预零抽卡”并在内置浏览器分屏预览 | 未披露全流程耗时分钟数、各个 Agent Token 消耗及中间是否出现审批卡点；坦白 Claude Code 因跑虚拟机隔离、Orca 暂不支持 Grok 未能入群 |
| 2. 核心功能梳理 | 官方文档＋作者测试（2 图未核） | 30+ Agent 识别、不重收费、额度监控、GUI/终端互通、`Steer`/`Rewind`/`/fork`/`/btw`、Git Worktree 隔离、Design Mode、`orca serve` | 仅地址校验图展示了 GUI/终端同显，Design Mode、Git Worktree 并发及远程 `orca serve` 未见作者逐一实跑故障测试 |
| 3. 底层架构拆解 | 作者翻源码解读（2 架构图未核） | `src/main/acp/` & `src/main/native-chat/` 中各 `dialect` 取结构化消息/审批并落盘（重启可续）；无适配器走 `node-pty`；Bot 人设/记忆分存 `SOUL.md`/`MEMORY.md`＋群记录存本地 SQLite | 未列出所看源码具体 commit/版本号，Star 数 `16 万` 为作者口述未核仓库实时数据 |

商业披露：Orca 为 GitHub 开源工作台工具，全文围绕开源使用体验与源码拆解展开，**无优惠码、收费套餐导流或合作声明**，商业合作状态记为未知（无广告）。

## 原文定位锚点

- `先创建四个 bot，基本上也是我制作视频的一个工作流，分别是总体规划的一个 bot、生图的一个 bot、写稿子的一个 bot、生成视频的一个 bot。`（第 01 节多 Bot 群组任务拆解与角色分工）
- `Orca 能自动识别并一键启动的 Agent 超过 30 种。除了我前面用到的 Antigravity、Codex 和 Pi，还有 Claude Code、DeepSeek Harness、OpenCode、Qoder CLI、Gemini CLI、Qwen Code、Kimi、MiniMax、MiMo Code 等。`（第 02 节明确列出支持自动识别的 CLI/Agent 范围）
- `Orca 在后端加了一层统一的会话适配层，代码主要在 src/main/acp/ 和 src/main/native-chat/ 两个目录里。`（第 03 节深入源码目录的底层解释依据）

## 结尾怎样收束

在“ending”小节切回读者最痛的工作场景——“以前写稿切 Antigravity、作图切 Codex，我这个当老板的反而成了‘传话筒’”，用“只做调度这一件事、不用来回切窗口很爽”轻快收尾，不硬塞大道理。

## 失败、限制与不宜照搬处

- **入群限制与环境缺口**：作者坦承两个限制——Claude Code 放在虚拟机隔离环境没能接进群；Orca 当时还不支持 Grok Bot。另外，虽说“零干预零抽卡”，但未给出这 1 分钟视频从发指令到出片耗时几分钟、是否遇到过权限弹窗或 CDN 上传失败。
- **支持列表 ≠ 全部实测**：30+ Agent 清单、Design Mode 与 `orca serve` 远程组网等主要源自文档和源码阅读，实际仅在视频群组中跑了 Antigravity、Codex、Pi 三家以及地址校验终端同步图，不能外推为 30 个适配器全部零 bug。
- **传播样本口径**：本篇采集快照阅读 `10939`、赞 `47`、在看 `147`、转发 `675`、收藏 `136`、评论 `42`（单篇基准 `1.0×`），仅作单次快照记录。

## 可迁移写法与自己的待测方向

- 可迁移动作：①写“多 Agent 工具工作台”测评时，先按真实内容生产流建一组角色明确、跨工具的群（如 Antigravity 统筹文稿＋Codex 出图＋Pi 跑固定脚本）演示“群内派单自动完结”；②评测软件不止步于 UI 截图，而是顺手翻 `src/main/...` 讲清楚 `dialect` 结构化协议 vs `node-pty` 伪终端、本地 `SOUL.md`/`MEMORY.md`/SQLite 持久化原理，技术说服力瞬间拉开差距；③诚实写出“为什么另外两个主力 Bot 没接进来”（虚拟机隔离、暂不支持）。
- **待实操**：面向同时使用多款 CLI/GUI Agent 的开发者，以 1 个含 2 个独立小任务的隔离本地仓库（如“生成 1 份数据报表脚本＋1 份配套单元测试”）为输入，在 `Orca` 中配置 2 个不同底层 Agent（如 Antigravity + Codex/DeepSeek CLI）开启并行 Worktree 与群聊派单各跑 1 轮。第一步先检查各自适配器状态、审批弹窗拦截与额度监控读数准确性，观察 Worktree 合并是否冲突、软件重启后未完成会话能否续接及实际总耗时；留存任务日志、git worktree 列表与重启恢复录屏；尚未执行，未验证本账号读者效果。

## 相关页面

- [[topics/沉默王二文章写法拆解]] · [[topics/AI写作案例库]] · [[sources/沉默王二Harness插件任务与终端验收文章拆解]]
