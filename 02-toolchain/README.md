# 02 · 关键工具链导航

按编码、调试、测试、构建、发布和运营阶段，收录官方基础工具与三方开发工具。

## 入门与环境

- 🌟 [DevEco Studio](https://developer.huawei.com/consumer/cn/download/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方 IDE，覆盖鸿蒙工程创建、开发、调试和发布 <!-- verified: 2026-09-14 -->
- [ohpm](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方包管理平台，提供三方库检索、安装与发布 <!-- verified: 2026-09-14 -->
- [DevBox](https://atomgit.com/OpenHarmonyPCDeveloper/DevBox) - 在鸿蒙 PC 管理语言运行环境、命令行工具和开发依赖 <!-- verified: 2026-12-29 -->
- [UBAA](https://github.com/BUAASubnet/UBAA) - 构建前检查 Flutter OH、DevEco、原生 SDK、JDK 及 Rust 环境 <!-- verified: 2026-12-29 -->

## 编码与构建

- [hvigor](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方构建体系，负责工程编译、签名和打包 <!-- verified: 2026-09-14 -->
- [DevEco CLI](https://gitcode.com/openharmony-sig/deveco-cli) - OpenHarmony SIG 主导的统一命令行工具，覆盖工程、文档、模拟器和设备操作
- [Naily's ArkTS Support](https://github.com/ohosvscode/arkTS) - VSCode ArkTS 插件，提供代码补全、跳转和 codelinter 诊断

- [PageSpy](https://gitee.com/pagespy/page-spy-web) - 支持鸿蒙应用的远程调试平台，可查看日志、网络请求与存储变化 <!-- verified: 2026-12-13 -->
- 🌟 [QualLens 质镜](https://atomgit.com/qq_44924880/ohmate-arkui-quality) - 在 DevEco Studio 或命令行扫描 ArkUI 代码，结合应用内调试定位故障 <!-- verified: 2026-12-24 -->
- [aspect](https://atomgit.com/CPF-ApplicationTPC/aspect) - 通过 Hvigor 插件和 libabckit 接口在构建阶段处理字节码 <!-- verified: 2026-12-29 -->
- [PlayfieldEngine](https://github.com/awemorris/PlayfieldEngine) - 将脚本预编译为 C 代码，生成适用于鸿蒙 ARM64 或 x86_64 的静态库 <!-- verified: 2026-12-29 -->
- [nsh-platform-harmonyos](https://github.com/huacnlee/nsh-platform-harmonyos) - 为 Native Shell 生成鸿蒙工程，打包 HAP 并用 hdc 部署和测试 <!-- verified: 2026-12-29 -->
- [Operit2](https://github.com/AAswordman/Operit2) - 为真机或模拟器构建 HAP，在签名前检查原生库依赖和架构 <!-- verified: 2026-12-29 -->
- [MRFFToolChainBuildShell](https://github.com/debugly/MRFFToolChainBuildShell) - 提供多个版本的FFmpeg预编译库及第三方依赖 <!-- verified: 2026-12-29 -->
- [ark-cli](https://atomgit.com/nutpi/ark-cli) - 从命令行执行鸿蒙应用开发任务 <!-- verified: 2026-12-29 -->
- [koala_projects](https://atomgit.com/rri_opensource/koala_projects) - 用于研究ArkTS与ArkUI的增量构建和性能 <!-- verified: 2026-12-29 -->
- [arkcompiler_runtime_core](https://atomgit.com/arkts_dev/arkcompiler_runtime_core) - 提供方舟字节码处理和语言运行时支持 <!-- verified: 2026-12-29 -->
- [panda-sdk](https://atomgit.com/rri_opensource/panda-sdk) - 从源码构建ArkTS运行时并发布可复现的工具链版本 <!-- verified: 2026-12-29 -->
- [arkts-toolchain](https://atomgit.com/rri_opensource/arkts-toolchain) - 集成ArkTS包管理、编译和测试工具 <!-- verified: 2026-12-29 -->
- [Egret_rebuild](https://github.com/cnedwin/Egret_rebuild) - 使用白鹭引擎命令行工具生成鸿蒙工程、检查构建输入并打包游戏 HAP <!-- verified: 2026-12-29 -->

## 调试与测试

- [hdc](https://gitcode.com/openharmony/docs) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 鸿蒙设备连接与调试工具，支持日志、文件传输和设备管理 <!-- verified: 2026-09-14 -->
- [Hypium](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方单元测试与 UI 测试框架 <!-- verified: 2026-09-14 -->
- [DevEco Testing](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方测试服务，支持云真机、稳定性与功耗测试 <!-- verified: 2026-09-14 -->
- [xpanda](https://github.com/asmjmp0/xpanda) - ArkTS 字节码反编译与工具链，支持 .hap/.abc 解析、反编译和 MCP 接入

- [FFI-MemGraph](https://gitcode.com/OpenHarmonyToolkitsPlaza/FFI-MemGraph) - 面向 ArkTS/Kotlin 跨语言场景的离线内存引用分析工具 <!-- verified: 2026-12-13 -->

- [BTrace](https://github.com/bytedance/btrace/) - 字节跳动开源的高性能 Trace 采集工具，支持 OpenHarmony 性能分析 <!-- verified: 2026-12-13 -->
- 🌟 [maestro_harmonyos](https://atomgit.com/qq_15502821/maestro_harmonyos) - 在鸿蒙真机和模拟器上执行 Maestro YAML 测试，支持命令行和 MCP 调用 <!-- verified: 2026-12-24 -->
- 🌟 [maestro-harmonyos](https://atomgit.com/HarmonyPandaWorkshop/maestro-harmonyos) - 在 VS Code 中录制和回放鸿蒙 UI 测试，生成带截图和录像的运行报告 <!-- verified: 2026-12-24 -->
- 🌟 [harmony-ui-walker](https://atomgit.com/weixin_50077637/harmony-ui-walker) - 无需应用源码即可自动遍历鸿蒙应用界面，识别可操作控件并统计页面覆盖率 <!-- verified: 2026-12-24 -->
- [hmnextauto](https://github.com/ziguiway/hmnextauto) - 通过兼容 uiautomator2 的接口执行鸿蒙 UI 自动化测试 <!-- verified: 2026-12-29 -->
- [ohos_hoppscotch](https://atomgit.com/OpenHarmonyPCDeveloper/ohos_hoppscotch) - 在鸿蒙 PC 上配置 HTTP 请求、调试接口并核对响应内容 <!-- verified: 2026-12-29 -->
- [ohos_sonarqube](https://atomgit.com/OpenHarmonyPCDeveloper/ohos_sonarqube) - 在鸿蒙 PC 上连接远端 SonarQube 服务，查看项目和代码质量检查结果 <!-- verified: 2026-12-29 -->
- [ohos_JD-GUI](https://atomgit.com/OpenHarmonyPCDeveloper/ohos_JD-GUI) - 在鸿蒙 PC 上离线打开单个 Java class 文件，查看并保存反编译结果 <!-- verified: 2026-12-29 -->
- [stealthcopter_NetworkTools](https://atomgit.com/hxa-atpc/stealthcopter_NetworkTools) - 为开发者提供网络连通性检测、延时统计及地址解析功能 <!-- verified: 2026-12-29 -->
- [Harmonios](https://github.com/oboard/Harmonios) - 为鸿蒙开发者提供跨平台运行与调试工具，支持应用包检查、真机部署和脚本化测试 <!-- verified: 2026-12-29 -->
- [blankdetector](https://atomgit.com/OpenHarmonyPerfSquad/blankdetector) - 通过端侧模型分析 PixelMap，定位鸿蒙页面白屏、黑屏及局部大片空白，返回检测结果与耗时 <!-- verified: 2026-12-29 -->
- [ArkUI_Component](https://gitee.com/J-Design/ArkUI_Component) - 在预览器或真机上交互调整 ArkUI 组件尺寸和字号，比较布局效果 <!-- verified: 2026-12-29 -->
- [hopa](https://github.com/agents-demo/hopa) - 导出鸿蒙设备界面树，按文本定位控件并模拟点击、截屏 <!-- verified: 2026-12-29 -->
- [hadice](https://github.com/HuolalaTech/hadice) - 通过桌面端调试鸿蒙与Android设备 <!-- verified: 2026-12-29 -->
- [ReArk](https://github.com/lkimuk/ReArk) - 辅助分析鸿蒙应用包及编译产物 <!-- verified: 2026-12-29 -->
- [rust_hdc](https://atomgit.com/jianguoxu/rust_hdc) - 使用Rust封装hdc设备连接与调试命令 <!-- verified: 2026-12-29 -->
- [arkdecompiler](https://github.com/jd-opensource/arkdecompiler) - 用于分析HarmonyOS NEXT应用的编译产物 <!-- verified: 2026-12-29 -->
- [ohos-scrcpy-app](https://github.com/guoxiucai/ohos-scrcpy-app) - 通过Flutter客户端投射和调试OpenHarmony设备画面 <!-- verified: 2026-12-29 -->
- [youmo-ime](https://github.com/Sraw/youmo-ime) - 在模拟器中重放输入法按键、滑动与长按，核对输入引擎输出并导出回归测试结果 <!-- verified: 2026-12-29 -->

- 🧩 CI/CD 流水线最佳实践套件：包含签名管理、hvigor 无头构建和 AGC 上传的鸿蒙 CI/CD 模板（[认领](../wanted/README.md) #4）
- 🧩 抓包/网络调试鸿蒙适配指引：覆盖证书安装、代理配置和常见失败场景的鸿蒙抓包与网络调试指引（[认领](../wanted/README.md) #5）

## 性能分析

- [DevEco Profiler](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方性能分析器，支持帧率、内存和启动耗时分析 <!-- verified: 2026-09-14 -->

- [BlankScreenDetector](https://gitcode.com/OpenHarmonyPerfSquad/BlankScreenDetector) - 小红书开源的白屏检测工具，用于识别页面空白与渲染异常 <!-- verified: 2026-12-13 -->
- [ArkAnalyzer-HapRay](https://atomgit.com/SMAT/ArkAnalyzer-HapRay) - 分析鸿蒙应用的性能表现及潜在瓶颈 <!-- verified: 2026-12-29 -->
- [HarpRay-290-test](https://atomgit.com/2201_76010299/HarpRay-290-test) - 支持HAP静态检查、性能测试和报告对比 <!-- verified: 2026-12-29 -->
- [MNN](https://github.com/alibaba/MNN) - 在主机导出模型，在鸿蒙手机上评测首轮处理速度、逐词生成速度和内存占用 <!-- verified: 2026-12-29 -->

## 质量监控（线上）

- 🌟 [Bugly 鸿蒙版](https://bugly.tds.qq.com/docs/sdk/harmony/) - 腾讯鸿蒙质量监控 SDK，提供崩溃与卡死监控上报 <!-- verified: 2026-09-14 -->

## 发布与运营

- [AppGallery Connect](https://developer.huawei.com/consumer/cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方应用发布与运营平台，支持上架、灰度和运营数据管理 <!-- verified: 2026-09-14 -->
- [Harmony Ops](https://atomgit.com/qq_15502821/harmony-ops) - 鸿蒙应用与元服务发布工具，可在命令行上传应用包、提交审核并查询运营报表 <!-- verified: 2026-12-28 -->
- [hat-controller](https://atomgit.com/ohos-pc-tpc-python/hat-controller) - 提供复现鸿蒙持续集成流程的配置 <!-- verified: 2026-12-29 -->

## 开发工作台与远程协作

- [xopc](https://github.com/xopcai/xopc) - 连接开发机网关，接续编程会话并查看任务记录和测试结果 <!-- verified: 2026-12-29 -->
- [orbit](https://github.com/danielgaoyy/orbit) - Orbit 让鸿蒙设备与开发主机配对，可发起编程任务、跟踪输出，并在独立 Git 工作区中检查修改 <!-- verified: 2026-12-29 -->
- [ds-harness-remote](https://github.com/liguobao/ds-harness-remote) - 在鸿蒙设备上查看开发工作区、跟踪任务并通过 ArkWeb 同步会话 <!-- verified: 2026-12-29 -->
- [codex-mobile-bridge](https://github.com/try2love/codex-mobile-bridge) - 通过 ArkWeb 访问已配对开发机上的编程会话和工作区文件，支持离线查阅记录 <!-- verified: 2026-12-29 -->
- [MusePi](https://github.com/MuseLinn/MusePi) - 连接远程编程环境并切换会话，通过 ArkTS 桥接处理配对、深链和输入事件 <!-- verified: 2026-12-29 -->
- [Agents-Anywhere](https://github.com/anywhere-labs/Agents-Anywhere) - 连接开发主机，在鸿蒙设备上查看编程任务、终端和日志并审批操作 <!-- verified: 2026-12-29 -->
- [clawbench](https://github.com/clawbench-dev/clawbench) - ClawBench 为鸿蒙设备提供开发工作台，可处理代码编辑、终端、Git 操作和任务调度 <!-- verified: 2026-12-29 -->

## 实战文章

- [工具链实战文章](Toolchain_articles.md) - 10 篇，涵盖开发环境、构建和调试 <!-- verified: 2026-12-29 -->

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
