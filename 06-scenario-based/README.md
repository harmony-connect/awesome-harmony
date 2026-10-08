# 06 · 场景化解决方案导航

> 单点能力好找，场景组合拳难打。这章按垂域场景把"该用哪些能力"串成串。
> 每个场景给的是**配方**：哪几味药、各管什么、去哪抓。单点详解回 [01 章](../01-core-libraries/README.md)。
>
> 阅读提示：🌟 是主编精选；🧩 是**生态缺口**——欢迎认领补齐。

## 💰 金融交易场景

**配方**：防窥屏（一方窗口隐私标记）+ 安全键盘（密码输入组件）+ 密钥 TEE（HUKS）+ 崩溃监控（Bugly）+ 支付通道（微信/支付宝/IAP）+ 业务热更（小程序容器）。

### [HUKS + Crypto Framework](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**密钥生成/存储/使用全生命周期可落 TEE，金融合规的地基。**

- **核心能力**：密钥不出安全区 / AES·RSA·ECC·SM 系列算法 / 密钥访问控制（指纹/锁屏绑定）
- **注意**：交易签名、敏感加密场景必须走这里，别在应用层裸存密钥

<!-- verified: 2026-09-14 -->

### [微信支付 OpenSDK](https://ohpm.openharmony.cn/#/cn/detail/@tencent%2Fwechat_open_sdk)

**拉起微信支付/登录/分享，鸿蒙版已上架 ohpm。**

- **上手**：`ohpm install @tencent/wechat_open_sdk`；微信开放平台注册鸿蒙应用（填 bundleName）
- **注意**：无测试号，联调参数必须与商户后台严格一致

<!-- verified: 2026-09-14 -->

### [支付宝支付 SDK](https://ohpm.openharmony.cn/#/cn/detail/@cashier_alipay%2Fcashiersdk)

**支付宝官方鸿蒙收银台，支付/授权登录两件套。**

- **上手**：`ohpm i @cashier_alipay/cashiersdk`，`Pay().pay(payInfo)` 起调
- **注意**：resultStatus 9000 才算成功，其余码都要在 UI 层兜底

<!-- verified: 2026-09-14 -->

### [Bugly 鸿蒙版](https://bugly.tds.qq.com/docs/sdk/harmony/)

**金融 App 稳定性红线：崩溃/卡死监控上报，当前免费。**

- **核心能力**：Js Crash / Cpp Crash / AppFreeze 全覆盖，堆栈聚类与符号表翻译
- **注意**：上架前必接——金融类审核对稳定性指标盯得紧

<!-- verified: 2026-09-14 -->

### [FinClip](https://www.finclip.com/)

**银行/证券 App 主流玩法：原生壳 + 小程序业务层，热更合规无忧。**

- **核心能力**：沙箱隔离 / 业务小程序独立发布 / 兼容微信小程序语法
- **适用**：活动页、理财产品页这类高频变化业务的最佳承载

<!-- verified: 2026-09-14 -->

### 🧩 留白 · 设备指纹/风控 SDK 鸿蒙版盘点

> **此处有缺口**：同盾、顶象这类风控 SDK 的鸿蒙版覆盖情况与能力差异没有可信盘点，金融风控链路选型缺一手信息。

- **期望形态**：盘点文档（实测过至少一家）
- **认领**：提 Issue 认领（[wanted 总榜](../wanted/README.md) #13）

## 📞 音视频通话场景

**配方**：RTC SDK（三选一）+ 美颜/降噪扩展 + IM 信令通道。

### 🌟 [声网 RTC 鸿蒙版](https://doc.shengwang.cn/doc/rtc/harmonyos/get-started/quick-start)

**鸿蒙文档与发版最齐的 RTC，已适配 HarmonyOS NEXT Release。**

- **核心能力**：`@shengwang/rtc-full`（视频）与 `rtc-voice`（音频）分包 / XComponent 渲染对接 / C/C++ 头文件直用
- **上手**：ohpm 加包 → RtcEngine.create → joinChannelWithOptions
- **注意**：HAR 是字节码格式，工程需开 `useNormalizedOHMUrl`

<!-- verified: 2026-09-14 -->

### [腾讯 TRTC 鸿蒙版](https://cloud.tencent.com/document/product/647/32689)

**腾讯会议同款底座的鸿蒙 SDK，当前面向企业级客户开放试用。**

- **核心能力**：音视频通话/会议/直播全场景，低代码方案可一天集成
- **注意**：鸿蒙版当前需商务申请试用，排期紧的项目先确认 availability

<!-- verified: 2026-09-14 -->

### [即构 Express SDK](https://www.zego.im/)

**4 行代码接入的实时音视频，语聊房/直播连麦场景成熟。**

- **核心能力**：音视频通话 / 超低延迟直播 / 云端实时语音识别，映客、酷狗 KTV 同款
- **注意**：与声网、TRTC 对比选型时重点看弱网指标与你的业务重合客户

<!-- verified: 2026-09-14 -->

## 💬 即时通讯场景

### 🧩 留白 · IM SDK 鸿蒙版能力矩阵

> **此处有缺口**：环信/融云/网易云信/腾讯 IM 的鸿蒙适配信息碎片化、质量参差，缺一份实测过的能力矩阵（单聊/群聊/离线/漫游/音视频通话联动）。

- **期望形态**：实测盘点文档（至少一家深度实测）
- **认领**：提 Issue 认领（[wanted 总榜](../wanted/README.md) #14）

## 🗺️ 地图出行场景

### 🌟 [高德地图鸿蒙 SDK](https://lbs.amap.com/)

**定位/地图/导航全线鸿蒙化，出行类 App 的默认答案。**

- **核心能力**：定位 SDK（高精度/低功耗模式）/ 地图渲染 / 导航 SDK（HarmonyOS NEXT 官方首发）
- **上手**：高德开放平台注册鸿蒙应用 → 配 Key（勾选纠偏服务）→ ohpm 集成
- **注意**：逆地理编码早期未完全适配，可先用 Web 服务兜底；模拟器 GPS 是假的，精度测试上真机

<!-- verified: 2026-09-14 -->

## 🔐 登录认证场景

**配方**：华为账号一键登录（一方）+ 运营商号码认证（三方）。

### [极光认证鸿蒙版](https://www.jiguang.cn/identify)

**整合三大运营商的一键登录/号码认证 SDK，已上架鸿蒙生态市场。**

- **核心能力**：本机号码一键登录 / 号码认证，极光与华为、运营商联合适配
- **适用**：登录转化率敏感的应用，一键登录比验证码登录转化高出一截

<!-- verified: 2026-09-14 -->

### [Account Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**华为账号一键登录，鸿蒙生态内的最短登录路径。**

- **核心能力**：华为账号授权登录 / 静默获取匿名手机号（需申请）
- **注意**：生态内体验最好，但出海/全平台场景要搭配其他登录方式

<!-- verified: 2026-09-14 -->

## 📣 消息推送场景

### [Push Kit](https://developer.huawei.com/consumer/cn/doc/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方推送通道，系统级触达的必选项。**

- **核心能力**：通知消息 / 数据消息 / 角标管理，系统通道送达率最高
- **注意**：通知权限默认关闭，引导开启是运营必修课

<!-- verified: 2026-09-14 -->

### [极光推送鸿蒙版](https://www.jiguang.cn/)

**聚合推送老牌玩家，多平台一套后台。**

- **核心能力**：基于华为厂商通道适配 / 目标筛选 / 后效分析，跨设备覆盖
- **上手**：官网注册 → 绑定 AGC 项目 → SDK 集成（其博客有鸿蒙平台框架详解）
- **适用**：iOS/Android/鸿蒙三端统一推送运营的团队

<!-- verified: 2026-09-14 -->

### [个推鸿蒙版](https://docs.getui.com/)

**个推 HarmonyOS NEXT 适配 SDK，存量个推用户的平滑迁移选择。**

- **核心能力**：推送通道封装 + 服务端 RestAPI 统一管理
- **注意**：需在个推后台配置华为 AGC 的服务密钥文件，SDK 初始化需联网校验（内网测试注意）

<!-- verified: 2026-09-14 -->

## 🛒 电商场景

**配方**：UI 套件（IBest-UI）+ 列表交互（PullToRefresh）+ 图片加载（ImageKnifePro）+ 图表（MPChart）+ 支付 + 推送 + 小程序容器（FinClip，大促页面热更）。

**典型组合导航：每个单点在 [01 章](../01-core-libraries/README.md) 有详解，这里只给配方——电商类项目照这个清单核对一遍，基建就齐了。**

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
