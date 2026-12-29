# 08 · 热门安卓库鸿蒙替代方案

安卓开源热门常用库鸿蒙替代方案合集

## 数据

- [moshi](https://github.com/square/moshi)：支持 JSON 解析和对象序列化。<br>
  替代方案：[ArkTS · @ohos.util.json](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/js-apis-json)，可用 ArkTS 解析和生成 JSON，原注解需改写，并核对长整数精度。

- [DBFlow](https://github.com/agrosner/DBFlow)：将实体映射到数据库表，简化关联查询。<br>
  替代方案：[ohos_dataorm](https://atomgit.com/CPF-ApplicationTPC/ohos_dataorm)，可用实体映射完成增删改查，需迁移原注解和历史数据，并验证升级失败时能回滚。

- [objectbox-java](https://github.com/objectbox/objectbox-java)：通过实体映射读写本地对象，旧数据需单独迁移。<br>
  替代方案：[ohos_dataorm](https://atomgit.com/CPF-ApplicationTPC/ohos_dataorm)，可用关联表保存对象，原数据文件不能直接读，需先导出再导入并核对关联关系。

- [sugar](https://github.com/chennaione/sugar)：封装实体的增删查操作，支持批量事务写入。<br>
  替代方案：[ohos_dataorm](https://atomgit.com/CPF-ApplicationTPC/ohos_dataorm)，可将实体读写改为统一的数据访问接口，迁移时需保留原主键和外键关系。

- [libaums](https://github.com/magnusja/libaums)：通过 USB 接口访问外设，存储协议需另行适配。<br>
  替代方案：[Basic Services Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/js-apis-usbmanager)，可连接 USB 设备，读盘需系统挂载或另行实现存储协议和文件系统解析。

## 工具与基础库

- [JetpackMvvm](https://github.com/hegaojian/JetpackMvvm)：观察视图模型的属性变化，自动更新界面。<br>
  替代方案：[ArkUI · @ObservedV2 / @Trace](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-new-observedv2-and-trace)，字段变化可触发界面刷新，需重写数据订阅和协程管理。

- [MVPArms](https://github.com/JessYanCoding/MVPArms)：将展示层的输出转为可观察的页面状态。<br>
  替代方案：[ArkUI · 状态管理](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-state-management-overview)，ArkUI 可根据状态更新页面，保留 MVP 架构时需重写视图接口和解绑逻辑。

- [AgentWeb](https://github.com/Justson/AgentWeb)：统一管理网页加载进度、错误提示和返回操作。<br>
  替代方案：[@pura/harmony-web](https://gitee.com/tongyuyan/harmony-utils)，可统一管理网页加载和回退，文件选择与 JS 桥需另行适配并限制可信来源。

- [ShortcutBadger](https://github.com/leolin310148/ShortcutBadger)：通过系统通知更新桌面应用图标的未读数。<br>
  替代方案：[Notification Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/notification-badge)，可通过系统通知更新桌面角标，启动时需与应用内未读数同步。

- [mosby](https://github.com/sockeqwe/mosby)：统一管理页面的加载、空结果和错误状态。<br>
  替代方案：[@hadss/state_store](https://atomgit.com/openharmony-sig/state_store)，可集中维护页面状态，需重写展示层生命周期逻辑，防止重入时重复请求。

- [android-job](https://github.com/Evernote/android-job)：按网络和充电条件调度后台任务。<br>
  替代方案：[Background Tasks Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/js-apis-resourceschedule-workscheduler)，系统可按网络和充电条件调度任务，执行时间不固定，重启后需按任务标识去重。

- [icepick](https://github.com/frankiesardo/icepick)：共享页面状态，配合应用恢复机制还原表单。<br>
  替代方案：[@hadss/state_store](https://atomgit.com/openharmony-sig/state_store)，状态仓库可共享页面数据，进程退出后恢复草稿需另存非敏感字段。

- [android-priority-jobqueue](https://github.com/path/android-priority-jobqueue)：按依赖关系执行后台任务，优先级由业务队列管理。<br>
  替代方案：[xuexiangjys_XTask](https://atomgit.com/hxa-atpc/xuexiangjys_XTask)，可用任务链安排执行顺序，退出进程后若要续跑，需保存任务并接入系统调度。

- [FinestWebView-Android](https://github.com/TheFinestArtist/FinestWebView-Android)：为网页提供统一的浏览工具栏和历史回退功能。<br>
  替代方案：[@pura/harmony-web](https://gitee.com/tongyuyan/harmony-utils)，可加载网页并优先回退浏览历史，需另配文件传输策略并限制原生接口访问。

- [AppUpdater](https://github.com/javiersantos/AppUpdater)：通过应用市场检查更新并下载安装新版本。<br>
  替代方案：[AppGallery Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/store-updatemanager)，应用市场可检查并发起升级，非市场渠道安装的应用需另设可信更新方式。

- [android-startup](https://github.com/idisfkj/android-startup)：将可延后的应用初始化任务按依赖顺序执行。<br>
  替代方案：[xuexiangjys_XTask](https://atomgit.com/hxa-atpc/xuexiangjys_XTask)，可按依赖编排初始化步骤，需区分首屏必需任务和延后任务，并排除循环依赖。

- [MVICore](https://github.com/badoo/MVICore)：将用户操作转为单向状态更新，供多页面共享。<br>
  替代方案：[@hadss/state_store](https://atomgit.com/openharmony-sig/state_store)，可按字段订阅状态变化，中间件和一次性事件需自行实现。

- [toothpick](https://github.com/stephanenicolas/toothpick)：注册并注入依赖，按作用域管理对象生命周期。<br>
  替代方案：[@chenjz/arkdi](https://atomgit.com/chenjz0369/arkdi)，可用单例和工厂重建依赖关系，需排查循环依赖并在退出页面时释放实例。

## 日志与性能

- [leakcanary](https://github.com/square/leakcanary)：追踪页面销毁后的对象引用，定位内存泄漏。<br>
  替代方案：[@duke/leak-canary](https://gitee.com/Duke_Bit/leak-canary)，可追踪页面销毁后仍被引用的对象，需检查监听器和定时器是否已释放。

- [hugo](https://github.com/JakeWharton/hugo)：在系统时间线上标记并测量方法耗时。<br>
  替代方案：[Performance Analysis Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/hitracemeter-guidelines-arkts)，可配对记录方法起止时间，异步调用需跟踪到任务实际完成。

- [AndroidPerformanceMonitor](https://github.com/markzhai/AndroidPerformanceMonitor)：订阅主线程超时事件，排查界面卡顿。<br>
  替代方案：[Performance Analysis Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/hiappevent-watcher-mainthreadjank-events-arkts)，可监听主线程超时事件，未达阈值的短时卡顿需结合帧率排查。

- [pidcat](https://github.com/JakeWharton/pidcat)：用 HiLog 按进程和标签筛选应用日志。<br>
  替代方案：[Performance Analysis Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/js-apis-hilog)，可按日志标签和进程筛选，原过滤规则需重写，进程重启后需更新进程号。

- [ArgusAPM](https://github.com/Qihoo360/ArgusAPM)：关联页面操作与异常堆栈，追踪应用错误。<br>
  替代方案：[ohos_sentry](https://atomgit.com/CPF-ApplicationTPC/ohos_sentry)，可关联异常堆栈与页面操作，性能指标和采样策略需另配，并核对上报授权。

- [MethodTraceMan](https://github.com/zhengcx/MethodTraceMan)：标记方法执行区间，关联异步任务的起止时间。<br>
  替代方案：[Performance Analysis Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/hitracemeter-guidelines-arkts)，可追踪同步和异步方法耗时，原自动插桩需重新配置，异常退出时也要结束跟踪。

- [LoggingInterceptor](https://github.com/ihsanbal/LoggingInterceptor)：查看网络请求链，记录响应耗时和状态码。<br>
  替代方案：[leavesCZY_Monitor](https://atomgit.com/hxa-atpc/leavesCZY_Monitor)，可记录网络请求和响应，需重写拦截器并过滤凭据信息。

## UI 组件

- [BaseRecyclerViewAdapterHelper](https://github.com/CymChad/BaseRecyclerViewAdapterHelper)：按数据类型选择列表组件，支持多种条目布局。<br>
  替代方案：[HpWens_BaseRecyclerAdapter](https://atomgit.com/hxa-atpc/HpWens_BaseRecyclerAdapter)，适配器可按数据类型加载不同卡片，分页、空态和多选需分别管理。

- [material-components-android](https://github.com/material-components/material-components-android)：复用 Material 风格的界面控件。<br>
  替代方案：[MaterialDesignLibrary](https://atomgit.com/hxa-atpc/MaterialDesignLibrary)，可复用同类控件，安卓主题需按颜色、字号和圆角逐项迁移。

- [QMUI_Android](https://github.com/Tencent/QMUI_Android)：统一表单、列表和弹窗的界面风格。<br>
  替代方案：[IBest-UI](https://atomgit.com/ibestservices/ibest-ui)，可复用表单、列表和弹层，原有主题与导航规则需重建。

- [AVLoadingIndicatorView](https://github.com/HarlonWang/AVLoadingIndicatorView)：根据加载状态显示或隐藏等待动画。<br>
  替代方案：[ohos_SpinKit](https://atomgit.com/CPF-ApplicationTPC/ohos_SpinKit)，可复用旋转、脉冲等加载动画，切到后台或加载失败时需停止播放。

- [accompanist](https://github.com/google/accompanist)：实现横向翻页，并同步更新页码和标签。<br>
  替代方案：[UltraViewPager](https://atomgit.com/hxa-atpc/UltraViewPager)，可复用滑页、页码和轮播功能，权限与系统栏等扩展需单独适配。

- [litho](https://github.com/meta/litho)：复用滚动组件，减少长列表的重复渲染。<br>
  替代方案：[@hadss/scroll_components](https://atomgit.com/openharmony-sig/scroll_components)，列表支持按需加载和局部刷新，原有布局需改写为 ArkUI 组件。

- [BoomMenu](https://github.com/Nightonke/BoomMenu)：点击悬浮按钮，沿圆弧展开多个操作选项。<br>
  替代方案：[CircularFloatingActionMenu](https://atomgit.com/hxa-atpc/CircularFloatingActionMenu)，圆形菜单支持展开和收起，原有爆炸轨迹和图标变形需另做动画。

- [Android-Iconics](https://github.com/mikepenz/Android-Iconics)：将图标名称映射为字体字形，统一显示图标。<br>
  替代方案：[iconify](https://atomgit.com/hxa-atpc/iconify)，可按图标键显示字体字形，需核对字体授权，并为缺失字形准备矢量图。

- [XUI](https://github.com/xuexiangjys/XUI)：复用表单和常用控件，统一页面主题。<br>
  替代方案：[IBest-UI](https://atomgit.com/ibestservices/ibest-ui)，可统一输入框、提示和弹窗样式，原 XML 配置需转为组件属性和事件。

- [MaterialDateTimePicker](https://github.com/wdullaer/MaterialDateTimePicker)：滑动选择日期和时间，合并为一个时间值。<br>
  替代方案：[jjobes_SlideDateTimePicker](https://atomgit.com/hxa-atpc/jjobes_SlideDateTimePicker)，选择器可同时处理日期和时间，需统一格式并验证闰日、跨年和时区切换。

- [BackgroundLibrary](https://github.com/JavaNoober/BackgroundLibrary)：组合圆角、描边和渐变，复用控件背景样式。<br>
  替代方案：[LiangLuDev_DevShapeUtils](https://atomgit.com/hxa-atpc/LiangLuDev_DevShapeUtils)，可组合填色、描边和圆角，原安卓背景需拆为正常、按下和禁用等状态。

- [AndroidViewHover](https://github.com/daimajia/AndroidViewHover)：在目标卡片旁弹出操作菜单。<br>
  替代方案：[kakajika_RelativePopupWindow](https://atomgit.com/hxa-atpc/kakajika_RelativePopupWindow)，弹窗可跟随目标卡片定位，背景变暗、高亮和关闭后的焦点恢复需单独处理。

- [FabulousFilter](https://github.com/Krupen/FabulousFilter)：组合多组筛选条件，确认后刷新列表。<br>
  替代方案：[ltym2016_FilterTabView](https://atomgit.com/hxa-atpc/ltym2016_FilterTabView)，筛选栏支持分组选择，取消时需恢复原有条件，按钮展开特效需另做。

- [android-menudrawer](https://github.com/SimonVT/android-menudrawer)：支持拖动打开或收起侧边抽屉菜单。<br>
  替代方案：[PureWriter_FullDraggableDrawer](https://atomgit.com/hxa-atpc/PureWriter_FullDraggableDrawer)，抽屉支持跟手拖动，需区分边缘手势和列表横滑，并适配大屏并排布局。

- [paper-onboarding-android](https://github.com/Ramotion/paper-onboarding-android)：用分页引导展示首次使用步骤，支持跳过。<br>
  替代方案：[AppIntro_AppIntro](https://atomgit.com/hxa-atpc/AppIntro_AppIntro)，引导组件支持分页、跳过和完成，纸张揭开效果需另做，完成状态需保存。

- [PlaceHolderView](https://github.com/janishar/PlaceHolderView)：在同一滚动容器内组合列表和网格布局。<br>
  替代方案：[ohos_vlayout](https://atomgit.com/CPF-ApplicationTPC/ohos_vlayout)，可在同一列表组合卡片和网格，原注解绑定需改为显式传参和事件回调。

- [android-about-page](https://github.com/medyo/android-about-page)：用列表项展示应用版本、用户协议和联系方式。<br>
  替代方案：[ArkUI · ComposeListItem](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ohos-arkui-advanced-composelistitem)，列表项可展示版本、协议和跳转入口，版本需从当前应用读取，外链需校验。

- [FancyShowCaseView](https://github.com/faruktoptas/FancyShowCaseView)：高亮目标控件，分步引导用户操作。<br>
  替代方案：[ohos_highlightguide](https://atomgit.com/CPF-ApplicationTPC/ohos_highlightguide)，可按控件位置展示高亮引导，需等布局完成后取坐标，窗口变化时重新定位。

- [Android-SlideExpandableListView](https://github.com/tjerkw/Android-SlideExpandableListView)：展开或收起分组列表，并在刷新后恢复展开状态。<br>
  替代方案：[zaihuishou_ExpandableRecyclerview](https://atomgit.com/hxa-atpc/zaihuishou_ExpandableRecyclerview)，可按分组展开和折叠子项，需用分组标识保存状态，避免复用时显示错位。

- [SpringView](https://github.com/liaoinstan/SpringView)：分别处理下拉刷新和上拉加载，支持自定义提示。<br>
  替代方案：[ohos_pull_to_refresh](https://atomgit.com/CPF-ApplicationTPC/ohos_pull_to_refresh)，可分别绑定刷新和加载回调，需调整释放阈值，避免重复拖动触发并发请求。

- [WaveSwipeRefreshLayout](https://github.com/recruit-lifestyle/WaveSwipeRefreshLayout)：根据下拉距离调整刷新头的波浪效果。<br>
  替代方案：[bingoogolapple_BGARefreshLayout](https://atomgit.com/hxa-atpc/bingoogolapple_BGARefreshLayout)，可复用下拉和刷新状态，波浪效果需自行绘制，失败时也要收起刷新头。

- [paris](https://github.com/airbnb/paris)：复用背景样式，统一控件字体和尺寸。<br>
  替代方案：[LiangLuDev_DevShapeUtils](https://atomgit.com/hxa-atpc/LiangLuDev_DevShapeUtils)，可复用圆角、描边等样式，安卓样式继承和注解生成的代码需改写。

- [ColorPickerView](https://github.com/skydoves/ColorPickerView)：通过 HSV 取色器调节颜色和透明度。<br>
  替代方案：[martin-stone_hsv-alpha-color-picker](https://atomgit.com/hxa-atpc/martin-stone_hsv-alpha-color-picker)，可实时预览颜色和透明度，回传色值时需统一 ARGB 与 RGBA 的通道顺序。

- [NotBoringActionBar](https://github.com/flavienlaurent/NotBoringActionBar)：随页面滚动折叠长标题并调整封面透明度。<br>
  替代方案：[opacapp_multiline-collapsingtoolbar](https://atomgit.com/hxa-atpc/opacapp_multiline-collapsingtoolbar)，工具栏支持折叠长标题，需处理嵌套滚动和安全区，避免遮挡返回按钮。

- [XRefreshView](https://github.com/huxq17/XRefreshView)：在同一列表中支持下拉刷新和上拉分页。<br>
  替代方案：[ohos_pull_to_refresh](https://atomgit.com/CPF-ApplicationTPC/ohos_pull_to_refresh)，可统一处理刷新和分页，刷新后需重置游标并忽略旧响应，防止重复追加。

- [ElasticDownload](https://github.com/Tibolte/ElasticDownload)：用波浪动画显示实际下载进度。<br>
  替代方案：[WaveLoadingView](https://atomgit.com/hxa-atpc/WaveLoadingView)，可按下载百分比更新动画，绳索弹性效果需另绘，校验完成后再显示成功。

- [material-sheet-fab](https://github.com/gowong/material-sheet-fab)：让悬浮按钮平滑展开为操作面板。<br>
  替代方案：[konifar_fab-transformation](https://atomgit.com/hxa-atpc/konifar_fab-transformation)，可复用悬浮按钮展开为面板的动画，关闭后需恢复按钮焦点和点击状态。

- [CompactCalendarView](https://github.com/SundeepK/CompactCalendarView)：在月历中标记日程，点击日期查看详情。<br>
  替代方案：[CalendarView](https://atomgit.com/hxa-atpc/CalendarView)，月历可按日期标记日程，需统一时区和每周起始日，切月后更新高亮。

- [AnimatedBottomBar](https://github.com/Droppers/AnimatedBottomBar)：联动底栏选中动画和页面滑动。<br>
  替代方案：[NavigationTabBar](https://atomgit.com/hxa-atpc/NavigationTabBar)，底栏支持标签切换动画，外部跳转时需同步选中项并避免重复触发回调。

- [android-edittext-validator](https://github.com/vekexasia/android-edittext-validator)：按字段校验表单输入，并定位首个错误。<br>
  替代方案：[AwesomeValidation](https://atomgit.com/hxa-atpc/AwesomeValidation)，可组合字段校验规则并统一报错，远程校验需忽略过期结果。

- [MeowBottomNavigation](https://github.com/oneHamidreza/MeowBottomNavigation)：通过底部导航切换页面，弧形背景需自行绘制。<br>
  替代方案：[BottomBar](https://atomgit.com/hxa-atpc/BottomBar)，底栏可管理标签和导航，凹槽曲线与弹跳动画需自绘。

- [anvil](https://github.com/anvil-ui/anvil)：用声明式组件构建界面，让状态变化驱动更新。<br>
  替代方案：[ArkUI · 状态管理](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-state-management-overview)，可用可观察状态驱动界面刷新，需将直接操作控件的代码改为更新状态。

- [fluid-slider-android](https://github.com/Ramotion/fluid-slider-android)：拖动滑块时，用气泡实时显示当前值。<br>
  替代方案：[BubbleSeekBar](https://atomgit.com/hxa-atpc/BubbleSeekBar)，滑块可用气泡显示当前值，需调整两端的气泡位置以免越界。

- [Android-ParallaxHeaderViewPager](https://github.com/kmshack/Android-ParallaxHeaderViewPager)：切换分页时保留各页滚动位置和头图视差。<br>
  替代方案：[AKParallax](https://atomgit.com/hxa-atpc/AKParallax)，头图可随滚动缩放并产生视差，需按页保存滚动位置以免切页时跳动。

- [android-flat-button](https://github.com/hoang8f/android-flat-button)：组合图标与文字，自定义按钮的交互样式。<br>
  替代方案：[medyo_fancybuttons](https://atomgit.com/hxa-atpc/medyo_fancybuttons)，可组合图标、文字和按钮背景，禁用状态还需提供颜色以外的提示。

- [android-satellite-menu](https://github.com/siyamed/android-satellite-menu)：按屏幕可用空间调整悬浮菜单的展开角度。<br>
  替代方案：[CircularFloatingActionMenu](https://atomgit.com/hxa-atpc/CircularFloatingActionMenu)，子按钮可沿圆弧展开，靠近屏幕边缘时需调整展开方向。

- [ArcMenu](https://github.com/daCapricorn/ArcMenu)：沿圆弧排列菜单项，并为各项绑定操作。<br>
  替代方案：[FilterMenu](https://atomgit.com/hxa-atpc/FilterMenu)，可配置弧形菜单和点击动作，需按可用空间调整展开角度和半径。

- [material-daterange-picker](https://github.com/heysupratim/material-daterange-picker)：选择起止日期并高亮整个日期区间。<br>
  替代方案：[CalendarDateRangePicker](https://atomgit.com/hxa-atpc/CalendarDateRangePicker)，可选择并高亮日期范围，需统一起止日的计入规则并验证跨月选择。

- [GoogleProgressBar](https://github.com/jpardogo/GoogleProgressBar)：在等待时长未知时显示循环加载动画。<br>
  替代方案：[ohos_SpinKit](https://atomgit.com/CPF-ApplicationTPC/ohos_SpinKit)，可用循环动画表示进度未知的等待过程，超时后需停止动画并提供重试。

- [Android-SwipeToDismiss](https://github.com/romannurik/Android-SwipeToDismiss)：侧滑列表项显示删除入口，整行划走需另加手势。<br>
  替代方案：[ohos_SwipeMenuListView](https://atomgit.com/CPF-ApplicationTPC/ohos_SwipeMenuListView)，可侧滑显示删除按钮，删除失败时需将条目恢复到原位置。

- [android-square-progressbar](https://github.com/mrwonderman/android-square-progressbar)：沿矩形边框绘制任务进度。<br>
  替代方案：[ArkUI · CanvasRenderingContext2D](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/ts-canvasrenderingcontext2d)，可按进度描绘矩形四边，计算路径长度时需计入圆角以保持连贯。

- [ReadableBottomBar](https://github.com/iammert/ReadableBottomBar)：选中底栏标签时展开文字，其余标签仅显示图标。<br>
  替代方案：[BottomBar](https://atomgit.com/hxa-atpc/BottomBar)，可管理底栏标签和选中项，需为长标题预留宽度以免按钮移位。

- [Graywater](https://github.com/tumblr/Graywater)：将复合数据拆成可独立更新的列表区段。<br>
  替代方案：[ohos_vlayout](https://atomgit.com/CPF-ApplicationTPC/ohos_vlayout)，可分区展示横幅、网格和列表，区段增减后需更新条目位置映射。

- [GlassActionBar](https://github.com/ManuelPeinado/GlassActionBar)：随滚动调整标题栏透明度，背景模糊需另行实现。<br>
  替代方案：[ManuelPeinado_FadingActionBar](https://atomgit.com/hxa-atpc/ManuelPeinado_FadingActionBar)，标题栏可随滚动渐变，背景取色需另做并保证文字清晰。

- [Renderers](https://github.com/pedrovgs/Renderers)：按列表数据类型匹配对应的渲染组件。<br>
  替代方案：[RendererRecyclerViewAdapter](https://atomgit.com/hxa-atpc/RendererRecyclerViewAdapter)，可按数据类型选择布局，需为未知类型提供默认布局并用唯一标识跟踪条目。

- [android-gesture-detectors](https://github.com/Almeros/android-gesture-detectors)：组合多指手势，控制各手势同时或互斥触发。<br>
  替代方案：[ArkUI · 组合手势](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/arkts-gesture-events-combined-gestures)，可组合缩放、拖动和旋转手势，切换手势时需保留中心点和累计角度。

- [ZoomLayout](https://github.com/natario1/ZoomLayout)：支持图片缩放、平移和越界回弹。<br>
  替代方案：[hsmnzaydn_image-zoom-view](https://atomgit.com/hxa-atpc/hsmnzaydn_image-zoom-view)，支持双指缩放、拖动和复位，需避免与外层列表同时响应手势。

- [SwipeSelector](https://github.com/roughike/SwipeSelector)：同步分段按钮的单选状态与左右滑动分页。<br>
  替代方案：[ceryle_SegmentedButton](https://atomgit.com/hxa-atpc/ceryle_SegmentedButton)，可用单选按钮切换内容，指示器跟随拖动的动画需另写。

- [Android-MonthCalendarWidget](https://github.com/romannurik/Android-MonthCalendarWidget)：在应用内展示月历和日期标记。<br>
  替代方案：[Applandeo_Material-Calendar-View](https://atomgit.com/hxa-atpc/Applandeo_Material-Calendar-View)，月历可选日期并标记事件，桌面常驻展示需另做服务卡片和更新逻辑。

## 调试与测试

- [Android-Debug-Database](https://github.com/amitshekhariitbhu/Android-Debug-Database)：在调试界面查看本地数据库的表和记录。<br>
  替代方案：[@hadss/debug-db](https://gitee.com/ohadss/debug-database)，调试包可查看数据库和首选项，发布包需关闭入口，导出时排除敏感列。

- [robolectric](https://github.com/robolectric/robolectric)：在鸿蒙单元测试中验证业务逻辑。<br>
  替代方案：[DevEco Studio · 单元测试](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/unittest-guidelines)，可迁移纯逻辑测试，安卓模拟对象无法复用，页面生命周期需在模拟器或真机验证。

- [mockk](https://github.com/mockk/mockk)：用测试替身模拟正常返回、异常和重试。<br>
  替代方案：[DevEco Studio · MockKit](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/unittest-guidelines)，可用 MockKit 模拟业务方法，系统依赖需先封装为接口，测试后恢复原行为。

- [chucker](https://github.com/ChuckerTeam/chucker)：在调试时查看网络请求和响应内容。<br>
  替代方案：[leavesCZY_Monitor](https://atomgit.com/hxa-atpc/leavesCZY_Monitor)，调试包接入监视器后可查看请求、响应和耗时，需隐藏令牌等敏感信息。

- [paparazzi](https://github.com/cashapp/paparazzi)：逐像素比较组件截图与基准图，识别界面差异。<br>
  替代方案：[ImageComparisonOH](https://atomgit.com/oh-tpc/ImageComparisonOH)，可逐像素比对截图，需固定字体、尺寸和密度，并重新建立鸿蒙基准图。

- [Shot](https://github.com/pedrovgs/Shot)：将设备截图与基准图对比，把差异写入测试报告。<br>
  替代方案：[ImageComparisonOH](https://atomgit.com/oh-tpc/ImageComparisonOH)，可将页面截图与鸿蒙基准图比对，需排除动态内容并单独检查系统窗口。

- [roborazzi](https://github.com/takahirom/roborazzi)：自动比对界面截图，发现视觉回归问题。<br>
  替代方案：[ImageComparisonOH](https://atomgit.com/oh-tpc/ImageComparisonOH)，可按像素比对界面截图，需重建鸿蒙基准图并设定差异容限。

## 网络

- [async-http-client](https://github.com/AsyncHttpClient/async-http-client)：异步发起 HTTP 请求，退出页面时取消。<br>
  替代方案：[ohos_axios](https://atomgit.com/CPF-ApplicationTPC/ohos_axios)，可用 Promise 封装异步请求，需核对重定向、超时和页面退出后的取消行为。

- [Fast-Android-Networking](https://github.com/amitshekhariitbhu/Fast-Android-Networking)：用请求拦截器统一处理鉴权和网络错误。<br>
  替代方案：[ohos_axios](https://atomgit.com/CPF-ApplicationTPC/ohos_axios)，可通过拦截器统一鉴权和错误处理，上传、下载及缓存策略需分别适配。

- [Fetch](https://github.com/tonyofrancis/Fetch)：管理前台下载队列，后台续传交给系统处理。<br>
  替代方案：[okdownload](https://atomgit.com/CPF-ApplicationTPC/okdownload)，可管理下载、取消和进度回调，断点续传还需服务器支持并保存任务状态。

## 动画

- [Depth-LIB-Android-](https://github.com/danielzeller/Depth-LIB-Android-)：联动前景旋转和背景位移，呈现立体转场。<br>
  替代方案：[material-motion](https://atomgit.com/hxa-atpc/material-motion)，分层转场可模拟页面纵深，真实三维深度和光照需另行实现。

- [RecyclerViewItemAnimators](https://github.com/gabrielemariotti/RecyclerViewItemAnimators)：为列表条目的插入和删除添加动画。<br>
  替代方案：[recyclerview-animators](https://atomgit.com/CPF-ApplicationTPC/recyclerview-animators)，可按列表增删触发动画，需用稳定的条目标识防止重排时重复播放。

- [TextSurface](https://github.com/elevenetc/TextSurface)：按段淡入文字，逐步展示内容。<br>
  替代方案：[chtgupta_FadeInTextView](https://atomgit.com/hxa-atpc/chtgupta_FadeInTextView)，可按段落淡入文字，原动画时序需重写，换行后需重新计算起点。

- [FlipViewPager.Draco](https://github.com/Yalantis/FlipViewPager.Draco)：为相邻卡片切换添加翻页变换。<br>
  替代方案：[ToxicBakery_ViewPagerTransforms](https://atomgit.com/hxa-atpc/ToxicBakery_ViewPagerTransforms)，可按滑动进度翻转卡片，双面内容需在翻转过半时切换，避免文字镜像。

- [Taurus](https://github.com/Yalantis/Taurus)：让加载动画随下拉刷新进度变化。<br>
  替代方案：[dinuscxj_LoadingDrawable](https://atomgit.com/hxa-atpc/dinuscxj_LoadingDrawable)，加载动画可跟随下拉进度，纸飞机和云层需重绘，中断后需停止帧回调。

- [RotatingText](https://github.com/mdgspace/RotatingText)：以淡入淡出的方式轮播短句。<br>
  替代方案：[FadingTextView](https://atomgit.com/hxa-atpc/FadingTextView)，可按间隔轮播短句并淡入淡出，需对齐文字基线，页面隐藏时暂停播放。

- [Dragger](https://github.com/ppamorim/Dragger)：支持从屏幕边缘滑动返回上一页。<br>
  替代方案：[Jude95_SwipeBackHelper](https://atomgit.com/hxa-atpc/Jude95_SwipeBackHelper)，支持从屏幕边缘滑动返回，任意方向拖动和背景缩放需另做。

- [TransitionPlayer](https://github.com/linfaxin/TransitionPlayer)：将转场拆成可暂停的动画序列，集中控制播放进度。<br>
  替代方案：[florent37_ViewAnimator](https://atomgit.com/hxa-atpc/florent37_ViewAnimator)，可组合平移、缩放和淡入淡出，需重建时间轴并处理拖动中断。

## 路由导航

- [DeepLinkDispatch](https://github.com/airbnb/DeepLinkDispatch)：校验深链参数后，将请求分发到目标页面。<br>
  替代方案：[bukalapak_url-router](https://atomgit.com/hxa-atpc/bukalapak_url-router)，路由可按路径分发链接，外部跳转还需配置系统入口并校验来源和参数。

- [scene](https://github.com/bytedance/scene)：集中注册路由，统一分发跨模块页面跳转。<br>
  替代方案：[HMRouter](https://atomgit.com/openharmony-sig/ohrouter)，路由可管理页面进退，原生命周期回调需映射到页面显示和隐藏事件。

- [Cicerone](https://github.com/terrakok/Cicerone)：统一处理路由命令和页面跳转拦截。<br>
  替代方案：[HMRouter](https://atomgit.com/openharmony-sig/ohrouter)，可将路由命令映射为打开、替换和返回操作，页面就绪前需暂存命令并防止重复执行。

- [FragmentRigger](https://github.com/JingYeoh/FragmentRigger)：分别维护各容器的页面栈，统一跨模块跳转。<br>
  替代方案：[HMRouter](https://atomgit.com/openharmony-sig/ohrouter)，可为每个容器维护独立页面栈，返回时先退出子页面，再处理主页面。

- [FragNav](https://github.com/ncapdevi/FragNav)：切换标签页时保留各自的导航历史。<br>
  替代方案：[HMRouter](https://atomgit.com/openharmony-sig/ohrouter)，每个标签可保留独立导航历史，返回时只退出当前标签内的页面。

- [android-slidingactivity](https://github.com/klinker41/android-slidingactivity)：在详情页通过边缘滑动手势返回列表。<br>
  替代方案：[Jude95_SwipeBackHelper](https://atomgit.com/hxa-atpc/Jude95_SwipeBackHelper)，详情页可滑动返回，需协调图片横滑和系统返回，避免一次退出多页。

## 安全与权限

- [PermissionX](https://github.com/guolindev/PermissionX)：检查应用权限，并在使用功能时申请授权。<br>
  替代方案：[Ability Kit](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/js-apis-abilityaccessctrl)，可在功能触发时检查并申请权限，需逐项映射安卓权限并处理拒绝和撤销。

## 设备与蓝牙

- [RxAndroidBle](https://github.com/dariuszseweryn/RxAndroidBle)：管理蓝牙扫描、设备连接和通知订阅。<br>
  替代方案：[FastBle](https://atomgit.com/CPF-ApplicationTPC/FastBle)，可将蓝牙扫描和连接回调封装为事件流，超时、重连和订阅释放需自行处理。

- [Android-BLE-Library](https://github.com/nordicsemi/Android-BLE-Library)：连接低功耗蓝牙设备，按顺序处理读写请求。<br>
  替代方案：[FastBle](https://atomgit.com/CPF-ApplicationTPC/FastBle)，支持蓝牙服务发现、读写和订阅，需按外设协议处理串行写入、超时和重连。

- [easydeviceinfo](https://github.com/nisrulz/easydeviceinfo)：获取设备品牌、系统版本和屏幕信息。<br>
  替代方案：[@pura/harmony-utils](https://gitee.com/tongyuyan/harmony-utils)，可读取设备类型、品牌和系统版本，需核对字段权限并为受限字段设默认值。

## 多媒体

- [VideoPlayerManager](https://github.com/danylovolokh/VideoPlayerManager)：在列表中播放视频，条目移出屏幕后解绑画面。<br>
  替代方案：[ohos_ijkplayer](https://atomgit.com/CPF-ApplicationTPC/ohos_ijkplayer)，播放器可绑定可见列表项，滚动复用前需清除旧画面并停止上一路音频。

- [LandscapeVideoCamera](https://github.com/JeroenMols/LandscapeVideoCamera)：预览并录制视频，横屏方向需单独设置。<br>
  替代方案：[MasayukiSuda_CameraRecorder](https://atomgit.com/hxa-atpc/MasayukiSuda_CameraRecorder)，可录制并保存横屏视频，需分别校验预览和成片的方向。

## 图表

- [AnyChart-Android](https://github.com/AnyChart/AnyChart-Android)：绘制交互式图表，支持选中数据点。<br>
  替代方案：[ohos_mpchart](https://atomgit.com/CPF-ApplicationTPC/ohos_mpchart)，可直接绘制折线图、柱状图和饼图，特殊统计图及标注需自行绘制。

## 图片处理

- [BlurEffectForAndroidDesign](https://github.com/PomepuyN/BlurEffectForAndroidDesign)：对静态背景图做模糊处理并缓存结果。<br>
  替代方案：[Blurry](https://atomgit.com/hxa-atpc/Blurry)，可生成指定强度的静态模糊背景，大图需先缩小以控制内存占用。

- [CustomShapeImageView](https://github.com/MostafaGazar/CustomShapeImageView)：显示圆角图片，其他轮廓可用自定义路径裁剪。<br>
  替代方案：[helloyingying_RoundCornerImageView](https://atomgit.com/hxa-atpc/helloyingying_RoundCornerImageView)，组件支持圆角和局部裁剪，多边形轮廓需按图片尺寸重新生成路径。

- [TileView](https://github.com/moagrius/TileView)：按缩放级别分块加载大图的可见区域。<br>
  替代方案：[ohos_subsampling_scale_image_view](https://atomgit.com/CPF-ApplicationTPC/ohos_subsampling_scale_image_view)，可分块加载和缩放大图，地图瓦片索引、坐标换算和标记需另做。

- [RxImagePicker](https://github.com/qingmei2/RxImagePicker)：将拍照、相册选择和取消操作统一为异步结果。<br>
  替代方案：[Dhaval2404_ImagePicker](https://atomgit.com/hxa-atpc/Dhaval2404_ImagePicker)，可拍照或从相册选图，需将 Rx 订阅改为异步回调并区分取消和授权失败。

## 弹窗

- [Flashbar](https://github.com/aritraroy/Flashbar)：用短时消息条显示操作结果或错误提示。<br>
  替代方案：[SwiftyWang_ToastBar](https://atomgit.com/hxa-atpc/SwiftyWang_ToastBar)，消息条可显示错误和进度，连续提示的排队、优先级与去重需自行处理。

- [MotionToast](https://github.com/Spikeysanju/MotionToast)：用不同图标和颜色区分操作结果。<br>
  替代方案：[Muddz_StyleableToast](https://atomgit.com/hxa-atpc/Muddz_StyleableToast)，可按操作结果配置提示图标和颜色，连续消息需合并，避免遮挡后续操作。

- [bubbles-for-android](https://github.com/txusballesteros/bubbles-for-android)：在应用窗口内拖动和展开聊天气泡。<br>
  替代方案：[FloatWindow](https://atomgit.com/hxa-atpc/FloatWindow)，可在应用内拖动和展开气泡，跨应用显示受系统能力和权限限制。

- [Caldroid](https://github.com/roomorama/Caldroid)：在月历中标记特殊日期并禁用不可选日期。<br>
  替代方案：[p-v_FlexibleCalendar](https://atomgit.com/hxa-atpc/p-v_FlexibleCalendar)，可在弹窗中嵌入月历并标记日期，用户确认后再更新选中值。

- [MaterialStyledDialogs](https://github.com/javiersantos/MaterialStyledDialogs)：统一对话框的标题、内容区和操作按钮布局。<br>
  替代方案：[ohos_material_dialogs](https://atomgit.com/CPF-ApplicationTPC/ohos_material_dialogs)，可组合输入框和确认按钮，校验失败时需保留弹窗和输入内容。

## 地图与定位
