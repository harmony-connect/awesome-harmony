# 01 · 关键库能力导航

> 写代码的弹药库：包管理、UI、路由、网络、存储、多媒体、安全。
> 规矩：**同品类最多留 2~3 个，能一句话讲清才配出现**；官方能力只收"绕不过去的关键少数"。
>
> 阅读提示：🌟 是主编精选；🧩 是**生态缺口**——看到它说明这块还没有公认答案，欢迎认领。

## 包管理与生态入口

### 🌟 [OpenHarmony 三方库中心仓](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**鸿蒙三方库的官方货架，`ohpm install` 的源头，找库先来这逛。**

- **核心能力**：三方库检索 / 版本与下载量数据 / 发布管理
- **上手**：CLI 已集成在 DevEco Studio 终端，`ohpm install <包名>` 即装
- **注意**：上架包有准出审核，新版本到仓有延迟，急用可走文件安装

<!-- verified: 2026-09-14 -->

### [OpenHarmony-TPC 仓库群](https://gitcode.com/openharmony-tpc) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**老牌三方组件聚集地，存量项目考古专用。**

- **核心能力**：早期 400+ 三方组件源码，适合研究实现思路
- **注意**：不少仓库停在 API 9 时代，用前先看适配状态，别盲目上车

<!-- verified: 2026-09-14 -->

## 路由导航

### 🌟 [HMRouter](https://gitee.com/hadss/hmrouter) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方开源的声明式路由框架，把 Navigation 的繁琐配置一次屏蔽。**

- **核心能力**：注解声明路由 / 全局与单页拦截器 / 转场动画 / 服务型路由 / Dialog 型页面
- **上手**：`ohpm install @hadss/hmrouter`，编译插件 `@hadss/hmrouter-plugin` 需同步配置
- **注意**：插件接入后预览器不可用，调试请用模拟器或真机；模块类型（HAP/HAR/HSP）对应不同 Plugin 别配错

<!-- verified: 2026-09-14 -->

## 网络

### 🌟 [@ohos/axios](https://gitcode.com/openharmony-sig/ohos_axios)

**前端最熟悉的 axios 鸿蒙适配版，API 零学习成本。**

- **核心能力**：Promise 风格 / 请求响应拦截器 / 自动 JSON 转换 / 上传下载
- **上手**：`ohpm install @ohos/axios`，记得声明 `ohos.permission.INTERNET`
- **注意**：生产项目建议再封一层统一拦截（鉴权/错误码/loading），别裸调

<!-- verified: 2026-09-14 -->

### [RCP（Remote Communication Platform）](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**系统级高性能网络框架，长连接、高并发、弱网场景比 HTTP API 能打。**

- **核心能力**：会话复用 / 优先级调度 / 网络感知，Network Kit 体系
- **适用**：IM、长连接推送、大文件传输等重度网络场景再考虑它，普通 CRUD 用 axios 足够

<!-- verified: 2026-09-14 -->

## 存储

### 🌟 [MMKV](https://github.com/Tencent/MMKV)

**腾讯微信同款的 mmap 高性能 KV 存储，官方支持 HarmonyOS NEXT。**

- **核心能力**：mmap 内存映射 / Protobuf 序列化 / 多进程并发读写 / 崩溃数据保护
- **上手**：`ohpm install @tencent/mmkv`，EntryAbility 里 `MMKV.initialize(appCtx)` 后即可用
- **注意**：Android 旧数据文件不能直接读（沙盒路径机制不同），迁移场景需写转换层

<!-- verified: 2026-09-14 -->

### [ibest-orm](https://ibest-orm.ibestservices.com/guide/home/)

**轻量 ORM，实体关联、事务、自动迁移都有，写 SQLite 不用拼 SQL。**

- **核心能力**：实体映射 / 关联查询 / 事务 / 自动建表迁移（灵感来自 GORM）
- **上手**：`ohpm install @ibestservices/ibest-orm`
- **适用**：关系型存储需求明确的业务（订单、通讯录式数据）；简单键值场景别用它，Preferences 就够

<!-- verified: 2026-09-14 -->

### [Preferences / RelationalStore](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**一方键值与关系型存储，轻配置用它，别上重型方案。**

- **核心能力**：Preferences 存配置键值对；RelationalStore 走标准 SQLite
- **注意**：Preferences 单条 value 有大小限制，大对象/高频写场景出门右转 MMKV

<!-- verified: 2026-09-14 -->

### 🧩 留白 · ArkTS 状态管理增强框架

> **此处有缺口**：官方 V1/V2 状态管理管"组件内/页面间"够用，但跨模块共享、中间件、DevTools 这类工程化增强（对标 Redux/Pinia 生态）还没有共识方案，中大型团队只能各自封装。

- **期望形态**：开源框架 + 设计文档，兼容 V2 状态管理
- **认领**：提 Issue 认领 → 评审收录 → 署名上墙（[wanted 总榜](../wanted/README.md) #2）

## UI 组件与列表

### 🌟 [IBest-UI](https://gitcode.com/ibestservices/ibest-ui)

**60+ 组件的鸿蒙 UI 套件，V2 版适配新状态管理，MIT 可商用。**

- **核心能力**：60+ 组件覆盖表单/反馈/导航/数据展示 / 100+ 主题变量 / 深色模式 / 国际化 / 单测覆盖率 >90%
- **上手**：`ohpm install @ibestservices/ibest-ui-v2`（V2 版），EntryAbility 里调 `IBestInit` 初始化
- **注意**：不支持预览器调试；还有同门配套 ucharts 图表、ibest-orm、ibest-barcode 可一起用

<!-- verified: 2026-09-14 -->

### 🌟 [PullToRefresh](https://gitcode.com/CPF-ApplicationTPC/ohos_pull_to_refresh)

**列表下拉刷新+上拉加载的标配答案，五大容器一行接入。**

- **核心能力**：List/Scroll/Tabs/Grid/WaterFlow 全覆盖 / 自定义动画 / LazyForEach 友好 / V1+V2 双版本组件
- **上手**：`ohpm install @ohos/pulltorefresh`，`onRefresh`/`onLoadMore` 返回 Promise 控制动画收放
- **注意**：容器必须设 `edgeEffect(EdgeEffect.None)`；暂不支持触底自动加载与代码触发刷新

<!-- verified: 2026-09-14 -->

### [FilterBar](https://gitee.com/ethan-coder/filterbar)

**筛选栏组件，电商/列表页高频控件。**

- **核心能力**：单列/双列/单选/多选筛选面板，网格与列表两种形态
- **上手**：`ohpm install filterbar`

<!-- verified: 2026-09-14 -->

### 🧩 留白 · 富文本 / Markdown 渲染组件

> **此处有缺口**：ArkUI 下还没有覆盖表格、代码块、图片、主题的完整富文本/Markdown 渲染方案——资讯、社区、AI 对话类应用全都绕不开，几乎每个项目都在重复造轮子。

- **期望形态**：开源组件库 + 示例工程
- **认领**：提 Issue 认领 → 评审收录 → 署名上墙（[wanted 总榜](../wanted/README.md) #1）

## 弹窗

### 🌟 [harmony-dialog](https://gitcode.com/tongzhanglao/harmony-utils/blob/master/harmony_dialog/README.md)

**零侵入弹窗库，一行代码唤起各类弹窗。**

- **核心能力**：Alert/Confirm/Select/BottomSheet/DatePicker/Loading/Toast 等十余种，全部支持自定义样式与全局默认配置
- **上手**：`ohpm i @pura/harmony-dialog`，无需在页面里预埋组件
- **注意**：与作者的 harmony-utils、@pura/spinkit 是同门，可搭配使用

<!-- verified: 2026-09-14 -->

### [SmartDialog](https://github.com/xdd666t/ohos_smart_dialog)

**Flutter 知名弹窗库的鸿蒙版，多弹窗管理优雅。**

- **核心能力**：单次初始化全局可用 / 多弹窗堆栈 / 定位弹窗（自动锚定组件）/ 跨页面交互
- **上手**：`ohpm install ohos_smart_dialog`
- **适用**：弹窗逻辑复杂（叠加、跳转后回传）的场景；简单提示用 harmony-dialog 更轻

<!-- verified: 2026-09-14 -->

### [QuickDialog](https://ohpm.openharmony.cn/#/cn/detail/quickdialog)

**企查查开源的复杂弹窗方案，主打高复杂交互场景。**

- **核心能力**：非侵入式弹窗管理，面向多层级、复杂交互的企业级场景
- **上手**：`ohpm install quickdialog`

<!-- verified: 2026-09-14 -->

## 图表与数据可视化

### 🌟 [MPChart](https://gitcode.com/CPF-ApplicationTPC/ohos_mpchart)

**MPAndroidChart 鸿蒙移植，七大类图表开箱即用。**

- **核心能力**：折线/柱状/饼图/K线/气泡/雷达/瀑布图 / 缩放平移手势 / 数据高亮 Marker
- **上手**：`ohpm install @ohos/mpchart`，数据模型 + 图表 Model 两段式配置
- **注意**：API 保留 Java 风格（如 JArrayList），写惯了 TS 的需要适应一下

<!-- verified: 2026-09-14 -->

### [ucharts](https://ibestui.ibestservices.com/guide/home/)

**IBest 生态的图表库，类型丰富、支持主题定制。**

- **核心能力**：折线/饼图/柱状等常用图表，主题变量与 IBest-UI 打通
- **适用**：已用 IBest-UI 的项目优先选它，风格统一；重度图表场景看 MPChart

<!-- verified: 2026-09-14 -->

## 图片加载与浏览

### 🌟 [ImageKnifePro](https://gitcode.com/CPF-ApplicationTPC/ImageKnife)

**对标 Glide 的图片加载库，新项目直接用 Pro 版。**

- **核心能力**：内存+磁盘二级缓存 / 责任链拦截器（自定义下载/解码/缓存）/ 生命周期感知 / 模糊亮度等变换
- **上手**：`ohpm install @ohos/imageknifepro`
- **注意**：老版 `@ohos/imageknife` 已停止演进，存量项目建议规划迁移

<!-- verified: 2026-09-14 -->

### [levixel](https://ohpm.openharmony.cn/#/cn/detail/@sandrox%2Flevixel)

**共享转场元素的图片/视频查看器，做朋友圈式大图浏览用。**

- **核心能力**：缩略图到大图的 shared-transition 过渡，图片/视频混排浏览

<!-- verified: 2026-09-14 -->

### 🧩 留白 · 图片编辑/裁剪组件

> **此处有缺口**：可用的裁剪、涂鸦、马赛克、滤镜组件缺位（IBest-UI 有 ImageCropper 雏形，独立完整方案没有），头像上传、内容编辑场景都得自己糊。

- **期望形态**：开源组件库
- **认领**：（[wanted 总榜](../wanted/README.md) #3）

## 音视频播放

### [hxplayer](https://ohpm.openharmony.cn/#/cn/detail/@hxplayer%2Fhxplayer)

**基于 AVPlayer 的视频播放器 SDK，UI 控件全套给齐。**

- **核心能力**：播放/暂停/进度条/全屏/倍速/选集/片头片尾跳过/投屏，完整 UI 拿来即用
- **上手**：`ohpm install @hxplayer/hxplayer`

<!-- verified: 2026-09-14 -->

## 动画

### 🌟 [lottie](https://gitcode.com/CPF-ApplicationTPC/lottieArkTS)

**一线主力 Lottie 方案，AE 动画 JSON 直接播。**

- **核心能力**：Bodymovin JSON 全量解析 / 播放控制 / 颜色修改 / 不可见自动暂停省电
- **上手**：`ohpm install @ohos/lottie`
- **注意**：多动画/复杂动画场景看 `@ohos/lottie-turbo`（并行加载、子线程渲染，性能 +30%）

<!-- verified: 2026-09-14 -->

### [SpinKit](https://ohpm.openharmony.cn/#/cn/detail/@pura%2Fspinkit)

**加载动画库，26 种内置 spinner 样式。**

- **核心能力**：SpinType 枚举 26 种加载动画，颜色/尺寸可调；配套 SpinKitDialog 加载框
- **上手**：`ohpm i @pura/spinkit`

<!-- verified: 2026-09-14 -->

## 扫码与条码

### 🌟 [zxing](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fzxing)

**老牌 ZXing 鸿蒙移植，一维码/二维码解析与生成。**

- **核心能力**：QR Code/Data Matrix/Code128/EAN 等主流码制解析与生成
- **上手**：`ohpm install @ohos/zxing`，相机帧或相册图片喂给 `MultiFormatReader`
- **注意**：要完整扫码 UI（取景框/闪光灯/相册选图）建议直接用下方 Scan Kit

<!-- verified: 2026-09-14 -->

### [Scan Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**系统级扫码能力，取景框 UI、暗光增强、多码识别都调优过。**

- **核心能力**：默认/自定义界面两种模式，码制识别率系统级优化
- **适用**：要体验要省心选它；要深度定制识别流程选 zxing

<!-- verified: 2026-09-14 -->

## 安全与加解密

### [HUKS + Crypto Framework](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**密钥管理+加解密的一方底座，金融级场景的合规地基。**

- **核心能力**：密钥生成/存储/使用全生命周期（可落 TEE）/ AES/RSA/ECC/SM 系列算法
- **注意**：涉及支付、身份认证的密钥务必走 HUKS，别自己落盘存密钥

<!-- verified: 2026-09-14 -->

### [@ohos/crypto-js](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fcrypto-js)

**crypto-js 的鸿蒙适配，MD5/AES/SHA 随手用。**

- **核心能力**：常见摘要/对称加密算法的纯 JS 实现
- **注意**：适合签名、校验、非敏感加密；敏感场景（密钥、支付）请用 HUKS

<!-- verified: 2026-09-14 -->

## 支付

### [微信支付 OpenSDK](https://ohpm.openharmony.cn/#/cn/detail/@tencent%2Fwechat_open_sdk)

**微信官方鸿蒙 OpenSDK，支付/分享/登录拉起微信。**

- **核心能力**：微信支付下单拉起 / 授权登录 / 分享
- **上手**：`ohpm install @tencent/wechat_open_sdk`，需先在微信开放平台注册鸿蒙应用拿 AppID
- **注意**：没有测试号，参数错误只在拉起时才暴露，联调时留足时间

<!-- verified: 2026-09-14 -->

### [支付宝支付 SDK](https://ohpm.openharmony.cn/#/cn/detail/@cashier_alipay%2Fcashiersdk)

**支付宝官方鸿蒙收银台 SDK，支付/登录授权两件套。**

- **核心能力**：订单支付 / 支付宝授权登录
- **上手**：`ohpm i @cashier_alipay/cashiersdk`，订单信息由服务端生成后调 `Pay().pay()`
- **注意**：release 模式唤起异常时先升级 DevEco Studio 再排查

<!-- verified: 2026-09-14 -->

## 工具库

### [harmony-utils](https://gitcode.com/tongzhanglao/harmony-utils)

**百宝箱式工具库，字符串/日期/加密/设备信息一把梭。**

- **核心能力**：60+ 工具类（判空、格式化、设备信息、权限辅助、Toast 封装等）
- **上手**：`ohpm i @pura/harmony-utils`

<!-- verified: 2026-09-14 -->

### [harmony-web](https://gitcode.com/tongzhanglao/harmony-utils)

**WebView 增强封装，混合开发常见坑都填了。**

- **核心能力**：ArkWeb 封装 / JSBridge 对象注册 / 预连接与加载优化
- **上手**：`ohpm i @pura/harmony-web`

<!-- verified: 2026-09-14 -->

### [@nutpi/pinyin](https://ohpm.openharmony.cn/#/cn/detail/@nutpi%2Fpinyin)

**汉字转拼音工具库，通讯录排序、搜索联想刚需。**

- **核心能力**：汉字转拼音（多音字/首字母），坚果派出品
- **上手**：`ohpm install @nutpi/pinyin`

<!-- verified: 2026-09-14 -->

### 🧩 留白 · 结构化日志与诊断框架

> **此处有缺口**：HiLog 之外，缺一个工程化的日志门面（分级落盘、采样、与 Bugly/崩溃平台联动的上下文注入），目前各团队都是手写封装。

- **期望形态**：开源库 + 与质量平台的集成示例
- **认领**：提 Issue 认领（[wanted 总榜](../wanted/README.md) 追加）

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
