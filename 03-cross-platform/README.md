# 03 · 跨平台框架导航

按 Flutter、React Native、Taro、uni-app x、KMP/CMP、Cordova 等跨平台路线分类。

## 总览速查

- **Flutter**：OpenHarmony SIG 共建，多版本维护，适合存量 Flutter 工程迁移。
- **React Native**：RNOH 适配层与插件体系较完整，适合 React/React Native 团队。
- **Taro**：京东开源 C-API 版本，适合小程序与 React 技术栈团队。
- **uni-app x**：DCloud 官方支持，UTS 编译为 ArkTS，适合 Vue 技术栈团队。
- **Cordova**：支持 OHOS 平台、ArkTS 插件和多 WebView，适合混合开发与热更新场景。
- **Ionic**：可复用 Cordova/Capacitor 插件体系，适合 Web 技术栈团队。
- **KMP / CMP**：暂无 JetBrains 官方鸿蒙 target，当前以社区和厂商探索为主，适合逻辑层复用与验证。

- 🧩 Flutter/RN 插件鸿蒙化评估工具：扫描插件依赖并输出鸿蒙化状态与适配工作量的评估工具（[认领](../wanted/README.md) #6）

## Flutter

- 🌟 [Flutter for OpenHarmony（flutter_flutter）](https://gitcode.com/openharmony-sig/flutter_flutter) - OpenHarmony SIG 共建的 Flutter 鸿蒙分支，支持 `flutter build hap` 出包 <!-- verified: 2026-09-14 -->
- [CPF-Flutter 社区](https://gitcode.com/CPF-Flutter) - Flutter 三方库鸿蒙化社区，提供大量插件适配与映射清单
- [Flutter 三方库清单](Flutter_ThirdpartyLibrarites.md) - 覆盖 UI、安全、工具等分类的 Flutter 鸿蒙三方库
- [Flutter 实战文章](Flutter_articles.md) - 按技术分类的 123 篇 Flutter 鸿蒙开发实战文章

## React Native

- 🌟 [RNOH（React Native for OpenHarmony）](https://atomgit.com/openharmony-sig) - 华为主导的 RN 鸿蒙适配层，支持 Fabric 新架构原生渲染
- [RN 三方库清单](RN_ThirdpartyLibrarites.md) - 覆盖 UI、安全、工具等分类的 RN 鸿蒙三方库
- [React Native 实战文章](RN_articles.md) - 按技术分类的 55 篇 React Native 鸿蒙开发实战文章

## Taro

- 🌟 [Taro on HarmonyOS](https://github.com/NervJS/taro) - 京东开源的 C-API 版本，支持使用 React DSL 开发鸿蒙页面 <!-- verified: 2026-09-14 -->

## uni-app 插件

- 🌟 [uni-harmony-kit](https://atomgit.com/lijincheng2022/HarmonyOS-uniapp-plugins) - 为 uni-app 提供鸿蒙 UTS 插件，支持华为账号登录、文字识别和应用内支付 <!-- verified: 2026-12-24 -->
- 🌟 [HarmonyOS-class2](https://atomgit.com/Charliezslyq/HarmonyOS-class2) - 为 uni-app 封装鸿蒙文字识别、语音合成等能力，提供接口可用性检测和示例页面 <!-- verified: 2026-12-24 -->
- [uni-app 三方库清单](UniApp_ThirdpartyLibrarites.md) - 覆盖 UI 组件、移动应用开发和列表分页的 uni-app 鸿蒙三方库 <!-- verified: 2026-12-29 -->
- [uni-app 实战文章](UniApp_articles.md) - 3 篇，涵盖迁移与适配、应用开发实践 <!-- verified: 2026-12-29 -->

## uni-app x

- 🌟 [uni-app x 鸿蒙版](https://doc.dcloud.net.cn/uni-app-x/app-harmony/) - DCloud 官方跨端方案，支持 UTS 编译为 ArkTS 原生代码 <!-- verified: 2026-09-14 -->

## Cordova

- 🌟 [cordova-ohos](https://atomgit.com/CPF-Cordova/cordova-openharmony) - Cordova 的 OHOS 适配版，支持 ArkTS 与 C/C++ 自定义插件开发
- [Cordova 三方库清单](cordova_ThirdpartyLibrarites.md) - 覆盖 UI、图片媒体和工具等分类的 Cordova 鸿蒙三方库
- [Cordova 实战文章](Cordova_articles.md) - 按技术分类的 25 篇 Cordova 鸿蒙开发实战文章

## Ionic

- [Ionic 三方库清单](Ionic_ThirdpartyLibrarites.md) - 覆盖文档扫描、日历和实况窗等能力的 Ionic 与 Capacitor 插件 <!-- verified: 2026-12-29 -->
- [Ionic 实战文章](Ionic_articles.md) - 按技术分类的 13 篇 Ionic 鸿蒙开发实战文章

## KMP / CMP（社区探索区）

KMP/CMP 暂无 JetBrains 官方鸿蒙 target。以下内容用于逻辑层复用与可行性验证，不代表可直接用于全量生产迁移。

- [Kotlin-OHOS](https://github.com/zxystd) - 社区探索的 OpenHarmony Kotlin/Native target 适配项目 <!-- verified: 2026-09-14 -->
- [KuiklyUI](https://github.com/Tencent-TDS/KuiklyUI) - 腾讯开源的 Kotlin 跨端 UI 框架，可结合 Kotlin 与 ArkTS 桥接探索鸿蒙化
- [KMP/CMP 三方库清单](KMP_CMP_ThirdpartyLibrarites.md) - 覆盖 UI、图片媒体和工具等分类的 KMP/CMP 鸿蒙三方库
- [KMP/CMP 实战文章](KMP_CMP_articles.md) - 按技术分类的 35 篇 KMP/CMP 鸿蒙开发实战文章
- [国内 KMP 实践案例集](https://github.com/xiaobailong24/kmp-case-studies-cn) - 国内团队 KMP 鸿蒙落地经验汇总 <!-- verified: 2026-09-14 -->

- 🧩 鸿蒙 PC 跨端适配方案梳理：覆盖窗口管理、键鼠交互和 2in1 形态的鸿蒙 PC 跨端适配方案（[认领](../wanted/README.md) #7）

## FlexUI

- [flexui](https://gitcode.com/openwebcore/flexui) - 在鸿蒙、Android和iOS上按小程序范式动态渲染组件 <!-- verified: 2026-12-29 -->

## Hippy

- [Hippy](https://github.com/Tencent/Hippy) - 使用JavaScript描述界面并由各平台原生渲染 <!-- verified: 2026-12-29 -->

## ArkUI-X

- [build_plugins](https://atomgit.com/arkui-x/build_plugins) - 为ArkUI-X跨平台工程提供编译构建插件 <!-- verified: 2026-12-29 -->

## HarmonyOS 原生

- [MobileIMSDK](https://github.com/JackJiang2011/MobileIMSDK) - 封装多平台即时通信连接与消息传输 <!-- verified: 2026-12-29 -->
- [sonicloud_opensdk](https://github.com/SonicloudTech/sonicloud_opensdk) - 演示如何接入低功耗蓝牙录音设备 <!-- verified: 2026-12-29 -->

## 仓颉语言框架

- [cj-tauri](https://atomgit.com/qq8864/cj-tauri) - 仓颉语言的 Tauri 2 实现：静态编译后端 + WebView 前端 + 双向 IPC 桥，支持 Windows/Linux/HarmonyOS PC <!-- verified: 2026-12-29 -->

## Swift 鸿蒙 UI 框架

- [OH-SwiftUI](https://atomgit.com/codelably/OH-SwiftUI) - 用 Swift 编写鸿蒙界面，SwiftNode 嵌入现有 ArkUI 布局，页面路由与签名仍由鸿蒙工程管理 <!-- verified: 2026-12-30 -->

## 跨平台选型与迁移

- [跨平台通用实战文章](General_articles.md) - 2 篇，比较跨平台框架架构与鸿蒙迁移路线 <!-- verified: 2026-12-29 -->

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)

- [Mpx](https://github.com/didi/mpx) - 滴滴开源的增强型跨端框架，支持小程序、Web 与 React Native（含 Harmony）输出 <!-- verified: 2026-12-13 -->
