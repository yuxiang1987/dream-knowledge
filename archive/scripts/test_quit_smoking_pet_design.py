"""Check the product design page and its links from the wiki."""

from pathlib import Path
import unittest


WIKI = Path(__file__).resolve().parents[1] / "wiki"
TITLE = "戒烟宠物产品设计"
LINK = f"[[topics/{TITLE}]]"


class QuitSmokingPetDesignTest(unittest.TestCase):
    def setUp(self):
        self.page = (WIKI / "topics" / f"{TITLE}.md").read_text(encoding="utf-8")

    def test_topic_is_indexed_and_logged(self):
        self.assertIn(f"title: {TITLE}\ntype: topic\n", self.page)
        for filename in ("index.md", "log.md"):
            with self.subTest(filename=filename):
                self.assertIn(LINK, (WIKI / filename).read_text(encoding="utf-8"))

    def test_prototype_has_acceptance_scenarios_for_record_lifecycle(self):
        acceptance = self.page.split("## 交付与验收", 1)[1].split("## 相关页面", 1)[0]
        for scenario in (
            "倒计时中途刷新或切后台",
            "到点后暂未选结果",
            "连点「这次没抽」并刷新",
            "倒计时中点「记一支」并确认",
            "改正、删除或跨零点补记",
        ):
            with self.subTest(scenario=scenario):
                self.assertIn(f"| {scenario} |", acceptance)

    def test_statistics_define_missing_and_confirmed_records(self):
        metrics = self.page.split("### 统计口径", 1)[1].split("## 交付与验收", 1)[0]
        self.assertIn("空白日期显示「未记录」", metrics)
        self.assertIn("已确认结果的陪伴轮次", metrics)
        self.assertIn("明确零支确认的完整日期", metrics)


if __name__ == "__main__":
    unittest.main()
