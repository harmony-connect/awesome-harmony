#!/usr/bin/env python3
"""harmony-awesome 条目格式检查器（v0.2 卡片式契约）。

条目格式（各章节 README）：
  ### 🌟 名称 `标签`                      ← 🌟 可选；标签必填
  > 一句话定位（散文 ≤60 字）
  - **链接**：https://...
  - **核心能力**：...                      ← 可选
  - **上手**：...                          ← 可选
  - **注意**：...                          ← 可选
  <!-- verified: YYYY-MM-DD -->

留白块格式（不参与条目校验）：
  ### 🧩 留白 · 缺口名称

检查项：
  1. 标题行：标签合法（官方/官方·开源/三方·开源/三方·商业/社区·开源）
  2. 必须有 "> " 定位行，散文 ≤60 字，无营销水词
  3. 必须有链接行且为 http(s)
  4. 同章节内链接不允许重复（门户型链接豁免）
  5. verified 时间戳缺失给警告
退出码：0 通过；1 有错误。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_FILES = sorted(ROOT.glob("0*/README.md"))

ALLOWED_TAGS = {"官方", "官方·开源", "三方·开源", "三方·商业", "社区·开源"}
BAD_WORDS = ("非常好用", "强烈推荐", "史上", "全网最全", "yyds", "绝绝子")

TITLE_RE = re.compile(r"^### (?P<featured>🌟 )?(?P<name>.+?) `(?P<tag>[^`]+)`\s*$")
WANTED_RE = re.compile(r"^### 🧩 留白 · .+")
LINK_RE = re.compile(r"^- \*\*链接\*\*：(https?://\S+|\.{1,2}/\S+)\s*$")
QUOTE_RE = re.compile(r"^> (?P<desc>.+)$")
VERIFIED_RE = re.compile(r"<!--\s*verified:\s*(?P<verified>\d{4}-\d{2}-\d{2})\s*-->")

# 门户型链接：官方文档中心/聚合仓等被多个条目共用的入口，豁免重复检查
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
        if WANTED_RE.match(line):
            i += 1
            continue
        m = TITLE_RE.match(line)
        if not m:
            i += 1
            continue
        # 命中一个条目卡片
        total += 1
        tag = m.group("tag").strip()
        if tag not in ALLOWED_TAGS:
            errors.append(f"[标签] {loc} 非法标签 `{tag}`，允许值: {sorted(ALLOWED_TAGS)}")
        # 收集卡片体（到下一个 ### 或文件尾）
        body = []
        j = i + 1
        while j < len(lines) and not lines[j].startswith("### "):
            body.append(lines[j].rstrip())
            j += 1
        i = j
        # 定位行
        quotes = [QUOTE_RE.match(b) for b in body if QUOTE_RE.match(b)]
        if not quotes:
            errors.append(f"[定位] {loc} 缺少 '> ' 一句话定位行")
        else:
            desc = quotes[0].group("desc")
            prose = re.sub(r"`[^`]*`", "", desc)  # 包名/代码标识不计入散文长度
            if len(prose) > 60:
                warnings.append(f"[长度] {loc} 定位散文 {len(prose)} 字，建议 ≤60: {prose[:40]}...")
            for w in BAD_WORDS:
                if w in desc:
                    errors.append(f"[水词] {loc} 含营销词 `{w}`")
        # 链接行（http(s) 外链或仓内相对路径均可）
        link_m = next((LINK_RE.match(b) for b in body if LINK_RE.match(b)), None)
        if not link_m:
            errors.append(f"[链接] {loc} 缺少 '- **链接**：http...' 行")
        else:
            url = link_m.group(1)
            is_internal = url.startswith(("./", "../"))
            if not is_internal and url not in PORTAL_WHITELIST:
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
