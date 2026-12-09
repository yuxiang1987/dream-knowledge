#!/usr/bin/env python3
"""知识库体检脚本：检查记忆层和技能的体积与链接。

结构：memory/ 是每次对话都读的薄记忆层；archive/ 是冷档案，平时不读，本脚本不检查；
.agents/skills/ 是工作区安装的技能。

用法：
    python scripts/wiki_lint.py
    python scripts/wiki_lint.py --root "E:\\work\\note\\dream-knowledge" --today 2026-12-09

退出码：存在错误时返回 1，否则返回 0。警告不影响退出码。
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

MEMORY_FILE_LIMIT = 8 * 1024        # 单个记忆文件上限（字节）
MEMORY_TOTAL_LIMIT = 30 * 1024      # 记忆层合计上限（字节）
SKILL_BYTES_LIMIT = 12 * 1024       # SKILL.md 字节上限
SKILL_LINES_LIMIT = 500             # SKILL.md 行数上限（Anthropic 建议）
DESCRIPTION_LIMIT = 300             # frontmatter description 字数上限
NEAR_RATIO = 0.8                    # 超过上限 80% 记为「接近上限」

# 已知超限、等待另开任务压缩的技能。只是暂缓，不是永久豁免：每月体检要复查。
KNOWN_OVER_BUDGET = {
    "wechat-article-writing": "2026-12-09",
    "md-wechat-layout": "2026-12-09",
    "gzh-final-check": "2026-12-09",
}

UPDATED_RE = re.compile(r"^最后更新：(\d{4}-\d{2}-\d{2})\s*$", re.M)
LOG_LINE_RE = re.compile(r"^## \[(\d{4}-\d{2}-\d{2})\] (\S+) \| (\S.*)$")
MD_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
PATH_RE = re.compile(r"`((?:archive|raw|output|memory|scripts|\.agents)/[^`]*)`")
DESC_RE = re.compile(r"^description:\s*(.*)$", re.M)


def check_memory(root: Path, today: dt.date, errors: list[str], warnings: list[str]) -> list[tuple[str, int]]:
    memory = root / "memory"
    sizes: list[tuple[str, int]] = []
    if not memory.is_dir():
        errors.append("找不到 memory/ 目录")
        return sizes
    files = sorted(memory.glob("*.md"))
    if not files:
        errors.append("memory/ 下没有 markdown 文件")
        return sizes
    total = 0
    for path in files:
        rel = path.relative_to(root).as_posix()
        size = path.stat().st_size
        total += size
        sizes.append((rel, size))
        if size > MEMORY_FILE_LIMIT:
            errors.append(f"{rel}：{size} 字节，超过单文件上限 {MEMORY_FILE_LIMIT}，先压缩再追加")
        elif size > MEMORY_FILE_LIMIT * NEAR_RATIO:
            warnings.append(f"{rel}：{size} 字节，接近单文件上限 {MEMORY_FILE_LIMIT}")
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.name == "log.md":
            check_log(rel, text, today, warnings)
        elif not UPDATED_RE.search("\n".join(text.splitlines()[:6])):
            errors.append(f"{rel}：前 6 行缺少「最后更新：YYYY-MM-DD」")
        check_links(root, path, text, errors)
    if total > MEMORY_TOTAL_LIMIT:
        errors.append(f"memory/ 合计 {total} 字节，超过上限 {MEMORY_TOTAL_LIMIT}")
    elif total > MEMORY_TOTAL_LIMIT * NEAR_RATIO:
        warnings.append(f"memory/ 合计 {total} 字节，接近上限 {MEMORY_TOTAL_LIMIT}")
    sizes.append(("memory/ 合计", total))
    return sizes


def check_log(rel: str, text: str, today: dt.date, warnings: list[str]) -> None:
    month = today.strftime("%Y-%m")
    old = 0
    for line in text.splitlines():
        if not line.startswith("## "):
            continue
        match = LOG_LINE_RE.match(line)
        if not match:
            warnings.append(f"{rel}：日志条目格式不规范 - {line[:60]}")
        elif not match.group(1).startswith(month):
            old += 1
    if old:
        warnings.append(f"{rel}：有 {old} 条不是本月的日志，归档到 archive/log/YYYY-MM.md")


def check_links(root: Path, path: Path, text: str, errors: list[str]) -> None:
    rel = path.relative_to(root).as_posix()
    for target in MD_LINK_RE.findall(text):
        if "://" in target or target.startswith("#"):
            continue
        if not (path.parent / target.split("#")[0]).exists():
            errors.append(f"{rel}：链接目标不存在 - {target}")
    for target in PATH_RE.findall(text):
        clean = target.strip()
        if any(ch in clean for ch in "<>*") or "YYYY" in clean:
            continue
        if not (root / clean).exists():
            errors.append(f"{rel}：路径不存在 - {clean}")


def check_skills(root: Path, errors: list[str], warnings: list[str]) -> list[tuple[str, int, int]]:
    rows: list[tuple[str, int, int]] = []
    skills = root / ".agents" / "skills"
    if not skills.is_dir():
        return rows
    for entry in sorted(skills.glob("*/SKILL.md")):
        name = entry.parent.name
        data = entry.read_bytes()
        text = data.decode("utf-8-sig", errors="replace")
        size, lines = len(data), len(text.splitlines())
        rows.append((name, size, lines))
        over = []
        if size > SKILL_BYTES_LIMIT:
            over.append(f"{size} 字节 > {SKILL_BYTES_LIMIT}")
        if lines > SKILL_LINES_LIMIT:
            over.append(f"{lines} 行 > {SKILL_LINES_LIMIT}")
        if over:
            if name in KNOWN_OVER_BUDGET:
                warnings.append(f"{name}/SKILL.md：{'，'.join(over)}（{KNOWN_OVER_BUDGET[name]} 登记待压缩）")
            else:
                errors.append(f"{name}/SKILL.md：{'，'.join(over)}，细节移到 references/")
        elif size > SKILL_BYTES_LIMIT * NEAR_RATIO:
            warnings.append(f"{name}/SKILL.md：{size} 字节，接近上限 {SKILL_BYTES_LIMIT}")
        desc = DESC_RE.search(text)
        if desc and len(desc.group(1).strip()) > DESCRIPTION_LIMIT:
            errors.append(f"{name}：description {len(desc.group(1).strip())} 字，超过 {DESCRIPTION_LIMIT}")
        references = entry.parent / "references"
        direct = {(entry.parent / t.split("#")[0]).resolve() for t in MD_LINK_RE.findall(text)
                  if "://" not in t and not t.startswith("#")}
        for ref in sorted(references.glob("*.md")) if references.is_dir() else []:
            for target in MD_LINK_RE.findall(ref.read_text(encoding="utf-8", errors="replace")):
                if "://" in target or target.startswith("#"):
                    continue
                resolved = (ref.parent / target.split("#")[0]).resolve()
                if (resolved.suffix == ".md" and resolved.parent == references.resolve()
                        and resolved not in direct):
                    errors.append(f"{name}/references/{ref.name}：{target} 只能经另一个 references 文件到达，"
                                  "SKILL.md 要直接链接它（引用只允许一层）")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="记忆层与技能体检")
    parser.add_argument("--root", default=None, help="知识库根目录，默认取脚本的上级目录")
    parser.add_argument("--today", default=None, help="按指定日期判断日志月份，格式 YYYY-MM-DD")
    args = parser.parse_args()

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    errors: list[str] = []
    warnings: list[str] = []

    sizes = check_memory(root, today, errors, warnings)
    skills = check_skills(root, errors, warnings)

    print(f"知识库体检：{root}")
    for rel, size in sizes:
        print(f"  {rel}：{size} 字节")
    for name, size, lines in skills:
        print(f"  skill {name}：{size} 字节 / {lines} 行")
    print()
    if errors:
        print(f"[错误] {len(errors)} 项")
        for item in errors:
            print(f"  - {item}")
        print()
    if warnings:
        print(f"[警告] {len(warnings)} 项")
        for item in warnings:
            print(f"  - {item}")
        print()
    print("结果：" + ("有错误，需要处理" if errors else "通过，仅有警告" if warnings else "通过"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
