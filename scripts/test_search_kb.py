"""Unit tests for scripts/search_kb.py and .rgignore search isolation."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts import search_kb


class SearchKbTest(unittest.TestCase):
    def test_rgignore_blocks_cold_directories(self):
        rgignore = Path(__file__).resolve().parents[1] / ".rgignore"
        self.assertTrue(rgignore.is_file(), "根目录应存在 .rgignore 隔离冷档案")
        lines = {line.strip() for line in rgignore.read_text(encoding="utf-8").splitlines() if line.strip() and not line.strip().startswith("#")}
        for cold_dir in ("raw/", "archive/", "output/", "assert/"):
            self.assertIn(cold_dir, lines)

    def test_strip_html_and_search_incremental(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "archive" / "wiki").mkdir(parents=True)
            (root / "raw" / "article").mkdir(parents=True)

            doc1 = root / "archive" / "wiki" / "kb_notes.md"
            doc1.write_text("# 知识库检索方法\n\n核心是冷热隔离与脚本化检查。\n", encoding="utf-8")

            doc2 = root / "raw" / "article" / "scraped.md"
            doc2.write_text(
                '<p style="color:#000"><span>知识库检索通过把重复 Skill 变成脚本来减少上下文负担。</span></p>',
                encoding="utf-8",
            )

            db = root / ".local" / "test.sqlite"
            conn = search_kb.init_db(db)
            try:
                s1 = search_kb.sync_index(conn, root=root, scopes=("archive", "raw"))
                self.assertEqual(s1["total"], 2)
                self.assertEqual(s1["updated"], 2)

                # Incremental sync without file changes updates 0 files.
                s2 = search_kb.sync_index(conn, root=root, scopes=("archive", "raw"))
                self.assertEqual(s2["updated"], 0)

                # Multi-keyword Chinese + English search strips HTML noise in snippet.
                hits = search_kb.search_index(conn, ["知识库检索", "Skill"], scope="all", limit=5)
                self.assertEqual(len(hits), 1)
                self.assertEqual(hits[0]["path"], "raw/article/scraped.md")
                self.assertNotIn("<p", hits[0]["snippet"])
                self.assertIn("脚本", hits[0]["snippet"])

                # Scope filter works.
                arch_hits = search_kb.search_index(conn, ["知识库检索"], scope="archive", limit=5)
                self.assertEqual(len(arch_hits), 1)
                self.assertEqual(arch_hits[0]["title"], "知识库检索方法")
            finally:
                conn.close()


if __name__ == "__main__":
    unittest.main()
