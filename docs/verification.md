# 质量验证流程（Verification）

本仓的核心承诺是"收录即可信"。靠的不是情怀，是流程。

## 三道关

### 一查：收录前（提交者自查）

提交 PR 前必须自查（PR 模板强制勾选）：

- [ ] 链接可公开访问，且指向官方/一手来源；
- [ ] 确认支持 HarmonyOS NEXT（API 12+）或 OpenHarmony 6.x（附证据）；
- [ ] 一句话简介 ≤50 字，无营销话术；
- [ ] 开源条目已确认 License；商业 SDK 来自厂商官方渠道；
- [ ] 非官方能力搬运、非教程软文。

### 二查：入库时（机器 + 人工）

- **CI 自动检查**（`.github/workflows/quality.yml`）：
  - `scripts/lint_entries.py`：校验条目格式（标题内嵌链接、官方徽章合法性、无重复、定位加粗且简介长度合规）；
  - 链接有效性检查（lychee）；
- **人工复核**：至少一名维护者实际访问链接、核对描述与实际能力一致后，打上 `<!-- verified: YYYY-MM-DD -->` 时间戳方可合入。

### 三查：入库后（季度复检）

- 每季度跑一次全量链接检查 + 维护活跃度抽查；
- 失效/停更条目进**观察名单**（页面标注 ⚠️），30 天内无改善即移除；
- 每次复检更新 `verified` 时间戳。

## 首版验证记录（2026-09-14）

首版条目的验证方式：维护者通过公开信源（官方文档、厂商公告、仓库实况）逐条核验。要点记录：

| 类别 | 验证结论摘记 |
|---|---|
| 三方开源库（ohpm） | HMRouter / axios / MMKV / ImageKnife(Pro) / MPChart / lottie / zxing / harmony-dialog / SmartDialog / QuickDialog / IBest-UI / ibest-orm / harmony-utils / harmony-web / hxplayer / crypto-js 等均确认在 ohpm 中心仓或官方仓库可查、支持 API 12+ |
| 跨平台框架 | Flutter（openharmony-sig/flutter_flutter + CPF-Flutter 社区 250+ 适配库）、RNOH（@react-native-oh/react-native-harmony + atomgit openharmony-sig rntpc_* 仓）、Taro on HarmonyOS C-API（京东开源）、uni-app x（HBuilderX 4.61+）均有官方信源；KMP/CMP 无官方 target，仅社区/厂商定制方案（如实标注） |
| AI 增强 | CodeGenie 官方文档可查；harmonyos-docs-mcp / harmonyos-best-practices-mcp / harmonyos-ui-inspector-mcp / harmony-mcp 均有公开仓库；DevEco Code / DevEco CLI 为 HDC 2026 发布信息 |
| 商业 SDK | 高德地图、极光推送/认证、个推、声网、腾讯 TRTC（企业试用）、即构、Bugly、微信支付、支付宝、FinClip 均确认有鸿蒙版官方渠道 |
| D2C | 墨刀、Pixso 均确认支持导出 ArkUI 代码 |

> 注意：条目现状以各项目方最新公告为准；发现偏差请按 [CONTRIBUTING](../CONTRIBUTING.md) 报错。

## 本地自检

```bash
# 条目格式 + 重复检查
python3 scripts/lint_entries.py

# 重新生成 AI 开放索引（catalog.json）
python3 scripts/build_catalog.py
```
