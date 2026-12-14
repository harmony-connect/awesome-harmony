#!/usr/bin/env python3
"""从各章节 README 解析收录条目（v0.2 卡片式），生成 ai-open/catalog.json。

单一真源原则：条目只维护在章节 MD 里，本脚本负责派生机器可读索引。
用法：python3 scripts/build_catalog.py
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "ai-open" / "catalog.json"
COMMIT_DATE = subprocess.check_output(["git", "log", "-1", "--format=%cs"], cwd=ROOT, text=True).strip()
CHAPTER_FILES = sorted(ROOT.glob("0*/README.md"))

CHAPTER_TITLES = {
    "01-core-libraries": "关键库能力导航",
    "02-toolchain": "关键工具链导航",
    "03-cross-platform": "跨平台框架解决方案导航",
    "04-ai-enhancement": "鸿蒙AI增强解决方案导航",
    "05-asset-reuse": "资产复用解决方案导航",
    "06-pc-dev-resources": "PC 开发资源导航",
    "07-pain-points": "痛点专项方案导航",
}

TITLE_RE = re.compile(
    r"^### (?P<featured>🌟 )?\[(?P<name>.+?)\]\((?P<url>(?:https?://|\.{1,2}/|[A-Za-z0-9_./-]+\.md)[^)\s]*)\)"
    r"(?P<badge>( ?!\[[^\]]*\]\([^)]*\))?)?\s*$"
)
OFFICIAL_BADGE_RE = re.compile(r"!\[官方\]\(https://img\.shields\.io/badge/[^)]+\)")
BULLET_RE = re.compile(
    r"^- (?P<featured>🌟 )?\[(?P<name>.+?)\]\((?P<url>(?:https?://|\.{1,2}/|[A-Za-z0-9_./-]+\.md)[^)\s]*)\)"
    r"(?P<badge>\s+!\[官方\]\([^)]+\))?\s+-\s+(?P<desc>.+?)"
    r"(?:\s*<!--\s*verified:\s*(?P<verified>\d{4}-\d{2}-\d{2})\s*-->)?\s*$"
)
GAP_BULLET_RE = re.compile(
    r"^- 🧩 (?P<name>[^：]+)：(?P<summary>.+?)(?:（\[认领\]\([^)]+\)(?:\s*#\d+)?）)?\s*$"
)
WANTED_RE = re.compile(r"^### 🧩 留白 · (?P<name>.+)$")
QUOTE_RE = re.compile(r"^> (?P<desc>.+)$")
BOLD_RE = re.compile(r"^\*\*(?P<desc>.+)\*\*\s*$")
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
        gm = GAP_BULLET_RE.match(line)
        if gm:
            wanted.append({
                "name": gm.group("name").strip(),
                "chapter": chapter,
                "summary": gm.group("summary").strip(),
            })
            i += 1
            continue
        wm = WANTED_RE.match(line)
        if wm:
            summary = ""
            for k in range(i + 1, min(i + 8, len(lines))):
                qm = QUOTE_RE.match(lines[k].rstrip())
                if qm:
                    summary = qm.group("desc")
                    break
                if lines[k].startswith("### ") or lines[k].startswith("## "):
                    break
            wanted.append({
                "name": wm.group("name").strip(),
                "chapter": chapter,
                "summary": summary,
            })
            i += 1
            continue
        tm = TITLE_RE.match(line)
        bm = BULLET_RE.match(line)
        if bm:
            entries.append({
                "name": bm.group("name").strip(),
                "url": bm.group("url"),
                "description": bm.group("desc").rstrip("。"),
                "chapter": chapter,
                "chapterTitle": CHAPTER_TITLES.get(chapter, chapter),
                "official": bool(bm.group("badge")),
                "featured": bool(bm.group("featured")),
                "highlights": "",
                "gettingStarted": "",
                "note": "",
                "verifiedAt": bm.group("verified"),
            })
            i += 1
            continue
        if not wm and not tm:
            i += 1
            continue
        body = []
        j = i + 1
        while j < len(lines) and not lines[j].startswith("### ") and not lines[j].startswith("## "):
            body.append(lines[j].rstrip())
            j += 1
        i = j
        url = tm.group("url")
        bold = next((BOLD_RE.match(b) for b in body if BOLD_RE.match(b)), None)
        quote = next((QUOTE_RE.match(b) for b in body if QUOTE_RE.match(b)), None)
        verified = next((VERIFIED_RE.search(b) for b in body if VERIFIED_RE.search(b)), None)
        fields = {}
        for b in body:
            fm = FIELD_RE.match(b)
            if fm:
                fields[fm.group("key")] = fm.group("val")
        desc_src = bold.group("desc") if bold else (quote.group("desc") if quote else "")
        entries.append({
            "name": tm.group("name").strip(),
            "url": url,
            "description": desc_src.rstrip("。"),
            "chapter": chapter,
            "chapterTitle": CHAPTER_TITLES.get(chapter, chapter),
            "official": bool(tm.group("badge") and OFFICIAL_BADGE_RE.search(tm.group("badge"))),
            "featured": bool(tm.group("featured")),
            "highlights": fields.get("核心能力", ""),
            "gettingStarted": fields.get("上手", ""),
            "note": fields.get("注意", fields.get("适用", "")),
            "verifiedAt": verified.group("verified") if verified else None,
        })

catalog = {
    "schema": "awesome-harmony/catalog@2",
    "generatedAt": COMMIT_DATE,
    "sourceOfTruth": "chapters 0*/README.md；本文件由 scripts/build_catalog.py 生成，请勿手改",
    "entryCount": len(entries),
    "wantedCount": len(wanted),
    "entries": entries,
    "wanted": wanted,
}

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"✅ 生成 {OUT.relative_to(ROOT)}：{len(entries)} 条目 + {len(wanted)} 留白")
