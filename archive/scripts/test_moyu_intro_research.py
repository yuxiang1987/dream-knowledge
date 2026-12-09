import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('moyu', ROOT / 'scripts/analyze_moyu_intro.py')
moyu = importlib.util.module_from_spec(spec)
spec.loader.exec_module(moyu)
REPORT = ROOT / 'output/ai-wechat-methodology/moyu-intro-research-20261119/metrics.json'


class IntroResearchTests(unittest.TestCase):
    def test_report_matches_archived_bytes_and_svg(self):
        rows = json.loads(REPORT.read_text(encoding='utf-8'))['articles']
        self.assertGreaterEqual(len(rows), 3)
        self.assertEqual(len(rows), len({r['source'] for r in rows}))
        for row in rows:
            with self.subTest(source=row['source']):
                actual, svg = moyu.inspect_article(ROOT / row['source'])
                self.assertEqual(row, actual)
                self.assertNotIn('script', row['tags'])
                self.assertFalse(row['external_refs'])
                self.assertGreater(row['tags'].get('animate', 0), 0)
                self.assertGreater(row['tags'].get('animatetransform', 0), 0)

    def test_known_multimodel_header(self):
        path = next((ROOT / 'raw/article/摸鱼小李/雷达-2026-11-16').glob('*.md'))
        row, _ = moyu.inspect_article(path)
        self.assertEqual(row['viewbox'], '0 0 1246 220')
        self.assertEqual(row['header_bytes'], 147296)
        self.assertEqual(row['tags']['animate'], 74)
        self.assertEqual(row['tags']['animatetransform'], 73)
        self.assertIn('8s', row['durations'])
        self.assertIn('卡带', row['label'])

    def test_self_closing_svg_elements(self):
        scan = moyu.SVGScan()
        scan.feed('<svg viewBox="0 0 1 1"><path/><animate dur="1s"/></svg>')
        self.assertEqual(scan.tags['path'], 1)
        self.assertEqual(scan.animations[0]['dur'], '1s')


if __name__ == '__main__':
    unittest.main()
