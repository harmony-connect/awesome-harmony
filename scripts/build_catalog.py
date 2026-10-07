#!/usr/bin/env python3
"""从各章节 README 解析收录条目（v0.2 卡片式），生成 ai-open/catalog.json。

单一真源原则：条目只维护在章节 MD 里，本脚本负责派生机器可读索引。
用法：python3 scripts/build_catalog.py
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "ai-open" / "catalog.json"
CHAPTER_FILES = sorted(ROOT.glob("0*/README.md"))

CHAPTER_TITLES = {
    "01-core-libraries": "关键库能力导航",
    "02-toolchain": "关键工具链导航",
    "03-cross-platform": "跨平台框架解决方案导航",
    "04-ai-enhancement": "鸿蒙AI增强解决方案导航",
    "05-asset-reuse": "资产复用解决方案导航",
    "06-scenario-based": "场景化解决方案导航",
    "07-pain-points": "痛点专项方案导航",
}

TITLE_RE = re.compile(r"^### (?P<featured>🌟 )?(?P<name>.+?) `(?P<tag>[^`]+)`\s*$")
WANTED_RE = re.compile(r"^### 🧩 留白 · (?P<name>.+)$")
LINK_RE = re.compile(r"^- \*\*链接\*\*：(https?://\S+)\s*$")
QUOTE_RE = re.compile(r"^> (?P<desc>.+)$")
FIELD_RE = re.compile(r"^- \*\*(?P<key>核心能力|上手|注意|适用)\*\*：(?P<val>.+)$")
VERIFIED_RE = re.compile(r"<!--\s*verified:\s*(?P<verified>\d{4}-\d{2}-\d{2})\s*-->")

entries = []
wanted = []

for f in CHAPTER_FILES:
    chapter = f.parent.name
    lines = f.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        wm = WANTED_RE.match(line)
        tm = TITLE_RE.match(line)
        if not wm and not tm:
            i += 1
            continue
        body = []
        j = i + 1
        while j < len(lines) and not lines[j].startswith("### "):
            body.append(lines[j].rstrip())
            j += 1
        i = j
        if wm:
            quote = next((QUOTE_RE.match(b) for b in body if QUOTE_RE.match(b)), None)
            wanted.append({
                "name": wm.group("name").strip(),
                "chapter": chapter,
                "summary": quote.group("desc") if quote else "",
            })
            continue
        link = next((LINK_RE.match(b) for b in body if LINK_RE.match(b)), None)
        quote = next((QUOTE_RE.match(b) for b in body if QUOTE_RE.match(b)), None)
        verified = next((VERIFIED_RE.search(b) for b in body if VERIFIED_RE.search(b)), None)
        fields = {}
        for b in body:
            fm = FIELD_RE.match(b)
            if fm:
                fields[fm.group("key")] = fm.group("val")
        entries.append({
            "name": tm.group("name").strip(),
            "url": link.group(1) if link else "",
            "description": quote.group("desc").rstrip("。") if quote else "",
            "chapter": chapter,
            "chapterTitle": CHAPTER_TITLES.get(chapter, chapter),
            "tags": [tm.group("tag").strip()],
            "featured": bool(tm.group("featured")),
            "highlights": fields.get("核心能力", ""),
            "gettingStarted": fields.get("上手", ""),
            "note": fields.get("注意", fields.get("适用", "")),
            "verifiedAt": verified.group("verified") if verified else None,
        })

catalog = {
    "schema": "harmony-awesome/catalog@2",
    "generatedAt": date.today().isoformat(),
    "sourceOfTruth": "chapters 0*/README.md；本文件由 scripts/build_catalog.py 生成，请勿手改",
    "entryCount": len(entries),
    "wantedCount": len(wanted),
    "entries": entries,
    "wanted": wanted,
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"✅ 生成 {OUT.relative_to(ROOT)}：{len(entries)} 条目 + {len(wanted)} 留白")
