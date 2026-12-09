# 06 · 鸿蒙PC开发资源合集

> 生态移植的军需处：Electron/Qt 复用、Go/Java/Node/Python/Rust 运行时嵌入、三方库鸿蒙化、开源软件，存量代码上PC全套补给。

## PC跨平台框架

|**资源**|**描述**|
|---|---|
|[Electron资源汇总](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E8%B7%A8%E5%B9%B3%E5%8F%B0%E6%A1%86%E6%9E%B6%E3%80%91Electron%E8%B5%84%E6%BA%90%E6%B1%87%E6%80%BB.md)|包括编译指南、应用开发、三方库集成等资源|
|[Qt资源汇总](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E8%B7%A8%E5%B9%B3%E5%8F%B0%E6%A1%86%E6%9E%B6%E3%80%91Qt%E8%B5%84%E6%BA%90%E6%B1%87%E6%80%BB.md)|包括Qt框架源码、应用开发、三方库集成等资源|
|[chromium框架](https://gitcode.com/openharmony-tpc/chromium_src)|包括框架开发、插件等资源|
|[CEF资源汇总](https://gitcode.com/openharmony-tpc/chromium_cef)|包括入门指南、源码等资源|

### PGC 技术案例

- [Electron PGC 技术案例](Electron_PGC_Articles.md)：按技术分类汇聚 12 篇 Electron 鸿蒙开发实战文章
- [QT PGC 技术案例](QT_PGC_Articles.md)：按技术分类汇聚 12 篇 QT 鸿蒙开发实战文章

## 语言进行时

> 紧跟 ArkTS 语言与鸿蒙 API 的最新动态，涵盖语法特性、版本演进、性能优化与最佳实践。

### C/C++

|**资源**|**描述**|
|---|---|
|[【Ubuntu 环境】 Ubuntu环境 鸿蒙PC 三方库交叉编译构建](https://blog.csdn.net/zl392321162/article/details/159284760)|介绍在 Ubuntu 中搭建鸿蒙 PC 三方库交叉编译构建开发环境。|
|[【macOS 环境】macOS环境 鸿蒙PC 三方库交叉编译](https://blog.csdn.net/zl392321162/article/details/159284830)|介绍在macOS 中搭建鸿蒙 PC 三方库交叉编译开发环境。|
|[【通用环境】vcpkg 为 HarmonyOS 构建 C/C++ 库](https://developer.huawei.com/consumer/cn/blog/topic/03211670168916361)|介绍使用 vcpkg 为 HarmonyOS 构建 C/C++ 库。
|[【通用环境】C/C++三方库移植到HarmonyOS平台应用开发详细教程](https://blog.csdn.net/qq8864/article/details/150605383)|C/C++三方库移植是指将现有的C/C++库适配到HarmonyOS平台，使其能够在ArkTS应用中调用。|
|[【原理与方法】HarmonyOS 鸿蒙原生应用调用 C/C++ 三方库 —— NAPI 开发完整指南](https://blog.csdn.net/qq8864/article/details/162080946)|本文聚焦最常见的场景——ArkTS 调用 C/C++ 三方库，从原理到实战。|

- **三方库**

|**资源**|**描述**|
|---|---|
|[C/C++三方库](https://gitcode.com/OpenHarmonyPCDeveloper/build_in_harmonyos)|C/C++三方库 & 命令行、工具代码仓地址。|

### GO

|**资源**|**描述**|
|---|---|
|[【适配编译示例】go-sqlite3适配鸿蒙PC指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/go-sqlite3%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md)|go-sqlite3是一个用 Go 语言编写的​SQLite3 数据库驱动。|
|[【适配编译示例】badger适配鸿蒙PC指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/badger%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md)|Badger是一个用纯Go语言编写的高性能、持久化的键值存储数据库。|
|[【Go语言应用开发及三方库编译适配](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/other_language/%E3%80%90Go%E8%AF%AD%E8%A8%80%E3%80%91%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91%E6%8C%87%E5%AF%BC.md)|Go语言鸿蒙化资源汇总。|
|[【开发鸿蒙应用】Go鸿蒙应用开发指导](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/go%E5%BA%94%E7%94%A8%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md)|通过对go的编译器、标准库和运行时等进行针对鸿蒙系统的适配修改，可以实现让go程序在鸿蒙系统上运行的效果。|
|[【开发鸿蒙应用】通过hnp集成go二进制指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/%E9%80%9A%E8%BF%87hnp%E9%9B%86%E6%88%90go%E4%BA%8C%E8%BF%9B%E5%88%B6%E6%8C%87%E5%8D%97.md)|使用hnp功能来快速集成使用go语言开发的二进制程序。|

### Java

|**资源**|**描述**|
|---|---|
|[开发鸿蒙应用【嵌入 Java 运行时及三方库】](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Java%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8EJVM%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md)|介绍如何在一个鸿蒙应用中嵌入完整的 JVM 运行时，让 ArkTS 负责应用壳和系统能力，Java 负责业务逻辑，并通过 JNA 的鸿蒙适配案例展示 Java 调用原生库的完整流程。|
|[开发鸿蒙应用【嵌入 Java 运行时及三方库】](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Java%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8EJVM%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md)|介绍如何在一个鸿蒙应用中嵌入完整的 JVM 运行时，让 ArkTS 负责应用壳和系统能力，Java 负责业务逻辑，并通过 JNA 的鸿蒙适配案例展示 Java 调用原生库的完整流程。|

- **三方库**

|**资源**|**描述**|
|---|---|
|[包兼容性验证与迁移工具集](https://gitcode.com/OpenHarmonyPCDeveloper/JavaScript_Package_For_HarmonyOS)|包含已验证兼容包列表、兼容包仓库及自动化迁移验证工具链。|

### Nodejs

|**资源**|**描述**|
|---|---|
|[Nodejs三方库鸿蒙化移植及贡献指南](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/adapter-guide/Nodejs%E4%B8%89%E6%96%B9%E5%BA%93%E9%B8%BF%E8%92%99%E5%8C%96%E7%A7%BB%E6%A4%8D%E5%8F%8A%E8%B4%A1%E7%8C%AE%E6%8C%87%E5%8D%97.md)|介绍如何获取、如何使用、如何贡献Nodejs三方库。|
|[【开发鸿蒙应用【嵌入 Nodejs 运行时及三方库】](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Node.js%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ENode.js%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md)|Node.js 可通过子进程调用或进程内嵌入两种方式集成到鸿蒙应用中，实现应用自包含。|
|[【开发鸿蒙应用【嵌入 Nodejs 运行时及三方库】](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Node.js%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ENode.js%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md)|Node.js 可通过子进程调用或进程内嵌入两种方式集成到鸿蒙应用中，实现应用自包含。|

### Python

|**资源**|**描述**|
|---|---|
|[开发鸿蒙应用【嵌入 Python 运行时及三方库】](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Python%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ECPython%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md)|介绍如何在一个鸿蒙应用中嵌入完整的 CPython 运行时，通过 Python C API 在 Native 层直接启动 Python 解释器并执行 Python 脚本，让 ArkTS 负责应用壳，Python 负责业务逻辑。|
|[开发鸿蒙应用【嵌入 Python 运行时及三方库】](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Python%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ECPython%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md)|介绍如何在一个鸿蒙应用中嵌入完整的 CPython 运行时，通过 Python C API 在 Native 层直接启动 Python 解释器并执行 Python 脚本，让 ArkTS 负责应用壳，Python 负责业务逻辑。|
|[开发鸿蒙应用【嵌入 Python 运行时及三方库】 PixelTune 技术实现教程](https://gitcode.com/OpenHarmonyPCDeveloper/PixelTune/blob/main/docs/TUTORIAL.md)|介绍如何在 HarmonyOS Next 上构建一个集成 Python 图像处理引擎的本地应用。|

- **三方库**

|**资源**|**描述**|
|---|---|
|[Python三方库](https://gitcode.com/OpenHarmonyPCDeveloper/Python_Package_For_HarmonyOS)|本仓库用于通过code agent对python三方库鸿蒙化迁移。|
|[Python 三方库鸿蒙化及贡献指南](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/adapter-guide/python%20%E4%B8%89%E6%96%B9%E5%BA%93%E9%B8%BF%E8%92%99%E5%8C%96%E5%8F%8A%E8%B4%A1%E7%8C%AE%E6%8C%87%E5%8D%97.md)|介绍如何获取、如何使用、如何贡献Python 三方库。|

### Rust


|**资源**|**描述**|
|---|---|
|[Rust三方库编译指导](https://gitcode.com/OpenHarmonyPCDeveloper/rust/blob/main/docs/cross-compilation/README.md)|OHOS Rust 交叉编译指南。|
|[鸿蒙应用导入Rust三方库开发指导](https://gitcode.com/OpenHarmonyPCDeveloper/rust/blob/main/docs/ohos-napi-usage/README.md)|OpenHarmony NAPI 使用指南。|

## 命令行工具

> 鸿蒙系统常用命令行工具。

|**资源**|**描述**|
|---|---|
|[OpenHarmony 预编译命令行工具包](https://gitcode.com/OpenHarmonyPCDeveloper/cmd-pkgs)|鸿蒙系统 (OpenHarmony) aarch64 平台预编译的常用命令行工具与三方库。|

## 开源软件

> 对社区鸿蒙PC开源软件应用相关项目进行归纳分类。

|**资源**|**描述**|
|---|---|
|[鸿蒙电脑开源应用](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E9%B8%BF%E8%92%99PC%E5%BC%80%E6%BA%90%E5%BA%94%E7%94%A8%E3%80%91%E5%BC%80%E6%BA%90%E5%BA%94%E7%94%A8%E6%B1%87%E6%80%BB.md)|收集社区鸿蒙PC开源软件。|
