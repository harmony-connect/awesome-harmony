# 04 · AI 增强导航

收录面向 HarmonyOS 开发的 AI 工具、知识服务、Skill 与 MCP 方案。

## AI 开发工具

- [DevEco Code](https://gitcode.com/openharmony-sig/deveco-code) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - OpenHarmony SIG 主导的 HarmonyOS AI Agent，支持代码生成、构建、运行、调试与知识检索
- [DevEco CLI](https://gitcode.com/openharmony-sig/deveco-cli) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 面向各类 AI Agent 的 HarmonyOS 标准化接口，支持工具集、知识库和 Skills 集成
- [HarmonyOS开发助手](https://developer.huawei.com/consumer/cn/doc/start/hosdevassistant-intro-0000002588328126?ha_source=awesome) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 面向 HarmonyOS 应用和元服务开发的官方 AI 插件 <!-- verified: 2026-11-05 -->
- [BitFun](https://github.com/GCWing/BitFun/tree/main) - 开源 AI Agent 工作区与代码迁移工具，支持 HarmonyOS 原生移动端接入 <!-- verified: 2026-12-13 -->
- 🌟 [鸿图智绘（harmony-draw-agent）](https://atomgit.com/gcw_7gdXzeEN/harmony-draw-agent) - 根据需求描述或鸿蒙工程源码生成可编辑的 draw.io 架构图、流程图和时序图 <!-- verified: 2026-12-24 -->
- 🌟 [HarmonyAIDraw](https://atomgit.com/Jiangbing321/HarmonyAIDraw) - 从鸿蒙工程生成流程图和 UML 图，也可将图转为 ArkTS 代码并编译检查 <!-- verified: 2026-12-24 -->
- [HarmonyPilot](https://atomgit.com/AI-SWE-SIG/HarmonyPilot) - 辅助鸿蒙代码生成、技术问答、测试和代码检查 <!-- verified: 2026-12-29 -->
- [ai-phone](https://github.com/dongxinsuperman/ai-phone) - 通过自然语言调度鸿蒙、Android与iOS设备并执行自动化任务 <!-- verified: 2026-12-29 -->
- [dsh-mobile](https://github.com/hyfdracula/dsh-mobile) - 从鸿蒙手机通过配对网关远程操作DeepSeek Harness <!-- verified: 2026-12-29 -->

## MCP 服务（给 AI 助手接上鸿蒙）

- 🌟 [鸿蒙开发者知识 MCP](https://developer.huawei.com/consumer/cn/doc/start/hosknowledgemcp-0000002664603963) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方知识检索 MCP，提供鸿蒙开发文档、API 参考、开发指南与最佳实践查询 <!-- verified: 2026-09-14 -->
- [harmony-mcp](https://www.npmjs.com/package/@yujiamei/harmony-mcp) - 将 HDC 设备自动化接入 AI 工作流，支持装包、调试和环境检查 <!-- verified: 2026-09-14 -->
- [codegenie-test](https://atomgit.com/devecoide/codegenie-test) - 为鸿蒙项目提供运行时调试、自动验证和包分发能力 <!-- verified: 2026-12-29 -->

- 🧩 鸿蒙报错智能诊断 MCP：聚合构建、运行和签名错误案例并提供修复路径的诊断 MCP（[认领](../wanted/README.md) #8）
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

## Skill / 流程资产

- 🌟 [本仓 AI 开放索引](../ai-open/README.md) - 全仓条目的结构化索引与 Agent Skill 示例，可用于鸿蒙技术选型问答 <!-- verified: 2026-09-14 -->
- 🌟 [flutter-ohos-skills](https://atomgit.com/Gitxiaozhu-oss/flutter-ohos-skills) - 辅助 Flutter 工程迁移到鸿蒙，涵盖插件桥接、构建签名和真机调试 <!-- verified: 2026-12-24 -->
- 🌟 [flutter-ohos-expert-agent](https://atomgit.com/zacksleo/flutter-ohos-expert-agent) - 分析 Flutter 插件依赖，为鸿蒙迁移选择替代库或生成桥接代码 <!-- verified: 2026-12-24 -->
- [skill-arkts-syntax-assistant](https://github.com/SummerKaze/skill-arkts-syntax-assistant) - 提供ArkTS语法学习与编码辅助技能 <!-- verified: 2026-12-29 -->
- [harmonyos-ai-skill](https://github.com/DengShiyingA/harmonyos-ai-skill) - 为不同编程助手生成可复用的鸿蒙开发知识包 <!-- verified: 2026-12-29 -->
- [harmonyos-agent-skills](https://atomgit.com/HarmonyOS_Skills/harmonyos-agent-skills) - 为智能编程助手提供鸿蒙应用开发技能 <!-- verified: 2026-12-29 -->
- [ohos-sdd](https://atomgit.com/oshunter/ohos-sdd) - 将OpenHarmony多仓开发的需求、设计与质量检查整合为工作流 <!-- verified: 2026-12-29 -->
- [AI辅助设计](https://atomgit.com/zhufenghao/AI-assisted-design) - 从需求分析生成设计稿，并复用设计流程中的技能 <!-- verified: 2026-12-29 -->
- [arkts-skills](https://atomgit.com/Maxi_241437/arkts-skills) - 为ArkTS编码、检视与调试提供可追溯的技术资料 <!-- verified: 2026-12-29 -->
- [HapRay-Skill](https://atomgit.com/SMAT/HapRay-Skill) - 按性能问题类型组合HapRay分析工具和诊断流程 <!-- verified: 2026-12-29 -->
- [ohos-marketplace](https://atomgit.com/oshunter/ohos-marketplace) - 发布OpenHarmony开发插件及安装所需的元数据 <!-- verified: 2026-12-29 -->
- [harmony-next.skills](https://github.com/linhay/harmony-next.skills) - 为编程助手提供可离线使用的鸿蒙开发资料 <!-- verified: 2026-12-29 -->

- 🧩 AI 生成 ArkUI 的质量评测基准：评估 AI 生成 ArkUI 代码的可编译率与规范符合度的公开评测集（[认领](../wanted/README.md) #9）

## 端侧 AI 应用

- [ChatDemo](https://atomgit.com/GenerativeUI/ChatDemo) - 集成大模型对话、流式数据解析与动态界面渲染 <!-- verified: 2026-12-29 -->
- [OrcaBuddy](https://atomgit.com/gcw_G0TDQQW1/OrcaBuddy) - 结合拍图释义和情景对话辅助英语学习 <!-- verified: 2026-12-29 -->
- [MiniCPM-V-Apps](https://github.com/OpenBMB/MiniCPM-V-Apps) - 在移动设备上离线运行多模态对话应用 <!-- verified: 2026-12-29 -->

## AI 三方库适配实战文章

- [AI 三方库适配实战文章](AI_articles.md) - 按技术分类的 28 篇 AI 三方库适配实战文章

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
