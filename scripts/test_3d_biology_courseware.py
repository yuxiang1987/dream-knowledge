"""Protect evidence boundaries and coverage in the biology tutorial notes."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
TITLE = "3D生物课件PPT制作流程"
LINK = f"[[topics/{TITLE}]]"


class BiologyCoursewareTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = (ROOT / "wiki/topics" / f"{TITLE}.md").read_text(encoding="utf-8")

    def test_timeline_is_ordered_and_covers_the_supplied_video(self):
        ranges = re.findall(r"\| (\d{2}):(\d{2})—(\d{2}):(\d{2}) \|", self.page)
        self.assertGreaterEqual(len(ranges), 12)
        previous_end = -1
        for start_m, start_s, end_m, end_s in ranges:
            start = int(start_m) * 60 + int(start_s)
            end = int(end_m) * 60 + int(end_s)
            self.assertLess(start, end)
            self.assertGreater(start, previous_end)
            self.assertLessEqual(end, 186)
            previous_end = end
        self.assertEqual(previous_end, 186)

    def test_original_prompts_are_separate_from_missing_video_prompt(self):
        prompts = re.findall(r"```text\n(.*?)\n```", self.page, flags=re.S)
        self.assertEqual(len(prompts), 5)
        for actual, evidence in zip(prompts[:4], [
            "真实嵌入原生3D模型的PPTX", "中性炭黑", "跨页保留同一3D模型", "不同的光影分布",
        ]):
            self.assertIn(evidence, actual)
        self.assertIn("完整视频生成提示词未展示", self.page)
        self.assertIn("下面是补充提示词，不是作者原话", self.page)
        self.assertIn("5秒", prompts[4])

    def test_style_and_validation_cover_independent_visual_layers(self):
        for phrase in ("神经元深色成品", "动物细胞浅色示例", "属于视频包装", "可选中 3D 对象",
                       "超过 10 秒", "单页内能循环", "跨页持续播放而不中断", "尚未在实际软件中复现"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.page)
        for filename in ("index.md", "log.md"):
            self.assertIn(LINK, (ROOT / "wiki" / filename).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
