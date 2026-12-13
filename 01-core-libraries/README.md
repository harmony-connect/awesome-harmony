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

### [CPF-ApplicationTPC 仓库群](https://gitcode.com/CPF-ApplicationTPC) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**老牌三方组件聚集地，存量项目考古专用。**

- **核心能力**：早期 400+ 三方组件源码，适合研究实现思路
- **注意**：不少仓库停在 API 9 时代，用前先看适配状态，别盲目上车

### [tpc_c_cplusplus](https://atomgit.com/CPF-ApplicationTPC/tpc_c_cplusplus) 

**已适配OpenHarmony的C/C++三方库的适配脚本和OpenHarmony三方库适配指导文档、三方库适配相关的工具。**

- **核心能力**：可借助此项目快速适配C/C++三方库至OpenHarmony，包含适配脚本、指导文档及工具，支持多种编译方式与平台，提供测试验证方案，助力开发者高效集成三方库

### [HXA·鸿蒙系统通用开源库社区](https://atomgit.com/hxa-atpc) 

**前沿开发者自发创建的硬核技术开源社区组织。**

- **核心能力**：构建、适配高质量的鸿蒙系统原生及跨平台框架生态三方库

<!-- verified: 2026-09-14 -->

## 路由导航

### 🌟 [HMRouter](https://gitcode.com/openharmony-sig/ohrouter) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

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

### [ohos_webrtc](https://atomgit.com/CPF-ApplicationTPC/ohos_webrtc)

**WebRTC 是实时通信框架，支持视频、音频和数据通道。**

- **核心能力**：实时音视频通信RTC / 音频适配与视频采集 / 跨设备协议互通 / 支持浏览器、移动及IoT设备
- **上手**：使用OHOS SDK构建WebRTC，参考官方文档配置音频适配器与视频采集模块
- **注意**：需了解WebRTC原生API；ArkTS集成需额外参考示例指南；构建前需修改HPKBUILD中openssl版本

### [@ohos/mqtt](https://atomgit.com/CPF-ApplicationTPC/ohos_mqtt)

**MQTT 协议客户端库，用于物联网消息传输。**

- **核心能力**：MQTT协议客户端 / QoS 0/1/2消息等级 / Last Will遗嘱消息 / 自动重连 / 离线消息缓存 / 心跳保活
- **上手**：`ohpm install @ohos/mqtt`，创建MqttClient实例后connect即可发布订阅
- **注意**：需声明ohos.permission.INTERNET；断网后自动重连可配最大重试间隔；TLS连接需证书

### [@ohos/mars](https://atomgit.com/CPF-ApplicationTPC/mars)

**Mars 是腾讯开源的移动网络优化框架，提供 TCP 优化、HTTP 优化等能力。**

- **核心能力**：XNet网络框架 / HTTP/HTTPS/Socket长连接 / 智能DNS / 弱网优化 / 链路质量探测 / Xlog日志系统
- **上手**：`ohpm install @ohos/mars`，MarsSDK.init()初始化后可使用XHttp发起请求；需自行编译openssl集成
- **注意**：底层C++实现，体积较大；暂不支持HTTP协议；需搭配mars_xlog使用日志功能；构建前需合入patch

<!-- verified: 2026-09-14 -->

## 存储

### 🌟 [MMKV](https://github.com/Tencent/MMKV)

**腾讯微信同款的 mmap 高性能 KV 存储，官方支持 HarmonyOS NEXT。**

- **核心能力**：mmap 内存映射 / Protobuf 序列化 / 多进程并发读写 / 崩溃数据保护
- **上手**：`ohpm install @tencent/mmkv`，EntryAbility 里 `MMKV.initialize(appCtx)` 后即可用
- **注意**：Android 旧数据文件不能直接读（沙盒路径机制不同），迁移场景需写转换层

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

### [@ohos/dataorm](https://atomgit.com/CPF-ApplicationTPC/ohos_dataorm)

**DataORM 是对象关系映射库，简化 OpenHarmony 中的数据库操作。**

- **核心能力**：多线程操作 / 轻量级 ORM
- **上手**：`ohpm install @ohos/dataorm`

### [@ohos/disklrucache](https://atomgit.com/CPF-ApplicationTPC/ohos_disklrucache)

**DiskLruCache 磁盘缓存库。**
- **核心能力**：磁盘LRU缓存 / 固定容量 / 支持valueKey映射 / 原子操作 / 并发安全 / 统计信息接口
- **上手**：`ohpm install @ohos/disklrucache`，DiskLruCache.open()打开后edit()/get()操作缓存条目
- **注意**：关闭应用时须调用close()；缓存目录需预先创建；大文件建议分片存储

### [@ohos/arangojs](https://atomgit.com/CPF-ApplicationTPC/arangojs)

**ArangoDB 的 JavaScript 驱动适配。**
- **核心能力**：ArangoDB官方JS驱动 / AQL查询语言 / 文档图集合操作 / 事务支持 / 批量操作 / 认证授权
- **上手**：`ohpm install @ohos/arangojs`，new ArangoDB({url})连接后db.collection()/db.query()操作数据
- **注意**：需ArangoDB服务端支持；AQL语法学习成本较高；WebSocket模式需额外配置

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

### [@ohos/danmakuflutemaster](https://atomgit.com/CPF-ApplicationTPC/ohos_danmaku_flame_master)

**弹幕库，用于视频播放时的弹幕显示。**

- **核心能力**：弹幕发射与渲染 / 多轨道防碰撞 / 字体颜色大小自定义 / 暂停恢复与速度控制 / 持久化存储 / 滚动固定高级三种模式
- **上手**：`ohpm install @ohos/danmakuflutemaster`，DanmakuContext初始化后addDanmaku即可发射
- **注意**：高性能场景建议限制同时显示条数；与视频播放器配合时需同步时间戳

### [@ohos/high_light_guide](https://atomgit.com/CPF-ApplicationTPC/ohos_highlightguide)

**高亮引导组件，用于新手引导。**

- **核心能力**：高亮区域新手引导 / 蒙版背景明暗对比 / 链式调用配置 / 多页引导 / 进入退出动画 / 显示次数控制
- **上手**：`ohpm install @ohos/high_light_guide`，HighLightGuideBuilder构建后通过Controller控制显示隐藏
- **注意**：componentId需应用内唯一；高亮区域形状支持矩形/圆形/椭圆/圆角矩形；不支持预览器调试

### [@ohos/vlayout](https://atomgit.com/CPF-ApplicationTPC/ohos_vlayout)

**阿里开源的虚拟布局库，用于快速构建复杂列表。**

- **核心能力**：处理列表&网格等布局 / 滑动容器 / 浮动容器
- **上手**：`ohpm install @ohos/vlayout`
- **注意**：vlayout建议在previewer屏宽720，屏高1280，DPI为240下进行预览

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

### [ijkplayer](https://atomgit.com/CPF-ApplicationTPC/ohos_ijkplayer)

**ijkplayer 是 Bilibili 开源的轻量级视频播放器，此库为OpenHarmony 适配版。**

- **核心能力**：视频播放/音频播放/倍速播放/硬解码/视频录制/截屏/HLS-RTSP-RTMP直播流 / 基于FFmpeg
- **上手**：`ohpm install @ohos/ijkplayer`，绑定XComponent后setDataSource+prepareAsync即可播放
- **注意**：API≥15；网络视频需INTERNET权限；录制备份需WRITE_IMAGEVIDEO权限；硬解码10bit需API≥22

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

### [@ohos/lottie-turbo](https://atomgit.com/CPF-ApplicationTPC/lottie_turbo)

**Lottie Turbo 是高性能的 Lottie 动画渲染引擎适配。**

- **核心能力**：Bodymovin JSON全量解析 / 并行加载与子线程渲染 / 播放控制与颜色修改 / 性能比原版提升30%
- **上手**：`ohpm install @ohos/lottie-turbo`，用法与@ohos/lottie一致，drop-in替换即可
- **注意**：复杂动画/多动画场景首选；简单单动画场景用原版lottie即可；不支持预览器调试

### [@ohos/recyclerview-animators](https://atomgit.com/CPF-ApplicationTPC/recyclerview-animators)

**RecyclerView 动画库，提供列表项动画效果。**

- **核心能力**：列表项入场出场动画 / 20+内置动画效果 / 自定义Animator / 滑动删除动画 / 拖拽排序动画 / 淡入缩放滑动等
- **上手**：`ohpm install @ohos/recyclerview-animators`，ListItemAnimator.setAnimator()设置动画类型
- **注意**：动画过多影响性能；低端设备建议简化动画；与LazyForEach配合使用时注意复用逻辑

### [@ohos/apng](https://atomgit.com/CPF-ApplicationTPC/ohos_apng)

**APNG 动画图片支持库。**

- **核心能力**：APNG格式解析与播放 / 帧率与循环次数控制 / 内存优化（逐帧解码）/ 暂停与Seek / 透明通道支持
- **上手**：`ohpm install @ohos/apng`，将APNG资源传入ApngPlayer组件即可播放
- **注意**：大尺寸APNG注意内存占用；建议配合ImageKnifePro做缓存；不支持预览器调试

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

### [@ohos/aki](https://atomgit.com/CPF-ApplicationTPC/aki)

**Aki是特定的开发工具或框架。**

- **核心能力**：轻量级KVO式属性监听 / 响应式数据绑定 / 链式API / 零反射开销 / 支持嵌套对象监听
- **上手**：`ohpm install @ohos/aki`，通过aki()包装对象后即可observe属性变化
- **注意**：仅支持装饰器语法；需Stage模型+ArkTS编译器支持；不适用于原始类型直接监听

### [@ohos/xutils](https://atomgit.com/CPF-ApplicationTPC/xutils_bak)

**工具库（含 HTTP、注解、数据库等）。**

- **核心能力**：注解路由 / Http请求封装 / 图片加载 / Db数据库封装 / View注入 / Task任务管理
- **上手**：`ohpm install @ohos/xutils`，XUtils.init(context)后可使用`@ViewInject/@OnClick`等注解
- **注意**：为xutils的备份维护版本；部分旧API可能不兼容最新ArkTS；图片加载建议用ImageKnifePro替代

### [ohos_checksum](https://atomgit.com/CPF-ApplicationTPC/ohos_checksum)

**校验和计算工具。**

- **核心能力**：MD5/SHA1/SHA256/SHA512校验和计算 / 文件流式校验 / 字符串校验 / 进度回调 / 增量计算
- **上手**：`ohpm install @ohos/checksum`，Checksum.calculate(file/path)返回对应算法校验值
- **注意**：大文件校验建议使用流式API避免OOM；不同算法安全性差异大，安全场景选SHA256以上

<!-- verified: 2026-09-14 -->

### 🧩 留白 · 结构化日志与诊断框架

> **此处有缺口**：HiLog 之外，缺一个工程化的日志门面（分级落盘、采样、与 Bugly/崩溃平台联动的上下文注入），目前各团队都是手写封装。

- **期望形态**：开源库 + 与质量平台的集成示例
- **认领**：提 Issue 认领（[wanted 总榜](../wanted/README.md) 追加）


## 文件处理

### [ohos_text_layout_builder](https://atomgit.com/CPF-ApplicationTPC/ohos_text_layout_builder)

**文本布局构建器。**

- **核心能力**：富文本排版引擎 / 混合字体支持 / 基线对齐 / 行间距字间距控制 / 文本测量 / 多语言混排
- **上手**：`ohpm install @ohos/textlayoutbuilder`，TextLayoutBuilder.build()生成排版结果后绘制
- **注意**：需手动管理文本更新后的重绘；复杂排版场景建议预计算布局尺寸

### [jtar](https://atomgit.com/CPF-ApplicationTPC/jtar)

**TAR 文件处理库。**

- **核心能力**：TAR格式打包解包 / 纯JS实现 / 流式处理 / 目录结构保留 / 权限属性记录 / 无平台依赖
- **上手**：`ohpm install @ohos/jtar`，Tar.create()/Tar.extract()即可完成打包解包操作
- **注意**：不支持压缩（仅TAR裸格式）；大文件处理需注意内存；部分特殊权限可能丢失

### [ohos_fileio-extra](https://atomgit.com/CPF-ApplicationTPC/ohos_fileio-extra)

**扩展的文件输入输出库。**

- **核心能力**：FileIO扩展API / 递归目录操作 / 文件搜索 / 批量复制删除 / 文件大小统计 / 路径工具函数
- **上手**：`ohpm install @ohos/fileio-extra`，import后fs.copy/fs.remove/fs.mkdirp等增强API即用
- **注意**：批量操作建议异步执行；递归删除需谨慎；部分API需申请存储权限

## IO库

### [okio](https://atomgit.com/CPF-ApplicationTPC/okio)

**Okio 是 Square 开源的高效 IO 库。**

- **核心能力**：现代化IO库 / Source/Sink流式读写 / Buffer缓冲区 / 字符集处理 / 超时控制 / 链式API
- **上手**：`ohpm install @ohos/okio`，Okio.buffer/Okio.source/Okio.sink创建流后读写数据
- **注意**：替代传统FileInputStream/OutputStream；大文件建议分块读取；部分API与Java Okio不完全一致

## RPC框架

### [ohos_grpc_node](https://atomgit.com/CPF-ApplicationTPC/ohos_grpc_node)

**gRPC Node.js 客户端。**

- **核心能力**：gRPC Node.js运行时 / Protobuf编解码 / HTTP/2传输 / 双向流式调用 / 服务端拦截器 / 负载均衡
- **上手**：`npm install grpc-node-ohos`，使用.proto定义服务后生成stub即可调用
- **注意**：依赖Node.js OHOS环境；proto文件需提前编译为JS stub；TLS连接需配置根证书

## 编译与调试

### [ohos_base64](https://atomgit.com/CPF-ApplicationTPC/ohos_base64)

**Base64 编码和解码库。**

- **核心能力**：Base64编码解码 / URL安全模式 / 二进制数据转换 / 字符串互转 / 零依赖纯TS实现
- **上手**：`ohpm install @ohos/base64`，import后Base64.encode()/decode()即可使用
- **注意**：大文件编码注意内存；URL场景使用urlSafe模式；非加密用途不可替代哈希

### [Hamcrest](https://atomgit.com/CPF-ApplicationTPC/Hamcrest)

**Hamcrest 匹配器库，用于单元测试。**

- **核心能力**：Matcher匹配器库 / 链式断言 / 自定义Matcher / 集合匹配 / 字符串匹配 / 数值范围匹配
- **上手**：`ohpm install @ohos/hamcrest`，import后Matchers.equalTo()/hasProperty()等组合使用
- **注意**：主要用于测试框架配合；生产代码中使用会增加包体积；部分Matcher需配合断言库

## 兼容性

### [ohos_polyfill](https://atomgit.com/CPF-ApplicationTPC/ohos_polyfill)

**Polyfill 库，用于补齐 OpenHarmony 缺失的 API。**

- **核心能力**：Web API兼容性垫片 / Promise/Array/Object等标准方法补齐 / ES6+语法降级 / 浏览器API模拟
- **上手**：`ohpm install @ohos/polyfill`，import后自动补齐缺失API，无需额外配置
- **注意**：仅补齐缺失API，已有原生实现不会覆盖；增加包体积；生产环境按需引入而非全量

## 蓝牙

### [FastBle](https://atomgit.com/CPF-ApplicationTPC/FastBle)

**快速蓝牙 BLE 通信库。**

- **核心能力**：BLE设备扫描连接 / 特征值读写通知 / 分包传输 / 自动重连 / 信号强度RSSI监控 / MTU协商
- **上手**：`ohpm install @ohos/fastble`，初始化BleManager后scan/connect即可操作外设
- **注意**：需声明ohos.permission.BLUETOOTH和ohos.permission.LOCATION；分包传输需注意MTU大小

## 命令行

### [commons-cli](https://atomgit.com/CPF-ApplicationTPC/commons-cli)

**Apache Commons CLI，命令行解析库。**

- **核心能力**：命令行参数解析 / Option定义 / 帮助信息自动生成 / 必填参数校验 / 短选项长选项支持 / 错误提示
- **上手**：`ohpm install @ohos/commons-cli`，Options.addOption()定义参数后CommandLineParser.parse()解析
- **注意**：仅适用于CLI工具开发；图形界面应用无需引入；帮助信息需手动维护Option描述


## 人工智能

### [ohos_onnxruntime](https://atomgit.com/CPF-ApplicationTPC/ohos_onnxruntime)

**ONNX Runtime 推理引擎，用于运行深度学习模型。**

- **核心能力**：ONNX模型推理引擎 / CPU/NPU加速 / 动态图静态图支持 / 多输入输出 / 量化模型支持 / 常见CV/NLP模型
- **上手**：`ohpm install @ohos/onnxruntime`，InferenceSession.loadModel()加载.onnx模型后run()执行推理
- **注意**：NPU加速需特定芯片支持；大模型推理注意内存；模型需提前转换为ONNX格式

## 日志

### [ohos_logback](https://atomgit.com/CPF-ApplicationTPC/ohos_logback)

**Logback 日志框架。**

- **核心能力**：Logback日志框架 / 多级日志输出 / 文件轮转 / 异步Appender / 彩色控制台输出 / JSON格式化
- **上手**：`ohpm install @ohos/logback`，logback.xml配置Appender后LoggerFactory.getLogger()即可使用
- **注意**：文件日志需申请存储权限；异步Appender关闭时需flush；生产环境建议关闭DEBUG级别

## 设备

### [ohos_usb_serial](https://atomgit.com/CPF-ApplicationTPC/ohos_usb_serial)

**USB 串口通信库。**

- **核心能力**：USB串口通信 / 波特率配置 / 数据收发 / 设备枚举 / 流控支持 / 字节流处理
- **上手**：`ohpm install @ohos/usbserial`，UsbSerialDevice.open()打开设备后read/write进行通信
- **注意**：需声明ohos.permission.USB_DEVICE权限；不同硬件波特率需匹配；热插拔需监听设备事件

## 事件总线

### [ohos_live_event_bus](https://atomgit.com/CPF-ApplicationTPC/ohos_live_event_bus)

**实时事件总线库，用于组件间通信。**

- **核心能力**：进程内事件总线 / 发布订阅模式 / 粘性事件 / 优先级订阅 / 线程切换 / 泛型消息体
- **上手**：`ohpm install @ohos/liveeventbus`，LiveEventBus.get(key).observe()订阅，post()发布
- **注意**：仅适用于同进程通信；跨进程需用AbilityKit；粘性事件需注意内存泄漏

## 思维导图

### [ohos_mind-elixir-core](https://atomgit.com/CPF-ApplicationTPC/ohos_mind-elixir-core)

**MindElixir 思维导图核心库。**

- **核心能力**：思维导图内核 / 节点增删改查 / 拖拽连线 / 主题样式 / 导出PNG/Markdown / 快捷键支持 / 协作编辑
- **上手**：`ohpm install @ohos/mind-elixir-core`，MindElixir.init()配置容器和选项后即可渲染导图
- **注意**：核心库不含UI，需自行封装交互层；大数据量导图注意性能；导出功能依赖Canvas API

## 搜索引擎

### [flexsearch-ohos](https://atomgit.com/CPF-ApplicationTPC/flexsearch-ohos)

**FlexSearch 全文搜索引擎。**

- **核心能力**：全文搜索引擎 / 模糊匹配 / 前缀搜索 / 权重排序 / 增量索引 / 内存高效 / 毫秒级响应
- **上手**：`ohpm install @ohos/flexsearch`，new Index()创建索引后add()/search()即可检索
- **注意**：数据量大时索引构建耗时；内存占用随数据增长；不适合精确匹配场景

## 通讯

### [RocketChat](https://atomgit.com/CPF-ApplicationTPC/RocketChat)

**Rocket.Chat 客户端集成，用于企业聊天。**

- **核心能力**：企业级即时通讯SDK / 群聊私聊 / 文件传输 / 音视频通话 / 消息加密 / 已读回执 / 离线推送
- **上手**：`ohpm install @ohos/rocketchat`，RocketChatSDK.init()配置服务器地址后login即可使用
- **注意**：需自建或接入RocketChat服务端；音视频通话需额外配置WebRTC；消息加密需交换密钥

## 图片处理

### [imageknifepro](https://atomgit.com/CPF-ApplicationTPC/imageknifepro)

**ImageKnife 专业版图像处理库。**

- **核心能力**：内存+磁盘二级缓存 / 责任链拦截器（自定义下载/解码/缓存）/ 生命周期感知 / 模糊亮度等变换 / GIF/APNG支持
- **上手**：`ohpm install @ohos/imageknifepro`，ImageKnife.with(context).load(url).into(imageView)

## 下载

### [okdownload](https://atomgit.com/CPF-ApplicationTPC/okdownload)

**OkDownload 下载管理器。**

- **核心能力**：断点续传下载 / 多线程加速 / 下载队列管理 / 后台下载 / 进度回调 / 安装完成后自动安装APK
- **上手**：`ohpm install @ohos/okdownload`，OkDownload.instance().create(url).start()即可开始下载
- **注意**：后台下载需配置保活策略；大文件下载注意存储空间；APK安装需REQUEST_INSTALL_PACKAGES权限

## 性能监测

### [ohos_sentry](https://atomgit.com/CPF-ApplicationTPC/ohos_sentry)

**Sentry 错误追踪和性能监控 SDK。**

- **核心能力**：异常捕获与上报 / 性能监控APM / 面包屑追踪 / 用户反馈 / 源码映射 / 释放健康检查 / 自定义事件
- **上手**：`ohpm install @ohos/sentry`，Sentry.init({dsn})配置DSN后自动捕获未处理异常
- **注意**：需注册Sentry账号获取DSN；生产环境建议配置采样率；敏感信息需过滤后再上报

## 压缩

### [CommonsCompress](https://atomgit.com/CPF-ApplicationTPC/CommonsCompress)

**Apache Commons Compress 压缩库。**

- **核心能力**：ZIP/TAR/GZ/BZ2/XZ压缩解压 / 流式读写 / 密码保护 / 分卷压缩 / 大文件支持 / 多格式归档
- **上手**：`ohpm install @ohos/commonscompress`，ArchiveStreamFactory.create()获取对应格式处理器
- **注意**：大文件解压需注意内存；部分格式仅支持读取不支持写入；加密压缩包需正确密码

## 邮件

### [ohos_mail](https://atomgit.com/CPF-ApplicationTPC/ohos_mail)

**邮件发送和接收库。**

- **核心能力**：SMTP/IMAP邮件收发 / HTML正文支持 / 附件上传 / SSL/TLS加密 / 多账号管理 / 草稿箱
- **上手**：`ohpm install @ohos/mail`，MailAccount配置SMTP/IMAP服务器后Mail.send/Mail.fetch操作邮件
- **注意**：需申请邮箱授权码而非登录密码；附件过大注意流量；IMAP同步建议增量拉取

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
