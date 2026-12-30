# 01 · 关键库能力导航

按包管理、路由、网络、存储、UI、多媒体和安全等能力分类。

## 包管理与生态入口

- 🌟 [OpenHarmony 三方库中心仓](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - OpenHarmony 三方库中心仓，提供三方库检索、版本数据与发布管理 <!-- verified: 2026-09-14 -->
- [CPF-ApplicationTPC 仓库群](https://gitcode.com/CPF-ApplicationTPC) - 早期三方组件仓库群，使用前需核对 OpenHarmony 版本适配
- [tpc_c_cplusplus](https://atomgit.com/CPF-ApplicationTPC/tpc_c_cplusplus) - OpenHarmony C/C++ 三方库适配脚本、指导文档与工具集
- [HXA·鸿蒙系统通用开源库社区](https://atomgit.com/hxa-atpc) - 面向鸿蒙生态的开源库社区，提供原生及跨平台三方库适配 <!-- verified: 2026-09-14 -->
- [HCompass Framework](https://atomgit.com/codelably/HCompass) - 模块化鸿蒙应用开发框架，提供模块生命周期、依赖注入、页面路由与数据存储 <!-- verified: 2026-12-30 -->

- [HarmonyOSRouter](https://github.com/AbnerMing888/HarmonyOsRouter) - 基于 Navigation 的路由封装，简化路由配置与页面跳转 <!-- verified: 2026-12-13 -->
- [关键库与应用开发实战文章](Core_articles.md) - 50 篇，涵盖 ArkUI 组件、数据存储、网络通信和多设备适配 <!-- verified: 2026-12-29 -->

## 路由导航

- 🌟 [HMRouter](https://gitcode.com/openharmony-sig/ohrouter) - 基于 Navigation 的声明式路由框架，支持路由拦截、生命周期与转场动画 <!-- verified: 2026-09-14 -->

- [cqhttp](https://gitcode.com/next-lyle/cqhttp) - 提供请求管理与拦截器能力的鸿蒙 HTTP 工具库 <!-- verified: 2026-12-13 -->

- [ftp4h](https://github.com/liuzhosoft/ftp4h) - HarmonyOS FTP 客户端库，支持文件上传、下载与传输管理 <!-- verified: 2026-12-13 -->

- [HarmonyOSNet](https://github.com/AbnerMing888/HarmonyOsNet) - 鸿蒙网络请求库，支持同步异步请求、数据缓存和格式化日志 <!-- verified: 2026-12-13 -->
- [arouter-api-onActivityResult](https://atomgit.com/CPF-ApplicationTPC/arouter-api-onActivityResult) - 在页面跳转后接收目标页返回的结果，供表单编辑、选项选择等交互使用 <!-- verified: 2026-12-29 -->
- [ZRouter](https://gitee.com/common-apps/ZRouter) - 在HAR与HSP模块间提供路由、拦截器及转场能力 <!-- verified: 2026-12-29 -->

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
- [aws-sdk-js-v3](https://atomgit.com/CPF-ApplicationTPC/aws-sdk-js-v3) - 适配 AWS JavaScript SDK 的核心客户端与请求处理能力 <!-- verified: 2026-12-29 -->
- [ohos_ksoap2](https://atomgit.com/CPF-ApplicationTPC/ohos_ksoap2) - 构建与解析 SOAP 消息，对接采用该协议的服务端 <!-- verified: 2026-12-29 -->
- [ohos_stompjs](https://atomgit.com/CPF-ApplicationTPC/ohos_stompjs) - 在 WebSocket 上建立 STOMP 会话并订阅消息 <!-- verified: 2026-12-29 -->
- [httpclient](https://atomgit.com/CPF-ApplicationTPC/httpclient) - 发起 HTTP 请求，管理参数、请求头和返回内容 <!-- verified: 2026-12-29 -->
- [AigeStudio_MultiThreadDownloader](https://atomgit.com/hxa-atpc/AigeStudio_MultiThreadDownloader) - 将下载任务按区段拆分，支持多任务传输与进度跟踪 <!-- verified: 2026-12-29 -->
- [yanzhenjie_NoHttp](https://atomgit.com/hxa-atpc/yanzhenjie_NoHttp) - 在鸿蒙端组织 HTTP 请求队列并处理网络响应 <!-- verified: 2026-12-29 -->
- [CoroutineRangeDownloader](https://atomgit.com/hxa-atpc/CoroutineRangeDownloader) - 用并行分段和断点续传方式下载文件 <!-- verified: 2026-12-29 -->
- [retrofit](https://atomgit.com/CPF-ApplicationTPC/retrofit) - 通过接口声明组织网络请求及响应处理，减少应用与后端接口对接时的重复代码 <!-- verified: 2026-12-29 -->
- [ohos_ftp_srv](https://atomgit.com/CPF-ApplicationTPC/ohos_ftp_srv) - 为鸿蒙应用提供 FTP 服务端，支持文件上传、下载、目录浏览和连接事件监听 <!-- verified: 2026-12-29 -->
- [ohos_coap](https://atomgit.com/CPF-ApplicationTPC/ohos_coap) - 封装 libcoap，向 ArkTS 提供 CoAP 客户端和服务端接口，用于访问和上报设备资源 <!-- verified: 2026-12-29 -->
- [communication_dhcp](https://atomgit.com/ohos-oneconnect/communication_dhcp) - 为OpenHarmony设备提供动态网络地址配置能力 <!-- verified: 2026-12-29 -->
- [chery-cloud-sdk](https://github.com/q10283245/chery-cloud-sdk) - 奇瑞车主应用的非官方 ArkTS 客户端，可按授权读取车辆清单、状态与账号权限 <!-- verified: 2026-12-29 -->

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
- [square_tape](https://atomgit.com/hxa-atpc/square_tape) - 用持久化队列保存并按先入先出顺序处理消息 <!-- verified: 2026-12-29 -->
- [ohos_realm-core](https://atomgit.com/CPF-ApplicationTPC/ohos_realm-core) - 为鸿蒙应用提供 Realm 本地数据存储能力，支持对象持久化与查询 <!-- verified: 2026-12-29 -->
- [state_store](https://atomgit.com/openharmony-sig/state_store) - 将共享状态与 ArkUI 界面分离，通过动作和状态更新函数管理跨组件数据及异步变化 <!-- verified: 2026-12-29 -->
- [distributeddatamgr_datamgr_service](https://atomgit.com/xuanwu/distributeddatamgr_datamgr_service) - 在多台设备间同步键值数据并管理访问权限 <!-- verified: 2026-12-29 -->
- [storm](https://gitee.com/ZXHHYJ/storm) - 为OpenHarmony应用提供轻量级SQL对象关系映射 <!-- verified: 2026-12-29 -->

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
- [ohos_ExpandableLayout](https://atomgit.com/CPF-ApplicationTPC/ohos_ExpandableLayout) - 为布局增加展开和收起动画，按需显示详细内容 <!-- verified: 2026-12-29 -->
- [ohos_SwipeMenuListView](https://atomgit.com/CPF-ApplicationTPC/ohos_SwipeMenuListView) - 为列表项提供侧滑操作菜单，承载删除等快捷操作 <!-- verified: 2026-12-29 -->
- [ohos_StatusBarUtil](https://atomgit.com/CPF-ApplicationTPC/ohos_StatusBarUtil) - 适配沉浸式状态栏及内容区域，协调页面与系统栏显示 <!-- verified: 2026-12-29 -->
- [ohos_flowlayout](https://atomgit.com/CPF-ApplicationTPC/ohos_flowlayout) - 按子组件尺寸顺序排列内容，在剩余宽度不足时换行 <!-- verified: 2026-12-29 -->
- [ohos_sticky-headers-recyclerview](https://atomgit.com/CPF-ApplicationTPC/ohos_sticky-headers-recyclerview) - 分组滚动时将当前组标题固定在列表顶部 <!-- verified: 2026-12-29 -->
- [ohos_FlycoRoundView](https://atomgit.com/CPF-ApplicationTPC/ohos_FlycoRoundView) - 为视图配置圆角、背景及边框 <!-- verified: 2026-12-29 -->
- [ws123_NotificationButton](https://atomgit.com/hxa-atpc/ws123_NotificationButton) - 在按钮角落显示未读数，支持动态刷新角标样式与数量 <!-- verified: 2026-12-29 -->
- [lguipeng_BubbleView](https://atomgit.com/hxa-atpc/lguipeng_BubbleView) - 为消息和提示绘制可调方向的带尖角气泡背景 <!-- verified: 2026-12-29 -->
- [ChoicesWang_RecyclerView_Divider](https://atomgit.com/hxa-atpc/ChoicesWang_RecyclerView_Divider) - 为 ArkUI 列表和网格配置条目分隔线 <!-- verified: 2026-12-29 -->
- [blipinsk_RecyclerViewHeader](https://atomgit.com/hxa-atpc/blipinsk_RecyclerViewHeader) - 将自定义头部内容与列表滚动区域组合展示 <!-- verified: 2026-12-29 -->
- [dvdciri_MultiChoiceRecyclerView](https://atomgit.com/hxa-atpc/dvdciri_MultiChoiceRecyclerView) - 为列表和网格提供基于稳定键的多选控制 <!-- verified: 2026-12-29 -->
- [woxthebox_DragListView](https://atomgit.com/hxa-atpc/woxthebox_DragListView) - 通过拖拽调整列表条目顺序 <!-- verified: 2026-12-29 -->
- [jenly1314_UltraSwipeRefresh](https://atomgit.com/hxa-atpc/jenly1314_UltraSwipeRefresh) - 通过拖动刷新容器触发更新并反馈加载状态 <!-- verified: 2026-12-29 -->
- [qyxxjd_MultipleStatusView](https://atomgit.com/hxa-atpc/qyxxjd_MultipleStatusView) - 在加载、空数据、异常与正常内容视图之间切换 <!-- verified: 2026-12-29 -->
- [MasayukiSuda_BubbleLayout](https://atomgit.com/hxa-atpc/MasayukiSuda_BubbleLayout) - 自定义气泡轮廓、尖角位置与内容间距 <!-- verified: 2026-12-29 -->
- [yarolegovich_DiscreteScrollView](https://atomgit.com/hxa-atpc/yarolegovich_DiscreteScrollView) - 用 Swiper 将滑动内容按条目居中停靠 <!-- verified: 2026-12-29 -->
- [DSAppTeam_PanelSwitchHelper](https://atomgit.com/hxa-atpc/DSAppTeam_PanelSwitchHelper) - 在系统输入法和自定义功能面板之间切换 <!-- verified: 2026-12-29 -->
- [cortinico_slidetoact](https://atomgit.com/hxa-atpc/cortinico_slidetoact) - 通过滑动确认执行操作，降低误触概率 <!-- verified: 2026-12-29 -->
- [canyinghao_CanRefresh](https://atomgit.com/hxa-atpc/canyinghao_CanRefresh) - 封装下拉刷新及上拉加载状态，适配列表内容更新 <!-- verified: 2026-12-29 -->
- [meetsl_SCardView-master](https://atomgit.com/hxa-atpc/meetsl_SCardView-master) - 为 ArkUI 卡片绘制随光照方向变化的渐变阴影，支持圆角与阴影偏移 <!-- verified: 2026-12-29 -->
- [rubensousa_GravitySnapHelper](https://atomgit.com/hxa-atpc/rubensousa_GravitySnapHelper) - 计算列表滚动停止后的吸附位置，让列表项按起点、终点或中心对齐 <!-- verified: 2026-12-29 -->
- [Gavin-ZYX_StickyDecoration](https://atomgit.com/hxa-atpc/Gavin-ZYX_StickyDecoration) - 为分组列表绘制吸顶标题，滚动时根据当前分组更新标题内容和位置 <!-- verified: 2026-12-29 -->
- [etsy_StaggeredGrid](https://atomgit.com/hxa-atpc/etsy_StaggeredGrid) - 按多列排列不同高度的列表项，可配置列数、间距和内边距，适合图片流与商品列表 <!-- verified: 2026-12-29 -->
- [L-Briand_ShadowLayout](https://atomgit.com/hxa-atpc/L-Briand_ShadowLayout) - 利用组件快照和模糊效果生成贴合内容轮廓的阴影，适用于不规则外形的控件 <!-- verified: 2026-12-29 -->
- [lankton-flowlayout](https://atomgit.com/hxa-atpc/lankton-flowlayout) - 按容器宽度排列子组件并自动换行，适合标签集合和可变宽度的筛选项 <!-- verified: 2026-12-29 -->
- [ohos_banner](https://atomgit.com/CPF-ApplicationTPC/ohos_banner) - 使用 Swiper 展示轮播内容，支持自动播放和指示器，适合首页推荐位 <!-- verified: 2026-12-29 -->
- [MultiType](https://atomgit.com/CPF-ApplicationTPC/MultiType) - 按数据类型绑定对应的列表项视图，支持在一个列表中混排不同样式的内容 <!-- verified: 2026-12-29 -->
- [ohos-SwipeLayout](https://atomgit.com/CPF-ApplicationTPC/ohos-SwipeLayout) - 拖动列表项展示隐藏的操作区域，支持滑动状态监听和菜单展开控制 <!-- verified: 2026-12-29 -->
- [overscroll-decor](https://atomgit.com/CPF-ApplicationTPC/overscroll-decor) - 为滑动到边界的列表和滚动内容添加回弹效果，向用户反馈可滚动范围 <!-- verified: 2026-12-29 -->
- [hadss_adaptive](https://atomgit.com/openharmony-sig/hadss_adaptive) - 按窗口可用空间调整内容分区、弹窗和视频布局，支持在窗口尺寸变化时重新排布界面 <!-- verified: 2026-12-29 -->
- [scroll_components](https://atomgit.com/openharmony-sig/scroll_components) - 为列表、网格和瀑布流管理可复用的组件节点，支持多个页面共享复用池 <!-- verified: 2026-12-29 -->
- [gv-code-cj](https://atomgit.com/Cangjie-TPC/gv-code-cj) - 用仓颉在鸿蒙界面绘制字母数字验证码，可配置干扰点、干扰线、字体与背景颜色，支持刷新和读取回调值 <!-- verified: 2026-12-29 -->
- [swipe-item-cj](https://atomgit.com/Cangjie-TPC/swipe-item-cj) - 为鸿蒙列表项提供左右滑动布局，可分别设置两侧菜单的宽度和内容，按条目标识处理操作 <!-- verified: 2026-12-29 -->
- [omni-ui](https://github.com/wuba/omni-ui) - 提供适用于鸿蒙应用的原生界面组件 <!-- verified: 2026-12-29 -->
- [arkui3](https://atomgit.com/rri_opensource/arkui3) - 使用静态ArkTS与Koala框架构建ArkUI界面 <!-- verified: 2026-12-29 -->

## 弹窗

- 🌟 [harmony-dialog](https://gitcode.com/tongzhanglao/harmony-utils/blob/master/harmony_dialog/README.md) - 非侵入式弹窗库，覆盖提示、选择、底部弹窗、加载与 Toast <!-- verified: 2026-09-14 -->
- [SmartDialog](https://github.com/xdd666t/ohos_smart_dialog) - 弹窗管理库，支持多弹窗堆栈、组件锚定与跨页交互；近一年未更新 <!-- verified: 2026-09-14 -->
- [QuickDialog](https://atomgit.com/qccmobileteam/QuickDialog) - 面向复杂交互的非侵入式弹窗管理方案 <!-- verified: 2026-09-14 -->
- [ohos_bottomsheet](https://atomgit.com/CPF-ApplicationTPC/ohos_bottomsheet) - 从页面底部拉起操作面板，用于选择和确认 <!-- verified: 2026-12-29 -->
- [ohos_alertView](https://atomgit.com/CPF-ApplicationTPC/ohos_alertView) - 提供带操作项的提示框与仿 iOS 操作菜单 <!-- verified: 2026-12-29 -->
- [ohos_SlidingUpPanel](https://atomgit.com/CPF-ApplicationTPC/ohos_SlidingUpPanel) - 支持拖动展开和折叠覆盖在主内容上的操作区域 <!-- verified: 2026-12-29 -->
- [Muddz_StyleableToast](https://atomgit.com/hxa-atpc/Muddz_StyleableToast) - 为短时提示配置图标、背景及文字样式 <!-- verified: 2026-12-29 -->
- [smuyyh_BubblePopupWindow](https://atomgit.com/hxa-atpc/smuyyh_BubblePopupWindow) - 围绕目标组件定位带箭头的提示气泡 <!-- verified: 2026-12-29 -->
- [yangchong211_YCDialog](https://atomgit.com/hxa-atpc/yangchong211_YCDialog) - 以可配置的布局和交互构建业务对话框 <!-- verified: 2026-12-29 -->
- [qhutch_BottomSheetLayout](https://atomgit.com/hxa-atpc/qhutch_BottomSheetLayout) - 用可展开的底部内容层承载详情和操作项 <!-- verified: 2026-12-29 -->
- [kakajika_RelativePopupWindow](https://atomgit.com/hxa-atpc/kakajika_RelativePopupWindow) - 根据参考视图的位置显示浮窗 <!-- verified: 2026-12-29 -->
- [limxing-PromptDialog](https://atomgit.com/hxa-atpc/limxing-PromptDialog) - 在 ArkUI 页面展示加载、成功、失败等状态提示，并控制弹窗的显示和关闭 <!-- verified: 2026-12-29 -->
- [guoyoujin_MySnackBar](https://atomgit.com/hxa-atpc/guoyoujin_MySnackBar) - 通过链式接口设置页面提示条的文案和样式，支持使用资源字符串 <!-- verified: 2026-12-29 -->
- [ohos_material_dialogs](https://atomgit.com/CPF-ApplicationTPC/ohos_material_dialogs) - 提供常用对话框和交互选项，便于在表单和列表中处理用户确认、选择与输入 <!-- verified: 2026-12-29 -->
- [dialoghub](https://atomgit.com/openharmony-sig/dialoghub) - 统一管理页面弹窗、轻提示和半模态界面，支持键盘避让及弹窗生命周期回调 <!-- verified: 2026-12-29 -->

## 图表与数据可视化

- 🌟 [MPChart](https://gitcode.com/CPF-ApplicationTPC/ohos_mpchart) - MPAndroidChart 的鸿蒙移植版，支持折线、柱状、饼图、K 线等图表 <!-- verified: 2026-09-14 -->
- [ucharts](https://github.com/ibestservices/ibest-ui) - IBest 生态图表库，支持常用图表与主题定制 <!-- verified: 2026-12-14 -->

- [ImageEdit](https://gitee.com/openharmony-tpc-incubate/photo-deal-demo) - 鸿蒙 ArkTS 图片编辑组件，提供画板、马赛克、裁剪和文字编辑能力 <!-- verified: 2026-12-13 -->

- [HDImageViewer](https://gitcode.com/openharmony-sig/hd_image_viewer/tree/dev_120fps) - 微信开源的大图/长图预览组件，支持分块渲染与自适应采样；停更较久，存量项目参考 <!-- verified: 2026-12-13 -->
- [ohos_vexflow](https://atomgit.com/CPF-ApplicationTPC/ohos_vexflow) - 解析 MIDI 文件内容并以五线谱形式显示 <!-- verified: 2026-12-29 -->
- [paulroehr_EazeGraph](https://atomgit.com/hxa-atpc/paulroehr_EazeGraph) - 用 Canvas 渲染柱状、堆叠等图表，展示多组数据 <!-- verified: 2026-12-29 -->
- [jenly1314_DragPolygonView](https://atomgit.com/hxa-atpc/jenly1314_DragPolygonView) - 绘制多边形并通过拖动整体或顶点改变图形 <!-- verified: 2026-12-29 -->
- [markushi-ui](https://atomgit.com/hxa-atpc/markushi-ui) - 用线条绘制可变换的操作图标 <!-- verified: 2026-12-29 -->
- [kingideayou_TagCloudView](https://atomgit.com/hxa-atpc/kingideayou_TagCloudView) - 以可交互的标签云展示一组关键词 <!-- verified: 2026-12-29 -->
- [ChillingVan-openGL-canvas](https://atomgit.com/hxa-atpc/ChillingVan-openGL-canvas) - 结合 OpenGL ES 渲染和画布接口绘制图形 <!-- verified: 2026-12-29 -->

## 图片加载与处理

- 🌟 [ImageKnifePro](https://gitcode.com/CPF-ApplicationTPC/ImageKnife) - 图片加载库，提供二级缓存、拦截器、生命周期感知与图片变换 <!-- verified: 2026-09-14 -->
- [levixel](https://github.com/sandroxy/levixel) - 支持共享元素转场的图片/视频查看器 <!-- verified: 2026-09-14 -->

- [imageknifepro](https://atomgit.com/CPF-ApplicationTPC/imageknifepro) - ImageKnifePro 图像加载与处理库，提供缓存、拦截器与图片变换

- [AudioPlayerManager](https://gitee.com/zhouyouli/hmrouter-yoili/tree/master/common/audio_player_manager) - 鸿蒙音频播放管理库，覆盖播放生命周期、焦点协商与打断恢复 <!-- verified: 2026-12-13 -->

- [SmartXPlayer](https://gitee.com/qingtingfm/smartx-player) - 蜻蜓 FM 开源的多线程音频播放器，支持本地/网络音频播放与投播 <!-- verified: 2026-12-13 -->

- [HJPusher](https://github.com/huajiao-tech/HJMedia) - 花椒直播开源的直播推流器，支持采集编码、网络重连与 MP4 录制 <!-- verified: 2026-12-13 -->

- [REDPlayer](https://github.com/RTE-Dev/REDPlayer) - 小红书开源的跨平台播放器；近一年未更新，存量项目参考 <!-- verified: 2026-12-13 -->
- [ohos_apng-drawable](https://atomgit.com/CPF-ApplicationTPC/ohos_apng-drawable) - 解析 APNG 图片帧并按时间顺序渲染动画 <!-- verified: 2026-12-29 -->
- [amulyakhare_TextDrawable](https://atomgit.com/hxa-atpc/amulyakhare_TextDrawable) - 将文字和背景绘制为头像、标识等图形元素 <!-- verified: 2026-12-29 -->
- [amitshekhariitbhu_GlideBitmapPool](https://atomgit.com/hxa-atpc/amitshekhariitbhu_GlideBitmapPool) - 对位图资源进行池化复用，减少重复分配 <!-- verified: 2026-12-29 -->
- [harjot-oberai_VectorMaster](https://atomgit.com/hxa-atpc/harjot-oberai_VectorMaster) - 读取 Android 矢量图资源，解析路径并在鸿蒙端渲染 <!-- verified: 2026-12-29 -->
- [chrisbanes-BitmapCache](https://atomgit.com/hxa-atpc/chrisbanes-BitmapCache) - 通过多级缓存保存和复用图像对象 <!-- verified: 2026-12-29 -->
- [HokoFly_HokoBlur](https://atomgit.com/hxa-atpc/HokoFly_HokoBlur) - 对图像应用模糊效果，生成背景和预览图 <!-- verified: 2026-12-29 -->
- [shehuan_NiceImageView](https://atomgit.com/hxa-atpc/shehuan_NiceImageView) - 为图片添加圆角、圆形裁剪及装饰效果 <!-- verified: 2026-12-29 -->
- [maoabc_libavif](https://atomgit.com/hxa-atpc/maoabc_libavif) - 为鸿蒙应用接入 AVIF 图像编解码能力 <!-- verified: 2026-12-29 -->
- [CanHub-Image-Cropper](https://atomgit.com/hxa-atpc/CanHub-Image-Cropper) - 交互式设置裁剪区域，输出头像或内容发布用图 <!-- verified: 2026-12-29 -->
- [smuyyh_ImageSelector](https://atomgit.com/hxa-atpc/smuyyh_ImageSelector) - 通过系统选择器或自定义图库选取图片，支持单选、多选、数量上限和初始选中项 <!-- verified: 2026-12-29 -->
- [maning0303_MNImageBrowser](https://atomgit.com/hxa-atpc/maning0303_MNImageBrowser) - 提供全屏图片预览、分页浏览和手势交互，方便相册或消息页面查看大图 <!-- verified: 2026-12-29 -->
- [ohos_image_view_zoom](https://atomgit.com/CPF-ApplicationTPC/ohos_image_view_zoom) - 为 ArkUI 图片浏览页面提供缩放、拖动与手势控制，支持查看局部细节 <!-- verified: 2026-12-29 -->
- [ohos_subsampling_scale_image_view](https://atomgit.com/CPF-ApplicationTPC/ohos_subsampling_scale_image_view) - 按缩放比例和可视区域分块加载大图，减少高分辨率图片在缩放浏览时的内存占用 <!-- verified: 2026-12-29 -->
- [ohos_svg](https://atomgit.com/CPF-ApplicationTPC/ohos_svg) - 解析 SVG 图形及其样式，在鸿蒙应用中绘制可缩放的矢量内容 <!-- verified: 2026-12-29 -->
- [RoundedImageView](https://atomgit.com/CPF-ApplicationTPC/RoundedImageView) - 在图片控件中绘制圆角或椭圆裁剪效果，可配置描边和图片显示方式 <!-- verified: 2026-12-29 -->
- [ohos_SimpleCropView](https://atomgit.com/CPF-ApplicationTPC/ohos_SimpleCropView) - 为鸿蒙应用提供可交互的图片裁剪区域，支持选取局部图像并保存裁剪结果 <!-- verified: 2026-12-29 -->
- [ohos_gif-drawable](https://atomgit.com/CPF-ApplicationTPC/ohos_gif-drawable) - 解析和播放 GIF 动画，在图片展示场景中管理动图的播放状态 <!-- verified: 2026-12-29 -->
- [CircleImageView](https://atomgit.com/CPF-ApplicationTPC/CircleImageView) - 在 ArkUI 中显示圆形图片与边框，便于为联系人列表和个人中心统一头像样式 <!-- verified: 2026-12-29 -->
- [ohos_photoview](https://atomgit.com/openharmony-sig/ohos_photoview) - 为 ArkUI 图片浏览提供缩放、平移和旋转手势，支持通过模型设置图片源和控制视图 <!-- verified: 2026-12-29 -->
- [applications_photos](https://atomgit.com/ohos-oneconnect/applications_photos) - 提供相册管理、图片浏览和媒体编辑功能 <!-- verified: 2026-12-29 -->
- [PixelFreeEffects](https://github.com/uu-code007/PixelFreeEffects) - 为鸿蒙及其他移动平台提供美颜和特效处理能力 <!-- verified: 2026-12-29 -->
- [Pixark](https://github.com/XHXYT/Pixark) - 在鸿蒙设备上浏览Pixiv插画 <!-- verified: 2026-12-29 -->

## 音视频与即时通信

- [hxplayer](https://gitee.com/haoxuan_2/hxplayer) - 基于 AVPlayer 的视频播放器 SDK，提供完整播放 UI
- [ijkplayer](https://atomgit.com/CPF-ApplicationTPC/ohos_ijkplayer) - Bilibili ijkplayer 的 OpenHarmony 适配版，基于 FFmpeg <!-- verified: 2026-09-14 -->

- 🌟 [声网 RTC 鸿蒙版](https://doc.shengwang.cn/doc/rtc/harmonyos/get-started/quick-start) - 声网实时音视频 SDK，提供 HarmonyOS NEXT 接入文档与发版说明 <!-- verified: 2026-09-14 -->
- [腾讯 TRTC 鸿蒙版](https://cloud.tencent.com/document/product/647/32689) - 腾讯实时音视频 SDK，适用于会议、语聊和直播场景 <!-- verified: 2026-09-14 -->
- [即构 Express SDK](https://www.zego.im/) - 即构实时音视频 SDK，覆盖语聊房与直播连麦场景 <!-- verified: 2026-09-14 -->
- [mpv](https://atomgit.com/CPF-ApplicationTPC/mpv) - 集成 mpv 播放能力，管理视频、字幕及播放状态 <!-- verified: 2026-12-29 -->
- [md360player](https://atomgit.com/CPF-ApplicationTPC/md360player) - 渲染全景图像及视频，支持切换观察方向 <!-- verified: 2026-12-29 -->
- [linphone_napi](https://atomgit.com/CPF-ApplicationTPC/linphone_napi) - 为 ArkTS 封装 Linphone 的音视频通话与底层驱动接口 <!-- verified: 2026-12-29 -->
- [ohos_matisse](https://atomgit.com/CPF-ApplicationTPC/ohos_matisse) - 在应用内浏览、预览和选择图片与视频 <!-- verified: 2026-12-29 -->
- [mp4parser](https://atomgit.com/CPF-ApplicationTPC/mp4parser) - 解析 MP4 容器并对音视频轨道进行裁剪与合并 <!-- verified: 2026-12-29 -->
- [coomar2841_image-chooser-library](https://atomgit.com/hxa-atpc/coomar2841_image-chooser-library) - 从相册或相机获取图片，统一处理选择结果 <!-- verified: 2026-12-29 -->
- [satorufujiwara_exoplayer-textureview](https://atomgit.com/hxa-atpc/satorufujiwara_exoplayer-textureview) - 使用 AVPlayer 和 XComponent 将视频画面嵌入组件 <!-- verified: 2026-12-29 -->
- [CJT2325_CameraView](https://atomgit.com/hxa-atpc/CJT2325_CameraView) - 对相机预览和拍摄流程进行组件化封装 <!-- verified: 2026-12-29 -->
- [esafirm-image-picker](https://atomgit.com/hxa-atpc/esafirm-image-picker) - 组合媒体浏览、图片选择与相机拍摄入口 <!-- verified: 2026-12-29 -->
- [Tourenathan-G5organisation_SiliCompressor](https://atomgit.com/hxa-atpc/Tourenathan-G5organisation_SiliCompressor) - 对本地媒体文件进行压缩，控制导出体积 <!-- verified: 2026-12-29 -->
- [donkingliang_ImageSelector](https://atomgit.com/hxa-atpc/donkingliang_ImageSelector) - 以网格浏览和选择本地图片，并返回选择结果 <!-- verified: 2026-12-29 -->
- [Jzvd_JZVideo](https://atomgit.com/hxa-atpc/Jzvd_JZVideo) - 提供可定制播放界面和控制逻辑的视频组件 <!-- verified: 2026-12-29 -->
- [SoundTouch](https://atomgit.com/hxa-atpc/SoundTouch) - 调整音频节奏、音调与播放速度 <!-- verified: 2026-12-29 -->
- [deano2390_libwebrtc](https://atomgit.com/hxa-atpc/deano2390_libwebrtc) - 在鸿蒙端初始化 WebRTC 并组织实时音视频会话 <!-- verified: 2026-12-29 -->
- [wildma_pictureselector](https://atomgit.com/hxa-atpc/wildma_pictureselector) - 使用仿 iOS 界面选择照片，并异步返回结果 <!-- verified: 2026-12-29 -->
- [ohos_videocompressor](https://atomgit.com/CPF-ApplicationTPC/ohos_videocompressor) - 调整输出视频的分辨率和质量，降低上传视频时的流量与本地存储占用 <!-- verified: 2026-12-29 -->
- [ohos_amazon-kinesis-video-streams-webrtc-sdk-js](https://atomgit.com/CPF-ApplicationTPC/ohos_amazon-kinesis-video-streams-webrtc-sdk-js) - 为 Amazon Kinesis 视频流提供 WebRTC 信令连接与消息交换 <!-- verified: 2026-12-29 -->
- [ohos_video_trimmer](https://atomgit.com/CPF-ApplicationTPC/ohos_video_trimmer) - 设置待保留的视频时间区间并导出裁剪片段，适用于短视频编辑与上传 <!-- verified: 2026-12-29 -->
- [ohos_ffmpeg_kit](https://atomgit.com/CPF-ApplicationTPC/ohos_ffmpeg_kit) - 通过 ArkTS 调用 FFmpeg，支持转码、媒体信息查询、异步会话和取消操作 <!-- verified: 2026-12-29 -->
- [swipe_player](https://atomgit.com/openharmony-sig/swipe_player) - 将短视频滑动切换、播放控制和动态数据源封装成 ArkUI 组件，支持刷新与追加视频 <!-- verified: 2026-12-29 -->
- [applications_sound_recorder](https://atomgit.com/openharmony/applications_sound_recorder) - 在 OpenHarmony 录音机中管理麦克风采集、文件写入、音频播放和会话状态 <!-- verified: 2026-12-29 -->
- [VideoLightEditing](https://atomgit.com/HarmonyOS_Samples/VideoLightEditing) - 通过 Node-API 为 ArkTS 提供视频贴纸定位、音乐混流、裁剪和导出接口 <!-- verified: 2026-12-29 -->
- [lvguo-core](https://github.com/Amor5207/lvguo-core) - 通过 NAPI 初始化媒体目录、启动本地服务并按视频标识查询弹幕 <!-- verified: 2026-12-29 -->
- [castengine_cast_framework](https://atomgit.com/ohos-oneconnect/castengine_cast_framework) - 统一管理多种投屏协议，按设备能力选择投播方式 <!-- verified: 2026-12-29 -->
- [castengine_wifi_display](https://atomgit.com/ohos-oneconnect/castengine_wifi_display) - 在设备间传输屏幕镜像，支持多路投屏 <!-- verified: 2026-12-29 -->
- [castengine_cast_plus_stream](https://atomgit.com/ohos-oneconnect/castengine_cast_plus_stream) - 支持跨设备媒体投射与双端播放控制 <!-- verified: 2026-12-29 -->
- [HCastHub](https://atomgit.com/codelably/HCompass/tree/master/kits/hcasthub) - 兼容 AirPlay 的局域网屏幕镜像接收 HAR，接收 H.264 画面与 AAC 伴音 <!-- verified: 2026-12-30 -->
- [applications_sample_camera](https://atomgit.com/caesar-wang/applications_sample_camera) - 展示相机拍摄、图库浏览与媒体播放的协作流程 <!-- verified: 2026-12-29 -->
- [Gramony](https://github.com/Gramony/Gramony) - 提供适用于HarmonyOS NEXT的Telegram客户端 <!-- verified: 2026-12-29 -->
- [Homogram](https://github.com/HomoArk/Homogram) - 为HarmonyOS提供第三方Telegram客户端 <!-- verified: 2026-12-29 -->
- [Melotopia-HMOS](https://github.com/Chenlvin/Melotopia-HMOS) - 集成鸿蒙媒体会话、后台音频与锁屏播放控制 <!-- verified: 2026-12-29 -->
- [moonlight-harmony](https://github.com/AlkaidLab/moonlight-harmony) - 将鸿蒙设备用作游戏串流接收端 <!-- verified: 2026-12-29 -->
- [MoviePilot-App](https://github.com/jxxghp/MoviePilot-App) - 提供适配HarmonyOS NEXT的MoviePilot原生客户端 <!-- verified: 2026-12-29 -->
- [SweetVideo](https://github.com/Yebingiscn/SweetVideo) - 为HarmonyOS NEXT提供原生视频播放器 <!-- verified: 2026-12-29 -->
- [liberika](https://github.com/AimesSoft/liberika) - 通过 ArkTS 绑定 XComponent 播放表面，控制视频尺寸和逐帧渲染 <!-- verified: 2026-12-29 -->
- [NECallKit](https://github.com/netease-kit/NECallKit) - 为鸿蒙应用提供网易云信呼叫界面组件，支持初始化通话引擎、发起和接听音视频通话、显示通话状态 <!-- verified: 2026-12-29 -->

- 🧩 IM SDK 鸿蒙版能力矩阵：主流 IM SDK 鸿蒙版的单聊、群聊、离线和音视频能力实测矩阵（[认领](../wanted/README.md) #14）

## 地图与定位

- 🌟 [高德地图鸿蒙 SDK](https://lbs.amap.com/) - 高德地图与定位 SDK，覆盖地图展示、定位和导航等出行场景 <!-- verified: 2026-09-14 -->

- [libpag](https://github.com/Tencent/libpag) - 腾讯 PAG 动画渲染库，支持鸿蒙 NEXT，提供 AE 动画解析与原生渲染 <!-- verified: 2026-12-13 -->
- [kungfoo_geohash](https://atomgit.com/hxa-atpc/kungfoo_geohash) - 在经纬度坐标和 GeoHash 区域编码之间转换 <!-- verified: 2026-12-29 -->
- [lostzen_lost](https://atomgit.com/hxa-atpc/lostzen_lost) - 在鸿蒙应用中查询最近位置、订阅位置更新，处理地理围栏的进入和离开事件 <!-- verified: 2026-12-29 -->

## 动画

- 🌟 [lottie](https://gitcode.com/CPF-ApplicationTPC/lottieArkTS) - Lottie 动画库，支持 Bodymovin JSON 播放与样式控制 <!-- verified: 2026-09-14 -->
- [SpinKit](https://gitcode.com/tongzhanglao/harmony-utils) - 提供 26 种加载动画样式的组件库
- [lottie-turbo](https://atomgit.com/CPF-ApplicationTPC/lottie_turbo) - 高性能 Lottie 渲染引擎，支持并行加载与子线程渲染
- [recyclerview-animators](https://atomgit.com/CPF-ApplicationTPC/recyclerview-animators) - 列表项动画库，提供入场、删除与拖拽排序等效果
- [apng](https://atomgit.com/CPF-ApplicationTPC/ohos_apng) - APNG 动画图片解析与播放库 <!-- verified: 2026-09-14 -->
- [ohos_ViewAnimations](https://atomgit.com/CPF-ApplicationTPC/ohos_ViewAnimations) - 为界面元素添加抖动等反馈动画 <!-- verified: 2026-12-29 -->
- [ohos_material-menu](https://atomgit.com/CPF-ApplicationTPC/ohos_material-menu) - 在不同菜单图标之间播放形态切换动画 <!-- verified: 2026-12-29 -->
- [ohos_ShineButton](https://atomgit.com/CPF-ApplicationTPC/ohos_ShineButton) - 为点赞及收藏按钮提供发光反馈动画 <!-- verified: 2026-12-29 -->
- [canyinghao_CanEffect](https://atomgit.com/hxa-atpc/canyinghao_CanEffect) - 提供阴影、触摸涟漪和圆形揭示等交互反馈 <!-- verified: 2026-12-29 -->
- [ToxicBakery_ViewPagerTransforms](https://atomgit.com/hxa-atpc/ToxicBakery_ViewPagerTransforms) - 为分页滑动添加缩放、旋转等页面切换变换 <!-- verified: 2026-12-29 -->
- [daimajia_AnimationEasingFunctions](https://atomgit.com/hxa-atpc/daimajia_AnimationEasingFunctions) - 为动画过程提供回弹、弹跳等缓动计算 <!-- verified: 2026-12-29 -->
- [cimi-chen_EaseInterpolator](https://atomgit.com/hxa-atpc/cimi-chen_EaseInterpolator) - 按时间进度计算不同缓动曲线的插值 <!-- verified: 2026-12-29 -->
- [flavienlaurent_discrollview](https://atomgit.com/hxa-atpc/flavienlaurent_discrollview) - 让画面元素的位移和显隐跟随页面滚动进度 <!-- verified: 2026-12-29 -->
- [florent37_ViewAnimator](https://atomgit.com/hxa-atpc/florent37_ViewAnimator) - 组合多个视图属性的动画和播放顺序 <!-- verified: 2026-12-29 -->
- [MasayukiSuda_EasingInterpolator](https://atomgit.com/hxa-atpc/MasayukiSuda_EasingInterpolator) - 将线性进度转换为多种缓动插值，控制动画节奏 <!-- verified: 2026-12-29 -->
- [yanzhenjie_Loading](https://atomgit.com/hxa-atpc/yanzhenjie_Loading) - 将 yanzhenjie 的旋转加载动画用于等待提示和提交对话框 <!-- verified: 2026-12-29 -->
- [geftimov-pathview](https://atomgit.com/hxa-atpc/geftimov-pathview) - 在 ArkUI 中解析 SVG 路径并显示描边动画，支持单条和多条路径 <!-- verified: 2026-12-29 -->
- [shimmer-ohos](https://atomgit.com/CPF-ApplicationTPC/shimmer-ohos) - 通过移动的高亮渐变展示内容加载状态，可用于列表和卡片的占位区域 <!-- verified: 2026-12-29 -->

## 扫码与条码

- 🌟 [zxing](https://gitcode.com/CPF-ApplicationTPC/zxing) - ZXing 鸿蒙移植版，支持常见一维码和二维码解析与生成 <!-- verified: 2026-09-14 -->
- [Scan Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方扫码能力，提供默认/自定义界面与多码识别 <!-- verified: 2026-09-14 -->
- [bertsir_zBarLibary](https://atomgit.com/hxa-atpc/bertsir_zBarLibary) - 为鸿蒙应用提供二维码和条形码的识别与生成能力 <!-- verified: 2026-12-29 -->
- [XCodeScanner](https://atomgit.com/hxa-atpc/XCodeScanner) - 基于 ZBar 在本地解码条码图像 <!-- verified: 2026-12-29 -->
- [MultiShopping](https://atomgit.com/scenario_samples/MultiShopping) - 用 XComponent 预览相机画面，通过 Scan Kit 扫码并展示相似商品 <!-- verified: 2026-12-29 -->

## 安全与加解密

- [HUKS + Crypto Framework](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square) - 官方密钥管理与加解密能力，覆盖密钥生命周期和常见算法 <!-- verified: 2026-09-14 -->
- [crypto-js](https://gitcode.com/CPF-ApplicationTPC/ohos_crypto_js) - crypto-js 鸿蒙适配版，提供常见摘要与对称加密算法 <!-- verified: 2026-09-14 -->
- [auth0_jwtdecode](https://atomgit.com/hxa-atpc/auth0_jwtdecode) - 在本地解析 JWT 的头部与载荷，供应用读取声明 <!-- verified: 2026-12-29 -->
- [MuntashirAkon_spake2](https://atomgit.com/hxa-atpc/MuntashirAkon_spake2) - 为鸿蒙应用提供 SPAKE2 协议的双方身份认证和共享密钥协商接口 <!-- verified: 2026-12-29 -->
- [ohos_jsonwebtoken](https://atomgit.com/CPF-ApplicationTPC/ohos_jsonwebtoken) - 为 ArkTS 应用提供 JSON Web Token 的签发、解析与验证接口 <!-- verified: 2026-12-29 -->
- [security_selinux_adapter](https://atomgit.com/caesar-wang/security_selinux_adapter) - 为文件、属性和服务配置强制访问控制策略 <!-- verified: 2026-12-29 -->
- [eudi_lib_mdoc_data_model](https://atomgit.com/wangzhepaohui/eudi_lib_mdoc_data_model) - 为欧盟数字身份钱包处理移动证件数据和签发方认证 <!-- verified: 2026-12-29 -->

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
- [custom-notification-badge](https://atomgit.com/HarmonyOS_Samples/custom-notification-badge) - 在鸿蒙手机上向用户请求通知授权，发布和查询通知，并在消息已读或移除后更新桌面图标角标 <!-- verified: 2026-12-29 -->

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
- [aventrix_jnanoid](https://atomgit.com/hxa-atpc/aventrix_jnanoid) - 为本地记录与业务对象生成紧凑的随机标识符 <!-- verified: 2026-12-29 -->
- [G00fY2_version-compare](https://atomgit.com/hxa-atpc/G00fY2_version-compare) - 解析版本字符串并按版本段比较先后顺序 <!-- verified: 2026-12-29 -->
- [jude95_utils](https://atomgit.com/hxa-atpc/jude95_utils) - 集中提供应用环境读取、日志提示和界面尺寸换算 <!-- verified: 2026-12-29 -->
- [Trinea_common](https://atomgit.com/hxa-atpc/Trinea_common) - 提供集合处理、时间转换、缓存、文件读写和 HTTP 请求工具 <!-- verified: 2026-12-29 -->
- [@ohos/tips_detail](https://atomgit.com/openharmony/applications_tips) - 从本地 JSON 生成系统技巧详情页，适配手机和平板布局 <!-- verified: 2026-12-29 -->
- [harmony-utils](https://github.com/787107497/harmony-utils) - 封装OpenHarmony和HarmonyOS应用常用工具类 <!-- verified: 2026-12-29 -->
- [lodash-arkts](https://gitee.com/ArkTSCentralRepository/lodash-arkts) - 在ArkTS项目中复用由lodash-es适配的工具函数 <!-- verified: 2026-12-29 -->

## 文件、IO 与压缩

- [ohos_text_layout_builder](https://atomgit.com/CPF-ApplicationTPC/ohos_text_layout_builder) - 文本排版库，支持混合字体、行距字距和文本测量
- [jtar](https://atomgit.com/CPF-ApplicationTPC/jtar) - TAR 打包与解包库，支持流式处理
- [ohos_fileio-extra](https://atomgit.com/CPF-ApplicationTPC/ohos_fileio-extra) - FileIO 扩展库，提供递归目录、文件搜索与批量操作

- [okio](https://atomgit.com/CPF-ApplicationTPC/okio) - Square Okio 的鸿蒙适配版，提供 Source/Sink 流式 IO

- [CommonsCompress](https://atomgit.com/CPF-ApplicationTPC/CommonsCompress) - Apache Commons Compress 适配版，支持 ZIP、TAR、GZ 等压缩格式
- [iPaulPro_aFileChooser](https://atomgit.com/hxa-atpc/iPaulPro_aFileChooser) - 通过系统文档选择器浏览文件并获取所选文件信息 <!-- verified: 2026-12-29 -->
- [zeroturnaround_zt-zip](https://atomgit.com/hxa-atpc/zeroturnaround_zt-zip) - 在应用沙箱内读写 ZIP 文件，支持查询、遍历和解压指定条目 <!-- verified: 2026-12-29 -->
- [StageModelContext](https://atomgit.com/HarmonyOS_Samples/StageModelContext) - 通过 ArkTS 共享包在页面外读取当前 Ability 名称和应用文件目录 <!-- verified: 2026-12-29 -->
- [applications_filemanager](https://atomgit.com/ohos-oneconnect/applications_filemanager) - 支持本地文件浏览、分类、检索和跨设备互传 <!-- verified: 2026-12-29 -->

## 蓝牙

- [FastBle](https://atomgit.com/CPF-ApplicationTPC/FastBle) - BLE 通信库，支持扫描连接、特征读写、分包和自动重连

- [SignLanguage](https://gitee.com/MakerStudio_OH/SignLanguage) - 基于 MindSpore Lite 的离线手语识别引擎，支持端侧推理 <!-- verified: 2026-12-13 -->

- [HandKeyPoint](https://gitee.com/MakerStudio_OH/handkeypoint) - 离线手部 21 个关节点识别库，支持端侧推理与人机交互 <!-- verified: 2026-12-13 -->
- [ohos-beacon-library](https://atomgit.com/CPF-ApplicationTPC/ohos-beacon-library) - 在鸿蒙设备上识别附近的蓝牙信标，供近场发现与区域感知功能使用 <!-- verified: 2026-12-29 -->

## 人工智能

- [ohos_onnxruntime](https://atomgit.com/CPF-ApplicationTPC/ohos_onnxruntime) - ONNX Runtime 鸿蒙适配版，支持模型推理和硬件加速

- [log4a](https://gitee.com/ericple/log4a) - 支持装饰器埋点、文件输出、线程管理与日志加密的鸿蒙日志库 <!-- verified: 2026-12-13 -->
- [A2UIRender](https://atomgit.com/GenerativeUI/A2UIRender) - `@arkui-genius/genui` 在 ArkUI 中渲染 A2UI 消息（API 20+） <!-- verified: 2026-12-29 -->
- [Handkeypoint](https://atomgit.com/MakerStudio/Handkeypoint) - 检测手部的21个关节点，支持手势识别 <!-- verified: 2026-12-29 -->
- [agent-protocol](https://github.com/openJiuwen-ai/agent-protocol) - 用 ArkTS 创建、签发和验证 A4P 支付意图，记录授权范围内的订单执行状态 <!-- verified: 2026-12-29 -->

## 日志与性能监测

- [ohos_logback](https://atomgit.com/CPF-ApplicationTPC/ohos_logback) - Logback 日志框架适配版，支持分级、轮转和异步输出

- [ohos_sentry](https://atomgit.com/CPF-ApplicationTPC/ohos_sentry) - Sentry 异常与性能监控 SDK 的鸿蒙适配版
- [ohos_xHook](https://atomgit.com/CPF-ApplicationTPC/ohos_xHook) - 为鸿蒙原生模块封装 xHook，在本应用中登记并观察共享库的函数调用 <!-- verified: 2026-12-29 -->

## 设备

- [ohos_usb_serial](https://atomgit.com/CPF-ApplicationTPC/ohos_usb_serial) - USB 串口通信库，支持设备枚举、参数配置和数据收发
- [CharonChui_CyberLink4](https://atomgit.com/hxa-atpc/CharonChui_CyberLink4) - 为局域网多媒体设备提供发现和控制接口 <!-- verified: 2026-12-29 -->
- [update_update_app](https://atomgit.com/openharmony/update_update_app) - 为 OpenHarmony 系统更新客户端提供版本查询、升级信息与自动更新设置 <!-- verified: 2026-12-29 -->
- [applications_startup_guide](https://atomgit.com/openharmony/applications_startup_guide) - 根据设备迁移场景和联网状态决定首次开机时是否展示 WLAN 设置页 <!-- verified: 2026-12-29 -->
- [systemabilitymgr_samgr](https://atomgit.com/ohos-oneconnect/systemabilitymgr_samgr) - 管理系统服务的注册、查询、启动与按需加载 <!-- verified: 2026-12-29 -->

## 事件总线

- [ohos_live_event_bus](https://atomgit.com/CPF-ApplicationTPC/ohos_live_event_bus) - 进程内事件总线，支持发布订阅、粘性事件与线程切换
- [hehonghui_EventBus](https://atomgit.com/hxa-atpc/hehonghui_EventBus) - 在 ArkTS 组件之间分发事件，支持订阅、取消订阅和粘性事件，减少页面间的直接依赖 <!-- verified: 2026-12-29 -->
- [ohos_mbassador](https://atomgit.com/CPF-ApplicationTPC/ohos_mbassador) - 为鸿蒙应用提供事件发布与订阅，支持同步或异步派发、事件过滤和监听器优先级设置 <!-- verified: 2026-12-29 -->

## 思维导图

- [ohos_mind-elixir-core](https://atomgit.com/CPF-ApplicationTPC/ohos_mind-elixir-core) - MindElixir 思维导图核心库，提供节点编辑、拖拽和导出能力

## 搜索引擎

- [flexsearch-ohos](https://atomgit.com/CPF-ApplicationTPC/flexsearch-ohos) - FlexSearch 全文搜索引擎适配版，支持模糊与前缀搜索

## 邮件

- [ohos_mail](https://atomgit.com/CPF-ApplicationTPC/ohos_mail) - SMTP/IMAP 邮件收发库，支持 HTML、附件与 SSL/TLS

## 文本与文档

- [ohos_HtmlSpanner](https://atomgit.com/CPF-ApplicationTPC/ohos_HtmlSpanner) - 将 HTML 转为可显示的富文本，并自定义标签样式 <!-- verified: 2026-12-29 -->
- [ohos_json2md](https://atomgit.com/CPF-ApplicationTPC/ohos_json2md) - 将结构化 JSON 数据转换为 Markdown 文本 <!-- verified: 2026-12-29 -->
- [square_phrase](https://atomgit.com/hxa-atpc/square_phrase) - 按名称替换文本模板中的占位符，生成本地化文案 <!-- verified: 2026-12-29 -->
- [ofdrw_ofdrw](https://atomgit.com/hxa-atpc/ofdrw_ofdrw) - 读取和处理 OFD 格式的版式文档 <!-- verified: 2026-12-29 -->
- [Manabu-GT_ExpandableTextView](https://atomgit.com/hxa-atpc/Manabu-GT_ExpandableTextView) - 限制初始文本行数，允许用户展开和收起长文 <!-- verified: 2026-12-29 -->
- [MZCretin_ExpandableTextView](https://atomgit.com/hxa-atpc/MZCretin_ExpandableTextView) - 在动态和评论中按需展开带格式的长文本 <!-- verified: 2026-12-29 -->
- [amplafi_htmlcleaner](https://atomgit.com/hxa-atpc/amplafi_htmlcleaner) - 解析 清理格式不规范的 HTML，生成可遍历的节点树，供内容提取和结构转换使用 <!-- verified: 2026-12-29 -->
- [ohos-autofittextview](https://atomgit.com/CPF-ApplicationTPC/ohos-autofittextview) - 根据可用宽度和文本内容调整字号，减少长标题或动态数值在固定区域内被截断的情况 <!-- verified: 2026-12-29 -->
- [juniversalchardet](https://atomgit.com/CPF-ApplicationTPC/juniversalchardet) - 识别字节数据的字符编码，帮助鸿蒙应用在导入外部文本时选择合适的解码方式 <!-- verified: 2026-12-29 -->
- [pinyin4js](https://atomgit.com/CPF-ApplicationTPC/pinyin4js) - 把汉字转换为拼音，为鸿蒙应用的中文搜索、联系人排序和索引生成提供基础能力 <!-- verified: 2026-12-29 -->
- [VCard](https://atomgit.com/CPF-ApplicationTPC/VCard) - 解析和生成 vCard 名片数据，便于在鸿蒙设备上导入、导出和共享联系人信息 <!-- verified: 2026-12-29 -->
- [ohos_exceljs](https://atomgit.com/openharmony-sig/ohos_exceljs) - 在鸿蒙应用内读写 XLSX 工作簿，支持修改工作表、单元格内容、样式和文档属性 <!-- verified: 2026-12-29 -->
- [CQEditor](https://atomgit.com/nutpi/CQEditor) - 支持在鸿蒙应用内编辑富文本 <!-- verified: 2026-12-29 -->
- [lv-markdown-in](https://gitee.com/luvi/lv-markdown-in) - 在OpenHarmony和HarmonyOS中原生渲染Markdown <!-- verified: 2026-12-29 -->
- [WengzhouVela-AnOpenSourceNovelEditorAndManager](https://github.com/KingPennymore/WengzhouVela-AnOpenSourceNovelEditorAndManager) - 提供小说章节管理、文件编辑、插件与GitHub同步功能 <!-- verified: 2026-12-29 -->
- [Koma](https://github.com/honjow/Koma) - 在鸿蒙设备上浏览和阅读多个来源的漫画 <!-- verified: 2026-12-29 -->

## 日期与选择器

- [ohos_CountdownView](https://atomgit.com/CPF-ApplicationTPC/ohos_CountdownView) - 以可配置样式显示倒计时，动态更新剩余时间 <!-- verified: 2026-12-29 -->
- [ohos_ambilwarna](https://atomgit.com/CPF-ApplicationTPC/ohos_ambilwarna) - 通过可配置调色盘选择颜色并返回颜色值 <!-- verified: 2026-12-29 -->
- [ohos_ical4j](https://atomgit.com/CPF-ApplicationTPC/ohos_ical4j) - 解析和生成符合 iCalendar 规范的日历与事件信息 <!-- verified: 2026-12-29 -->
- [attenzione-ColorPickerPreference](https://atomgit.com/hxa-atpc/attenzione-ColorPickerPreference) - 用 HSV 调色、透明度与十六进制输入配置颜色偏好 <!-- verified: 2026-12-29 -->
- [jjobes_SlideDateTimePicker](https://atomgit.com/hxa-atpc/jjobes_SlideDateTimePicker) - 在日期与时间两个页面中完成日期时间选择 <!-- verified: 2026-12-29 -->
- [vikramkakkar_SublimePicker](https://atomgit.com/hxa-atpc/vikramkakkar_SublimePicker) - 设置日期、时间与重复规则，适用于周期性提醒 <!-- verified: 2026-12-29 -->
- [venshine_WheelView](https://atomgit.com/hxa-atpc/venshine_WheelView) - 通过 ArkUI 滚轮和 ArkTS 控制器切换选项 <!-- verified: 2026-12-29 -->
- [RangeSeekBar](https://atomgit.com/hxa-atpc/RangeSeekBar) - 通过滑块选择单值或数值区间，供价格筛选、进度调节等场景使用 <!-- verified: 2026-12-29 -->
- [ohos-PickerView](https://atomgit.com/CPF-ApplicationTPC/ohos-PickerView) - 在选项或时间选择场景中使用滚轮交互，减少用户手工输入和格式校验 <!-- verified: 2026-12-29 -->
- [WheelPicker_bak](https://atomgit.com/CPF-ApplicationTPC/WheelPicker_bak) - 提供可自定义样式的滚轮选择器，支持时间选择和省市区多级联动 <!-- verified: 2026-12-29 -->

## 进度与加载

- [ohos_process-button](https://atomgit.com/CPF-ApplicationTPC/ohos_process-button) - 将任务进度和操作状态显示在按钮上 <!-- verified: 2026-12-29 -->
- [DevLight-Mobile-Agency_ArcProgressStackView](https://atomgit.com/hxa-atpc/DevLight-Mobile-Agency_ArcProgressStackView) - 用多段同心弧显示各项任务的完成比例 <!-- verified: 2026-12-29 -->
- [jenly1314_ArcSeekBar](https://atomgit.com/hxa-atpc/jenly1314_ArcSeekBar) - 沿弧形轨迹拖动滑块，选择数值并更新进度 <!-- verified: 2026-12-29 -->
- [jamesnguyenhub_mkloader](https://atomgit.com/hxa-atpc/jamesnguyenhub_mkloader) - 以可替换的动画组件显示等待与加载状态 <!-- verified: 2026-12-29 -->
- [skydoves_Veil](https://atomgit.com/hxa-atpc/skydoves_Veil) - 在内容到达前以骨架屏显示预期布局 <!-- verified: 2026-12-29 -->
- [daimajia_NumberProgressBar](https://atomgit.com/hxa-atpc/daimajia_NumberProgressBar) - 在水平进度条中显示当前数值及进度文字 <!-- verified: 2026-12-29 -->
- [rahatarmanahmed_CircularProgressView](https://atomgit.com/hxa-atpc/rahatarmanahmed_CircularProgressView) - 用 Canvas 绘制圆弧，支持已知与未知时长的任务进度 <!-- verified: 2026-12-29 -->
- [ohos_material_progress_bar](https://atomgit.com/CPF-ApplicationTPC/ohos_material_progress_bar) - 为鸿蒙应用提供线性与环形进度指示，便于展示后台操作的执行状态 <!-- verified: 2026-12-29 -->

## 导航与分页

- [ohos_PagerSlidingTabStrip](https://atomgit.com/CPF-ApplicationTPC/ohos_PagerSlidingTabStrip) - 让顶部标签和分页内容联动，并跟随滑动更新选中位置 <!-- verified: 2026-12-29 -->
- [RecyclerViewPager](https://atomgit.com/CPF-ApplicationTPC/RecyclerViewPager) - 将列表内容按页定位，支持自定义切页效果 <!-- verified: 2026-12-29 -->
- [zaaach_TransformersLayout](https://atomgit.com/hxa-atpc/zaaach_TransformersLayout) - 以可翻动的网格展示应用功能入口，联动位置指示器 <!-- verified: 2026-12-29 -->
- [nanchen2251_WaveSideBar](https://atomgit.com/hxa-atpc/nanchen2251_WaveSideBar) - 用字母索引、波浪侧边栏和搜索框定位联系人 <!-- verified: 2026-12-29 -->
- [yewei02538_ColorTrackTabLayout](https://atomgit.com/hxa-atpc/yewei02538_ColorTrackTabLayout) - 随分页滑动进度连续改变标签文字颜色 <!-- verified: 2026-12-29 -->
- [PureWriter_FullDraggableDrawer](https://atomgit.com/hxa-atpc/PureWriter_FullDraggableDrawer) - 支持从页面内容区域拖动侧边抽屉，控制展开与锁定状态 <!-- verified: 2026-12-29 -->
- [qstumn_VerticalTabLayout](https://atomgit.com/hxa-atpc/qstumn_VerticalTabLayout) - 以纵向标签栏组织多组可切换的内容 <!-- verified: 2026-12-29 -->
- [ManuelPeinado_FadingActionBar](https://atomgit.com/hxa-atpc/ManuelPeinado_FadingActionBar) - 根据内容滚动距离逐渐改变标题栏透明度 <!-- verified: 2026-12-29 -->
- [romandanylyk_PageIndicatorView](https://atomgit.com/hxa-atpc/romandanylyk_PageIndicatorView) - 跟随分页或轮播内容显示当前位置 <!-- verified: 2026-12-29 -->
- [viewpagerindicator](https://atomgit.com/hxa-atpc/viewpagerindicator) - 根据外部传入的页数与滚动进度绘制页面指示器 <!-- verified: 2026-12-29 -->
- [Jude95_SwipeBackHelper](https://atomgit.com/hxa-atpc/Jude95_SwipeBackHelper) - 在页面边缘识别侧滑返回手势，可按固定宽度或页面宽度比例设置触发区域 <!-- verified: 2026-12-29 -->
- [Andy671_Dachshund-Tab-Layout](https://atomgit.com/hxa-atpc/Andy671_Dachshund-Tab-Layout) - 联动标签点击与页面横向滑动，在分页切换时同步更新选中标签及指示器 <!-- verified: 2026-12-29 -->
- [ohos_circle_indicator](https://atomgit.com/CPF-ApplicationTPC/ohos_circle_indicator) - 配合轮播组件显示当前页和总页数，以圆点位置及样式变化提示翻页进度 <!-- verified: 2026-12-29 -->
- [CYLTabBarController](https://github.com/ChenYilong/CYLTabBarController) - 在 ArkUI 底部标签栏组合操作按钮和角标，随页面切换更新选中图标 <!-- verified: 2026-12-29 -->

## 数据解析与序列化

- [ohos_avroc](https://atomgit.com/CPF-ApplicationTPC/ohos_avroc) - 从 ArkTS 调用 Avro C 接口，按模式编码和读取数据 <!-- verified: 2026-12-29 -->
- [dd-plist](https://atomgit.com/CPF-ApplicationTPC/dd-plist) - 读取与生成属性列表文件，在应用间交换结构化配置 <!-- verified: 2026-12-29 -->
- [protobuf](https://atomgit.com/CPF-ApplicationTPC/protobuf) - 通过 Protocol Buffers 消息定义编解码结构化数据 <!-- verified: 2026-12-29 -->
- [opencsv](https://atomgit.com/CPF-ApplicationTPC/opencsv) - 读写 CSV 表格，处理分隔符、字段引用与记录转换 <!-- verified: 2026-12-29 -->
- [kaitai-io_kaitai_struct_runtime](https://atomgit.com/hxa-atpc/kaitai-io_kaitai_struct_runtime) - 为 Kaitai Struct 生成的解析器提供二进制流读取接口 <!-- verified: 2026-12-29 -->
- [ohos_aisparser](https://atomgit.com/CPF-ApplicationTPC/ohos_aisparser) - 解析船舶自动识别系统的 AIS 报文，处理六位编码、符号转换和时间字段 <!-- verified: 2026-12-29 -->
