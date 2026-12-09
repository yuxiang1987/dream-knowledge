"""Verify that every 「...」 quotation in the notes file appears verbatim in a source article."""

import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(r"E:\work\note\dream-knowledge")
NOTES = BASE / "output" / "ai-wechat-methodology" / "洛洛AI说对标拆解笔记.md"
SRC_DIR = BASE / "raw" / "article" / "洛洛AI说"

# Quotes in the notes may also come from the article titles (stored as filenames)
# or from the repo's own reference/wiki files used for the cross-author comparison.
EXTRA_CORPUS = [
    BASE / "wiki" / "topics" / "路人甲TM文章写法拆解.md",
    BASE / "wiki" / "topics" / "数字生命卡兹克文章写法拆解.md",
    BASE / ".agents" / "skills" / "wechat-article-writing" / "references" / "benchmark-methods.md",
]


def norm(text: str) -> str:
    """Normalize quotes, whitespace, and full/half width punctuation for comparison."""
    text = unicodedata.normalize("NFKC", text)
    for ch in "\u201c\u201d\u300c\u300d\u300e\u300f\"":
        text = text.replace(ch, "")
    text = re.sub(r"\s+", "", text)
    return text


sources = {}
for path in SRC_DIR.glob("*.md"):
    body = norm(path.read_text(encoding="utf-8"))
    sources[path.name] = body
    sources[f"title::{path.stem}"] = norm(path.stem)
for path in EXTRA_CORPUS:
    if path.exists():
        sources[path.name] = norm(path.read_text(encoding="utf-8"))

notes = NOTES.read_text(encoding="utf-8")
quotes = re.findall(r"「([^「」]{6,})」", notes)

missing = []
for q in quotes:
    nq = norm(q)
    if not any(nq in body for body in sources.values()):
        missing.append(q)

print(f"total 「」 quotes checked: {len(quotes)}")
print(f"NOT FOUND verbatim in any source: {len(missing)}")
for q in missing:
    print("  MISSING:", q[:120])

sys.exit(1 if missing else 0)
