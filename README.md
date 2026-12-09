# 程序员梦哥公众号工作区

结构是「薄记忆 + 冷档案」：Skill 管怎么做，`memory/` 管我们的状态，`archive/` 平时不读。维护规范见 `AGENTS.md`。

## 目录

| 目录 | 内容 | 谁改 |
| --- | --- | --- |
| `memory/` | 账号现状、已发文章、偏好与禁区、选题池、对标账号、当月日志；每次对话先读 | AI 维护，人拍板 |
| `archive/` | 旧 wiki（对标拆解、案例库、写法库、旧索引和旧日志）、旧模板、一次性脚本；平时不读，按需搜索 | 只移动不删除 |
| `raw/` | 原始资料，只读（视频素材只存本地，不进 Git） | 人放进去 |
| `scripts/` | 体检脚本、每月体检说明、安装清单 | 人 + AI |
| `AGENTS.md` | 维护规范 | 人 + AI |

## 用法

**提问**：直接问。AI 先读 `memory/`，需要旧资料时再去 `archive/` 搜索，带来源回答。

**体检**：运行 `python scripts/wiki_lint.py`，检查记忆层和 Skill 的体积上限与链接。每月体检按 `scripts/monthly_checkup.md` 做，可用 `/schedule` 每月触发。

脚本输出为 UTF-8。在 Windows PowerShell 5.1 里如果看到乱码，先执行 `chcp 65001` 再运行。

## TikHub 本机凭据

公众号采集脚本 `scripts/download_benchmark_articles.py` 的凭据读取顺序为：显式 `--key-file`、`TIKHUB_API_KEY` 环境变量、本仓库 `.local/tikhub.json`。本机配置使用 JSON 对象，字段名为 `api_key`，值为用户自己的令牌。

`.local/tikhub.json` 仅保存在当前电脑，已加入 Git 忽略，禁止提交或在日志中记录令牌。后续在本知识库调用 TikHub 时，可复用脚本中的 `read_key()`；换电脑需要重新配置。可用 `git check-ignore .local/tikhub.json` 检查忽略规则。采集脚本默认目标是路人甲账号，不要用它的默认下载命令采集其他账号。

## 在 Obsidian 里看

把本目录作为仓库（vault）打开。旧 wiki 的双链和图谱在 `archive/wiki/` 里照常可用，入口是 `archive/wiki/index.md`。

## 工作空间公众号技能

项目级技能安装在 `.agents/skills/`，来源为 https://github.com/yuxiang1987/dream-skills，各技能独立版本与全文件哈希见 `scripts/installed_skills.json`。

- `wechat-article-writing`：公众号案例策划、正文写作和改稿。
- `gzh-final-check`：最终定稿检查。
- `gzh-webchat-cover`：公众号横版封面。
- `gzh-svg-intro`：公众号纯内嵌 SVG+SMIL 开头动画（1246×220，8秒循环，零 text/image/script/defs），输出可一键复制粘贴到公众号后台的预览页，也可通过 `--intro-svg` 传给 `md-wechat-layout` 替换默认 GIF。
- `md-wechat-layout`：Markdown 转微信公众号富文本排版；首次使用前在技能目录运行 `npm ci` 安装依赖。
- `gzh-topic-planning`：选题编辑，六类来源＋八类切入点，至多3候选推荐1个。
- `gzh-benchmark-deconstruct`：对标文章拆解，写入 `archive/wiki/`，只在用户点名时使用。
- `gzh-benchmark-radar`：对标雷达，采集原文、算阅读基线、聚同题事件，更新 `memory/选题池.md`，不自动深拆；每日 9:30 由 Orca 自动化 `对标雷达每日9:30` 调用。

这些目录是工作空间安装副本，技能源码仍由 dream-skills 仓库维护。可通过 `$技能名` 调用。

## 注意

已移除工作区安装的 `wechat-viral-topic`，改用自有 `gzh-topic-planning`（公众号选题编辑）：从六类来源搜集线索，结合账号历史比较至多3个候选，推荐一个最小实测任务；不承诺爆款，不套用H5规则或统一评分门槛。技能源码与同步记录见 `scripts/installed_skills.json`；流水线S1使用新技能，正式标题交由 `wechat-article-writing`。

这个文件夹现在专门用作知识库，不建议再往里放无关代码项目，否则 `AGENTS.md` 的维护规范会跟着生效。
