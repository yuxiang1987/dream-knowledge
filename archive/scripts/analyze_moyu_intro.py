"""Inspect archived article SVG headers without modifying raw sources."""
import argparse
from collections import Counter
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


class SVGScan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = Counter()
        self.root = {}
        self.animations = []
        self.external_refs = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] += 1
        if tag == 'svg' and not self.root:
            self.root = attrs
        if tag in ('animate', 'animatetransform', 'animatemotion'):
            self.animations.append({'tag': tag, **attrs})
        for name, value in attrs.items():
            if name in ('href', 'xlink:href') and value and not value.startswith('#'):
                self.external_refs.append(value)
            if name == 'style' and value and 'url(' in value:
                self.external_refs.append(value)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def inspect_article(path):
    data = path.read_bytes()
    text = data.decode('utf-8-sig')
    # Only an actual header before prose/media, not the first SVG later in a body.
    body = text.split('---', 2)[-1] if text.startswith('---') else text
    match = re.search(r'<svg\b.*?</svg>', body, re.S | re.I)
    if not match or re.search(r'<(?:p|img|video)\b', body[:match.start()], re.I):
        return None
    svg = match.group()
    scan = SVGScan()
    scan.feed(svg)
    if scan.root.get('viewbox') != '0 0 1246 220':
        return None
    url = re.search(r'^source: "([^"]+)"', text, re.M)
    return {
        'source': path.relative_to(ROOT).as_posix(),
        'article_url': url.group(1) if url else None,
        'source_sha256': hashlib.sha256(data).hexdigest(),
        'header_sha256': hashlib.sha256(svg.encode()).hexdigest(),
        'header_bytes': len(svg.encode()),
        'label': scan.root.get('aria-label'),
        'viewbox': scan.root['viewbox'],
        'tags': dict(scan.tags),
        'durations': dict(Counter(a.get('dur') for a in scan.animations)),
        'animation_types': dict(Counter(a.get('type', a.get('attributename', a['tag'])) for a in scan.animations)),
        'loop_values': sorted(set(a.get('repeatcount', '') for a in scan.animations)),
        'spline_count': sum(a.get('calcmode') == 'spline' for a in scan.animations),
        'external_refs': scan.external_refs,
    }, svg


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--preview', type=Path)
    args = parser.parse_args()
    rows, samples = [], []
    for path in sorted((ROOT / 'raw/article/摸鱼小李').rglob('*.md')):
        result = inspect_article(path)
        if result:
            row, svg = result
            rows.append(row)
            if any(day in row['source'] for day in ('雷达-2026-11-13/', '雷达-2026-11-14/', '雷达-2026-11-16/')):
                samples.append((path.stem, svg))
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps({'scope': 'archived headers; no live WeChat validation', 'articles': rows}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if args.preview:
        cards = ''.join('<h2>' + escape(title) + '</h2><section>' + svg + '</section>' for title, svg in samples)
        html = '<!doctype html><html lang="zh"><meta charset="utf-8"><title>摸鱼小李片头研究 · 原文复现</title><style>body{max-width:1000px;margin:36px auto;font:16px sans-serif;background:#f6f7f8}section{background:white;padding:20px}h2{font-size:18px;margin-top:30px}button{padding:10px;margin:6px}</style><h1>摸鱼小李片头研究 · 原文复现</h1><p>仅用于研究；原作者片头，不是本账号作品。播放脚本仅用于本地研究。</p><button onclick="document.querySelectorAll(\'svg\').forEach(s=>{s.setCurrentTime(0);s.unpauseAnimations()})">重播</button>'
        for sec in (0.5, 1.8, 3.2, 5, 7.4):
            html += f'<button onclick="document.querySelectorAll(\'svg\').forEach(s=>{{s.pauseAnimations();s.setCurrentTime({sec})}})">{sec} 秒定格</button>'
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        args.preview.write_text(html + cards + '</html>', encoding='utf-8')
    print(json.dumps({'headers': len(rows), 'preview_samples': len(samples)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
