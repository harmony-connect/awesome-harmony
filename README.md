# awesome-harmony

> 鸿蒙生态精选能力全景图：一三方精选库、工具链、跨平台方案、AI 增强与场景化打法。
> 一份让你少翻 100 篇水文、少踩 50 个坑的技术选型导航。

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](https://creativecommons.org/publicdomain/zero/1.0/)
[![收录标准](https://img.shields.io/badge/收录标准-严格-blue.svg)](docs/inclusion-policy.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## 这是什么

做鸿蒙开发最痛苦的事，不是写代码，是**找答案**：

- 官方文档只讲一方能力，"XX场景要用什么三方库、三方工具？" 得靠各种翻找、人肉求助；
- 搜出来的内容很多是过时内容、营销内容；
- 各种能力/方案散落在 Github、GitCode、Gitee、掘金、公众号等众多平台上，想看个全景，想找个靠谱的能力/方案太累了

这个仓库就干一件事：**把鸿蒙开发要用到的方方面面的技术、工具、方案，按"精选 + 验证过"的标准盘点出来**，一句话讲清每个东西是干嘛的，让你 5 分钟完成技术选型（**或者让你的Agent快速完成技术选型**）。

## 章节导航

| 章节 | 一句话定位 | 去哪 |
|---|---|---|
| **01 关键库能力导航** | 包管理、UI、路由、网络、存储、多媒体、安全……写代码的弹药库 | [01-core-libraries](01-core-libraries/README.md) |
| **02 关键工具链导航** | 按开发者旅程（编码→调试→测试→发布→运营）盘点顺手的家伙事 | [02-toolchain](02-toolchain/README.md) |
| **03 跨平台框架导航** | Flutter / RN / Taro / uni-app x / KMP 鸿蒙化全景与插件映射 | [03-cross-platform](03-cross-platform/README.md) |
| **04 AI 增强导航** | Skill、MCP 服务、Agent 资产——AI 时代的鸿蒙开发姿势 | [04-ai-enhancement](04-ai-enhancement/README.md) |
| **05 资产复用导航** | C 库、JS 库、设计稿、小程序……存量资产怎么搬进鸿蒙 | [05-asset-reuse](05-asset-reuse/README.md) |
| **06 PC开发导航** | Electron/Qt 复用、Go/Java/Node/Python/Rust 运行时嵌入……PC全套补给 | [06-pc-dev-resources](06-pc-dev-resources/README.md) |
| **07 场景化方案导航** | 金融、音视频、电商、出行……垂域场景的组合拳打法 | [07-scenario-based](07-scenario-based/README.md) |
| **08 痛点专项导航** | 一多、流转、跨应用通信、动态化……硬骨头的当前最优解 | [08-pain-points](08-pain-points/README.md) |
| **🧩 留白招募总榜** | 生态缺口清单，想刷存在感/攒影响力从这入手 | [wanted](wanted/README.md) |
| **🤖 AI 开放资产** | 给 Agent 用的结构化索引、Skill 与 MCP 化方案 | [ai-open](ai-open/README.md) |

## 我想…… 直达电梯

| 我想…… | 去看 |
|---|---|
| 找个弹窗/图表/图片加载库 | [01 → UI 与组件](01-core-libraries/README.md) |
| 找顺手的开发/调试/测试/发布工具 | [02 → 工具链](02-toolchain/README.md) |
| 把 Flutter/RN 工程搬上鸿蒙 | [03 跨平台](03-cross-platform/README.md) |
| 让 AI 助手懂鸿蒙开发 | [04 AI 增强](04-ai-enhancement/README.md) |
| 把设计稿变成 ArkUI 代码 | [05 → D2C](05-asset-reuse/README.md) |
| 获取PC开发全量资源 | [06 → PC开发](06-pc-dev-resources/README.md) |
| 做金融 App 过安全合规 | [07 → 金融交易](07-scenario-based/README.md) |
| 搞一多/流转/跨应用通信 | [08 痛点专项](08-pain-points/README.md) |
| 给生态做贡献但不知道做啥 | [wanted 总榜](wanted/README.md) |

## 标签怎么看

| 标记 | 含义 |
|---|---|
| ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) | 官方能力：华为或 OpenHarmony 官方出品 |
| 🌟 | 主编精选：同品类里的推荐答案 |
| 🧩 | 留白招募：看到它说明这块还缺公认答案，欢迎认领🎉 |

## 参与共建

- **报料/纠错**：提 Issue，格式见 [CONTRIBUTING.md](CONTRIBUTING.md)；
- **认领留白**：各章节正文里的 🧩 块都可以认领（[wanted](wanted/README.md) 是聚合总榜），成果达标即收录；
- **三条红线**：不收没验证过的、不收营销稿、不收官方能力的搬运复读。

> 本仓库内容遵循 [CC0-1.0](LICENSE)，随便用，注明出处更欢迎。
> 条目信息有时会效性，每个条目带 `verified` 时间戳（HTML 注释，CI 可查），过期信息会以季度为周期复检。

## 收录原则

1. **三方优先**：优先收录三方优质开闭源 SDK、框架、插件与社区方案；一方能力只收"必备且关键"的少数（如 HUKS、RCP）。
2. **一句话讲清**：每个条目必须一句话说清核心定位与功能，不讲废话。
3. **宁缺毋滥**：每条收录都经过人工验证（验证流程见 [docs/verification.md](docs/verification.md)），宁留白，不收水货。
4. **留白也是内容**：高频刚需但生态有缺口的地方，我们明确挂出 🧩 招募，写清缺什么、要什么——这是给贡献者的藏宝图。

完整规则：[docs/inclusion-policy.md](docs/inclusion-policy.md)（收录准入）、[CONTRIBUTING.md](CONTRIBUTING.md)（怎么投稿）。

---



*维护者寄语：这个仓库的价值不在"多"，在"信得过"。每条收录背后都是一次人工验证。*
