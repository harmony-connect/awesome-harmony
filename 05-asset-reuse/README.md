# 05 · 资产复用解决方案导航

> 迁移鸿蒙最贵的不是写新代码，是**盘活旧资产**：C 库、JS 库、设计稿、小程序、跨平台插件……
> 这章的主题只有一个：能搬的别重写。
>
> 阅读提示：🌟 是主编精选；🧩 是**生态缺口**——欢迎认领补齐。

## C/C++ 库复用

### 🌟 [tpc_c_cplusplus（lycium 构建体系）](https://gitcode.com/openharmony-sig/tpc_c_cplusplus) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**OpenHarmony C/C++ 三方库移植大本营，硬核库的鸿蒙编译都走这套体系。**

- **核心能力**：lycium 交叉编译框架 / 大量已移植库的参考实现（ffmpeg、openssl 等同源路线）
- **上手**：clone 后 `./build <库名>`，产物在 `lycium/usr`
- **注意**：鸿蒙用 Musl  libc 而非 glibc，系统调用差异是移植翻车高发区

<!-- verified: 2026-09-14 -->

### [C 库鸿蒙化适配规范](https://atomgit.com/openharmony-tpc/tpc_resource) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**官方标准化模板：6 个文件完成一款 C/C++ 库的鸿蒙适配。**

- **核心能力**：编译脚本 / 测试校验 / 开源声明的固定模板，交叉编译 + GN 双路线
- **适用**：要把自家私有 C/C++ 库搬进鸿蒙的团队，先抄这个模板

<!-- verified: 2026-09-14 -->

### [@sj/ffmpeg](https://ohpm.openharmony.cn/#/cn/detail/@sj%2Fffmpeg)

**编译好的 ffmpeg 鸿蒙包，不想自己交叉编译就直接用。**

- **核心能力**：ffmpeg 常用编解码/转封装能力的鸿蒙预编译产物
- **上手**：`ohpm install @sj/ffmpeg`
- **注意**：要裁剪体积或加自定义编解码器，还是回 lycium 自己编

<!-- verified: 2026-09-14 -->

## JS/TS 库复用

### 🌟 [纯 JS 库直接复用](https://ohpm.openharmony.cn/) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**好消息：不碰 DOM 和 Node API 的纯 JS 库，鸿蒙大概率直接能用。**

- **核心能力**：ohpm 兼容 npm 包机制，`ohpm install dayjs` / `ohpm install lodash` 直接装；`@ohos/crypto-js` 等热门库有官方适配版
- **判断法则**：依赖 `window`/`document`/`fs`/`process` 的不能直接用；纯逻辑库（数据处理、时间、加解密）基本可以
- **注意**：别用 npm 装——npm 拉来的包缺 ohpm 元数据，工程会报 OhmUrl 解析错误

<!-- verified: 2026-09-14 -->

### [@ohos/crypto-js](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fcrypto-js)

**纯 JS 加密库鸿蒙适配的样板，MD5/AES/SHA 开箱即用。**

- **核心能力**：常见摘要与对称加密算法
- **注意**：敏感场景的密钥管理请走 HUKS（见 [01 章](../01-core-libraries/README.md)）

<!-- verified: 2026-09-14 -->

### 🧩 留白 · JS 库鸿蒙兼容性对照表

> **此处有缺口**：npm 高频库在鸿蒙 runtime 下的兼容性标注（直接可用 / 需垫片 / 不可用 + 替代方案）还没有公开数据集，"这个库能不能用"目前只能试出来。

- **期望形态**：结构化数据集 + 展示页（本仓 ai-open 可承载）
- **认领**：提 Issue 认领（[wanted 总榜](../wanted/README.md) #11）

## 设计稿资产（D2C）

### 🌟 [墨刀 D2C](https://modao.cc/ad/blog/d2c-design-to-arkui.html)

**设计稿一键转 ArkUI 页面骨架，可直接进 DevEco 工程。**

- **核心能力**：布局层级→ArkUI 组件结构映射（Column/Row/Stack）/ 支持导入 Figma、Sketch、Adobe XD 文件 / 输出完整项目结构代码包
- **上手**：设计稿导入 → 研发模式 → 选 ArkUI → 生成下载
- **注意**：生成的是"页面骨架"，数据绑定和复杂交互还得自己写——它的价值是省掉纯体力活

<!-- verified: 2026-09-14 -->

### 🌟 [Pixso D2C](https://pixso.cn/designskills/harmonyos-design-to-code/)

**鸿蒙官方合作设计平台，内置 HDS 组件库，D2C 直出 ArkUI/ArkTS。**

- **核心能力**：内置 HarmonyOS Design System 组件库 / D2C 选 ArkUI 格式直出 / 支持私有化部署（金融政企合规刚需）
- **上手**：新建鸿蒙设备画板 → 拖 HDS 组件搭页面 → 研发模式导出
- **注意**：Figma 官方 Dev Mode 只支持 CSS/iOS/Android，**没有原生 ArkUI 导出**；务实路线就是把 .fig 导入墨刀/Pixso 再转

<!-- verified: 2026-09-14 -->

## 小程序资产

### 🌟 [FinClip](https://www.finclip.com/)

**小程序容器 SDK：存量小程序不改代码跑进鸿蒙，金融/央国企大量在用。**

- **核心能力**：兼容微信/支付宝/抖音小程序语法 / 沙箱隔离（安全合规过等保）/ 独立发布更新（合规热更）/ 体积约 3MB
- **上手**：`.ohpmrc` 加 `@finclip` 仓库源 → `ohpm install @finclip/sdk` → `startApplet` 拉起
- **注意**：典型架构是"原生壳（账号/支付/推送）+ 小程序业务层"，别把一切都塞进小程序

<!-- verified: 2026-09-14 -->

## 跨平台插件映射

### [CPF-Flutter 适配清单](https://gitcode.com/CPF-Flutter)

**Flutter 插件 → 鸿蒙适配版的版本映射总表，迁移评估第一步查它。**

- **核心能力**：250+ 已适配插件的版本对应关系 / 适配中的问题追踪
- **用法**：`dependency_overrides` 指向适配仓对应 TAG

<!-- verified: 2026-09-14 -->

### [RNOH 三方库鸿蒙化仓库群](https://atomgit.com/openharmony-sig) ![官方](https://img.shields.io/badge/-官方-14264C?style=flat-square)

**RN 常用三方库的鸿蒙实现（`rntpc_*` 系列），各带能力支持矩阵。**

- **核心能力**：lottie-react-native 等 200+ 库的鸿蒙版，README 里标明能力支持范围与 Autolink 情况
- **用法**：npm 包名加 `@react-native-ohos/` 前缀检索，装前先看能力矩阵

<!-- verified: 2026-09-14 -->

### 🧩 留白 · Android/iOS 存量代码资产评估工具

> **此处有缺口**：扫描存量工程输出"可直接复用 / 需适配 / 必须重写"三色报告的工具缺位——立项决策的第一块基石，目前靠架构师人肉盘点。

- **期望形态**：CLI/IDE 插件 + 规则库
- **认领**：（[wanted 总榜](../wanted/README.md) #10）

### 🧩 留白 · i18n 资源批量转换工具

> **此处有缺口**：Android strings.xml / iOS Localizable → 鸿蒙资源体系的批量转换工具缺失，多语言项目迁移时逐条搬运。

- **期望形态**：CLI 工具
- **认领**：（[wanted 总榜](../wanted/README.md) #12）

---

收录规则见 [docs/inclusion-policy.md](../docs/inclusion-policy.md) ｜ 报错/补充见 [CONTRIBUTING](../CONTRIBUTING.md)
