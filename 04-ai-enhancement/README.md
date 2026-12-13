# 04 · AI 增强导航

收录面向 HarmonyOS 开发的 AI 工具、知识服务、Skill 与 MCP 方案。

## AI 开发工具

- [BitFun](https://github.com/GCWing/BitFun/tree/main) - 开源 AI Agent 工作区与代码迁移工具，支持 HarmonyOS 原生移动端接入 <!-- verified: 2026-12-13 -->
- [DevEco Code](https://gitcode.com/openharmony-sig/deveco-code) - OpenHarmony SIG 主导的 HarmonyOS AI Agent，支持代码生成、构建、运行、调试与知识检索
- [DevEco CLI](https://gitcode.com/openharmony-sig/deveco-cli) - 面向各类 AI Agent 的 HarmonyOS 标准化接口，支持工具集、知识库和 Skills 集成
- [HarmonyOS开发助手](https://developer.huawei.com/consumer/cn/doc/start/hosdevassistant-intro-0000002588328126?ha_source=awesome) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 面向 HarmonyOS 应用和元服务开发的官方 AI 插件 <!-- verified: 2026-11-05 -->

## AI 三方库适配实战文章

- [AI 三方库适配实战文章](AI_articles.md) - 按技术分类的 23 篇 AI 三方库适配实战文章

## 格物市场（Matrix）

- [鸿蒙格物市场（Matrix）](https://matrix.openharmony.cn/) - OpenHarmony AI 技能聚合平台，提供 Skill、MCP、Plugin 与 SkillSet 的检索、下载和场景化组合（[官方介绍](https://developer.huawei.com/consumer/cn/doc/guidebook/aitech2026-3-3-0000002656609186)）

### 热门精选 Skill

- [hmos-arkui-develop-skill](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/02-development/arkui/hmos-arkui-develop-skill/SKILL.md) - ArkUI 代码开发助手，遵循状态管理、布局与性能最佳实践
- [hmos-arkts-knowledge-retriever](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/02-development/arkts/hmos-arkts-knowledge-retriever/SKILL.md) - ArkTS 文档与语法知识检索
- [hmos-arkts-syntax-checker](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/02-development/arkts/hmos-arkts-syntax-checker/SKILL.md) - ArkTS 语法检查、自动修复与构建
- [hmos-arkts-deprecated-interface-checker](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/02-development/arkts/hmos-arkts-deprecated-interface-checker/SKILL.md) - 废弃 SDK 接口检查与迁移建议
- [hmos-arkui-statemgt-migration](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/02-development/arkui/hmos-arkui-statemgt-migration/SKILL.md) - ArkUI 状态管理 V1 到 V2 迁移
- [hmos-local-test](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/03-test/hmos-local-test/SKILL.md) - ArkTS/JS 单元测试与覆盖率统计
- [hmos-arkui-knowledge-retriever](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/02-development/arkui/hmos-arkui-knowledge-retriever/SKILL.md) - ArkUI API 与最佳实践检索
- [hmos-multidevice-screen-window-size](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/06-solutions/multi-device/hmos-multidevice-screen-window-size/SKILL.md) - 多设备响应式布局与窗口尺寸适配
- [hmos-multidevice-scenario-entry](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/06-solutions/multi-device/hmos-multidevice-scenario-entry/SKILL.md) - 多设备适配场景入口与任务分诊
- [hmos-jscrash-analysis](https://gitcode.com/HarmonyOS_Skills/harmonyos-agent-skills/blob/main/06-solutions/stability/hmos-jscrash-analysis/SKILL.md) - ArkTS/JS 闪退日志分析

## MCP 服务（给 AI 助手接上鸿蒙）

- 🌟 [鸿蒙开发者知识 MCP](https://developer.huawei.com/consumer/cn/doc/start/hosknowledgemcp-0000002664603963) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方知识检索 MCP，提供鸿蒙开发文档、API 参考、开发指南与最佳实践查询 <!-- verified: 2026-09-14 -->
- [harmony-mcp](https://www.npmjs.com/package/@yujiamei/harmony-mcp) - 将 HDC 设备自动化接入 AI 工作流，支持装包、调试和环境检查 <!-- verified: 2026-09-14 -->

## Skill / 流程资产

- 🌟 [本仓 AI 开放索引](../ai-open/README.md) - 全仓条目的结构化索引与 Agent Skill 示例，可用于鸿蒙技术选型问答 <!-- verified: 2026-09-14 -->

## AI Native 工具鸿蒙化使用指引

- **Claude Code / Cursor / Cline 接鸿蒙知识**：优先接入 harmonyos-docs MCP，配合 best-practices Skill，提高 ArkTS 代码生成质量；
- **端侧智能体**：小艺开放平台支持 MCP 插件注册，自部署 MCP Server 可接入鸿蒙智能体生态；
- **通用 AI 编程工具**：生成 ArkTS 后应执行 hvigor 构建验证，装饰器、状态管理 V2 等鸿蒙约束仍需人工复核。

- 🧩 鸿蒙报错智能诊断 MCP：聚合构建、运行和签名错误案例并提供修复路径的诊断 MCP（[认领](../wanted/README.md) #8）
- 🧩 AI 生成 ArkUI 的质量评测基准：评估 AI 生成 ArkUI 代码的可编译率与规范符合度的公开评测集（[认领](../wanted/README.md) #9）

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
