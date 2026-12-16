---
title: 沉默王二DeepSeekV4.1Flash1214ComputerUse与许愿编程实测文章拆解
type: source
tags: [公众号, 对标拆解, 沉默王二, DeepSeekV4.1Flash1214, ComputerUse, DeepSeekHarness]
status: 稳定
sources: ["raw/article/chenmowanger/雷达-2026-12-16/DeepSeek V4.1 Flash 1214 来了，Computer Use 给我用爽了。-c9f584621c.md"]
created: 2026-12-16
updated: 2026-12-16
---

# 沉默王二DeepSeekV4.1Flash1214ComputerUse与许愿编程实测文章拆解

## 主问题与证据身份

- 原题《DeepSeek V4.1 Flash 1214 来了，Computer Use 给我用爽了。》，raw 署名“沉默王二”，账号沉默王二（`gh_f0ee5948865f`），发布时间 `2026-12-15 14:13`，[微信原文](https://mp.weixin.qq.com/s?__biz=MzIxNzQwNjM3NA%3D%3D&mid=2247552855&idx=1&sn=7dd6f9b87822862dc17bf08fa58805e3)。核对原链接、原题与正文，为作者实测前晚刚升级的 `DeepSeek-V4.1-Flash-1214`（重点测 `DeepSeek Harness` 自动电脑操作 Computer Use 跨软件控 Codex/Chrome/Blender/Playwright 自动化测试，以及许愿式游戏/GLSL 编程）并解读官方跑分与 `RSI`（递归自我改进）数据的首发实测，独立新建 source 页。
- 实际阅读范围：通读 raw 全部可提取正文文字及 4 段提示词代码块（约 4731 字）；正文含 27 张图片（含 6 张 GIF，均无 `alt`）与 2 段内嵌视频，**全部 27 张图片/GIF 与 2 段视频及音频均未核看/核听**，未运行 `DeepSeek Harness` 或求职派网站。
- 读者：想了解 `DeepSeek-V4.1-Flash-1214` 升级点、特别是 `Computer Use` 到底能不能真的接管电脑帮干活（又会遇到什么坑）的开发者。主问题：`DeepSeek-V4.1-Flash-1214` 的 `Computer Use` 在实际跨软件协同与浏览器自动化中好不好用、跑分与速度省了多少、所谓的 `RSI` 自我改进又到了哪一步？
- 主分类：实操测评；主研究对象：`DeepSeek-V4.1-Flash-1214`（搭配 `DeepSeek Harness` 桌面端）。
- 逐项证据身份：
  - **作者亲测 Computer Use 四连环与两项许愿式编程**（图/GIF/视频未核、作者亲测）：
    1. *Computer Use 控 Codex（GPT-6.3 Astra）做鹈鹕骑车游戏*：在 Harness 插件打开「自动电脑操作」并开系统辅助功能＋屏幕录制权限；输入 10 分钟限时提示词，DS Harness 自动加工细节发给 Codex，期间**诚实指出“有时候它会和我抢鼠标”**。
    2. *Computer Use 控 Chrome 录入 DeepSeek 招聘进自研「求职派」*：让 DS Harness 找 Codex 问后台账号再操作 Chrome，**暴露显著缺陷：连上 Chrome 很快关窗再重连**；作者人工用提示词干预后完成 4 岗位录入，次日逐条核对链接均有效（且其中招聘岗位提到 `RSI` 顺势引出第 4 节）。
    3. *控 Blender 复刻阿房宫*：查史料（含考古队台基淤泥）写 Python 脚本调 Blender 同工程建两场景。
    4. *自动化验收鹈鹕骑车游戏*：让 Harness 访问页面玩 30 秒并带声录屏＋跑 `23 项` 功能测试全过；作者扒源码发现其用 `Playwright` 发按键、读鹈鹕高度/障碍距离，并把 Web Audio 分一路给 `MediaRecorder` 合成 MP4。
    5. *许愿式编程对照与 GLSL*：用同一句话提示词做《暴力摩托》对比 `GPT-6.3 Astra`（承认“和 GPT-6.3 Astra 的差距还挺大”，但比自己之前测的倒着跑已大进步）；做《指环王》360° `Three.js + 自定义 GLSL shader` 至尊魔戒（按住鼠标从 24°C 升温显铭文）。
  - **官方跑分与 RSI 自我改进转述**（引用 DeepSeek 官方发布图与日志，未独立核实）：`OSWorld V2.1` 无网 82 题子集 `74.9 → 83.3`；`Terminal-Bench 4.1`（在 Claude Code 里跑）`39.2 → 61.1`（接近 GPT-6.2 Sol 61.5）；Low 档耗时约 `14m` 超过 `1017` Max 档 `48m`（靠并行工具调用省时）；`Internal-RSI-Infra-Bench` `41.5% → 48.1%`；`Internal-Ascend-Kernel-Bench`（昇腾 950DT 算子）解决率 `50.0% → 65.3%`、加速比 `3.57×`。

## 标题与开头

标题“DeepSeek V4.1 Flash 1214 来了，Computer Use 给我用爽了。”直给版本号＋核心卖点。开头不拖泥带水，两句话点明昨晚由 1017 升级为 1214，立刻丢出三样重货预览（Harness 控 Codex 做鹈鹕游戏视频、Blender 阿房宫、空中花园复刻）与四条“省流”，再逐节展开。

标题兑现情况：既有 4 个场景的 `Computer Use` 真实操作细节、抢鼠标与反复关 Chrome 的缺陷记录，又扒了 Playwright+MediaRecorder 测试脚本原理和官方 `RSI` 跑分细节，收尾也坦承“离 Codex 仍有很大差距但已达可用状态”，分寸稳健。

## 结构推进

昨晚更新声明＋3 成果预告＋4 条省流 → `01 Computer Use 实测`（权限说明 → 控 Codex 抢鼠标 → 控 Chrome 关窗重连 bug 与人工干预录入 4 岗位 → 引出求职派岗位里的 RSI 伏笔 → 控 Blender → Playwright+MediaRecorder 自动验收） → `02 许愿式编程`（暴力摩托对比 6.3 Astra 承认差距＋GLSL 至尊魔戒扒 shader 源码） → `03 跑分`（拆解 OSWorld 无网子集星号与 Claude Code 跑分宿主注解＋Low 档 14m 反超 Max 48m） → `04 RSI 自我改进`（接回前文招聘岗位，解释昇腾 950DT 算子 3.57×） → `ending`（附 @stevibe 3D 游乐园岛提示词）。

## 案例、解释与观察

| 材料与步骤 | 逐项证据身份 | 输入、操作与观察 | 限度与未核项 |
| --- | --- | --- | --- |
| 1. Harness Computer Use 4 场景 | 作者亲测（部分公开提示词，图/视频未核） | 测出权限要求（辅助功能+录屏）、抢鼠标、反复关 Chrome 须提示干预、Playwright+MediaRecorder 自动测录 | 未列 4 项任务各自耗时分钟、Token 耗量与 API 费用；Chrome 录入后台属作者自建求职派 |
| 2. 暴力摩托＋GLSL 魔戒 | 作者亲测（图未核） | 同提示词对比 6.3 Astra 诚实承认“差距还挺大”；扒源码讲清 Canvas 铭文+法线刻痕 shader | 《暴力摩托》和魔戒均未展示多轮修改记录或帧率数据 |
| 3. OSWorld/TB4.1/RSI 跑分 | 官方图与日志转述 | 细心拆出 `OSWorld` 无网 82 题星号与 `Terminal-Bench` 跑在 Claude Code 的限定条件 | 全属官方公布数据，未独立验证 |

商业披露：文中“求职派”为作者自建待开源项目（提到免费含测试支付、可找作者要邀请码）；对 `DeepSeek` 及 `DeepSeek Harness` **未披露任何付费合作、广告费或推广返佣**，商业合作状态记为未知。

## 原文定位锚点

- `但我发现一个问题，它连上 Chrome 之后，很快就会把窗口关掉，然后再重新请求控制 Chrome。这一块做得还不够好。`（直接暴露新版本 Computer Use 的真实工程 Bug）
- `我翻了一下录屏脚本，DeepSeek Harness 是用 Playwright 直接发送按键的，还能直接读取鹈鹕的高度，以及前方障碍物的距离。我还专门看了下它是怎么录音的。游戏用 Web Audio 播放音乐和音效，录屏脚本在游戏的声音输出上多接了一路，交给 MediaRecorder 录下来，最后再和画面合成 MP4。`（扒开测试脚本看穿 AI 如何自动“边玩边录带声视频”）
- `还有个细节，1214 的 Coding Agent 分数是在 Claude Code 里跑出来的。同一个模型放进不同的 Harness，分数可能会差不少。`（读官方跑分时主动挑明 Harness 宿主差异对分数的影响）
- `整体来说，这次 DeepSeek-V4.1-Flash-1214 确实加强了很多，尤其是 Computer Use，DeepSeek Harness 确实已经达到了可用的状态，虽然离 Codex 有很大差距。`（结尾落回克制结论：可用、惊喜，但承认与 Codex 差距）

## 结尾怎样收束

肯定 1214 进步与 Harness `Computer Use` 跨过可用线，保留“离 Codex 仍有很大差距”的边界，最后贴出一条 `@stevibe` 的 3D 热带岛屿乐园提示词供读者实操。

## 失败、限制与不宜照搬处

- **注意 Anchor 核对提示**：本篇 Chrome 操控实测暴露了“抢鼠标”和“连接 Chrome 后很快自动关窗再重连”的真实稳定性问题，涉及浏览器后台操作时不宜无人值守放任，需人工提示干预或加紧约束。
- **未报费用与单任务耗时**：全文未记录跑这几项 Computer Use 与 GLSL 任务花了多少 Token 和人民币（特别是控制 Chrome 截图循环通常较吃视觉 Token）。
- **传播与媒体边界**：本轮统计快照阅读 `11670`（刚好位于沉默王二本批 3 篇中位数）、点赞 `27`、分享 `365`、评论 `35`（含系统推荐不作因果判断）；27 图/GIF 与 2 视频均未核看/核听。

## 可迁移写法与自己的待测方向

- 可迁移动作：①用“埋伏笔—收伏笔”串起工具实测和行业深度概念（测试控浏览器录招聘信息，正好在岗位职责里读到 `RSI` 招聘需求，顺水推舟拆官方 `RSI` 跑分表）；②读官方跑分表一定要放大看角标星号（无网 82 题、在 Claude Code 里跑分），这是普通水文绝对不会写的细节。
- **待实操**：面向想用国产模型低成本跑桌面/浏览器自动化的开发者，在隔离测试环境启用 `DeepSeek Harness` 的「自动电脑操作」接 `DeepSeek-V4.1-Flash-1214`，跑 1 项 5 分钟以内带浏览器的页面表单填写＋Playwright 自动验收小任务；记录是否仍出现关窗重连、抢鼠标频率、总耗时及视觉截图消耗的 Token 费用，并与 `Low` 档对比耗时差；尚未执行，未验证本账号读者效果。

## 相关页面

- [[topics/沉默王二文章写法拆解]] · [[topics/AI写作案例库]] · [[sources/卡尔OpenAISkydive实时桌面操控与遥控器联动实测文章拆解]] · [[sources/沉默王二Codex6.3Astra持久模式与极简规则六招实测文章拆解]]
