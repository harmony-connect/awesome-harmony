# awesome-harmony MCP 化设计草案

> 状态：**设计草案，欢迎认领实现**（对应 wanted #22 延伸课题）。
> 目标：把本仓变成 Agent 的原生能力——`awesome-harmony` MCP Server。

## 为什么值得做

本仓的 catalog.json 已经是结构化数据，包一层 MCP，AI 助手就能直接回答：

- "鸿蒙上图片加载用什么？" → 查 catalog，返回 ImageKnifePro + 一句话理由；
- "我要做金融 App，安全方面要接什么？" → 返回 06 章金融配方；
- "有什么生态缺口可以认领？" → 返回 wanted 清单。

## 工具面设计（Tools）

| Tool | 入参 | 返回 | 说明 |
|---|---|---|---|
| `search_entries` | `query`, `chapter?`, `tag?` | 匹配条目列表 | 全文/关键词检索 catalog |
| `get_chapter` | `chapterId` | 章节条目全集 | 按章节拉取 |
| `get_scenario` | `scenario` | 场景配方 | 06 章场景化组合 |
| `list_wanted` | `level?` | 缺口清单 | wanted 总榜查询 |

## 实现要点

- **数据源**：直接读仓库 `ai-open/catalog.json`（或启动时从 GitHub raw 拉取并缓存）；
- **运行时**：Node/Python 均可，stdio 传输优先（Claude Code / Cursor / Cline 都能挂）；
- **冷启动体积**：catalog 全量 < 100KB，可整个塞进内存，检索用简单包含匹配就够用；
- **更新策略**：catalog 带 `generatedAt`，Server 侧做 24h 缓存 + 后台刷新。

## 参考实现样板

社区已有多个鸿蒙 MCP 可抄作业（配置方式、发布到 npm 的姿势）：

- [harmonyos-docs-mcp](https://developer.harmonyos.cool/blog/harmonyos-docs-mcp/) — 文档检索型；
- [harmonyos-best-practices-mcp](https://github.com/2351548518/harmonyos-best-practices-mcp) — 语料检索型（npx 即装）；
- [harmonyos-ui-inspector-mcp](https://github.com/withwz/harmonyos-ui-inspector-mcp) — 设备操控型。

## 认领

按 [wanted](../../wanted/README.md) 流程认领。产出要求：可 `npx` 直接启动 + 四工具全实现 + README 写清客户端配置方法。
