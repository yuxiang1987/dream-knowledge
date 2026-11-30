"""Offline checks for 2026-11-30 radar batch evidence, source ownership, exclusions and final report."""
import hashlib
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[2]


class BodyText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        self.skip += tag in {"script", "style", "svg"}

    def handle_endtag(self, tag):
        self.skip -= tag in {"script", "style", "svg"} and self.skip > 0

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def visible_body(path):
    parser = BodyText()
    parser.feed(read(path).split("---", 2)[2])
    return re.sub(r"\s+", "", "".join(parser.parts))


class DailyEvidence20261130(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(read(BATCH / "coverage.json"))
        cls.fetch = json.loads(read(BATCH / "fetch-summary.json"))
        cls.report = json.loads(read(BATCH / "report.json"))
        cls.index = read("wiki/index.md").split("## 雷达2026-11-30新增拆解与筛选登记", 1)[1].split("\n## ", 1)[0]

    def test_each_capture_has_one_disposition(self):
        expected = [(a["account"], r["id"], r["url"], r["raw_path"]) for a in self.fetch["accounts"]
                    for r in a["added_articles"]]
        actual = [(r["account"], r["id"], r["url"], r["raw_path"]) for r in self.rows]
        self.assertCountEqual(actual, expected)
        self.assertEqual(len(actual), 21)
        self.assertEqual(len(actual), len({r[3] for r in actual}))
        disps = [r["disposition"] for r in self.rows]
        self.assertEqual(disps.count("deep"), 19)
        self.assertEqual(disps.count("exclude_registration_only"), 1)
        self.assertEqual(disps.count("reuse_registration_only"), 1)

    def test_anchored_evidence_and_source_ownership(self):
        sources = {p.relative_to(ROOT).as_posix(): read(p).split("---", 2)[1]
                   for p in (ROOT / "wiki/sources").glob("*.md")}
        for row in self.rows:
            path = row["raw_path"]
            with self.subTest(path=path):
                self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), row["raw_sha256"])
                body = visible_body(path)
                self.assertGreaterEqual(len(set(row["anchors"])), 2)
                for anchor in row["anchors"]:
                    self.assertIn(re.sub(r"\s+", "", anchor), body)
                author_section = re.search(r"(?m)^## [^\n]*2026-11-30[^\n]*\n", read(row["author_path"]))
                self.assertIsNotNone(author_section)
                author = author_section.string[author_section.end():].split("\n## ", 1)[0]
                self.assertIn(path, author)
                owners = [p for p, front in sources.items() if path in front]
                if row["disposition"] == "exclude_registration_only":
                    self.assertEqual(owners, [])
                    self.assertIsNone(row["source_path"])
                    self.assertIn(row["title"], author)
                    self.assertIn(row["title"], self.index)
                elif row["disposition"] == "reuse_registration_only":
                    source = row["source_path"]
                    self.assertEqual(owners, [source])
                    link = source.removeprefix("wiki/").removesuffix(".md")
                    self.assertIn(f"[[{link}", author)
                    self.assertIn(f"[[{link}", self.index)
                    page = read(source)
                    self.assertIn("2026-11-30", page)
                    self.assertIn(path, page)
                else:
                    source = row["source_path"]
                    self.assertEqual(owners, [source])
                    link = source.removeprefix("wiki/").removesuffix(".md")
                    self.assertIn(f"[[{link}", author)
                    self.assertIn(f"[[{link}", self.index)
                    page = read(source)
                    for anchor in row["anchors"]:
                        self.assertIn(anchor, page)
                    for section in ("主问题与证据身份", "标题与开头", "结构推进", "案例、解释与观察",
                                    "原文定位锚点", "结尾怎样收束", "失败、限制与不宜照搬处",
                                    "可迁移写法与自己的待测方向", "商业披露"):
                        self.assertIn(section, page)

    def test_cases_preserve_human_owned_fields(self):
        cards = read("wiki/topics/AI写作案例库.md").split("## 雷达2026-11-30：", 1)[1].split("\n## ", 1)[0]
        expected = [r for r in self.rows if r["case_card"]]
        self.assertEqual(len(expected), 19)
        self.assertEqual(len(re.findall(r"^### 案例：", cards, re.M)), len(expected))
        for row in expected:
            card = cards.split(f"\n### {row['case_card']}\n", 1)[1].split("\n### ", 1)[0]
            self.assertRegex(card, r"(?m)^- 测试角度：[ \t]*$")
            self.assertRegex(card, r"(?m)^- 步骤：[ \t]*$")
            self.assertIn(Path(row["source_path"]).stem, card)

    def test_report_distinguishes_pending_and_briefing_complete(self):
        deep_and_reused = {r["raw_path"] for r in self.rows if r["disposition"] in {"deep", "reuse_registration_only"}}
        excluded = {r["raw_path"] for r in self.rows if r["disposition"] == "exclude_registration_only"}
        self.assertEqual(set(self.report["raw_without_source"]) & deep_and_reused, set())
        self.assertEqual(set(self.report["raw_without_source"]) & excluded, excluded)
        self.assertEqual(self.report["analysis_scope"]["covered"], 21)
        self.assertEqual(self.report["analysis_scope"]["deep"], 19)
        self.assertEqual(self.report["analysis_scope"]["excluded_without_source"], 1)
        self.assertEqual(self.report["analysis_scope"]["reused"], 1)
        self.assertEqual(self.report["analysis_scope"]["case_cards"], 19)
        self.assertEqual(self.report["analysis_scope"]["batch_unreviewed"], 0)
        stats = json.loads(read(BATCH / "stats-2026-11-30/all-stats.json"))
        self.assertCountEqual([s["id"] for s in stats], [r["id"] for r in self.rows])
        briefing = read(BATCH / "雷达简报-2026-11-30.md")
        self.assertIn("互动统计请求 21 篇全部成功（21/21）", briefing)
        self.assertIn("雷达日报 9 号采集 21 篇增量拆解与筛选登记", read("wiki/log.md"))


if __name__ == "__main__":
    unittest.main()
