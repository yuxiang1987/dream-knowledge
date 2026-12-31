# 日志

只保留当月记录，每条一两行。上个月的记录移到 `archive/log/YYYY-MM.md`；2026-12-09 之前的完整历史在 `archive/wiki/log.md`。

## [2026-12-31] skill | 知识库瘦身 P1：压缩三核心技能并删除选题/拆解技能与对应记忆页

- 同步 `dream-skills`（`0b95b43`）：删除 `gzh-topic-planning`、`gzh-benchmark-deconstruct`，将 `wechat-article-writing`、`md-wechat-layout`、`gzh-final-check` 主文件压缩至 12 KB 内并下沉细则至 `references/`。
- 删除常驻记忆页选题池与对标账号，重构 `scripts/installed_skills.json` 排除 `node_modules/` 哈希。

## [2026-12-31] maintenance | 知识库瘦身 P0：清理垃圾缓存、过期热点并归档 12 月日志

- 删除根目录 7 个误重定向垃圾文件与 `optix7cache.db`；清理 `.local/` 历史缓存与调试文件（保留 `.local/tikhub.json`）。
- 清理选题池中 11 条已过期 12 月热点，将 `memory/log.md` 历史记录归档至 `archive/log/2026-12.md`。
