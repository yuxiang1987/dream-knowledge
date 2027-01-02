# 日志

只保留当月记录，每条一两行。上个月的记录移到 `archive/log/YYYY-MM.md`；2026-12-09 之前的完整历史在 `archive/wiki/log.md`。

## [2027-01-02] maintenance | 新增冷档案搜索隔离 .rgignore 与本地索引检索脚本 search_kb.py

- 新增 `.rgignore`（并加入 `.gitignore` 追踪）屏蔽 `raw/`、`archive/`、`output/`、`assert/`、`.obsidian/` 的默认全文检索。
- 新增 `scripts/search_kb.py` 及单测 `scripts/test_search_kb.py`，支持对 `archive/` 与 `raw/` 的增量索引、HTML 清洗与摘要按需检索。

## [2027-01-02] skill | 晴蓝手记三级标题新增蓝色方块点前缀

- 同步 `dream-skills`（`06cb456`）：在 `md-wechat-layout` 的晴蓝手记主题（`blue-journal.mjs`）三级标题前新增 8px×8px `#46b7ff` 实心蓝色方块点（微信防过滤内联写法），更新参考文档与回归测试。
- 同步工作区副本 `.agents/skills/md-wechat-layout/` 并重新生成 `scripts/installed_skills.json`。

## [2027-01-02] skill | 删除创意动画开头技能 gzh-svg-intro 并解耦排版前置流程

- 同步 `dream-skills`（`8cc1915`）：删除 `gzh-svg-intro` 技能目录及 README/测试引用，移除 `md-wechat-layout/SKILL.md` 中强依赖 `gzh-svg-intro` 的三方案分镜前置流程（恢复默认品牌 GIF 排版）。
- 删除工作区副本 `gzh-svg-intro`，更新 `README.md` 并重新生成 `scripts/installed_skills.json`。

## [2026-12-31] maintenance | 知识库瘦身 P2+P3：清理 output 调试目录、avi 视频并归档一次性脚本

- 删除根目录 3 个 `.avi` 视频（约 234 MB）及 `output/` 下 5 个历史调试与雷达产物目录（含 ai-wechat-methodology），更新 `.gitignore`。
- 将 `scripts/` 中 26 个早期像素片头与对标一次性脚本/测试移至 `archive/scripts/`，保留 7 个常驻维护文件。

## [2026-12-31] skill | 知识库瘦身 P1：压缩三核心技能并删除选题/拆解技能与对应记忆页

- 同步 `dream-skills`（`0b95b43`）：删除 `gzh-topic-planning`、`gzh-benchmark-deconstruct`，将 `wechat-article-writing`、`md-wechat-layout`、`gzh-final-check` 主文件压缩至 12 KB 内并下沉细则至 `references/`。
- 删除常驻记忆页选题池与对标账号，重构 `scripts/installed_skills.json` 排除 `node_modules/` 哈希。

## [2026-12-31] maintenance | 知识库瘦身 P0：清理垃圾缓存、过期热点并归档 12 月日志

- 删除根目录 7 个误重定向垃圾文件与 `optix7cache.db`；清理 `.local/` 历史缓存与调试文件（保留 `.local/tikhub.json`）。
- 清理选题池中 11 条已过期 12 月热点，将 `memory/log.md` 历史记录归档至 `archive/log/2026-12.md`。
