#!/usr/bin/env python3
"""awesome-harmony 条目格式检查器（v0.3 链接标题式契约）。

条目格式（各章节 README）：
  ### 🌟 [名称](https://链接) ![官方](徽章)      ← 🌟 与官方徽章均可选
  **一句话定位（加粗，散文 ≤60 字）**

  - **核心能力**：...                      ← 可选
  - **上手**：...                          ← 可选
  - **注意**：...                          ← 可选

  <!-- verified: YYYY-MM-DD -->

留白块格式（不参与条目校验）：
  ### 🧩 留白 · 缺口名称

检查项：
  1. 标题行：名称为 markdown 链接，只允许可选的「官方」徽章，无其它标签
  2. 必须有加粗定位行，散文 ≤60 字，无营销水词
  3. 链接不允许同章节重复（门户型链接豁免）
  4. verified 时间戳缺失给警告
退出码：0 通过；1 有错误。
"""
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_FILES = sorted(ROOT.glob("0*/README.md"))

OFFICIAL_BADGE_RE = re.compile(r"!\[官方\]\(https://img\.shields\.io/badge/[^)]+\)")
BAD_WORDS = ("非常好用", "强烈推荐", "史上", "全网最全", "yyds", "绝绝子")

TITLE_RE = re.compile(
    r"^### (?P<featured>🌟 )?\[(?P<name>.+?)\]\((?P<url>(?:https?://|\.{1,2}/|[A-Za-z0-9_./-]+\.md)[^)\s]*)\)"
    r"(?P<badge>( ?!\[[^\]]*\]\([^)]*\))?)\s*$"
)
BULLET_RE = re.compile(
    r"^- (?P<featured>🌟 )?\[(?P<name>.+?)\]\((?P<url>(?:https?://|\.{1,2}/|[A-Za-z0-9_./-]+\.md)[^)\s]*)\)"
    r"(?P<badge>\s+!\[官方\]\([^)]+\))?\s+-\s+(?P<desc>.+?)"
    r"(?:\s*<!--\s*verified:\s*(?P<verified>\d{4}-\d{2}-\d{2})\s*-->)?\s*$"
)
GAP_BULLET_RE = re.compile(
    r"^- 🧩 (?P<name>[^：]+)：(?P<summary>.+?)(?:（\[认领\]\([^)]+\)(?:\s*#\d+)?）)?\s*$"
)
WANTED_RE = re.compile(r"^### 🧩 留白 · .+")
QUOTE_RE = re.compile(r"^> (?P<desc>.+)$")
BOLD_RE = re.compile(r"^\*\*(?P<desc>.+)\*\*\s*$")
VERIFIED_RE = re.compile(r"<!--\s*verified:\s*(?P<verified>\d{4}-\d{2}-\d{2})\s*-->")

# 门户型链接：官方文档中心/聚合仓等被多个条目共用的入口，豁免重复检查
def is_official_doc_url(url):
    """官方徽章仅用于官网文档/官方中心仓明确收录的官方能力，以及确认的官方产品。"""
    if url.rstrip("/") in OFFICIAL_PRODUCT_URLS:
        return True
    u = urllib.parse.urlparse(url)
    host = u.netloc.lower()
    path = u.path.lower()
    if host in {"developer.huawei.com", "developer.harmonyos.com", "docs.openharmony.cn", "ohpm.openharmony.cn", "openharmony.cn", "www.openharmony.cn"}:
        return True
    return host in {"gitcode.com", "atomgit.com", "gitee.com"} and path.startswith("/openharmony/docs")


OFFICIAL_PRODUCT_URLS = {
    "https://gitcode.com/openharmony-sig/deveco-code",
    "https://gitcode.com/openharmony-sig/deveco-cli",
}

PORTAL_WHITELIST = {
    "https://developer.huawei.com/consumer/cn/doc/",
    "https://gitcode.com/tongzhanglao/harmony-utils",
    "https://gitcode.com/openharmony/docs",
}

errors = []
warnings = []
total = 0

for f in CHAPTER_FILES:
    chapter = f.parent.name
    seen_urls = {}  # 重复检测按章节隔离：跨章节重复引用是设计允许的
    lines = f.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        loc = f"{chapter}:{i + 1}"
        if WANTED_RE.match(line) or GAP_BULLET_RE.match(line):
            i += 1
            continue
        bm = BULLET_RE.match(line)
        if bm:
            total += 1
            url = bm.group("url")
            badge = (bm.group("badge") or "").strip()
            if badge and not OFFICIAL_BADGE_RE.fullmatch(badge):
                errors.append(f"[标签] {loc} 非法标记 `{badge}`，只允许 `![官方](shields徽章)`")
            if badge and not is_official_doc_url(url):
                errors.append(f"[标签] {loc} 官方徽章只能用于官网文档明确收录的官方能力，SIG/三方项目不得打标")
            desc = bm.group("desc")
            prose = re.sub(r"`[^`]*`", "", desc).replace("**", "")
            if len(prose) > 60:
                warnings.append(f"[长度] {loc} 定位散文 {len(prose)} 字，建议 ≤60: {prose[:40]}...")
            for w in BAD_WORDS:
                if w in desc:
                    errors.append(f"[水词] {loc} 含营销词 `{w}`")
            if url not in PORTAL_WHITELIST:
                if url in seen_urls:
                    errors.append(f"[重复] {loc} 链接与同章 {seen_urls[url]} 重复: {url}")
                else:
                    seen_urls[url] = loc
            if not bm.group("verified"):
                warnings.append(f"[验证戳] {loc} 缺少 verified 时间戳")
            i += 1
            continue
        m = TITLE_RE.match(line)
        if not m:
            i += 1
            continue
        # 命中一个条目卡片
        total += 1
        url = m.group("url")
        # 徽章合法性：只允许「官方」徽章，且至多一个
        badge = (m.group("badge") or "").strip()
        if badge:
            if not OFFICIAL_BADGE_RE.fullmatch(badge):
                errors.append(f"[标签] {loc} 非法标记 `{badge}`，只允许 `![官方](shields徽章)`，三方能力不加标记")
            elif not is_official_doc_url(url):
                errors.append(f"[标签] {loc} 官方徽章只能用于官网文档明确收录的官方能力，SIG/三方项目不得打标")
        # 收集卡片体（到下一个 ### 或文件尾）
        body = []
        j = i + 1
        while j < len(lines) and not lines[j].startswith("### "):
            body.append(lines[j].rstrip())
            j += 1
        i = j
        # 定位行：优先加粗行，兼容残留引用行（过渡期）
        bolds = [BOLD_RE.match(b) for b in body if BOLD_RE.match(b)]
        quotes = [QUOTE_RE.match(b) for b in body if QUOTE_RE.match(b)]
        dm = bolds[0] if bolds else (quotes[0] if quotes else None)
        if not dm:
            errors.append(f"[定位] {loc} 缺少加粗的一句话定位行（**...**）")
        else:
            desc = dm.group("desc")
            prose = re.sub(r"`[^`]*`", "", desc)  # 包名/代码标识不计入散文长度
            prose = prose.replace("**", "")
            if len(prose) > 60:
                warnings.append(f"[长度] {loc} 定位散文 {len(prose)} 字，建议 ≤60: {prose[:40]}...")
            for w in BAD_WORDS:
                if w in desc:
                    errors.append(f"[水词] {loc} 含营销词 `{w}`")
        # 链接重复
        if url not in PORTAL_WHITELIST:
            if url in seen_urls:
                errors.append(f"[重复] {loc} 链接与同章 {seen_urls[url]} 重复: {url}")
            else:
                seen_urls[url] = loc
        # verified 戳
        if not any(VERIFIED_RE.search(b) for b in body):
            warnings.append(f"[验证戳] {loc} 缺少 verified 时间戳")

print(f"共检查 {len(CHAPTER_FILES)} 个章节，{total} 个条目")
for w in warnings:
    print(f"  WARN  {w}")
for e in errors:
    print(f"  ERROR {e}")

if errors:
    print(f"\n❌ {len(errors)} 个错误，{len(warnings)} 个警告")
    sys.exit(1)
print(f"\n✅ 通过（{len(warnings)} 个警告）")
