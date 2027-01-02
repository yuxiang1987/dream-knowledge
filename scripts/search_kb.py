"""Lightweight local index and snippet search for cold knowledge-base archives (archive/ and raw/).

Usage:
    python scripts/search_kb.py <keyword> [keyword2 ...] [--scope all|archive|raw] [--limit 5] [--rebuild] [--json]
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sqlite3
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / ".local" / "kb_index.sqlite"
DEFAULT_SCOPES = ("archive", "raw")
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".obsidian"}

TAG_RE = re.compile(r"<[^>]+>")
SCRIPT_STYLE_RE = re.compile(r"<(script|style)[\s\S]*?</\1>", re.IGNORECASE)
WS_RE = re.compile(r"\s+")
HEADING_RE = re.compile(r"^\s*#\s+(.+?)\s*$", re.MULTILINE)


def strip_html_and_noise(text: str) -> str:
    """Strip inline HTML/CSS noise from scraped Markdown while preserving readable text."""
    if "<" in text and ">" in text:
        text = SCRIPT_STYLE_RE.sub(" ", text)
        text = TAG_RE.sub(" ", text)
        text = html.unescape(text)
    return WS_RE.sub(" ", text).strip()


def extract_title(raw_text: str, path: Path) -> str:
    m = HEADING_RE.search(raw_text[:2000])
    if m:
        title = strip_html_and_noise(m.group(1))
        if title:
            return title[:120]
    return path.stem[:120]


def init_db(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS docs (
            rel_path TEXT PRIMARY KEY,
            scope TEXT NOT NULL,
            title TEXT NOT NULL,
            mtime REAL NOT NULL,
            size INTEGER NOT NULL,
            body TEXT NOT NULL
        )
        """
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_docs_scope ON docs(scope)")
    conn.commit()
    return conn


def iter_markdown_files(root: Path, scopes: tuple[str, ...]) -> list[tuple[str, Path]]:
    found: list[tuple[str, Path]] = []
    for scope in scopes:
        base = root / scope
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for fn in filenames:
                if fn.lower().endswith(".md"):
                    found.append((scope, Path(dirpath) / fn))
    return found


def sync_index(
    conn: sqlite3.Connection,
    root: Path = ROOT,
    scopes: tuple[str, ...] = DEFAULT_SCOPES,
    rebuild: bool = False,
) -> dict[str, int]:
    if rebuild:
        conn.execute("DELETE FROM docs")
        conn.commit()

    existing: dict[str, tuple[float, int]] = {
        row[0]: (row[1], row[2])
        for row in conn.execute("SELECT rel_path, mtime, size FROM docs")
    }

    current_files = iter_markdown_files(root, scopes)
    seen: set[str] = set()
    added_or_updated = 0

    for scope, fp in current_files:
        rel = fp.relative_to(root).as_posix()
        seen.add(rel)
        try:
            st = fp.stat()
        except OSError:
            continue
        prev = existing.get(rel)
        if prev is not None and abs(prev[0] - st.st_mtime) < 1e-6 and prev[1] == st.st_size:
            continue
        try:
            raw_text = fp.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        title = extract_title(raw_text, fp)
        body = strip_html_and_noise(raw_text)
        conn.execute(
            """
            INSERT INTO docs (rel_path, scope, title, mtime, size, body)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(rel_path) DO UPDATE SET
                scope=excluded.scope,
                title=excluded.title,
                mtime=excluded.mtime,
                size=excluded.size,
                body=excluded.body
            """,
            (rel, scope, title, st.st_mtime, st.st_size, body),
        )
        added_or_updated += 1

    removed = 0
    for old_path in set(existing.keys()) - seen:
        conn.execute("DELETE FROM docs WHERE rel_path = ?", (old_path,))
        removed += 1

    if added_or_updated or removed:
        conn.commit()

    total = conn.execute("SELECT COUNT(*) FROM docs").fetchone()[0]
    return {"total": total, "updated": added_or_updated, "removed": removed}


def make_snippet(body: str, keywords: list[str], window: int = 160) -> str:
    lower_body = body.lower()
    pos = -1
    for kw in keywords:
        idx = lower_body.find(kw.lower())
        if idx != -1 and (pos == -1 or idx < pos):
            pos = idx
    if pos == -1:
        snippet = body[:window]
        return snippet + ("..." if len(body) > window else "")
    half = window // 2
    start = max(0, pos - half)
    end = min(len(body), start + window)
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(body) else ""
    return f"{prefix}{body[start:end].strip()}{suffix}"


def search_index(
    conn: sqlite3.Connection,
    keywords: list[str],
    scope: str = "all",
    limit: int = 5,
) -> list[dict[str, Any]]:
    clean_kws = [k.strip() for k in keywords if k.strip()]
    if not clean_kws:
        return []

    where_clauses: list[str] = []
    params: list[Any] = []
    if scope != "all":
        where_clauses.append("scope = ?")
        params.append(scope)

    for kw in clean_kws:
        like_pat = f"%{kw.lower()}%"
        where_clauses.append("(LOWER(title) LIKE ? OR LOWER(body) LIKE ?)")
        params.extend([like_pat, like_pat])

    sql = f"SELECT rel_path, scope, title, body FROM docs WHERE {' AND '.join(where_clauses)}"
    rows = conn.execute(sql, params).fetchall()

    scored: list[tuple[int, dict[str, Any]]] = []
    for rel_path, doc_scope, title, body in rows:
        t_low = title.lower()
        b_low = body.lower()
        score = 0
        hits = 0
        for kw in clean_kws:
            k_low = kw.lower()
            t_cnt = t_low.count(k_low)
            b_cnt = b_low.count(k_low)
            score += t_cnt * 20 + min(b_cnt, 30)
            hits += t_cnt + b_cnt
        # Slight preference for archive/ summaries over raw/ scraped articles when scores tie.
        if doc_scope == "archive":
            score += 3
        scored.append(
            (
                score,
                {
                    "path": rel_path,
                    "scope": doc_scope,
                    "title": title,
                    "hits": hits,
                    "snippet": make_snippet(body, clean_kws),
                },
            )
        )

    scored.sort(key=lambda item: (-item[0], item[1]["path"]))
    return [item[1] for item in scored[:limit]]


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Search cold knowledge-base archives (archive/ and raw/).")
    parser.add_argument("keywords", nargs="+", help="One or more keywords (AND-matched).")
    parser.add_argument("--scope", choices=("all", "archive", "raw"), default="all")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--rebuild", action="store_true", help="Force full index rebuild.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON.")
    args = parser.parse_args(argv)

    t0 = time.perf_counter()
    conn = init_db(DEFAULT_DB)
    try:
        stats = sync_index(conn, ROOT, DEFAULT_SCOPES, rebuild=args.rebuild)
        results = search_index(conn, args.keywords, scope=args.scope, limit=args.limit)
    finally:
        conn.close()
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)

    if args.as_json:
        print(json.dumps({"elapsed_ms": elapsed_ms, "index": stats, "results": results}, ensure_ascii=False, indent=2))
        return 0

    print(
        f"索引文档：{stats['total']} 篇（本次更新 {stats['updated']}，清理 {stats['removed']}）｜耗时：{elapsed_ms} ms｜返回前 {len(results)} 条"
    )
    if not results:
        print("未命中结果。")
        return 0

    for idx, item in enumerate(results, 1):
        print(f"\n[{idx}] [{item['scope']}] {item['title']}")
        print(f"    路径：{item['path']}（命中 {item['hits']} 次）")
        print(f"    摘要：{item['snippet']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
