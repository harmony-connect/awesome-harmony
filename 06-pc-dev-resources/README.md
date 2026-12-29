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
- [qt-harmonyos-pc-file-permission](https://atomgit.com/oh-tpc/qt-harmonyos-pc-file-permission) - 验证鸿蒙电脑上 Qt 应用的沙箱文件读写权限 <!-- verified: 2026-12-29 -->
- [qt-ohos-ai-vision](https://atomgit.com/oh-tpc/qt-ohos-ai-vision) - 在 Qt 与鸿蒙之间传递像素数据，实现图像放大 <!-- verified: 2026-12-29 -->
- [qt-ohos-ai-agent](https://atomgit.com/oh-tpc/qt-ohos-ai-agent) - 通过 N-API 将小艺技能和智能体接入 Qt 应用 <!-- verified: 2026-12-29 -->
- [qt-ohos-immersion](https://atomgit.com/oh-tpc/qt-ohos-immersion) - 在 Qt 界面中使用鸿蒙空间化沉浸光感材质 <!-- verified: 2026-12-29 -->
- [qt-screen-recovery](https://atomgit.com/oh-tpc/qt-screen-recovery) - 在鸿蒙电脑切换显示器时恢复应用窗口位置和状态 <!-- verified: 2026-12-29 -->

## Electron 桥接与 Tauri 迁移

- 🌟 [Electron ArkTS Bridge Kit](https://atomgit.com/he-nan/electron-arkts-bridge-kit) - 为鸿蒙 Electron 工程接入 ArkTS，支持同步调用、异步调用和事件推送 <!-- verified: 2026-12-24 -->
- 🌟 [ArkSpan](https://atomgit.com/mumu_xsy/ArkSpan) - 让 Electron 与 ArkTS 双向调用，支持请求超时与取消，无需手写 C++ <!-- verified: 2026-12-24 -->
- 🌟 [tauri2harmony](https://atomgit.com/lqjmac/OHOS_Tauri) - 将 Tauri 2 应用迁移到鸿蒙 PC 的智能体技能，支持代码改写、构建和真机验证 <!-- verified: 2026-12-24 -->
- 🌟 [灵渠（Lingqu）](https://atomgit.com/qq8864/lingqu) - 通过图形界面将 Tauri 应用迁移到鸿蒙 PC，查看构建和部署结果并导出报告 <!-- verified: 2026-12-24 -->
- [leakscope-electron](https://atomgit.com/oh-tpc/leakscope-electron) - 跟踪主进程与渲染进程的内存变化，复现资源泄漏 <!-- verified: 2026-12-29 -->
- [electron-ohos-ocr](https://atomgit.com/oh-tpc/electron-ohos-ocr) - 在 Electron 桌面应用中识别本地图片文字 <!-- verified: 2026-12-29 -->
- [electron-push-ohos](https://atomgit.com/oh-tpc/electron-push-ohos) - 管理桌面通知的发布、取消、授权和推送接入 <!-- verified: 2026-12-29 -->
- [electron-ohos-ai-vision](https://atomgit.com/oh-tpc/electron-ohos-ai-vision) - 将桌面图片交给鸿蒙 NPU 处理，恢复放大后的细节 <!-- verified: 2026-12-29 -->
- [tts-spatial-glass-electron](https://atomgit.com/oh-tpc/tts-spatial-glass-electron) - 在桌面端调度朗读队列，通过系统服务合成语音 <!-- verified: 2026-12-29 -->
- [electron-egg](https://github.com/dromara/electron-egg) - 在鸿蒙电脑上复用 Vue 界面，以 IPC 调用主进程服务并打包 Go 子进程 <!-- verified: 2026-12-29 -->
- [BiliMusic-Desktop](https://github.com/licpp/BiliMusic-Desktop) - 通过 ArkWeb 加载音乐插件页面，按宿主权限扩展歌词、主题与交互 <!-- verified: 2026-12-29 -->
- [mini-hbut](https://github.com/superdaobo/mini-hbut) - 通过服务卡片和深链打开校园服务，使用 ArkWeb 与 Rust 交互 <!-- verified: 2026-12-29 -->

## C / C++

- [Ubuntu 环境鸿蒙 PC 三方库交叉编译](https://blog.csdn.net/zl392321162/article/details/159284760) - 在 Ubuntu 中搭建鸿蒙 PC 三方库交叉编译环境
- [macOS 环境鸿蒙 PC 三方库交叉编译](https://blog.csdn.net/zl392321162/article/details/159284830) - 在 macOS 中搭建鸿蒙 PC 三方库交叉编译环境
- [使用 vcpkg 构建 C/C++ 鸿蒙库](https://developer.huawei.com/consumer/cn/blog/topic/03211670168916361) - 使用 vcpkg 为 HarmonyOS 构建 C/C++ 库
- [C/C++ 三方库移植教程](https://blog.csdn.net/qq8864/article/details/150605383) - 将现有 C/C++ 库适配到鸿蒙并在 ArkTS 应用中调用
- [ArkTS 调用 C/C++ 三方库的 NAPI 指南](https://blog.csdn.net/qq8864/article/details/162080946) - ArkTS 与 C/C++ 三方库集成的原理与实战
- [C/C++ 三方库与命令行工具仓](https://gitcode.com/OpenHarmonyPCDeveloper/build_in_harmonyos) - C/C++ 三方库、命令行工具与相关代码仓
- [CoralReefPlayer](https://github.com/DawningW/CoralReefPlayer) - 跨平台流媒体播放库，支持鸿蒙工程接入 RTSP 等视频流 <!-- verified: 2026-12-29 -->
- [fastkit_samplecode_rectpartition_cpp](https://atomgit.com/HarmonyOS_Samples/fastkit_samplecode_rectpartition_cpp) - 用 FAST Kit 重新划分网格选区，在保持覆盖范围的同时减少矩形数量 <!-- verified: 2026-12-29 -->
- [AliceHub](https://github.com/TomorrowX6/AliceHub) - 用 XComponent 承载 SDL3 渲染，提供资源目录校验与移植单元测试 <!-- verified: 2026-12-29 -->
- [SDL](https://github.com/libsdl-org/SDL) - 为鸿蒙 C/C++ 应用提供统一的窗口、剪贴板、音频与键鼠输入接口 <!-- verified: 2026-12-29 -->
- [C/C++ 实战文章](CPP_articles.md) - 23 篇，涵盖工程与工具链、迁移与适配 <!-- verified: 2026-12-29 -->

## Go

- [go-sqlite3 适配鸿蒙 PC 指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/go-sqlite3%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md) - Go SQLite3 数据库驱动的鸿蒙 PC 适配示例
- [badger 适配鸿蒙 PC 指南](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/badger%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md) - Go 键值数据库 Badger 的鸿蒙 PC 适配示例
- [Go 语言应用开发与三方库适配](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/other_language/%E3%80%90Go%E8%AF%AD%E8%A8%80%E3%80%91%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91%E6%8C%87%E5%AF%BC.md) - Go 语言鸿蒙化资源汇总
- [Go 鸿蒙应用开发指导](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/go%E5%BA%94%E7%94%A8%E9%80%82%E9%85%8D%E9%B8%BF%E8%92%99PC%E6%8C%87%E5%8D%97.md) - 通过编译器、标准库和运行时适配让 Go 程序运行在鸿蒙系统
- [通过 hnp 集成 Go 二进制](https://gitcode.com/lycodestore1/thirdpartydocs/wiki/%E9%80%9A%E8%BF%87hnp%E9%9B%86%E6%88%90go%E4%BA%8C%E8%BF%9B%E5%88%B6%E6%8C%87%E5%8D%97.md) - 使用 hnp 快速集成 Go 语言开发的二进制程序

## Java / JVM

- [嵌入 Java 运行时及三方库](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Java%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8EJVM%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md) - 在鸿蒙应用中嵌入 JVM，使用 ArkTS 负责应用壳、Java 负责业务逻辑
- [Java / JVM 实战文章](Java_articles.md) - 4 篇，涵盖迁移与适配、应用开发实践 <!-- verified: 2026-12-29 -->

## Node.js

- [Node.js 三方库鸿蒙化移植及贡献指南](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/adapter-guide/Nodejs%E4%B8%89%E6%96%B9%E5%BA%93%E9%B8%BF%E8%92%99%E5%8C%96%E7%A7%BB%E6%A4%8D%E5%8F%8A%E8%B4%A1%E7%8C%AE%E6%8C%87%E5%8D%97.md) - Node.js 三方库获取、使用与贡献流程
- [嵌入 Node.js 运行时及三方库](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Node.js%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ENode.js%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md) - 通过子进程或进程内嵌入方式在鸿蒙应用中集成 Node.js
- [JavaScript 包兼容性验证与迁移工具集](https://gitcode.com/OpenHarmonyPCDeveloper/JavaScript_Package_For_HarmonyOS) - 已验证兼容包列表、兼容包仓库与自动化迁移验证工具链
- [dshm](https://github.com/sol5766/dshm) - 提供适用于鸿蒙PC的DeepSeek Harness客户端 <!-- verified: 2026-12-29 -->

## Python

- [嵌入 Python 运行时及三方库](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/develop-guide/%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E5%B5%8C%E5%85%A5Python%E8%BF%90%E8%A1%8C%E6%97%B6-ArkTS%E4%B8%8ECPython%E6%B7%B7%E5%90%88%E5%BC%80%E5%8F%91%E5%AE%9E%E6%88%98.md) - 在鸿蒙应用中嵌入 CPython，使用 ArkTS 负责应用壳、Python 负责业务逻辑
- [PixelTune 技术实现教程](https://gitcode.com/OpenHarmonyPCDeveloper/PixelTune/blob/main/docs/TUTORIAL.md) - 在 HarmonyOS NEXT 上构建集成 Python 图像处理引擎的本地应用
- [Python 三方库仓](https://gitcode.com/OpenHarmonyPCDeveloper/Python_Package_For_HarmonyOS) - 通过代码 Agent 迁移 Python 三方库到鸿蒙
- [Python 三方库鸿蒙化及贡献指南](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/contribute/adapter-guide/python%20%E4%B8%89%E6%96%B9%E5%BA%93%E9%B8%BF%E8%92%99%E5%8C%96%E5%8F%8A%E8%B4%A1%E7%8C%AE%E6%8C%87%E5%8D%97.md) - Python 三方库获取、使用与贡献流程

- 🌟 [pycompat-scan（PTH）](https://atomgit.com/wangdanhui/PTH) - 在鸿蒙 PC 与其他平台运行相同的 Python 三方库测试，对比返回值和异常 <!-- verified: 2026-12-24 -->
- [Python 实战文章](Python_articles.md) - 3 篇，介绍 Python IDLE 和 ESP-IDF 开发环境适配 <!-- verified: 2026-12-29 -->

## Rust

- [Rust 三方库交叉编译指导](https://gitcode.com/OpenHarmonyPCDeveloper/rust/blob/main/docs/cross-compilation/README.md) - OpenHarmony Rust 交叉编译指南
- [鸿蒙应用导入 Rust 三方库开发指导](https://gitcode.com/OpenHarmonyPCDeveloper/rust/blob/main/docs/ohos-napi-usage/README.md) - 使用 OpenHarmony NAPI 在应用中集成 Rust 三方库
- [mail](https://github.com/flectar/mail) - 基于 Rust 和 Slint 的桌面邮件客户端，支持浏览器授权、凭据存储和键盘操作 <!-- verified: 2026-12-29 -->
- [op-studio](https://github.com/ZSeven-W/op-studio) - 在鸿蒙电脑打开本地设计文件，向 Rust 渲染引擎传递窗口与键鼠事件 <!-- verified: 2026-12-29 -->
- [Rust 实战文章](Rust_articles.md) - 2 篇，介绍 SSCom 与 GitUI 的鸿蒙 PC 移植 <!-- verified: 2026-12-29 -->

## 命令行工具

- [OpenHarmony 预编译命令行工具包](https://gitcode.com/OpenHarmonyPCDeveloper/cmd-pkgs) - OpenHarmony aarch64 平台预编译的常用命令行工具与三方库
- [HiSH](https://gitee.com/hackeris/HiSH) - 在鸿蒙手机、平板和PC上运行Linux命令行环境 <!-- verified: 2026-12-29 -->

## 数据处理与组件复用

- [LargeImage](https://atomgit.com/CPF-ApplicationTPC/LargeImage) - 支持分块加载大图，可缩放、平移和切换图像来源 <!-- verified: 2026-12-29 -->
- [node_pool](https://atomgit.com/openharmony-sig/node_pool) - 通过 BuilderNode 跨页面复用 ArkUI 组件，减少切换标签页时的重复创建 <!-- verified: 2026-12-29 -->
- [turbo_trans](https://atomgit.com/openharmony-sig/turbo_trans) - 为 ArkTS 提供类型化 JSON 编解码，支持嵌套对象与批量导入 <!-- verified: 2026-12-29 -->
- [pen-kit_-sample-code_-arkts](https://atomgit.com/HarmonyOS_Samples/pen-kit_-sample-code_-arkts) - 在鸿蒙电脑上接入手写画布，监听笔记加载完成的回调，并将手写内容保存到应用目录，供下次打开时恢复 <!-- verified: 2026-12-29 -->

## 通信与跨设备协作

- [restsend-im](https://github.com/restsend/restsend-im) - 封装登录、消息收发和会话同步，支持为 PC 端独立配置存储与网络适配器 <!-- verified: 2026-12-29 -->
- [super_fast_file_trans](https://atomgit.com/openharmony-sig/super_fast_file_trans) - 鸿蒙 PC 大文件传输组件，支持并发分块下载、分片上传、断点续传和重试 <!-- verified: 2026-12-29 -->
- [OnlineEditorCollaboration](https://atomgit.com/HarmonyOS_Samples/OnlineEditorCollaboration) - 在电脑上编辑在线文档，支持插入手机分享的文件并通过 ArkWeb 接续编辑 <!-- verified: 2026-12-29 -->
- [ContinuationBasics](https://atomgit.com/HarmonyOS_Samples/ContinuationBasics) - 在手机和鸿蒙电脑之间传递页面栈，接续应用并控制源设备是否退出 <!-- verified: 2026-12-29 -->

## 窗口与自适应布局

- [AdaptiveVideo](https://atomgit.com/HarmonyOS_Samples/AdaptiveVideo) - 演示鸿蒙电脑本地和网络视频播放，支持独立控制栏、全屏切换和进度调节 <!-- verified: 2026-12-29 -->
- [MultiDeviceLibrary](https://atomgit.com/HarmonyOS_Samples/MultiDeviceLibrary) - 根据窗口尺寸和页面切换调整布局方向，提供自适应视频容器 <!-- verified: 2026-12-29 -->
- [MultiDeviceRules](https://atomgit.com/HarmonyOS_Samples/MultiDeviceRules) - 按窗口宽度计算瀑布流列数、分栏和标题栏布局，复用多设备布局规则 <!-- verified: 2026-12-29 -->
- [AdjustBrightness](https://atomgit.com/HarmonyOS_Samples/AdjustBrightness) - 演示在视频页和付款码页分别调整窗口亮度，返回主页时恢复系统设置 <!-- verified: 2026-12-29 -->
- [text-display-font](https://atomgit.com/HarmonyOS_Samples/text-display-font) - 演示鸿蒙电脑应用如何注册和切换字体、记住用户选择，并在跟随系统字号和保持固定显示大小之间切换 <!-- verified: 2026-12-29 -->
- [ResponsiveModal](https://atomgit.com/HarmonyOS_Samples/ResponsiveModal) - 随窗口宽度切换底部弹窗、居中弹窗和跟随按钮的气泡 <!-- verified: 2026-12-29 -->
- [special-window-shape](https://atomgit.com/HarmonyOS_Samples/special-window-shape) - 按圆形、三角形或图片轮廓创建异形子窗口，适用于桌面浮窗 <!-- verified: 2026-12-29 -->
- [Immersive](https://atomgit.com/HarmonyOS_Samples/Immersive) - 演示自由窗口下的沉浸式布局、标题栏恢复和安全区处理 <!-- verified: 2026-12-29 -->
- [ef-tool](https://gitee.com/yunkss/ef-tool) - ef_ui 为鸿蒙电脑应用提供窗口管理、弹窗、权限检查和文件选择组件 <!-- verified: 2026-12-29 -->
- [DesktopExtensionKit-samplecode](https://atomgit.com/HarmonyOS_Samples/DesktopExtensionKit-samplecode) - 演示鸿蒙电脑状态栏图标的增删、菜单配置和自定义视图展示 <!-- verified: 2026-12-29 -->
- [arkts-clock](https://atomgit.com/HarmonyOS_Samples/arkts-clock) - 用 Canvas 随窗口尺寸绘制模拟时钟，每秒刷新表盘指针 <!-- verified: 2026-12-29 -->

## 账号与设备管理

- [multi-mobile-payment](https://atomgit.com/HarmonyOS_Samples/multi-mobile-payment) - 演示手机和电脑共用的扫码与条码生成功能，电脑端支持半模态相机预览 <!-- verified: 2026-12-29 -->
- [accountkit-samplecode-clientdemo-arkts](https://atomgit.com/HarmonyOS_Samples/accountkit-samplecode-clientdemo-arkts) - 演示二合一设备上的华为账号一键登录、静默登录和头像昵称授权 <!-- verified: 2026-12-29 -->
- [DeviceSecurityKit_samplecode_Clientdemo_ArkTS](https://atomgit.com/HarmonyOS_Samples/DeviceSecurityKit_samplecode_Clientdemo_ArkTS) - 演示在鸿蒙电脑获取设备安全令牌，检查设备状态检测服务的返回值和错误码 <!-- verified: 2026-12-29 -->
- [EnterpriseFoundationKit_EnterpriseDeployRestore_ArkTS](https://atomgit.com/HarmonyOS_Samples/EnterpriseFoundationKit_EnterpriseDeployRestore_ArkTS) - 演示企业批量部署时查询备份大小、选择应用和备份还原沙箱数据 <!-- verified: 2026-12-29 -->

## 实战文章

- [Electron 实战文章](Electron_articles.md) - 按技术分类的 67 篇 Electron 鸿蒙开发实战文章
- [Qt 实战文章](QT_articles.md) - 按技术分类的 23 篇 Qt 鸿蒙开发实战文章

## 更多实战文章

- [HarmonyOS 原生实战文章](HarmonyOS_articles.md) - 12 篇，涵盖应用开发实践、安全性能优化、工程与工具链 <!-- verified: 2026-12-29 -->
- [鸿蒙 PC 通用实战文章](General_articles.md) - 8 篇，涵盖工程与工具链、应用开发实践 <!-- verified: 2026-12-29 -->
- [JS/TS 实战文章](JS_TS_articles.md) - 2 篇，涵盖迁移与适配、应用开发实践 <!-- verified: 2026-12-29 -->

## 开源应用
- [鸿蒙 PC 开发编程工具盘点](https://github.com/awesome-HarmonyOS-dev/awesome-harmonyOS) - 鸿蒙 PC 开发编程工具盘点，覆盖开发指南、IDE、AI 工具与效率工具 <!-- verified: 2026-12-13 -->

- [鸿蒙电脑开源应用汇总](https://gitcode.com/OpenHarmonyPCDeveloper/docs/blob/main/aggregate/%E3%80%90%E9%B8%BF%E8%92%99PC%E5%BC%80%E6%BA%90%E5%BA%94%E7%94%A8%E3%80%91%E5%BC%80%E6%BA%90%E5%BA%94%E7%94%A8%E6%B1%87%E6%80%BB.md) - 社区鸿蒙 PC 开源软件与项目汇总
- 🌟 [易调（Bruno for HarmonyOS PC）](https://atomgit.com/JaneConan/bruno4HarmonyOS) - 鸿蒙 PC 版 API 调试客户端，兼容 Bruno 的 .bru 集合，支持 Git 协作 <!-- verified: 2026-12-24 -->
- [PiliNara](https://github.com/dev4harmony/PiliNara) - 在手机、平板和二合一设备浏览视频内容，适配方向变化与安全区域 <!-- verified: 2026-12-29 -->
- [ohos_localsend](https://atomgit.com/OpenHarmonyPCDeveloper/ohos_localsend) - 在鸿蒙 PC 与手机、其他桌面设备之间通过局域网收发文件 <!-- verified: 2026-12-29 -->
- [ohos_Photoflare](https://atomgit.com/OpenHarmonyPCDeveloper/ohos_Photoflare) - 在鸿蒙 PC 上编辑图片，支持裁剪、缩放、旋转和常用图像处理 <!-- verified: 2026-12-29 -->
- [crossdesk](https://github.com/kunkundi/crossdesk) - 在鸿蒙 PC 上控制远端桌面或接受远程控制，支持独立窗口与会话恢复 <!-- verified: 2026-12-29 -->
- [DailyNic_HMOS](https://github.com/Your-USTC/DailyNic_HMOS) - 整合中科大课表、考试和待办，支持宽屏双栏布局和附件预览 <!-- verified: 2026-12-29 -->
- [GeoSketch](https://github.com/Allen-Lofy/GeoSketch) - 在鸿蒙电脑上用构造语句绘制点、线和内切圆，演示几何关系 <!-- verified: 2026-12-29 -->
- [aira-browser](https://github.com/mason173/aira-browser) - 在鸿蒙电脑上浏览网页、管理书签，可通过自建服务与其他设备同步页面 <!-- verified: 2026-12-29 -->
- [applications_calculator](https://atomgit.com/openharmony/applications_calculator) - 提供适合 PC 的标准与科学计算界面，支持后台计算和历史记录查询 <!-- verified: 2026-12-29 -->
- [HarmonyOS-APP-mortgage-calculator](https://atomgit.com/harmony-practice-center/HarmonyOS-APP-mortgage-calculator) - 离线比较多种房贷方案，演示 ArkUI 金额校验、逐期明细和历史记录刷新 <!-- verified: 2026-12-29 -->
- [OpenAuthenticator](https://atomgit.com/mroble/Authenticator) - 跨设备管理本地动态令牌，支持扫码导入、备份导出与服务卡片 <!-- verified: 2026-12-29 -->
- [ohos_TeXstudioNext](https://atomgit.com/OpenHarmonyPCDeveloper/ohos_TeXstudioNext) - 面向鸿蒙 PC 的 LaTeX 编辑环境，支持文稿编辑、编译与预览 <!-- verified: 2026-12-29 -->
- [persona](https://github.com/nwverse/persona) - 在宽窗口切换智能体会话和工作区，通过桌面状态栏访问快捷操作 <!-- verified: 2026-12-29 -->
- [p2wlan](https://github.com/yhan-sun/p2wlan) - 通过房间号组建跨设备虚拟局域网，以 ArkTS 管理 VPN 授权和隧道 <!-- verified: 2026-12-29 -->
- [msime](https://github.com/metasequoiaime/msime) - 支持鸿蒙 PC 实体键盘输入、候选窗和本地候选词重排 <!-- verified: 2026-12-29 -->
- [miao](https://github.com/mttydev/miao) - 在 PC 窗口选择远程开发主机和工作目录，查看任务用量并同步文件 <!-- verified: 2026-12-29 -->
- [OpenDesk](https://atomgit.com/openharmony-robot/OpenDesk) - OpenDesk 提供鸿蒙 PC 桌面端和命令行工具，支持模型配置、任务切换和技能管理 <!-- verified: 2026-12-29 -->
