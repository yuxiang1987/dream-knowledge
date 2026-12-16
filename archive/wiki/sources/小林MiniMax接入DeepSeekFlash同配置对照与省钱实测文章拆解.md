---
title: 小林MiniMax接入DeepSeekFlash同配置对照与省钱实测文章拆解
type: source
tags: [公众号, 对标拆解, 小林coding, MiniMax, DeepSeekV4.1Flash, 成本对比]
status: 稳定
sources: ["raw/article/小林coding/雷达-2026-12-16/离谱，MiniMax接入DeepSeek，竟然还比DS官方便宜一半！-0f8dc654d1.md"]
created: 2026-12-16
updated: 2026-12-16
---

# 小林MiniMax接入DeepSeekFlash同配置对照与省钱实测文章拆解

## 主问题与证据身份

- 原题《离谱，MiniMax接入DeepSeek，竟然还比DS官方便宜一半！》，raw 署名“小林coding”，账号小林coding（`gh_fc46cf2353fc`），发布时间 `2026-12-14 09:53`，[微信原文](https://mp.weixin.qq.com/s?__biz=MzUxODAzNDg4NQ%3D%3D&mid=2247567244&idx=1&sn=4f4b44699de8ba69ef867d5121e37d0c)。核对原链接、原题与正文，为作者实测 `MiniMax` 将开源 `DeepSeek-V4.1-Flash` 自部署接入 `M Plan` 后，与 `DeepSeek` 官方 `DeepSeek Harness` 在相同闲时窗口跑 3 项重任务并核算 Token 吞吐、耗时与实扣账单的对照评测，独立新建 source 页。
- 实际阅读范围：通读 raw 全部可提取正文文字及 3 段完整提示词代码块（约 3915 字）；正文含 28 张图片（含 6 张 GIF，均无 `alt`）与 2 段内嵌视频，**全部 28 张图片/GIF 与 2 段视频均未核看**，未查证 `MiniMax` 或 `DeepSeek` 后台账单原图。
- 读者：使用 `M4` 嫌贵、或原本另充 `DeepSeek API` 做高频编程的开发者。主问题：`MiniMax` 自部署接入 `DeepSeek-V4.1-Flash` 后，真实生成质量、速度和 `DeepSeek` 官方比有没有缩水，折算单价到底有没有便宜一半？
- 主分类：实操测评；主研究对象：`MiniMax` 自部署 `DeepSeek Flash`（`M Plan Build` 档）vs `DeepSeek` 官方 `DeepSeek-V4.1-Flash`。
- 逐项证据身份：
  - **技术底层与套餐规则转述**（MiniMax 官方公告/技术介绍，未独立核实）：将开源 `DeepSeek-V4.1-Flash` 部署在自家集群，基于 `DeepInfer` 自研 `Dynamic Verify`（声称 Prefill 吞吐 `+5%`、Decode `+15%`）；纳入 `M Plan` 全档位、闲时同享五折、不占 5 小时额度，搭配 `M4` 官方数据称可省 `72%` Token 成本。
  - **三道题同配置（Max 推理＋周末闲时）对照实测**（作者亲测，图/GIF/视频未核；注：客户端分别为 `MiniMax Code` 与 `DeepSeek Harness`）：
    1. *SVG 动物骑单车（禁用 Skill）*：DS 官方 `15m31s / 257 tok/s`（站起来蹬车但缺向前冲动感）；MiniMax `18m01s / 221 tok/s / 98% 缓存`（脚不太踩踏板但动感足且带倍速切换，多出 2 分钟因无头浏览器多轮自检）。
    2. *Three.js 自动运转汽车工厂（禁用 Skill）*：DS 官方 `40m44s / 264 tok/s / 79M Token`；MiniMax `33m53s / 220 tok/s / 99% 缓存 / 41.4M Token`（从光底盘拼装工序更细，且快近 7 分钟、省近一半 Token）。
    3. *联网整理《流浪地球 3》做 PPT＋Excel*：均成重工业科幻风＋9 工作表深色终端风；DS 官方 `17m22s / 286 tok/s / 30.5M`；MiniMax `31m58s / 226 tok/s / 99% / 30.6M`，**深挖日志发现慢 14 分钟原因**：本机未装 `LibreOffice`，`MiniMax Code` 绕路调 macOS `Keynote`/`Numbers` 导出校验，而 `DeepSeek Harness` 自带 `LibreOffice`。
  - **总账单折算**（作者按周末闲时五折计算）：MiniMax `M Plan Build`（469 元/月≈109 元/周），5h 限额 0%、周额度掉 `2%`、烧 `91.26M` 折合约 `2.2 元`；DS 官方烧 `121.34M` 实扣 `6.23 元`（按每亿 Token 单价 DS 官方 `5.13 元` vs MiniMax 约 `2.4 元`，便宜约 `53%`；按三题总花销 `2.2 vs 6.23`，便宜约 `65%`）。

## 标题与开头

标题用“离谱”和反常识“MiniMax 接入 DeepSeek 竟然还比 DS 官方便宜一半！”制造强钩子。开头借用前文《M4 额度烧得太快》的真实读者反馈做铺垫，先亮出不是调官方 API 而是自家集群部署+投机解码降本的逻辑，再明确用两套问题直入实测：“速度跟不跟得上 200 tok/s、效果有没有缩水”。

标题兑现情况：不仅实测了速度和效果，还把“便宜一半”拆成了按单价（53%）和按任务总开销（65%）两笔明账，甚至连耗时反常的本机软件环境原因都查清了，兑现度很高。

## 结构推进

M4 烧额度痛点引出 `DeepSeek Flash` → 揭秘自部署与 `M Plan` 规则 → `01 动物骑车`（速度相当、自检解释） → `02 Three.js 汽车工厂`（工序、省 Token 与快 7 分钟） → `03 流浪地球 3 PPT+Excel`（拆解日志揭露本机缺 LibreOffice 致耗时翻倍真相） → `写在最后`（周额度 2% vs 6.23 元详细算账＋打破门户之见感慨）。

## 案例、解释与观察

| 材料与步骤 | 逐项证据身份 | 输入、操作与观察 | 限度与未核项 |
| --- | --- | --- | --- |
| 1. 动物骑车 SVG＋汽车工厂 3D＋流球 3 PPT/Excel | 作者同配置闲时实测（图片/视频未核） | 逐题记分秒级耗时、tok/s、缓存命中与 Token 耗量，用日志解释第 3 题多出 14 分钟系本机缺 LibreOffice | 测试跨了两个客户端宿主（`MiniMax Code` vs `DeepSeek Harness`），Agent 自检策略与上下文开销不同影响了总 Token |
| 2. 单价与周额度折算账单 | 作者按 Build 档（469 元/月）推算 | 91.26M（2% 周额度≈2.2 元）vs 121.34M（6.23 元），折算每亿 Token 2.4 vs 5.13 元 | 仅测周末闲时五折场景，未测高峰非闲时及较低订阅档（Plus/Starter）是否同比例划算，且 2% 周额度属界面百分比取整 |

商业披露：正文高度推荐 `MiniMax M Plan`（“目前最值得订阅的国产 AI 套餐之一”），**未见任何合作声明、优惠码或推广返利链接**，商业合作状态记为未知。

## 原文定位锚点

- `MiniMax 并不是直接调 DeepSeek 官方 API，而是把开源的 DeepSeek-V4.1-Flash 部署在了自家集群上，靠自己的 Infra 优化把推理成本压了下来。`（解释为什么第三方平台能比原厂更便宜的商业逻辑）
- `翻了下两边的执行记录才发现，其实两边都是用 Python 脚本生成的 PPT 和 Excel，差别出在做完后的版面自检上。MiniMax Code 检查发现我电脑没装 LibreOffice，只好绕路调起 macOS 本地的 Keynote 和 Numbers`（不满足于“耗时慢了”的表面数据，下钻日志找真因）
- `纯按每亿 Token 折算单价，DeepSeek 官方是 5.13 元，MiniMax M Plan 折合下来大概 2.4 元，便宜了约 53%，确实不到官方的一半。`（把标题“便宜一半”落实到按亿 Token 可复算的基准单价）
- `按一个月 30 天算，Build 档每周成本大概 109 元，用掉 2% 周额度，折合下来这三道题也就花了2.2元左右。`（同时给出按订阅周占比折算的实际开销）

## 结尾怎样收束

逐笔核清闲时五折下的三题总成本账（2.2 元 vs 6.23 元），讲清以前写代码切模型管 Key 的割裂痛点，评价“一个套餐装进 M4 + DeepSeek Flash”是最值国产套餐之一，落回“抱团取暖”。

## 失败、限制与不宜照搬处

- **周额度百分比取整与跨宿主偏差**：周额度显示 `2%` 存在四舍五入或阶梯取整误差（`1.5%` 到 `2.4%` 折合金额波动较大），且 `MiniMax Code` 与 `DeepSeek Harness` 本身的系统提示词和内置工具链（如 LibreOffice）不同，Token 省 30M 不能全归因于模型推理本身。
- **仅适用周末闲时与能吃满周额度的重度用户**：如果买 469 元/月但每周用不完额度，实际单亿 Token 成本会高于官方按量计费。
- **传播与媒体边界**：本轮统计快照阅读 `14798`（`1.17×` 小林本批中位数）、点赞 `20`、分享 `351`、评论 `28`（含系统推荐不作因果判断）；28 图/GIF 与 2 视频均未核看。

## 可迁移写法与自己的待测方向

- 可迁移动作：①测任何带“省钱/提速”卖点的平台，**必须把每道题的耗时、tok/s、总 Token 和最后账单四列齐，并下钻执行日志解释反常耗时**（如本机缺 LibreOffice 调 Keynote 拖慢 14 分钟）；②区分“每亿 Token 理论折算单价（-53%）”与“实际完成任务总花销（-65%）”两笔账，算得更扎实时读感极强。
- **待实操**：面向纠结“继续按量充 DeepSeek API 还是转套餐”的个人开发者，在同一客户端（如 `Claude Code` 或 `OpenCode`）分别配置 `MiniMax M Plan` 提供的 `DeepSeek Flash` 端点与官方 API，选 2 个标准编码小任务在工作日非闲时各跑 1 轮；记录首包延迟、生成速度、实际扣费/额度占比与缓存命中率，核实非闲时与同宿主下的真实性价比差；尚未执行，未验证本账号读者效果。

## 相关页面

- [[topics/小林coding文章写法拆解]] · [[topics/AI写作案例库]] · [[sources/小林星辰MaaS接入DeepSeekHarness省钱对照实测文章拆解]] · [[sources/小林IQuestQ1与GLM5.3及DeepSeek六场景对照实测文章拆解]]
