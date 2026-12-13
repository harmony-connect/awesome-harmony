# 02 · 关键工具链导航

按编码、调试、测试、构建、发布和运营阶段，收录官方基础工具与三方开发工具。

## 入门与环境

- 🌟 [DevEco Studio](https://developer.huawei.com/consumer/cn/download/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方 IDE，覆盖鸿蒙工程创建、开发、调试和发布 <!-- verified: 2026-09-14 -->
- [ohpm](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方包管理平台，提供三方库检索、安装与发布 <!-- verified: 2026-09-14 -->

## 编码与构建

- [hvigor](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方构建体系，负责工程编译、签名和打包 <!-- verified: 2026-09-14 -->
- [DevEco CLI](https://gitcode.com/openharmony-sig/deveco-cli) - OpenHarmony SIG 主导的统一命令行工具，覆盖工程、文档、模拟器和设备操作
- [Naily's ArkTS Support](https://github.com/ohosvscode/arkTS) - VSCode ArkTS 插件，提供代码补全、跳转和 codelinter 诊断

- [PageSpy](https://gitee.com/pagespy/page-spy-web) - 支持鸿蒙应用的远程调试平台，可查看日志、网络请求与存储变化 <!-- verified: 2026-12-13 -->

## 调试与测试

- [hdc](https://gitcode.com/openharmony/docs) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 鸿蒙设备连接与调试工具，支持日志、文件传输和设备管理 <!-- verified: 2026-09-14 -->
- [Hypium](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方单元测试与 UI 测试框架 <!-- verified: 2026-09-14 -->
- [DevEco Testing](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方测试服务，支持云真机、稳定性与功耗测试 <!-- verified: 2026-09-14 -->
- [xpanda](https://github.com/asmjmp0/xpanda) - ArkTS 字节码反编译与工具链，支持 .hap/.abc 解析、反编译和 MCP 接入

- [FFI-MemGraph](https://gitcode.com/OpenHarmonyToolkitsPlaza/FFI-MemGraph) - 面向 ArkTS/Kotlin 跨语言场景的离线内存引用分析工具 <!-- verified: 2026-12-13 -->

- [BTrace](https://github.com/bytedance/btrace/) - 字节跳动开源的高性能 Trace 采集工具，支持 OpenHarmony 性能分析 <!-- verified: 2026-12-13 -->

- 🧩 CI/CD 流水线最佳实践套件：包含签名管理、hvigor 无头构建和 AGC 上传的鸿蒙 CI/CD 模板（[认领](../wanted/README.md) #4）
- 🧩 抓包/网络调试鸿蒙适配指引：覆盖证书安装、代理配置和常见失败场景的鸿蒙抓包与网络调试指引（[认领](../wanted/README.md) #5）

## 性能分析

- [DevEco Profiler](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方性能分析器，支持帧率、内存和启动耗时分析 <!-- verified: 2026-09-14 -->

- [BlankScreenDetector](https://gitcode.com/OpenHarmonyPerfSquad/BlankScreenDetector) - 小红书开源的白屏检测工具，用于识别页面空白与渲染异常 <!-- verified: 2026-12-13 -->

## 质量监控（线上）

- 🌟 [Bugly 鸿蒙版](https://bugly.tds.qq.com/docs/sdk/harmony/) - 腾讯鸿蒙质量监控 SDK，提供崩溃与卡死监控上报 <!-- verified: 2026-09-14 -->

## 发布与运营

- [AppGallery Connect](https://developer.huawei.com/consumer/cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方应用发布与运营平台，支持上架、灰度和运营数据管理 <!-- verified: 2026-09-14 -->

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
