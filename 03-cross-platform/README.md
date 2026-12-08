# 03 · 跨平台框架解决方案导航

> 存量代码不想重写？这章就是迁移地图。
> 先说一个大实话：**官方 KMP/CMP 目前没有鸿蒙 target**——社区方案在路上，选型前看清楚成熟度。
>
> 阅读提示：🌟 是主编精选；🧩 是**生态缺口**——欢迎认领补齐。

## 总览速查

| 框架 | 鸿蒙支持现状 | 适合谁 |
|---|---|---|
| Flutter | ✅ SIG 共建，多版本线维护 | 存量 Flutter 工程迁移 |
| React Native | ✅ RNOH 华为主导开源，200+ 三方库已鸿蒙化 | 前端技术栈团队 |
| Taro | ✅ 京东开源 C-API 版，京东 App 实战验证 | 小程序/React 技术栈 |
| uni-app x | ✅ DCloud 官方支持，编译为 ArkTS 原生 | Vue 技术栈、快速多端 |
| Cordova | ✅ 支持OHOS平台、ArkTS插件开发、多WebView支持 | WebView技术栈、快速多端、热更新 |
| Ionic | ✅ 基于 Cordova/Capacitor 的混合方案，可复用 OHOS 插件 | Web 技术栈、快速多端 |
| KMP / CMP | ⚠️ 无官方 target，社区/厂商定制探索中 | 观望，或只共享逻辑层 |

## Flutter

### 🌟 [Flutter for OpenHarmony（flutter_flutter）](https://gitcode.com/openharmony-sig/flutter_flutter) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**OpenHarmony SIG 共建的 Flutter 鸿蒙分支，`flutter build hap` 直接出包。**

- **核心能力**：Flutter Tools 全指令支持（run/build/debug）/ engine 云端产物 / 多 Flutter 版本线（3.7/3.22/3.27/3.35）维护
- **上手**：clone 仓库选分支配环境变量（PUB 镜像 + DEVECO_SDK_HOME），`flutter doctor -v` 验证
- **注意**：Windows 下工程与插件需同盘符；纯 Dart 插件无需适配，涉及系统 API 的插件要查适配清单

<!-- verified: 2026-09-14 -->

### [CPF-Flutter 社区](https://gitcode.com/CPF-Flutter)

**Flutter 三方库鸿蒙化大本营，250+ 插件已完成适配。**

- **核心能力**：插件鸿蒙化仓库群 / 框架版本↔插件版本映射总表 / 问题统一收集跟进
- **上手**：pubspec 里 `dependency_overrides` 指向适配仓 + 对应 TAG
- **注意**：迁移前先查它的适配总览，别自己重写已有适配的插件

### [Flutter热门三方库](Flutter_ThirdpartyLibrarites.md)
- **核心能力**：覆盖UI、安全、工具等热门三方库资源

### [Flutter PGC 技术案例](Flutter_PGC_Articles.md)
- **核心能力**：按技术分类汇聚 40 篇 Flutter 鸿蒙开发实战文章

<!-- verified: 2026-09-14 -->

## React Native

### 🌟 [RNOH（React Native for OpenHarmony）](https://atomgit.com/openharmony-sig) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**华为主导的 RN 鸿蒙适配层，Fabric 新架构直出原生渲染。**

- **核心能力**：`@react-native-oh/react-native-harmony` 适配层 / Hermes 引擎 / TurboModule / 同组织 `rntpc_*` 仓含 200+ 鸿蒙化三方库（各带能力支持矩阵）
- **上手**：RN 0.72.5 稳态线，`npm install @react-native-oh/react-native-harmony` + metro 配置 + DevEco 壳工程
- **注意**：metro bundle 与鸿蒙工程签名是两条流水线，CI 里要串好

### [RN热门三方库](RN_ThirdpartyLibrarites.md)
- **核心能力**：覆盖UI、安全、工具等热门三方库资源

### [React Native PGC 技术案例](RN_PGC_Articles.md)
- **核心能力**：按技术分类汇聚 46 篇 React Native 鸿蒙开发实战文章

<!-- verified: 2026-09-14 -->

## Taro

### 🌟 [Taro on HarmonyOS](https://github.com/NervJS/taro)

**京东开源的 C-API 版本，React DSL 直出高性能鸿蒙页面。**

- **核心能力**：React 18+ / C++ 侧节点直建（绕开 JS Bridge 损耗）/ 长列表懒加载与节点复用 / 鸿蒙组件混编
- **上手**：Taro 工程安装 Harmony 插件，按文档编译鸿蒙目标
- **注意**：该方案经过京东 App 生产验证，性能是跨端方案里的第一梯队

<!-- verified: 2026-09-14 -->

## uni-app x

### 🌟 [uni-app x 鸿蒙版](https://doc.dcloud.net.cn/uni-app-x/app-harmony/)

**UTS 编译为 ArkTS 原生代码，一套代码五端运行。**

- **核心能力**：UTS→ArkTS 编译 / Vue3 语法 / 无 WebView 无 JS 引擎的原生性能 / 可直接 import `@ohos.*` 系统 API
- **上手**：HBuilderX 4.61+ 创建项目编译鸿蒙目标，配好 DevEco Studio 路径
- **注意**：插件市场里带"鸿蒙"标签的插件才可放心用；深度能力仍需写 UTS 插件桥接

<!-- verified: 2026-09-14 -->

## Cordova
### 🌟 [cordova-ohos](https://atomgit.com/CPF-Cordova/cordova-openharmony)

**是 Cordova 的 OHOS 化版本，支持 ArkTS 侧和 C/C++ 侧自定义插件研发。**

- **核心能力**： 一次编写，多端运行 / WebView容器 / 插件机制
- **注意**：本工程依赖 [openssl](https://openssl.org)，编译之前先集成 openssl，只有成功集成后，才可编译，[集成方法](https://gitcode.com/chenlihuiabc/openharmony-cordova-openssl)

### [Cordova热门三方库](cordova_ThirdpartyLibrarites.md)
- **核心能力**：覆盖UI、图片媒体、工具等热门三方库资源

### [Cordova PGC 技术案例](Cordova_PGC_Articles.md)
- **核心能力**：按技术分类汇聚 25 篇 Cordova 鸿蒙开发实战文章

## Ionic

### [Ionic PGC 技术案例](Ionic_PGC_Articles.md)
- **核心能力**：按技术分类汇聚 13 篇 Ionic 鸿蒙开发实战文章

## KMP / CMP（社区探索区）

说清楚：JetBrains 官方 target 列表里**没有鸿蒙**。以下是探路成果，可作逻辑层复用参考，别默认能全量上生产。

### [Kotlin-OHOS](https://github.com/zxystd)

**社区探索：为 OpenHarmony 适配 Kotlin/Native target。**

- **核心能力**：stdlib / 协程 / 序列化的鸿蒙 target 移植
- **注意**：实验性质，对宿主架构与 SDK 版本绑定较强，上生产前充分评估

<!-- verified: 2026-09-14 -->

### [KuiklyUI](https://github.com/Tencent-TDS/KuiklyUI)

**腾讯开源的 Kotlin 跨端 UI 框架，配合 Kotlin↔ArkTS 桥接探索鸿蒙化。**

- **核心能力**：Kotlin 写声明式 UI 跨端渲染，腾讯系应用实战背景
- **注意**：鸿蒙支持依赖定制 Kotlin 版本与桥接层，跟进官方进展

### [KMP/CMP热门三方库](KMP_CMP_ThirdpartyLibrarites.md)
- **核心能力**：覆盖UI、图片媒体、工具等热门三方库资源

### [KMP-CMP PGC 技术案例](KMP_CMP_PGC_Articles.md)
- **核心能力**：按技术分类汇聚 32 篇 KMP-CMP 鸿蒙开发实战文章

<!-- verified: 2026-09-14 -->

### [国内 KMP 实践案例集](https://github.com/xiaobailong24/kmp-case-studies-cn)

**B 站等大厂 KMP 鸿蒙落地经验汇总。**

- **核心能力**：Kotlin/Native + NAPI（NMB 桥）路线实战、构建优化、模块化导出方案
- **适用**：评估"KMP 只共享逻辑层"路线的团队，先读它再动手

<!-- verified: 2026-09-14 -->

### 🧩 留白 · 鸿蒙 PC 跨端适配方案梳理

> **此处有缺口**：鸿蒙 PC（MateBook Pro 形态）起量后，各框架的 PC 端适配情况、窗口管理、键鼠交互、2in1 形态方案缺一份系统梳理。

- **期望形态**：指引文档（各框架 × PC 适配矩阵 + 关键方案）
- **认领**：提 Issue 认领 → 评审收录（[wanted 总榜](../wanted/README.md) #7）

### 🧩 留白 · Flutter/RN 插件鸿蒙化评估工具

> **此处有缺口**：扫描存量工程 pubspec/package.json，自动输出"哪些插件已鸿蒙化、哪些要自己写"的评估报告——迁移立项第一步，目前全靠人肉对表。

- **期望形态**：CLI 工具（读依赖清单 + 对照 CPF/RNOH 适配库）
- **认领**：（[wanted 总榜](../wanted/README.md) #6）

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
