# 🤖 AI 开放资产（ai-open）

> 这个目录是给 **Agent** 看的，不是给人看的。
> 目标：让任何 AI 助手接入本仓后，都能做鸿蒙技术选型问答、方案推荐、缺口分析。

## 目录里有什么

```
ai-open/
├── README.md                    # 本文件
├── catalog.json                 # 全仓条目的结构化索引（机器可读，scripts/build_catalog.py 生成）
├── mcp/
│   └── README.md                # 本仓 MCP 化的设计草案与接入指引
└── skills/
    └── harmony-awesome-advisor/
        └── SKILL.md             # Agent Skill 示例：教 AI 用本仓做技术选型
```

## catalog.json：结构化索引

由 `scripts/build_catalog.py` 从各章节 README 自动解析生成，字段：

| 字段 | 说明 |
|---|---|
| `name` | 条目名称 |
| `url` | 一手来源链接 |
| `description` | 一句话定位 |
| `chapter` | 所属章节（01-core-libraries 等） |
| `tags` | 标签（官方/三方·开源/三方·商业/社区·开源） |
| `featured` | 是否主编精选（🌟） |
| `verifiedAt` | 人工验证日期 |

> Agent 用法：直接 fetch 本文件，按 `chapter`/`tags`/关键词检索，把 `description` 作为答案素材。
> 注意：索引是派生物，**真源永远是各章节 README**。

## 设计原则

1. **单一真源**：条目只维护在章节 MD 里，catalog.json 由脚本生成，杜绝两处不一致；
2. **格式即契约**：条目单行格式（见[收录规则](../docs/inclusion-policy.md)）既是给人读的排版，也是给机器解析的协议；
3. **留白也开放**：wanted 清单同样适合 Agent 消费（"有什么可以贡献的"这类问题）。

## 路线图

- ✅ v0.1：catalog.json + Skill 示例 + MCP 设计草案
- 🔲 v0.2：catalog 自动生成接入 CI（留白 #22）
- 🔲 v0.3：本仓 MCP Server 实现（见 mcp/README.md，可认领）
