# 01 · 关键库能力导航

按包管理、路由、网络、存储、UI、多媒体和安全等能力分类。

## 包管理与生态入口

- 🌟 [OpenHarmony 三方库中心仓](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - OpenHarmony 三方库中心仓，提供三方库检索、版本数据与发布管理 <!-- verified: 2026-09-14 -->
- [CPF-ApplicationTPC 仓库群](https://gitcode.com/CPF-ApplicationTPC) - 早期三方组件仓库群，使用前需核对 OpenHarmony 版本适配
- [tpc_c_cplusplus](https://atomgit.com/CPF-ApplicationTPC/tpc_c_cplusplus) - OpenHarmony C/C++ 三方库适配脚本、指导文档与工具集
- [HXA·鸿蒙系统通用开源库社区](https://atomgit.com/hxa-atpc) - 面向鸿蒙生态的开源库社区，提供原生及跨平台三方库适配 <!-- verified: 2026-09-14 -->

- [HarmonyOSRouter](https://github.com/AbnerMing888/HarmonyOsRouter) - 基于 Navigation 的路由封装，简化路由配置与页面跳转 <!-- verified: 2026-12-13 -->
- [关键库与应用开发实战文章](Core_articles.md) - 50 篇，涵盖 ArkUI 组件、数据存储、网络通信和多设备适配 <!-- verified: 2026-12-29 -->

## 路由导航

- 🌟 [HMRouter](https://gitcode.com/openharmony-sig/ohrouter) - 基于 Navigation 的声明式路由框架，支持路由拦截、生命周期与转场动画 <!-- verified: 2026-09-14 -->

- [cqhttp](https://gitcode.com/next-lyle/cqhttp) - 提供请求管理与拦截器能力的鸿蒙 HTTP 工具库 <!-- verified: 2026-12-13 -->

- [ftp4h](https://github.com/liuzhosoft/ftp4h) - HarmonyOS FTP 客户端库，支持文件上传、下载与传输管理 <!-- verified: 2026-12-13 -->

- [HarmonyOSNet](https://github.com/AbnerMing888/HarmonyOsNet) - 鸿蒙网络请求库，支持同步异步请求、数据缓存和格式化日志 <!-- verified: 2026-12-13 -->

## 网络与通信

- 🌟 [axios](https://gitcode.com/openharmony-sig/ohos_axios) - axios 的鸿蒙适配版，支持请求拦截、JSON 转换与上传下载 <!-- verified: 2026-09-14 -->
- [RCP（Remote Communication Platform）](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 系统级高性能网络框架，适用于长连接、高并发与弱网场景
- [ohos_webrtc](https://atomgit.com/CPF-ApplicationTPC/ohos_webrtc) - WebRTC 鸿蒙适配版，支持实时音视频通信与数据通道
- [mqtt](https://atomgit.com/CPF-ApplicationTPC/ohos_mqtt) - MQTT 客户端库，支持 QoS、遗嘱消息、自动重连与离线缓存
- [mars](https://atomgit.com/CPF-ApplicationTPC/mars) - 腾讯 Mars 移动网络框架的鸿蒙适配版，面向长连接与弱网优化 <!-- verified: 2026-09-14 -->

- [ohos_grpc_node](https://atomgit.com/CPF-ApplicationTPC/ohos_grpc_node) - gRPC Node.js 客户端鸿蒙适配版，支持 Protobuf 与 HTTP/2

- [RocketChat](https://atomgit.com/CPF-ApplicationTPC/RocketChat) - Rocket.Chat 客户端集成方案，用于企业聊天场景

- [okdownload](https://atomgit.com/CPF-ApplicationTPC/okdownload) - 下载管理器，支持断点续传、多线程、队列与进度回调

- [Room](https://gitee.com/mlethe/room) - 基于 SQLite 的鸿蒙持久化库，提供数据库访问抽象与多线程支持 <!-- verified: 2026-12-13 -->

- [Rdbstore](https://github.com/bytedance/rdbStore) - 字节跳动开源数据库，ohpm 下载量较高；近一年未更新，存量项目参考 <!-- verified: 2026-12-13 -->

## 存储

- 🌟 [MMKV](https://github.com/Tencent/MMKV) - 腾讯 MMKV 键值存储库，基于 mmap，支持多进程与并发读写
- [ibest-orm](https://github.com/ibestservices/ibest-orm) - 轻量级 ORM，支持实体映射、关联查询、事务与自动迁移 <!-- verified: 2026-12-14 -->
- [Preferences / RelationalStore](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方键值与关系型存储接口，分别适用于轻量配置和结构化数据 <!-- verified: 2026-09-14 -->
- [dataorm](https://atomgit.com/CPF-ApplicationTPC/ohos_dataorm) - OpenHarmony 对象关系映射库，简化数据库操作
- [disklrucache](https://atomgit.com/CPF-ApplicationTPC/ohos_disklrucache) - 磁盘 LRU 缓存库，支持容量控制与并发安全
- [arangojs](https://atomgit.com/CPF-ApplicationTPC/arangojs) - ArangoDB JavaScript 驱动的鸿蒙适配版 <!-- verified: 2026-09-14 -->

- [FluidMarkdown](https://github.com/antgroup/FluidMarkdown) - 支付宝开源的鸿蒙 Markdown 渲染引擎，兼容 CommonMark 等语法规范 <!-- verified: 2026-12-13 -->

- [refresh](https://github.com/AbnerMing888/HarmonyOsRefresh) - 鸿蒙刷新组件，支持列表、网格、瀑布流及自定义刷新交互 <!-- verified: 2026-12-13 -->

- [mongoliantext](https://gitee.com/legendary-knife/mongoliantext) - 蒙古文 UI 组件，支持竖排蒙古文及中蒙混排渲染 <!-- verified: 2026-12-13 -->

- [MTabLayout](https://gitcode.com/maomaotouopen/MTablayout) - 高性能鸿蒙标签栏组件，提供多种标签样式与交互能力 <!-- verified: 2026-12-13 -->

- [Calendar](https://gitee.com/mlethe/Calendar-hm) - 鸿蒙日历视图组件，支持单日期、周、多项与时间段选择 <!-- verified: 2026-12-13 -->

- 🧩 ArkTS 状态管理增强框架：支持跨模块共享、中间件和 DevTools 的状态管理增强框架（[认领](../wanted/README.md) #2）

## UI 组件与列表

- 🌟 [IBest-UI](https://gitcode.com/ibestservices/ibest-ui) - 包含 60+ 组件的鸿蒙 UI 套件，支持主题、深色模式与 V2 状态管理 <!-- verified: 2026-09-14 -->
- 🌟 [PullToRefresh](https://gitcode.com/CPF-ApplicationTPC/ohos_pull_to_refresh) - 支持下拉刷新与上拉加载的列表组件，适配 List、Scroll、Grid 等容器 <!-- verified: 2026-09-14 -->
- [FilterBar](https://gitee.com/ethan-coder/filterbar) - 筛选栏组件，支持单列、双列、单选和多选；原仓长期停更，存量项目参考
- [danmakuflutemaster](https://atomgit.com/CPF-ApplicationTPC/ohos_danmaku_flame_master) - 视频弹幕组件，支持滚动、固定、高级模式与样式配置
- [high_light_guide](https://atomgit.com/CPF-ApplicationTPC/ohos_highlightguide) - 新手高亮引导组件，支持多页引导、动画与显示次数控制
- [vlayout](https://atomgit.com/CPF-ApplicationTPC/ohos_vlayout) - 虚拟布局库，用于构建复杂列表与网格布局 <!-- verified: 2026-09-14 -->

- [HarmonyOSDialog](https://github.com/AbnerMing888/HarmonyOsDialog) - 便捷的鸿蒙弹窗组件，支持多种内置样式与自定义内容 <!-- verified: 2026-12-13 -->
- 🌟 [@luvi/lv-markdown-in](https://atomgit.com/weixin_44640245/lv-markdown-in) - 鸿蒙原生 Markdown 组件，支持公式、Mermaid 图表和长文按需渲染 <!-- verified: 2026-12-24 -->
- 🌟 [ArkMark](https://atomgit.com/QZRuoCheng/ArkMark) - 用 ArkUI 原生组件流式渲染 Markdown，支持表格和代码高亮 <!-- verified: 2026-12-24 -->

## 弹窗

- 🌟 [harmony-dialog](https://gitcode.com/tongzhanglao/harmony-utils/blob/master/harmony_dialog/README.md) - 非侵入式弹窗库，覆盖提示、选择、底部弹窗、加载与 Toast <!-- verified: 2026-09-14 -->
- [SmartDialog](https://github.com/xdd666t/ohos_smart_dialog) - 弹窗管理库，支持多弹窗堆栈、组件锚定与跨页交互；近一年未更新 <!-- verified: 2026-09-14 -->
- [QuickDialog](https://atomgit.com/qccmobileteam/QuickDialog) - 面向复杂交互的非侵入式弹窗管理方案 <!-- verified: 2026-09-14 -->

## 图表与数据可视化

- 🌟 [MPChart](https://gitcode.com/CPF-ApplicationTPC/ohos_mpchart) - MPAndroidChart 的鸿蒙移植版，支持折线、柱状、饼图、K 线等图表 <!-- verified: 2026-09-14 -->
- [ucharts](https://github.com/ibestservices/ibest-ui) - IBest 生态图表库，支持常用图表与主题定制 <!-- verified: 2026-12-14 -->

- [ImageEdit](https://gitee.com/openharmony-tpc-incubate/photo-deal-demo) - 鸿蒙 ArkTS 图片编辑组件，提供画板、马赛克、裁剪和文字编辑能力 <!-- verified: 2026-12-13 -->

- [HDImageViewer](https://gitcode.com/openharmony-sig/hd_image_viewer/tree/dev_120fps) - 微信开源的大图/长图预览组件，支持分块渲染与自适应采样；停更较久，存量项目参考 <!-- verified: 2026-12-13 -->

## 图片加载与处理

- 🌟 [ImageKnifePro](https://gitcode.com/CPF-ApplicationTPC/ImageKnife) - 图片加载库，提供二级缓存、拦截器、生命周期感知与图片变换 <!-- verified: 2026-09-14 -->
- [levixel](https://github.com/sandroxy/levixel) - 支持共享元素转场的图片/视频查看器 <!-- verified: 2026-09-14 -->

- [imageknifepro](https://atomgit.com/CPF-ApplicationTPC/imageknifepro) - ImageKnifePro 图像加载与处理库，提供缓存、拦截器与图片变换

- [AudioPlayerManager](https://gitee.com/zhouyouli/hmrouter-yoili/tree/master/common/audio_player_manager) - 鸿蒙音频播放管理库，覆盖播放生命周期、焦点协商与打断恢复 <!-- verified: 2026-12-13 -->

- [SmartXPlayer](https://gitee.com/qingtingfm/smartx-player) - 蜻蜓 FM 开源的多线程音频播放器，支持本地/网络音频播放与投播 <!-- verified: 2026-12-13 -->

- [HJPusher](https://github.com/huajiao-tech/HJMedia) - 花椒直播开源的直播推流器，支持采集编码、网络重连与 MP4 录制 <!-- verified: 2026-12-13 -->

- [REDPlayer](https://github.com/RTE-Dev/REDPlayer) - 小红书开源的跨平台播放器；近一年未更新，存量项目参考 <!-- verified: 2026-12-13 -->

## 音视频与即时通信

- [hxplayer](https://gitee.com/haoxuan_2/hxplayer) - 基于 AVPlayer 的视频播放器 SDK，提供完整播放 UI
- [ijkplayer](https://atomgit.com/CPF-ApplicationTPC/ohos_ijkplayer) - Bilibili ijkplayer 的 OpenHarmony 适配版，基于 FFmpeg <!-- verified: 2026-09-14 -->

- 🌟 [声网 RTC 鸿蒙版](https://doc.shengwang.cn/doc/rtc/harmonyos/get-started/quick-start) - 声网实时音视频 SDK，提供 HarmonyOS NEXT 接入文档与发版说明 <!-- verified: 2026-09-14 -->
- [腾讯 TRTC 鸿蒙版](https://cloud.tencent.com/document/product/647/32689) - 腾讯实时音视频 SDK，适用于会议、语聊和直播场景 <!-- verified: 2026-09-14 -->
- [即构 Express SDK](https://www.zego.im/) - 即构实时音视频 SDK，覆盖语聊房与直播连麦场景 <!-- verified: 2026-09-14 -->

- 🧩 IM SDK 鸿蒙版能力矩阵：主流 IM SDK 鸿蒙版的单聊、群聊、离线和音视频能力实测矩阵（[认领](../wanted/README.md) #14）

## 地图与定位

- 🌟 [高德地图鸿蒙 SDK](https://lbs.amap.com/) - 高德地图与定位 SDK，覆盖地图展示、定位和导航等出行场景 <!-- verified: 2026-09-14 -->

- [libpag](https://github.com/Tencent/libpag) - 腾讯 PAG 动画渲染库，支持鸿蒙 NEXT，提供 AE 动画解析与原生渲染 <!-- verified: 2026-12-13 -->

## 动画

- 🌟 [lottie](https://gitcode.com/CPF-ApplicationTPC/lottieArkTS) - Lottie 动画库，支持 Bodymovin JSON 播放与样式控制 <!-- verified: 2026-09-14 -->
- [SpinKit](https://gitcode.com/tongzhanglao/harmony-utils) - 提供 26 种加载动画样式的组件库
- [lottie-turbo](https://atomgit.com/CPF-ApplicationTPC/lottie_turbo) - 高性能 Lottie 渲染引擎，支持并行加载与子线程渲染
- [recyclerview-animators](https://atomgit.com/CPF-ApplicationTPC/recyclerview-animators) - 列表项动画库，提供入场、删除与拖拽排序等效果
- [apng](https://atomgit.com/CPF-ApplicationTPC/ohos_apng) - APNG 动画图片解析与播放库 <!-- verified: 2026-09-14 -->

## 扫码与条码

- 🌟 [zxing](https://gitcode.com/CPF-ApplicationTPC/zxing) - ZXing 鸿蒙移植版，支持常见一维码和二维码解析与生成 <!-- verified: 2026-09-14 -->
- [Scan Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方扫码能力，提供默认/自定义界面与多码识别 <!-- verified: 2026-09-14 -->

## 安全与加解密

- [HUKS + Crypto Framework](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方密钥管理与加解密能力，覆盖密钥生命周期和常见算法 <!-- verified: 2026-09-14 -->
- [crypto-js](https://gitcode.com/CPF-ApplicationTPC/ohos_crypto_js) - crypto-js 鸿蒙适配版，提供常见摘要与对称加密算法 <!-- verified: 2026-09-14 -->

## 支付

- [微信支付 OpenSDK](https://ohpm.openharmony.cn/#/cn/detail/@tencent%2Fwechat_open_sdk) - 微信官方鸿蒙 OpenSDK，支持支付、分享和授权登录 <!-- verified: 2026-09-14 -->
- [支付宝支付 SDK](https://ohpm.openharmony.cn/#/cn/detail/@cashier_alipay%2Fcashiersdk) - 支付宝官方鸿蒙收银台 SDK，支持支付和授权登录 <!-- verified: 2026-09-14 -->

- [MultiApi](https://gitee.com/mlethe/MultiApi-hm) - 封装微信、QQ、支付宝和华为的支付、登录与分享能力 <!-- verified: 2026-12-13 -->

## 登录、推送与风控

- [极光认证鸿蒙版](https://www.jiguang.cn/identify) - 极光号码认证 SDK，整合三大运营商一键登录与号码认证 <!-- verified: 2026-09-14 -->
- [Account Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 华为账号登录与授权能力 <!-- verified: 2026-09-14 -->
- [Push Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方消息推送通道，支持系统级触达 <!-- verified: 2026-09-14 -->
- [极光推送鸿蒙版](https://www.jiguang.cn/) - 极光推送 SDK，支持多平台统一推送管理 <!-- verified: 2026-09-14 -->
- [个推鸿蒙版](https://docs.getui.com/) - 个推 HarmonyOS NEXT 适配 SDK，适用于存量个推项目迁移 <!-- verified: 2026-09-14 -->

- [QuickTransformer](https://gitee.com/KwaiAppTeam/quick-transformer/tree/main) - 快手开源的高性能序列化/反序列化工具，提供 ArkTS 代码生成插件 <!-- verified: 2026-12-13 -->

- [smart_prerender_framework](https://gitee.com/wyfcyx/smart_prerender_framework) - 智能预渲染框架，平衡页面加载性能与功耗；近一年未更新，存量项目参考 <!-- verified: 2026-12-13 -->

- 🧩 设备指纹/风控 SDK 鸿蒙版盘点：主流风控 SDK 鸿蒙版覆盖情况与能力差异盘点（[认领](../wanted/README.md) #13）

## 工具与基础库

- [harmony-utils](https://gitcode.com/tongzhanglao/harmony-utils) - 常用工具库，覆盖字符串、日期、加密和设备信息等能力 <!-- verified: 2026-09-14 -->
- [harmony-web](https://gitcode.com/tongzhanglao/harmony-utils) - ArkWeb 增强封装，提供 JSBridge、预连接与加载优化 <!-- verified: 2026-09-14 -->
- [pinyin](https://atomgit.com/nutpi_tpc/pinyin) - 汉字转拼音工具库，支持多音字和首字母
- [aki](https://atomgit.com/CPF-ApplicationTPC/aki) - 提供属性监听与响应式数据绑定的工具库
- [xutils](https://atomgit.com/CPF-ApplicationTPC/xutils_bak) - 包含 HTTP、注解、数据库和图片加载等能力的工具库
- [ohos_checksum](https://atomgit.com/CPF-ApplicationTPC/ohos_checksum) - MD5、SHA1、SHA256、SHA512 校验和计算工具 <!-- verified: 2026-09-14 -->

- [ohos_base64](https://atomgit.com/CPF-ApplicationTPC/ohos_base64) - Base64 编解码库，支持 URL 安全模式
- [Hamcrest](https://atomgit.com/CPF-ApplicationTPC/Hamcrest) - Hamcrest 匹配器库，用于组合式单元测试断言
- [ohos_polyfill](https://atomgit.com/CPF-ApplicationTPC/ohos_polyfill) - 用于补齐 OpenHarmony 缺失 Web/JavaScript API 的兼容层
- [commons-cli](https://atomgit.com/CPF-ApplicationTPC/commons-cli) - Apache Commons CLI 鸿蒙适配版，用于命令行参数解析

## 文件、IO 与压缩

- [ohos_text_layout_builder](https://atomgit.com/CPF-ApplicationTPC/ohos_text_layout_builder) - 文本排版库，支持混合字体、行距字距和文本测量
- [jtar](https://atomgit.com/CPF-ApplicationTPC/jtar) - TAR 打包与解包库，支持流式处理
- [ohos_fileio-extra](https://atomgit.com/CPF-ApplicationTPC/ohos_fileio-extra) - FileIO 扩展库，提供递归目录、文件搜索与批量操作

- [okio](https://atomgit.com/CPF-ApplicationTPC/okio) - Square Okio 的鸿蒙适配版，提供 Source/Sink 流式 IO

- [CommonsCompress](https://atomgit.com/CPF-ApplicationTPC/CommonsCompress) - Apache Commons Compress 适配版，支持 ZIP、TAR、GZ 等压缩格式

## 蓝牙

- [FastBle](https://atomgit.com/CPF-ApplicationTPC/FastBle) - BLE 通信库，支持扫描连接、特征读写、分包和自动重连

- [SignLanguage](https://gitee.com/MakerStudio_OH/SignLanguage) - 基于 MindSpore Lite 的离线手语识别引擎，支持端侧推理 <!-- verified: 2026-12-13 -->

- [HandKeyPoint](https://gitee.com/MakerStudio_OH/handkeypoint) - 离线手部 21 个关节点识别库，支持端侧推理与人机交互 <!-- verified: 2026-12-13 -->

## 人工智能

- [ohos_onnxruntime](https://atomgit.com/CPF-ApplicationTPC/ohos_onnxruntime) - ONNX Runtime 鸿蒙适配版，支持模型推理和硬件加速

- [log4a](https://gitee.com/ericple/log4a) - 支持装饰器埋点、文件输出、线程管理与日志加密的鸿蒙日志库 <!-- verified: 2026-12-13 -->

## 日志与性能监测

- [ohos_logback](https://atomgit.com/CPF-ApplicationTPC/ohos_logback) - Logback 日志框架适配版，支持分级、轮转和异步输出

- [ohos_sentry](https://atomgit.com/CPF-ApplicationTPC/ohos_sentry) - Sentry 异常与性能监控 SDK 的鸿蒙适配版

## 设备

- [ohos_usb_serial](https://atomgit.com/CPF-ApplicationTPC/ohos_usb_serial) - USB 串口通信库，支持设备枚举、参数配置和数据收发

## 事件总线

- [ohos_live_event_bus](https://atomgit.com/CPF-ApplicationTPC/ohos_live_event_bus) - 进程内事件总线，支持发布订阅、粘性事件与线程切换

## 思维导图

- [ohos_mind-elixir-core](https://atomgit.com/CPF-ApplicationTPC/ohos_mind-elixir-core) - MindElixir 思维导图核心库，提供节点编辑、拖拽和导出能力

## 搜索引擎

- [flexsearch-ohos](https://atomgit.com/CPF-ApplicationTPC/flexsearch-ohos) - FlexSearch 全文搜索引擎适配版，支持模糊与前缀搜索

## 邮件

- [ohos_mail](https://atomgit.com/CPF-ApplicationTPC/ohos_mail) - SMTP/IMAP 邮件收发库，支持 HTML、附件与 SSL/TLS
