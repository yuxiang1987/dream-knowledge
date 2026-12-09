"""Exercise the memory/skill lint: size budgets, freshness line, links, and reference depth."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

LINT = Path(__file__).with_name("wiki_lint.py")
HEADER = "# 页\n\n最后更新：2026-12-09\n\n"


class LintTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "memory").mkdir()
        self.write("memory/账号现状.md", HEADER + "正文\n")
        self.write("memory/log.md", "# 日志\n\n## [2026-12-09] refactor | 重构\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        return path

    def pad(self, rel, size):
        """Write a valid memory file of exactly `size` bytes."""
        body = HEADER.encode("utf-8")
        self.write(rel, "")
        (self.root / rel).write_bytes(body + b"a" * (size - len(body)))

    def lint(self, today="2026-12-09"):
        return subprocess.run([sys.executable, str(LINT), "--root", str(self.root), "--today", today],
                              capture_output=True, encoding="utf-8")

    def skill(self, name, body="正文\n", description="做一件事。"):
        self.write(f".agents/skills/{name}/SKILL.md",
                   f"---\nname: {name}\ndescription: {description}\n---\n{body}")

    def test_clean_memory_passes(self):
        result = self.lint()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_file_exactly_at_limit_passes(self):
        self.pad("memory/选题池.md", 8 * 1024)
        result = self.lint()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_file_one_byte_over_limit_fails(self):
        self.pad("memory/选题池.md", 8 * 1024 + 1)
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("超过单文件上限", result.stdout)

    def test_total_over_limit_fails(self):
        for i in range(4):
            self.pad(f"memory/页{i}.md", 8 * 1024)
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("合计", result.stdout)
        self.assertIn("超过上限", result.stdout)

    def test_missing_updated_line_fails(self):
        self.write("memory/偏好.md", "# 偏好\n\n没有日期\n")
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("最后更新", result.stdout)

    def test_broken_archive_path_fails_and_existing_passes(self):
        self.write("archive/wiki/topics/有.md", "x")
        self.write("memory/对标.md", HEADER + "见 `archive/wiki/topics/有.md` 和 `archive/wiki/topics/无.md`\n")
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("路径不存在 - archive/wiki/topics/无.md", result.stdout)
        self.assertNotIn("有.md", result.stdout.split("[错误]")[1])

    def test_old_month_log_warns_only(self):
        result = self.lint(today="2027-01-03")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("不是本月的日志", result.stdout)

    def test_skill_over_budget_fails(self):
        self.skill("new-skill", body="a" * (12 * 1024 + 1))
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("new-skill/SKILL.md", result.stdout)

    def test_skill_over_line_limit_fails(self):
        self.skill("long-skill", body="行\n" * 501)
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("行 > 500", result.stdout)

    def test_known_over_budget_skill_only_warns(self):
        self.skill("wechat-article-writing", body="a" * (13 * 1024))
        result = self.lint()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("登记待压缩", result.stdout)

    def test_long_description_fails(self):
        self.skill("wordy", description="字" * 301)
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("description 301 字", result.stdout)

    def test_reference_linking_reference_fails(self):
        self.skill("nested")
        self.write(".agents/skills/nested/references/a.md", "见 [b](b.md)\n")
        self.write(".agents/skills/nested/references/b.md", "细节\n")
        result = self.lint()
        self.assertEqual(result.returncode, 1)
        self.assertIn("引用只允许一层", result.stdout)

    def test_cross_link_ok_when_skill_links_both_directly(self):
        self.skill("flat", body="[a](references/a.md) [b](references/b.md)\n")
        self.write(".agents/skills/flat/references/a.md", "见 [b](b.md)\n")
        self.write(".agents/skills/flat/references/b.md", "细节\n")
        result = self.lint()
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
