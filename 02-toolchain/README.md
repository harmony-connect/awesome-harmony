# 02 · 关键工具链导航

> 按开发者旅程盘点：装环境 → 写代码 → 调试测试 → 性能 → 上架运营，每一站挑顺手的。
> 鸿蒙工具链一方底座很全，所以本章多给三方和 AI 新物种镜头。
>
> 阅读提示：🌟 是主编精选；🧩 是**生态缺口**——欢迎认领补齐。

## 入门与环境

### 🌟 [DevEco Studio](https://developer.huawei.com/consumer/cn/download/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方 IDE，鸿蒙开发的第一步都在这迈。**

- **核心能力**：工程脚手架 / 方舟编译器工具链 / 模拟器与真机调试 / 性能分析器全家桶
- **上手**：官网下载即用，内置 ohpm/hvigor/node，无需单独配置
- **注意**：版本与 API Level 强绑定，跟项目 compatibleSdkVersion 对齐再开工

<!-- verified: 2026-09-14 -->

### [ohpm](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方包管理器，装三方库就像 npm 一样顺手。**

- **核心能力**：三方库安装/卸载/版本锁定；中心仓检索与发布
- **上手**：`ohpm install <包名>`；镜像加速 `ohpm config set registry <镜像>`
- **注意**：全局命令需把 ohpm/bin 加进 PATH（DevEco 终端里开箱即用）

<!-- verified: 2026-09-14 -->

## 编码与构建

### [hvigor](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方构建体系，工程编译、签名、打包的底座。**

- **核心能力**：hvigorfile 任务编排 / HAR·HSP·HAP 构建 / 与 ohpm 依赖联动
- **注意**：CI 无头构建用它（`hvigorw assembleHap`），签名配置要走环境变量注入

<!-- verified: 2026-09-14 -->

### 🌟 [DevEco CodeGenie](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/ide-codegenie) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**IDE 内置 AI 助手：鸿蒙问答（RAG）、ArkTS 代码生成、万能卡片生成，原厂外挂。**

- **核心能力**：鸿蒙知识智能问答（官方语料 RAG，答得准）/ ArkTS·C++ 代码生成补全 / 万能卡片工程生成 / 编译报错分析
- **上手**：DevEco Studio 5.0.3.403+，插件市场或自带，华为账号登录即用
- **注意**：生成代码要过一眼编译和规范，别盲目全收

<!-- verified: 2026-09-14 -->

### [DevEco Code / DevEco CLI](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**HDC 2026 发布的 Agent 化开发工具链，AI 参与编码到修复的完整闭环。**

- **核心能力**：CLI 化的工程创建/构建/运行/日志，天然适配 AI Agent 调用；Code 侧承接需求到代码的自主流转
- **适用**：想玩"AI 全流程开发鸿蒙"的团队重点关注，配合 [04 章](../04-ai-enhancement/README.md) 食用

<!-- verified: 2026-09-14 -->

## 调试与测试

### [hdc](https://gitcode.com/openharmony/docs) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**鸿蒙版 adb，设备连接、日志、文件传输的日常神器。**

- **核心能力**：设备发现与连接 / shell / 文件收发 / 日志抓取 / 应用安装卸载
- **上手**：SDK toolchains 目录自带；日常 `hdc list targets`、`hdc hilog` 最高频
- **注意**：真机需开开发者模式 + USB 调试；也是各类鸿蒙 MCP 的底层依赖

<!-- verified: 2026-09-14 -->

### [Hypium](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方单元/UI 测试框架，测试用例标准化的起点。**

- **核心能力**：ArkTS 单测 / UI 自动化（控件查找、点击断言）/ 测试报告
- **适用**：质量要求高的项目（金融/政务）建议从立项就挂上

<!-- verified: 2026-09-14 -->

### [DevEco Testing](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方测试服务，云真机、稳定性、功耗测试一站包圆。**

- **核心能力**：云真机远程调试 / 兼容性遍历 / 稳定性 monkey / 功耗与启动分析
- **适用**：没有全机型真机矩阵的团队，云测是性价比最高的兜底

<!-- verified: 2026-09-14 -->

## 性能分析

### [DevEco Profiler](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方性能分析器，帧率、内存、启动耗时定位的放大镜。**

- **核心能力**：CPU/内存/帧率时序图 / 启动 trace / 网络请求瀑布
- **注意**：卡顿问题先抓 trace 再猜原因，别反过来

<!-- verified: 2026-09-14 -->

### 🧩 留白 · CI/CD 流水线最佳实践套件

> **此处有缺口**：鸿蒙工程的 Jenkins/GitLab CI/GitHub Actions 开箱模板（签名管理、hvigor 无头构建、自动上传 AGC）没有公开标准答案，每个团队都在手写流水线脚本，签名与构建环境是重复踩坑重灾区。

- **期望形态**：模板仓库 + 搭建指引
- **认领**：提 Issue 认领 → 评审收录（[wanted 总榜](../wanted/README.md) #4）

### 🧩 留白 · 抓包/网络调试鸿蒙适配指引

> **此处有缺口**：Charles/Proxyman 在 HarmonyOS NEXT 上的证书安装、代理配置、常见翻车（证书不信任、元服务限制）缺一份系统梳理。

- **期望形态**：指引文档
- **认领**：（[wanted 总榜](../wanted/README.md) #5）

## 质量监控（线上）

### 🌟 [Bugly 鸿蒙版](https://bugly.tds.qq.com/docs/sdk/harmony/)

**腾讯出品的鸿蒙质量监控 SDK，崩溃/卡死监控当前免费开放。**

- **核心能力**：Js Crash / Cpp Crash / AppFreeze 三类异常捕获上报（基于 HiAppEvent）/ 堆栈聚类 / 符号表翻译
- **上手**：Bugly 平台注册 Harmony 产品 → HAR 包集成 → 几行初始化代码
- **注意**：平台选择填 `Harmony`，Bundle ID 对应 app.json5 的 bundleName

<!-- verified: 2026-09-14 -->

## 发布与运营

### [AppGallery Connect](https://developer.huawei.com/consumer/cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**上架、灰度、运营数据的官方总台。**

- **核心能力**：应用上架与审核 / 分阶段发布 / 崩溃与留存数据 / 推送与活动运营
- **注意**：AGC 的项目配置（包名、签名指纹）与三方 SDK 注册信息强关联，改签名前想清楚

<!-- verified: 2026-09-14 -->

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
