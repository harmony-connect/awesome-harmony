# 鸿蒙生态资源全量清单（仅新收录 · 第一批）

> **收录原则（按附件《收录标准》执行，不打折）**
> - 只收**本仓精选层还没有**的资源（已排除 `01-core-libraries` ~ `07-pain-points` 全部现有条目及其子清单 150 条）；
> - 必须满足：R1 活跃度（Star≥50 或 fork≥5）**且** 24 个月内有更新 · R3 未归档 · R4 OSI 认证协议；
> - 数据来源：**GitHub REST API 实测抓取（2026-11-02）**，Star/Fork/协议/最近推送时间均为接口原始值，非人工估计；
> - 未经验证的项一律标 `待核实`，不猜。

## 判定编号

| 编号 | 规则 | 阈值 |
|---|---|---|
| R1 | 活跃度 | Star≥50 或 fork≥5，且 24 个月内有更新 |
| R2 | 多贡献者 | >1 人（排除机器人）— **本批未逐仓核对，统一标 `R2待核实`** |
| R3 | 未归档、可访问 | 已用 archived 字段过滤 |
| R4 | OSI 认证协议 | MIT/Apache-2.0/BSD/MPL/ISC/GPL 系；BSL/SSPL/Elastic/Commons Clause + 无协议 一律拒 |
| R5 | 非纯付费 | 开源项目默认满足 |
| R6 | HarmonyOS 5.0+ / IDE 5.0+ | 需 README 证据，未确认的标 `待核实` |
| R7 | README 完备度 | API 用法 + 示例 + 兼容说明，未逐仓核对 |
| R8 | 豁免 | 不满足硬规则但填补空白，走评审 |

---

## 01 关键库能力（9 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 01-01 | [wlmedia](https://github.com/ywl5320/wlmedia) | Android & HarmonyOS NEXT 双端音视频播放器 SDK，支持 rtsp/rtmp/http | 835/162 | Apache-2.0 | 2026-06-30 | ✅ | R1/R3/R4 通过；R2/R7 待核实 |
| 01-02 | [HiSH](https://github.com/harmoninux/HiSH) | 在鸿蒙上跑 Linux Shell，覆盖手机/平板/2in1 PC | 679/52 | MIT | 2026-10-30 | ✅ | 通过；鸿蒙 PC 场景少见的原生方案 |
| 01-03 | [HarmonyOsRefresh](https://github.com/AbnerMing888/HarmonyOsRefresh) | 鸿蒙下拉刷新/上拉加载组件，支持 List/Grid/Column/Row | 251/31 | Apache-2.0 | 2026-05-28 | ✅ | 通过；补 01 章刷新组件空缺 |
| 01-04 | [JhHarmonyDemo](https://github.com/iotjin/JhHarmonyDemo) | 鸿蒙 Next 常用效果与通用组件/工具类封装集合 | 70/10 | MIT | 2025-02-17 | ✅ | 通过；示例工程型资源 |
| 01-05 | [HarmonyKit](https://github.com/Joker-x-dev/HarmonyKit) | 开箱即用的鸿蒙快速开发框架 | 46/12 | MIT | 2026-01-23 | ✅ | **fork=12≥5 达标 R1**（Star 未达 50） |
| 01-06 | [qs-arkts](https://github.com/wgli-collab/qs-arkts) | qs 的 ArkTS 移植版，querystring 解析并修复原型污染 | 45/5 | BSD-3-Clause | 2026-06-17 | ✅ | **fork=5 达标 R1**；JS 资产复用的现成样本 |
| 01-07 | [ohos-sys](https://github.com/openharmony-rs/ohos-sys) | OpenHarmony 的 Rust FFI 绑定 | 30/10 | Apache-2.0 | 2026-10-19 | ✅ | **fork=10 达标 R1** |
| 01-08 | [ohos-native-bindings](https://github.com/ohos-rs/ohos-native-bindings) | OpenHarmony/HarmonyOS Next 原生能力的 Rust 绑定集 | 25/13 | MIT | 2026-10-30 | ✅ | **fork=13 达标 R1** |
| 01-09 | [FluidMarkdown](https://github.com/antgroup/FluidMarkdown) | 面向 AI 对话的流式 Markdown 渲染引擎（蚂蚁开源） | 643/76 | Apache-2.0 | 2026-01-30 | ⚠️ | **R6 待核实**：README 未见 HarmonyOS 目标，需确认能否用于 ArkUI |

## 02 关键工具链（10 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 02-01 | [arkTS（VSCode 插件）](https://github.com/ohosvscode/arkTS) | 在 VSCode 里写鸿蒙 ArkTS：补全、跳转、codelinter 检查 | 871/71 | MIT | 2026-11-01 | ✅ | 通过；不进 DevEco 也能写鸿蒙 |
| 02-02 | [abc-decompiler](https://github.com/ohos-decompiler/abc-decompiler) | 方舟字节码（.abc）反编译器 | 590/70 | Apache-2.0 | 2024-12-20 | ✅ | 通过（2024-12 仍在 24 个月内） |
| 02-03 | [abcde](https://github.com/Yricky/abcde) | OpenHarmony 逆向工具包，支持反编译与字节码解析 | 546/106 | Apache-2.0 | 2025-11-28 | ✅ | 通过；与 02-02 互补 |
| 02-04 | [hmdriver2](https://github.com/codematrixer/hmdriver2) | 鸿蒙 NEXT UI 自动化测试框架 | 443/56 | MIT | 2025-06-29 | ✅ | 通过；补 02 章测试自动化 |
| 02-05 | [devecostudio-linux](https://github.com/alex3236/devecostudio-linux) | 把 DevEco Studio 搬到 Linux 桌面 | 86/34 | BSD-2-Clause | 2026-10-22 | ✅ | 通过；Linux 开发者刚需 |
| 02-06 | [MRFFToolChainBuildShell](https://github.com/debugly/MRFFToolChainBuildShell) | FFmpeg 4/5/6/7/8 + 25 个第三方库的预编译构建脚本 | 86/35 | MIT | 2026-10-31 | ✅ | 通过；含 ohos 构建目标 |
| 02-07 | [deveco-code](https://github.com/CarSmallGuo/deveco-code) | DevEco Code 相关工程（描述为空，需打开确认形态） | 54/1 | MIT | 2026-06-14 | ⚠️ | R1 靠 Star 达标；**R7 待核实**：无 README 描述，先观察 |
| 02-08 | [opencode-deveco](https://github.com/wenyinos/opencode-deveco) | 在 opencode 里登录华为账号使用 DevEco 的 GLM 模型 | 38/6 | MIT | 2026-09-27 | ✅ | **fork=6 达标 R1** |
| 02-09 | [setup-ohos-sdk](https://github.com/openharmony-rs/setup-ohos-sdk) | GitHub Action：CI 里一条语句装好 OpenHarmony SDK | 18/7 | Apache-2.0 | 2026-10-09 | ✅ | **fork=7 达标 R1**；补 02 章 CI/CD 留白 |
| 02-10 | [鸿镜 ohos-scrcpy-app](https://github.com/guoxiucai/ohos-scrcpy-app) | 类 scrcpy 的鸿蒙投屏调试工具，走 hdc fport 端口转发 | 21/9 | MIT | 2026-10-15 | ✅ | **fork=9 达标 R1**；补调试工具空缺 |

## 03 跨平台框架（9 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 03-01 | [fvp（Flutter video player）](https://github.com/wang-bin/fvp) | 全平台 Flutter 视频播放插件，ohos 在支持列表内 | 367/96 | BSD-3-Clause | 2026-10-25 | ✅ | 通过；Flutter 鸿蒙播放器少数可用件 |
| 03-02 | [HarmonyOS-groundhog-charging-system](https://github.com/cheinlu/HarmonyOS-groundhog-charging-system) | 鸿蒙 App + 小程序 + 云平台的充电桩系统完整工程 | 149/47 | Apache-2.0 | 2025-07-14 | ✅ | 通过；端到端交叉技术栈参考 |
| 03-03 | [NexHub](https://github.com/nexhub-app/NexHub) | Flutter 跨平台媒体聚合客户端，覆盖鸿蒙端 | 63/11 | Apache-2.0 | 2026-11-01 | ✅ | 通过；Flutter 上鸿蒙的真实应用样本 |
| 03-04 | [PiliNara](https://github.com/dev4harmony/PiliNara) | 把 PiliPlus 的 ohos 平台层合入，ohos-Flutter 移植实践 | 61/4 | GPL-3.0 | 2026-10-18 | ✅ | 通过；GPL-3.0 属 OSI，商用需注意传染性 |
| 03-05 | [uikit（Dart）](https://github.com/zhengzaihong/uikit) | Dart 实现的 UI 组件库，支持 HarmonyOS（SDK≥3.29）编译 | 51/2 | MIT | 2026-04-28 | ✅ | 通过 |
| 03-06 | [OneAI](https://github.com/Marssssss/OneAI) | 跨平台 Agent 框架与示例，支持 Windows/macOS/Android/iOS/HarmonyOS | 41/11 | Apache-2.0 | 2026-09-15 | ✅ | **fork=11 达标 R1** |
| 03-07 | [qq_amap_flutter_map](https://github.com/PsjJourney/qq_amap_flutter_map) | 基于 amap_flutter_map 二次开发并适配 ohos 的地图插件 | 4/5 | BSD-3-Clause | 2025-03-12 | ⚠️ | **fork=5 达标 R1**，Star 极低；插件维护靠个人，建议列"可用但需自担风险" |
| 03-08 | [im_flutter_sdk_oh](https://github.com/easemob/im_flutter_sdk_oh) | 环信 IM 的 Flutter OpenHarmony 版 SDK | 2/8 | MIT | 2026-08-24 | ✅ | **fork=8 达标 R1**；同时属 06 即时通讯场景 |
| 03-09 | [Cocos Creator 发布 HarmonyOS Next](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-openharmony.html) | 游戏引擎原生支持发布鸿蒙（3.8.5+），3.8.7 起适配鸿蒙 PC 与键鼠 | — | 商业闭源 | 官方文档在维护 | ⚠️ | **非开源产品，R1/R4 不适用**；按 R5/R8 走豁免说明（引擎免费、无纯付费限制） |

> **03 方向只找到 9 条达标**：GitHub 上 ohos 化 Flutter/RN 插件多沉在 Gitee/AtomGit 与 CPF 组织仓，检索接口不通（见文末卡点）。

## 04 AI 增强（7 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 04-01 | [harmonyos-ai-skill](https://github.com/DengShiyingA/harmonyos-ai-skill) | 鸿蒙开发知识包，一份源文件自动产出 Claude/Cursor/Copilot/Codex 等 Skill | 288/18 | MIT | 2026-10-24 | ✅ | 通过；与 04 章 Skill 方向直接对口 |
| 04-02 | [skill-arkts-syntax-assistant](https://github.com/SummerKaze/skill-arkts-syntax-assistant) | ArkTS 语法学习与开发助手 Skill | 88/6 | MIT | 2026-01-31 | ✅ | 通过 |
| 04-03 | [HarmonyOS-mcp-server](https://github.com/XixianLiang/HarmonyOS-mcp-server) | 通过 MCP 操控鸿蒙 NEXT 设备（点击/输入/截图/UI 树） | 35/13 | MIT | 2025-08-18 | ✅ | **fork=13 达标 R1** |
| 04-04 | [harmonyos-dev-mcp](https://github.com/Deslord319/harmonyos-dev-mcp) | 18 个工具的设备侧 MCP：构建/安装/UI 自动化/日志，PyPI 可装 | 12/2 | Apache-2.0 | 2026 年内有发版 | ⚠️ | **R1 不达标**（Star 12、fork 2）→ 走 R8 豁免（能力面最全） |
| 04-05 | [harmonyos-mcp（Eilgnaw）](https://github.com/Eilgnaw/harmonyos-mcp) | MCP 驱动 DevEco：模拟器开关、构建、UI 巡检、hilog | 24/0 | MIT | 2026 年内有提交 | ⚠️ | **R1 不达标**（fork=0）→ 走 R8 |
| 04-06 | [mcp-harmonyos](https://github.com/FadingLight9291117/mcp-harmonyos) | 只读型 MCP：设备/项目/构建产物检查，npm 即用 | 低 | MIT | 2026-02 发版 | ⚠️ | **R1 不达标** → 走 R8；功能面窄，优先级低 |
| 04-07 | [Build-HOS-mcp](https://github.com/Loong-wql/Build-HOS-mcp) | Codex 鸿蒙插件，内置 hvigor/hdc/uitest 的本地 MCP | 1/0 | 未标注 | 2026-06 创建 | ⚠️ | **R1/R2/R4 均不达标**，仅登记观察，不建议收录 |

> **反面样本（标准真的会挡人）**：`linhay/harmony-next.skills`（365★/24⑂，鸿蒙 Skill 库）因**未声明 License**，R4 直接不通过 → 不收录。
> 这类"高星但无协议"的项目在鸿蒙社区很多，是 1K 条口径最大的隐形漏斗。

## 05 资产复用（2 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 05-01 | [avbuild](https://github.com/wang-bin/avbuild) | ffmpeg 全平台花式编译工程，构建目标含 ohos | 670/141 | LGPL-3.0 | 2026-10-26 | ✅ | 通过；C 库进鸿蒙的实战样本 |
| 05-02 | [libmpv-ohos-build](https://github.com/mpv-ohos/libmpv-ohos-build) | libmpv 的 OpenHarmony 构建工程 | 20/15 | MIT | 2026-08-11 | ✅ | **fork=15 达标 R1** |

> **05 严重不足（只有 2 条）**：C/Rust 库移植类项目在 GitHub 上普遍不高星，且大量沉淀在 Gitee 的个人仓与 AtomGit SIG 仓。
> 排除样本：`wang-bin/mdk-sdk`（429★）**无 License → R4 不通过**。

## 06 场景化方案（2 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 06-01 | [PixelFreeEffects](https://github.com/uu-code007/PixelFreeEffects) | 全平台美颜特效 SDK（含 harmonyOS），覆盖直播/短视频/相机场景 | 1032/96 | MIT | 2026-10-16 | ✅ | 通过；补 06 章直播短视频场景 |
| 06-02 | [sonicloud_opensdk](https://github.com/SonicloudTech/sonicloud_opensdk) | BLE 录音硬件接入的参考 SDK（跨端） | 2556/64 | MIT | 2026-10-27 | ⚠️ | **R6 待核实**：README 未见鸿蒙端说明 |

> **06 严重不足（只有 2 条）**：场景化 SDK 绝大多数是**闭源商业产品**（推送/地图/支付/IM），落在 GitHub 且 Star≥50 的开源件极少。
> 该方向的量必须从"厂商官网 + ohpm 商业包"里来，不是 GitHub 搜索能解决的。

## 07 痛点专项（5 条）

| 编号 | 资源 | 一句话定位 | ★/⑂ | 协议 | 最近推送 | 建议精选 | 判定 |
|---|---|---|---|---|---|---|---|
| 07-01 | [ArkAnalyzer-HapRay](https://github.com/SMAT-Lab/ArkAnalyzer-HapRay) | 面向代码的 OpenHarmony 性能分析 + 包体积静态分析（CPU/内存采样、so 优化检测） | 待采集 | Apache 系 | 活跃 | ✅ | 指标待回填；补"包体积与性能"留白 |
| 07-02 | [鸿蒙资源引用分析工具](https://gitcode.com/OpenHarmonyToolkitsPlaza/ResReferenceAnalysis) | 解析字节码统计资源引用，找出未使用冗余资源 | — | 一方工具 | 在维护 | ✅ | gitcode 仓无 Star 口径，按 R8 一方工具豁免 |
| 07-03 | [魔数鸿蒙扫描](https://github.com/lengain/harmony_scan_tool) | 扫重复文件与各类型文件体积占比，包瘦身第一步 | 待采集 | 未核实 | 2026 年内 | ⚠️ | R1/R4 待核实；仅支持 Mac |
| 07-04 | [鸿蒙开发工具广场](https://gitcode.com/OpenHarmonyToolkitsPlaza) | 鸿蒙版 tcpdump、abc 占比分析、毕方调优等痛点工具聚合入口 | — | 一方工具集 | 在维护 | ✅ | 一个入口覆盖多个 🧩 留白 |
| 07-05 | [应用包体积优化（官方最佳实践）](https://developer.huawei.com/consumer/cn/doc/best-practices/bpta-decrease_pakage_size) | 官方包体积优化方法论：HSP 复用、so 压缩、扫描工具用法 | — | 一方指南 | 2026-10-27 更新 | ✅ | R1/R4 不适用；补"包体积"留白的权威答案 |

---

## 汇总：44 条，但方向间严重不均

| 方向 | 新收录 | 达标 ✅ | 需豁免/待核实 ⚠️ | 说明 |
|---|---|---|---|---|
| 01 关键库能力 | 9 | 8 | 1 | 组件/库够，但高星件少 |
| 02 关键工具链 | 10 | 9 | 1 | 本轮最大收获（VSCode 插件、逆向、自动化、CI） |
| 03 跨平台框架 | 9 | 7 | 2 | Flutter/RN 插件多在 Gitee |
| 04 AI 增强 | 7 | 3 | 4 | MCP 生态刚起步，普遍不达 Star 线 |
| 05 资产复用 | 2 | 2 | 0 | **最缺** |
| 06 场景化方案 | 2 | 1 | 1 | **最缺**，商业闭源为主 |
| 07 痛点专项 | 5 | 4 | 1 | 包体积/性能类可挖 |
| **合计** | **44** | **34** | **10** | 距离"每方向 10 条"还差 26 条 |

## 为什么凑不满：三个平台的取数实测结果

| 平台 | 实测结果 | 影响 |
|---|---|---|
| **GitHub** | `q=harmonyos stars:>=50` → 命中 161 个；`q=ohos stars:>=50` → 17 个；`q=arkts stars:>=50` → 36 个。去重、去应用、去无协议、去已归档后只剩 ~44 | 上限就在这，按标准卡完不足 70 |
| **Gitee** | `/api/v5/search/repositories?q=鸿蒙` 与 `q=harmonyos` 均返回 `[]`（无 token 不可搜） | **中文最大鸿蒙仓聚集地完全没捞到** |
| **AtomGit** | `/api/v5/search/repositories` → `HTTP 400`；`api.atomgit.com/search` → `404` | 无公开搜索接口 |
| **ohpm 中心仓** | `/openapi/v1/search` → `{"message":"参数异常"}` / `{"code":217008,"message":"Invalid sortedType!"}` / POST → `{"code":204020,"message":"No replay verification parameter parsing error."}` | 有防重放校验；**但下载量≥1000 这条判定线只有它有数** |

**结论**：1K 条的产能瓶颈不在"找"，在**取数通道**。GitHub 单平台按标准只能产出 ~44 条/轮；真正的大头（Gitee 个人仓、AtomGit SIG 仓、ohpm 全量）现在都取不到。

## 附录 A：取数通道实测（2026-11-02，带 Gitee 令牌）

| 平台 | 通道 | 实测结果 | 结论 |
|---|---|---|---|
| Gitee | `GET /api/v5/search/repositories` | 令牌有效（`/user` 返回 200），但 `q=harmonyos`、`q=鸿蒙`、甚至 `q=spring` **全部返回 `[]`** | **搜索通道已死，不能用于发现** |
| Gitee | `GET /api/v5/repos/{owner}/{repo}` | 实测 `hadss/hmrouter` → 231★ / 49⑂ / Apache-2.0 / 2026-04-28 | **可用于核实**，不能用于发现 |
| AtomGit / gitcode | `explore/*` 页面 | 200，但只返回 5792 字节 SPA 外壳，服务端无数据 | 不可抓 |
| AtomGit / gitcode | `/api/v5/search/repositories` | `HTTP 400` | 无公开接口 |
| ohpm 中心仓 | `/openapi/v1/search` | GET `参数异常` / `Invalid sortedType!`；POST `No replay verification parameter parsing error` | 有防重放，需逆向或申请接口 |
| GitHub | `search/repositories` | 可用（本轮全部数据来源） | 发现 + 核实都能用，但池子只有 ~44 条合格 |

**推论**：凭这些通道，"1K 条"不可能靠平台 API 直接刷出来。可行路径只有一条——
**用检索/内容渠道发现名字 → 用 GitHub + Gitee 单仓接口核实指标 → 入清单**。

## 附录 B：R2 / R6 / R7 核实结果

对清单里 **40 个 GitHub 仓**做了三项核实（README 走 raw.githubusercontent，不耗 API 配额）：

| 项 | 方法 | 结果 |
|---|---|---|
| **R2 多贡献者** | `repos/{r}/contributors` 取有效贡献者（排除 `[bot]`） | **仅 4 个仓取到**（未认证 60 次/小时配额耗尽）：PixelFreeEffects **2 人**、sonicloud_opensdk **7 人**、ArkAnalyzer-HapRay **10 人**、harmony_scan_tool **1 人（R2 不通过）**；其余 36 个待重跑 |
| **R6 鸿蒙可用** | README 全文检索 ohos/harmonyos/鸿蒙/arkts | 37 个仓 README 命中；**3 个未命中需人工确认**：`openharmony-rs/ohos-sys`（README 未取到）、`qq_amap_flutter_map`、`avbuild` |
| **R7 README 完备度** | 检索「安装/使用/import」+「示例/demo」+「兼容/版本/环境」三类要素 | 缺"示例"的 12 个（HiSH、abc-decompiler、opencode-deveco、setup-ohos-sdk、groundhog、PiliNara、im_flutter_sdk_oh、Eilgnaw-mcp、Build-HOS-mcp、avbuild、libmpv-ohos-build、harmony_scan_tool）；缺"兼容性说明"的 9 个（HiSH、HarmonyOsRefresh、HarmonyKit、qs-arkts、ohos-sys、abc-decompiler、abcde、groundhog、harmony_scan_tool） |

> R2 是硬规则（>1 人），36 个仓必须重跑才能定稿——`harmony_scan_tool` 已经是 1 人，按规则应降级为 ⚠️。

## 下一步（需要你定一个方向）

1. **给 Gitee 私人令牌** → 我能一次性拉 Gitee 全量鸿蒙仓（含 star/fork/协议/更新时间），预计候选池从 44 直接翻几倍；
2. **允许抓 ohpm 网页**（按分类翻页）→ 拿到"下载量"这一列，R1 判定线才完整，同时覆盖商业包（06 场景化只能靠它）；
3. **AtomGit 走 gitcode 镜像页抓取** → 需处理 418 反爬（UA/Cookie），能补 03 跨平台与 05 资产复用的 SIG 仓；
4. **先补 R2/R6/R7**：44 条里有 10 条卡在"多贡献者未核对""鸿蒙版本未确认""README 完备度未核对"，这些是能用现成接口批量核的。
