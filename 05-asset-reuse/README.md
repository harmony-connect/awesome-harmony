# 05 · 资产复用导航

按 C/C++、JS/TS、设计稿和小程序等存量资产的迁移与复用方式分类。

## C/C++ 库复用

- 🌟 [tpc_c_cplusplus（lycium 构建体系）](https://gitcode.com/openharmony-sig/tpc_c_cplusplus) - OpenHarmony C/C++ 三方库适配脚本、指导文档与构建工具 <!-- verified: 2026-09-14 -->
- [C 库鸿蒙化适配规范](https://atomgit.com/openharmony-tpc/tpc_resource) - 官方标准化模板：6 个文件完成一款 C/C++ 库的鸿蒙适配 <!-- verified: 2026-09-14 -->
- [ffmpeg](https://gitee.com/changsanjiang/ffmpeg_harmony_os) - 编译好的 ffmpeg 鸿蒙包，不想自己交叉编译就直接用 <!-- verified: 2026-09-14 -->
- [asn1c](https://atomgit.com/oh-tpc/asn1c) - 将 ASN.1 定义编译为 C/C++ 源码，用于数据编解码 <!-- verified: 2026-12-29 -->
- [editline](https://atomgit.com/oh-tpc/editline) - 为命令行程序提供输入编辑、快捷键和历史记录 <!-- verified: 2026-12-29 -->
- [libFilter](https://atomgit.com/oh-tpc/libFilter) - 为采样信号提供 Butterworth 低通和高通滤波 <!-- verified: 2026-12-29 -->
- [mxlogger](https://github.com/coder-dongjiayi/MXLogger) - 通过内存映射写入日志，支持跨平台复用和日志加密 <!-- verified: 2026-12-29 -->
- [SweetEditor](https://github.com/FinalScave/SweetEditor) - 复用C++17编辑器内核，在多端应用中提供代码编辑能力 <!-- verified: 2026-12-29 -->
- [d2r-mobile](https://github.com/jhaizhou-ops/d2r-mobile) - 提供在移动端运行暗黑破坏神II重制版的兼容层 <!-- verified: 2026-12-29 -->
- [opencv-mobile](https://github.com/nihui/opencv-mobile) - 为鸿蒙等平台提供精简的OpenCV图像处理能力 <!-- verified: 2026-12-29 -->
- [suika3](https://github.com/awemorris/suika3) - 使用C语言实现跨平台视觉小说引擎和脚本运行时 <!-- verified: 2026-12-29 -->

## JS/TS 库复用

- 🌟 [纯 JS 库直接复用](https://ohpm.openharmony.cn/) - 好消息：不碰 DOM 和 Node API 的纯 JS 库，鸿蒙大概率直接能用 <!-- verified: 2026-09-14 -->
- [crypto-js](https://gitcode.com/CPF-ApplicationTPC/ohos_crypto_js) - 纯 JS 加密库鸿蒙适配的样板，MD5/AES/SHA 可直接接入 <!-- verified: 2026-09-14 -->
- [primjs](https://github.com/lynx-family/primjs) - 为Lynx优化JavaScript引擎，支持鸿蒙构建 <!-- verified: 2026-12-29 -->
- [lodash](https://github.com/lodash/lodash) - 提供模块化的JavaScript数据处理工具函数 <!-- verified: 2026-12-29 -->
- [remeda](https://github.com/remeda/remeda) - 在JavaScript和TypeScript项目中复用数据处理函数 <!-- verified: 2026-12-29 -->
- [dayjs](https://github.com/iamkun/dayjs) - 解析、格式化并计算日期和时间 <!-- verified: 2026-12-29 -->
- [punycode](https://gitee.com/ArkTSCentralRepository/punycode) - 在ArkTS中按Punycode规则转换Unicode与ASCII域名 <!-- verified: 2026-12-29 -->

- 🧩 JS 库鸿蒙兼容性对照表：标注 npm 库直接可用、需垫片或不可用及替代方案的兼容性数据集（[认领](../wanted/README.md) #11）

## 设计稿资产（D2C）

- 🌟 [墨刀 D2C](https://modao.cc/ad/blog/d2c-design-to-arkui.html) - 设计稿一键转 ArkUI 页面骨架，可直接进 DevEco 工程 <!-- verified: 2026-09-14 -->
- 🌟 [Pixso D2C](https://pixso.cn/designskills/harmonyos-design-to-code/) - 鸿蒙官方合作设计平台，内置 HDS 组件库，D2C 直出 ArkUI/ArkTS <!-- verified: 2026-09-14 -->

## 小程序资产

- 🌟 [FinClip](https://www.finclip.com/) - 小程序容器与业务热更新方案，适用于原生应用集成小程序业务层 <!-- verified: 2026-09-14 -->

## Android 应用迁移与界面对比

- 🌟 [ArchTrace](https://atomgit.com/same4869/ArchTrace) - 从 Android 源码提取页面、控件及跳转关系，生成 OpenHarmony 工程骨架 <!-- verified: 2026-12-24 -->
- 🌟 [AtCH-UICompare](https://atomgit.com/x2CJHarmony/AtCH-UICompare/tree/dev) - 离线比对 Android 与鸿蒙页面的控件树和截图，定位差异并生成 ArkUI 修复建议 <!-- verified: 2026-12-24 -->
- 🌟 [pcp（android-harmony-page-compare）](https://atomgit.com/kirkWang/android-harmony-page-compare) - 自动配对 Android 与鸿蒙页面，比较布局、文案和视觉差异，在 HTML 报告中标出差异控件 <!-- verified: 2026-12-24 -->
- [HomeTrans](https://atomgit.com/SMAT/HomeTrans) - 将Android工程的接口、资源和界面转换为鸿蒙项目 <!-- verified: 2026-12-29 -->

## 跨平台插件映射

- [CPF-Flutter 适配清单](https://gitcode.com/CPF-Flutter) - Flutter 插件 → 鸿蒙适配版的版本映射总表，迁移评估第一步查它 <!-- verified: 2026-09-14 -->
- [RNOH 三方库鸿蒙化仓库群](https://atomgit.com/openharmony-sig) - RN 常用三方库的鸿蒙实现（`rntpc_*` 系列），各带能力支持矩阵 <!-- verified: 2026-09-14 -->

- 🧩 Android/iOS 存量代码资产评估工具：输出可直接复用、需适配和必须重写的存量工程评估报告工具（[认领](../wanted/README.md) #10）
- 🧩 i18n 资源批量转换工具：将 Android/iOS 多语言资源批量转换为鸿蒙资源格式的工具（[认领](../wanted/README.md) #12）

## 应用架构复用

- [CoolMallArkTS](https://github.com/Joker-x-dev/CoolMallArkTS) - 展示基于MVVM和模块化设计的鸿蒙电商应用 <!-- verified: 2026-12-29 -->

## 实战文章

- [资产复用实战文章](Reuse_articles.md) - 5 篇，涵盖原生库接入、三方库迁移与元服务开发 <!-- verified: 2026-12-29 -->

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
