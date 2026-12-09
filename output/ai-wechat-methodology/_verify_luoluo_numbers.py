"""Cross-check numeric tokens in the notes against the source articles and repo files."""

import glob
import io
import re
import unicodedata

BASE = r"E:\work\note\dream-knowledge"


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    for ch in "\u201c\u201d\u300c\u300d\u300e\u300f\"":
        text = text.replace(ch, "")
    return re.sub(r"\s+", "", text)


corpus = ""
for f in glob.glob(BASE + r"\raw\article\洛洛AI说\*.md"):
    corpus += norm(io.open(f, encoding="utf-8").read())
    corpus += norm(f.rsplit("\\", 1)[-1].rsplit(".md", 1)[0])  # title, stored as filename
for f in [
    BASE + r"\wiki\topics\路人甲TM文章写法拆解.md",
    BASE + r"\wiki\topics\数字生命卡兹克文章写法拆解.md",
    BASE + r"\.agents\skills\wechat-article-writing\references\benchmark-methods.md",
]:
    corpus += norm(io.open(f, encoding="utf-8").read())

notes = io.open(BASE + r"\output\ai-wechat-methodology\洛洛AI说对标拆解笔记.md", encoding="utf-8").read()

pattern = re.compile(
    r"\d+(?:\.\d+)?\s*(?:%|元\s*/\s*秒|元|秒|分钟|小时|倍|篇|集|万|亿|折|token|个)"
)

seen: dict[str, list[int]] = {}
for i, line in enumerate(notes.splitlines(), 1):
    for m in pattern.finditer(line):
        seen.setdefault(norm(m.group(0)), []).append(i)

missing = [(t, sorted(set(v))) for t, v in sorted(seen.items()) if t not in corpus]
print("distinct numeric tokens in notes:", len(seen))
print("not found verbatim in sources:", len(missing))
for t, lines in missing:
    print("   ", t, "-> lines", lines)
