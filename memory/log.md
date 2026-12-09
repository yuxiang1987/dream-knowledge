# 日志

只保留当月记录，每条一两行。上个月的记录移到 `archive/log/YYYY-MM.md`；2026-12-09 之前的完整历史在 `archive/wiki/log.md`。

## [2026-12-09] refactor | 知识库改为「薄记忆 + 冷档案」

- 原 `wiki/`、`templates/` 整体移到 `archive/`；23 个一次性脚本移到 `archive/scripts/`（21 个写死 wiki 路径，2 个重构前就已失败的历史产物测试）；新建 `memory/` 五个状态文件；视频素材加入 Git 忽略。
- `AGENTS.md` 改为先读 memory、规则准入和体积上限；`wiki_lint.py` 改为检查记忆层和 Skill 体积；新增 `scripts/monthly_checkup.md`。
- 4 个 Skill 适配新结构并同步 dream-skills（`e89828a`）：雷达不再自动深拆，只更新选题池。
