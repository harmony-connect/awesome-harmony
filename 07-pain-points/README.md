# 07 · 痛点专项导航

按一多、流转、跨应用通信、动态化、WebView、后台任务和性能等高频问题分类。

## 一多开发（一次开发，多端部署）

- [一多开发官方指南](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 断点、栅格、响应式布局的系统打法，先读官方再打补丁 <!-- verified: 2026-09-14 -->
- 🌟 [arkui-adapt-check](https://atomgit.com/youlanjihua/arkui-adapt-check) - 对比折叠或旋转前后的鸿蒙页面，检测文字截断、控件遮挡和越界并导出标注报告 <!-- verified: 2026-12-24 -->

- 🧩 一多场景三方组件方案：覆盖折叠屏悬停、PC 键鼠和平板双栏等一多场景的组件方案（[认领](../wanted/README.md) #15）

## 跨设备流转

- [跨设备流转官方指南](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 跨端迁移与协同的系统能力入口（continuation / 分布式） <!-- verified: 2026-09-14 -->
- [HandySend](https://atomgit.com/springtwr/HandySend) - 支持鸿蒙设备通过LocalSend和互传联盟协议传输文件 <!-- verified: 2026-12-29 -->

- 🧩 流转场景工程化模板：包含状态同步、断点续传和失败回退的跨设备流转工程模板（[认领](../wanted/README.md) #16）

## 跨应用通信

- [App Linking / DeepLink / Want](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 应用间跳转与数据传递的系统机制，拉起、分享、回流都走这 <!-- verified: 2026-09-14 -->

- 🧩 跨应用通信调试 checklist：覆盖配置清单、失败码和链接无响应排查的调试清单（[认领](../wanted/README.md) #17）

## 动态化与热更新

> 大实话：鸿蒙对热更管控严格，没有安卓那种自由热修复土壤。当前务实路线如下。

- 🌟 [FinClip](https://www.finclip.com/) - 用小程序容器承接高频变化的业务页面，最主流的合规动态化方案 <!-- verified: 2026-09-14 -->
- [AGenUI（A2UI 引擎）](https://github.com/AGenUI/AGenUI) - 服务端下发 UI 描述 → 端侧动态渲染的新锐尝试 <!-- verified: 2026-09-14 -->

- 🧩 轻量页面动态化成熟方案：经过生产验证并支持灰度、回滚和性能预算管理的页面动态化方案（[认领](../wanted/README.md) #18）

## WebView 混合开发

- [harmony-web](https://gitcode.com/tongzhanglao/harmony-utils) - WebView 增强封装：JSBridge、预连接、常见坑都填了 <!-- verified: 2026-09-14 -->
- [ohos-dsbridge](https://github.com/751496032/DSBridge-HarmonyOS) - 在鸿蒙原生页面与网页之间传递消息并调用接口 <!-- verified: 2026-12-29 -->

- 🧩 H5 容器完整方案：覆盖离线包、降级策略和性能监控的一体化 H5 容器方案（[认领](../wanted/README.md) #19）

## 后台任务与保活

- 🧩 后台任务/保活实况文档：持续记录各系统版本后台任务、代理提醒和后台播放行为与合规要求（[认领](../wanted/README.md) #20）

## 包体积与性能

- 🧩 包体积分析工具与瘦身清单：拆解 HAR、so 和资源占用的分析工具及包体优化清单（[认领](../wanted/README.md) #21）

## 实战文章

- [痛点专项实战文章](Topics_articles.md) - 10 篇，涵盖一多开发、跨设备流转、后台任务和性能优化 <!-- verified: 2026-12-29 -->

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
