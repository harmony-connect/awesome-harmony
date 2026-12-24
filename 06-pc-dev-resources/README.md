# 06 · PC 开发资源导航

按应用框架、语言/运行时和开发工具分类，覆盖鸿蒙 PC 的跨端迁移、运行时嵌入与三方库适配。

## 跨端与浏览器框架

- [Electron 资源汇总](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E8%B7%A8%E5%B9%B3%E5%8F%B0%E6%A1%86%E6%9E%B6%E3%80%91Electron%E8%B5%84%E6%BA%90%E6%B1%87%E6%80%BB.md) - Electron 鸿蒙 PC 编译、应用开发与三方库集成指南
- [openharmony-sig/electron](https://atomgit.com/openharmony-sig/electron) - OpenHarmony SIG 的 Electron 适配仓，提供鸿蒙 PC 构建与运行支持
- [Qt 资源汇总](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E8%B7%A8%E5%B9%B3%E5%8F%B0%E6%A1%86%E6%9E%B6%E3%80%91Qt%E8%B5%84%E6%BA%90%E6%B1%87%E6%80%BB.md) - Qt 框架源码、应用开发与三方库集成指南
- [openharmony-sig/qt](https://atomgit.com/openharmony-sig/qt) - OpenHarmony SIG 的 Qt 适配仓，提供鸿蒙 PC 构建与运行支持
- [chromium 框架](https://gitcode.com/openharmony-tpc/chromium_src) - Chromium 框架开发与插件资源
- [CEF 资源汇总](https://gitcode.com/openharmony-tpc/chromium_cef) - CEF 入门指南与源码资源
- [Servo](https://github.com/servo/servo) - Rust 浏览器引擎，支持 64-bit OpenHarmony，可作为 PC 与嵌入式 Web 渲染底座

## Electron 桥接与 Tauri 迁移

- 🌟 [Electron ArkTS Bridge Kit](https://atomgit.com/he-nan/electron-arkts-bridge-kit) - 为鸿蒙 Electron 工程接入 ArkTS，支持同步调用、异步调用和事件推送 <!-- verified: 2026-12-24 -->
- 🌟 [ArkSpan](https://atomgit.com/mumu_xsy/ArkSpan) - 让 Electron 与 ArkTS 双向调用，支持请求超时与取消，无需手写 C++ <!-- verified: 2026-12-24 -->
- 🌟 [tauri2harmony](https://atomgit.com/lqjmac/OHOS_Tauri) - 将 Tauri 2 应用迁移到鸿蒙 PC 的智能体技能，支持代码改写、构建和真机验证 <!-- verified: 2026-12-24 -->
- 🌟 [灵渠（Lingqu）](https://atomgit.com/qq8864/lingqu) - 通过图形界面将 Tauri 应用迁移到鸿蒙 PC，查看构建和部署结果并导出报告 <!-- verified: 2026-12-24 -->

## C / C++

- [Ubuntu 环境鸿蒙 PC 三方库交叉编译](https://blog.csdn.net/zl392321162/article/details/159284760) - 在 Ubuntu 中搭建鸿蒙 PC 三方库交叉编译环境
- [macOS 环境鸿蒙 PC 三方库交叉编译](https://blog.csdn.net/zl392321162/article/details/159284830) - 在 macOS 中搭建鸿蒙 PC 三方库交叉编译环境
- [使用 vcpkg 构建 C/C++ 鸿蒙库](https://developer.huawei.com/consumer/cn/blog/topic/03211670168916361) - 使用 vcpkg 为 HarmonyOS 构建 C/C++ 库
- [C/C++ 三方库移植教程](https://blog.csdn.net/qq8864/article/details/150605383) - 将现有 C/C++ 库适配到鸿蒙并在 ArkTS 应用中调用
- [ArkTS 调用 C/C++ 三方库的 NAPI 指南](https://blog.csdn.net/qq8864/article/details/162080946) - ArkTS 与 C/C++ 三方库集成的原理与实战
- [C/C++ 三方库与命令行工具仓](https://gitcode.com/OpenHarmonyPCDeveloper/build_in_harmonyos) - C/C++ 三方库、命令行工具与相关代码仓

## Go

- [go-sqlite3 适配鸿蒙 PC 指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/go-sqlite3%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md) - Go SQLite3 数据库驱动的鸿蒙 PC 适配示例
- [badger 适配鸿蒙 PC 指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/badger%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md) - Go 键值数据库 Badger 的鸿蒙 PC 适配示例
- [Go 语言应用开发与三方库适配](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/other_language/%E3%80%90Go%E8%AF%AD%E8%A8%80%E3%80%91%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91%E6%8C%87%E5%AF%BC.md) - Go 语言鸿蒙化资源汇总
- [Go 鸿蒙应用开发指导](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/go%E5%BA%94%E7%94%A8%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md) - 通过编译器、标准库和运行时适配让 Go 程序运行在鸿蒙系统
- [通过 hnp 集成 Go 二进制](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/%E9%80%9A%E8%BF%87hnp%E9%9B%86%E6%88%90go%E4%BA%8C%E8%BF%9B%E5%88%B6%E6%8C%87%E5%8D%97.md) - 使用 hnp 快速集成 Go 语言开发的二进制程序

## Java / JVM

- [嵌入 Java 运行时及三方库](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Java%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8EJVM%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md) - 在鸿蒙应用中嵌入 JVM，使用 ArkTS 负责应用壳、Java 负责业务逻辑

## Node.js

- [Node.js 三方库鸿蒙化移植及贡献指南](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/adapter-guide/Nodejs%E4%B8%89%E6%96%B9%E5%BA%93%E9%B8%BF%E8%92%99%E5%8C%96%E7%A7%BB%E6%A4%8D%E5%8F%8A%E8%B4%A1%E7%8C%AE%E6%8C%87%E5%8D%97.md) - Node.js 三方库获取、使用与贡献流程
- [嵌入 Node.js 运行时及三方库](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Node.js%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ENode.js%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md) - 通过子进程或进程内嵌入方式在鸿蒙应用中集成 Node.js
- [JavaScript 包兼容性验证与迁移工具集](https://gitcode.com/OpenHarmonyPCDeveloper/JavaScript_Package_For_HarmonyOS) - 已验证兼容包列表、兼容包仓库与自动化迁移验证工具链

## Python

- [嵌入 Python 运行时及三方库](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Python%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ECPython%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md) - 在鸿蒙应用中嵌入 CPython，使用 ArkTS 负责应用壳、Python 负责业务逻辑
- [PixelTune 技术实现教程](https://gitcode.com/OpenHarmonyPCDeveloper/PixelTune/blob/main/docs/TUTORIAL.md) - 在 HarmonyOS NEXT 上构建集成 Python 图像处理引擎的本地应用
- [Python 三方库仓](https://gitcode.com/OpenHarmonyPCDeveloper/Python_Package_For_HarmonyOS) - 通过代码 Agent 迁移 Python 三方库到鸿蒙
- [Python 三方库鸿蒙化及贡献指南](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/adapter-guide/python%20%E4%B8%89%E6%96%B9%E5%BA%93%E9%B8%BF%E8%92%99%E5%8C%96%E5%8F%8A%E8%B4%A1%E7%8C%AE%E6%8C%87%E5%8D%97.md) - Python 三方库获取、使用与贡献流程

- 🌟 [pycompat-scan（PTH）](https://atomgit.com/wangdanhui/PTH) - 在鸿蒙 PC 与其他平台运行相同的 Python 三方库测试，对比返回值和异常 <!-- verified: 2026-12-24 -->

## Rust

- [Rust 三方库交叉编译指导](https://gitcode.com/OpenHarmonyPCDeveloper/rust/blob/main/docs/cross-compilation/README.md) - OpenHarmony Rust 交叉编译指南
- [鸿蒙应用导入 Rust 三方库开发指导](https://gitcode.com/OpenHarmonyPCDeveloper/rust/blob/main/docs/ohos-napi-usage/README.md) - 使用 OpenHarmony NAPI 在应用中集成 Rust 三方库

## 命令行工具

- [OpenHarmony 预编译命令行工具包](https://gitcode.com/OpenHarmonyPCDeveloper/cmd-pkgs) - OpenHarmony aarch64 平台预编译的常用命令行工具与三方库

## 实战文章

- [Electron 实战文章](Electron_articles.md) - 按技术分类的 12 篇 Electron 鸿蒙开发实战文章
- [Qt 实战文章](QT_articles.md) - 按技术分类的 12 篇 Qt 鸿蒙开发实战文章

## 开源应用
- [鸿蒙 PC 开发编程工具盘点](https://github.com/awesome-HarmonyOS-dev/awesome-harmonyOS) - 鸿蒙 PC 开发编程工具盘点，覆盖开发指南、IDE、AI 工具与效率工具 <!-- verified: 2026-12-13 -->

- [鸿蒙电脑开源应用汇总](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E9%B8%BF%E8%92%99PC%E5%BC%80%E6%BA%90%E5%BA%94%E7%94%A8%E3%80%91%E5%BC%80%E6%BA%90%E5%BA%94%E7%94%A8%E6%B1%87%E6%80%BB.md) - 社区鸿蒙 PC 开源软件与项目汇总
- 🌟 [易调（Bruno for HarmonyOS PC）](https://atomgit.com/JaneConan/bruno4HarmonyOS) - 鸿蒙 PC 版 API 调试客户端，兼容 Bruno 的 .bru 集合，支持 Git 协作 <!-- verified: 2026-12-24 -->
