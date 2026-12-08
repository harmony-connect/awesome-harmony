# 04 · 鸿蒙 AI 增强解决方案导航

> AI 时代的鸿蒙开发，姿势已经变了：文档不用翻，问 Agent；代码不用全写，AI 补；设备不用手点，MCP 帮你操作。
> 本章收两类：**AI 开放能力（MCP/Skill/插件）** 与 **AI Native 工具的鸿蒙化使用指引**。
>
> 阅读提示：🌟 是主编精选；🧩 是**生态缺口**——欢迎认领补齐。

## 官方 AI 能力

### 🌟 [DevEco CodeGenie](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ide-codegenie) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**IDE 内置 AI 助手：鸿蒙问答（RAG）、代码生成、万能卡片生成，原厂外挂。**

- **核心能力**：鸿蒙知识智能问答（官方语料 RAG）/ ArkTS·C++ 代码生成与补全 / 万能卡片工程生成 / 编译报错智能分析
- **上手**：DevEco Studio 5.0.3.403+ 自带或插件市场安装，华为账号登录即用
- **注意**：官方口径"智能问答 85% 场景能给准确方案"，剩下 15% 记得核对文档

<!-- verified: 2026-09-14 -->

### [DevEco Code / DevEco CLI](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**HDC 2026 发布的 Agent 化工具链，AI 深度参与编码→构建→调试→修复闭环。**

- **核心能力**：CLI 化工程操作（天然适配 Agent 调用）/ AI 自主完成构建验证与故障修复
- **适用**：HarmonyOS 7（API 26）时代的开发主力形态，建议团队尽早建立使用习惯

<!-- verified: 2026-09-14 -->

### [HarmonyOS开发助手](https://developer.huawei.com/consumer/cn/doc/start/hosdevassistant-intro-0000002588328126?ha_source=awesome) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) 

**专为HarmonyOS应用/元服务开发者设计的AI插件。**

- **核心能力**：以自然语言对话为核心交互方式，提供一站式生成元服务、小程序转元服务、三方库鸿蒙化以及多设备适配能力。
- **适用**：支持在DevEco Studio、HBuilderX、VS Code及其衍生IDE（Cursor、码道、TRAE CN、CodeBuddy等）上安装使用，支持情况见官方文档说明。

<!-- verified: 2026-11-05 -->


## AI 三方库适配实战（PGC）

- [AI 三方库适配工具 PGC 技术案例](AI_PGC_Articles.md)：按技术分类汇聚 23 篇 AI 三方库适配实战文章

## MCP 服务（给 AI 助手接上鸿蒙）

### 🌟 [HarmonyOS 开发者文档 MCP](https://developer.harmonyos.cool/blog/harmonyos-docs-mcp/)

**万篇官方指南 + 3786 篇 API 参考封装成 MCP 检索服务，一行 URL 让 AI 查官方文档。**

- **核心能力**：官方指南与 API 参考的全文检索 / streamable-http 协议 / 持续同步官方更新
- **上手**：MCP 客户端配置加 `"url": "https://mcp.developer.harmonyos.cool/mcp"`，Claude Code/Cursor/Continue 通用
- **注意**：这是治理 AI 鸿蒙幻觉的最有效手段——先检索官方文档，再生成代码

<!-- verified: 2026-09-14 -->

### [harmonyos-best-practices-mcp](https://github.com/2351548518/harmonyos-best-practices-mcp)

**鸿蒙开发最佳实践检索 MCP，让 AI "先检索官方推荐做法再写代码"。**

- **核心能力**：官方最佳实践语料检索 / 配套 Skill（自动走"先检索后编码"流程）
- **上手**：`npx -y harmonyos-best-practices-mcp@latest` 即可挂载，Skill 复制到 `~/.claude/skills/`
- **注意**：与上面的文档 MCP 互补——一个查 API，一个查"该怎么写"

<!-- verified: 2026-09-14 -->

### [harmonyos-ui-inspector-mcp](https://github.com/withwz/harmonyos-ui-inspector-mcp)

**让大模型感知并操作真实鸿蒙设备：看 UI 树、截图、点击滑动。**

- **核心能力**：hidumper 取窗口列表与 UI 组件树 / 截图 / hdc 点击滑动返回 / 应用重启
- **上手**：`npm install -g harmonyos-rn-ui-mcp-server`，MCP 配置里指定 HDC_PATH
- **适用**：UI 自动化巡检、AI 驱动的界面验收测试

<!-- verified: 2026-09-14 -->

### [harmony-mcp](https://www.npmjs.com/package/@yujiamei/harmony-mcp)

**把 HDC 设备自动化接入 AI 工作流，装包、调试、环境检查一句话指挥。**

- **核心能力**：环境检查 / 编译诊断 / HDC 设备自动化（多设备支持）/ 卸载等危险操作带 destructive 标记
- **上手**：`npx -y @yujiamei/harmony-mcp`，或 `harmony-mcp.json` 指定 hdc 路径
- **注意**：真机需开开发者模式；卸载类操作有安全提示，别给 AI 乱授权

<!-- verified: 2026-09-14 -->

## Skill / 流程资产

### [harmonyos6 开发规范 Skill（Codex）](https://github.com/luweisong-R/harmonyos6-0exp-guide-codex)

**给 Codex 装上的鸿蒙 6 开发工作流 Skill。**

- **核心能力**：官方工具优先策略 / HDS 与 ArkUI 规范约束 / 排障路径（构建失败、签名失败、设备不可用）
- **适用**：用 Codex 做鸿蒙开发的团队，先装它再开工

<!-- verified: 2026-09-14 -->

### 🌟 [本仓 AI 开放索引](../ai-open/README.md) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**全仓条目的结构化索引 + Agent Skill 示例，接入即可做鸿蒙技术选型问答。**

- **核心能力**：catalog.json（条目+留白全量结构化）/ awesome-harmony-advisor Skill 示例 / MCP 化设计草案
- **上手**：Agent 直接 fetch `ai-open/catalog.json` 消费；Skill 拷进 Agent skills 目录
- **注意**：catalog 由脚本从章节 MD 派生，真源永远是各章节

<!-- verified: 2026-09-14 -->

## AI Native 工具鸿蒙化使用指引

- **Claude Code / Cursor / Cline 接鸿蒙知识**：优先挂 harmonyos-docs MCP（上文第一条），配合 best-practices Skill，生成质量肉眼可见提升；
- **端侧智能体**：小艺开放平台支持 MCP 插件注册（标准注册 + 魔搭导入两通道），自部署 MCP Server 可零适配接入鸿蒙智能体生态；
- **通用 AI 编程工具**：生成 ArkTS 后务必过一遍 hvigor 构建验证——AI 对鸿蒙特有约束（装饰器、状态管理 V2）的理解仍需人工兜底。

### 🧩 留白 · 鸿蒙报错智能诊断 MCP

> **此处有缺口**：hvigor 构建报错、运行时错误码、签名翻车的案例语料散落在论坛帖子里，缺一个检索型 MCP 让 AI 直接给出修复路径——这是 AI 辅助最高频的场景。

- **期望形态**：MCP Server + 报错语料库
- **认领**：提 Issue 认领 → 评审收录（[wanted 总榜](../wanted/README.md) #8）

### 🧩 留白 · AI 生成 ArkUI 的质量评测基准

> **此处有缺口**：各家 AI 工具生成 ArkUI 代码的可编译率、规范符合度，缺公开评测集与基准，选型只能靠体感。

- **期望形态**：评测集 + 跑分脚本
- **认领**：（[wanted 总榜](../wanted/README.md) #9）

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
