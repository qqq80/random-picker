# 随机抽取 v2.6.2 发版说明

设置页新增主题色预设（对齐 soft-card-design-system v4.3）：8 套强调色点选即时换色，深色模式自动跟随。图标、抽取算法、数据结构与 v2.6.1 一致。

## 本版变更

### 设置页：主题色预设（8 套强调色）
- **8 套强调色**：7 套官方预设（翡翠绿 `emerald`、陶土珊瑚 `terracotta`、紫藤 `violet`、玫瑰豆沙 `rose`、海雾青 `ocean`、石墨蓝灰 `slate`、苔绿 `moss`）+ 规范默认雾靛蓝 `indigo`；每套按设计规范 `presets/*.css` 原值覆盖同一组 12 个令牌（5 主色 + `focus` + `heat-0..4`），浅 / 深两套值均过 WCAG AA，默认仍为翡翠绿。
- **入口与交互**：设置 → 外观与显示 → 主题色，4×2 色点 + 名称（`role="radiogroup"`，选中态主色双环标记，支持方向键切换与 `aria-checked`），点选即时换色并给出 toast。
- **持久化**：选择写入原有 `rp_ui_v2`（新增 `accent` 字段），刷新 / 重开保持；旧数据缺 `accent` 或值非法时回退翡翠绿；与深色模式、大字模式组合互不影响。
- **覆盖范围**：只换强调色系令牌，背景、卡片、文字、圆角、阴影与动效不变；主按钮、徽标、模式图标、底栏指示器、舞台聚光、彩带与长图导出均走 `--ui-*`，自动跟随。
- **实现**：8 套预设以 `[data-accent="…"]` / `[data-accent="…"][data-theme="dark"]` 内联进页面首个 `<style>`，`<html data-accent="emerald">`，仍是单文件零外链。

### 未改动
- 应用图标、抽取算法、数据结构（`schema_version=2.0`）与 v2.6.1 完全一致；`random-picker.html` 相对 v2.6.1 仅主题预设相关改动（+223 行）。

## 兼容与升级
- **Android**：与 v2.0.0 以来各版同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.6.1 可直接覆盖安装并继承本机数据。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容；`rp_ui_v2` 新增可选 `accent` 字段向下兼容。
- **PWA 缓存**：`rp-v2.6.1` → `rp-v2.6.2`，升级后自动切到新外壳。

## 下载与核验
- 单文件网页版：`random-picker.html`（390,356 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.6.2.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布前门禁
- 8 套预设 × 浅 / 深共 16 组 `--ui-primary` / `--ui-primary-2` / `--ui-primary-strong` / `--ui-primary-soft` / `--ui-on-primary` / `--ui-focus` / `--ui-heat-0..4` 与设计规范 `presets/*.css` 逐值比对通过。
- Playwright 自动化验证：8 主题点选与方向键切换、计算值匹配、刷新后持久化（含 violet + dark 组合）、旧数据无 `accent` 回退翡翠绿、非法 `accent` 兜底、大字 + 暗色 + 主题色组合、390 / 320 宽度无横向溢出、控制台无报错。
- 截图目检：设置页主题卡片、抽取页主按钮 / 模式图标 / 结果落定聚光 / 彩带 / 长图导出随强调色变化，无残留默认绿色。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。

## 发布后核验记录（2027-01-02）

- tag `v2.6.2`（附注标签，对象 `6c00f676`）→ `8107832`；提交链 `349f10a`（设置页新增主题色预设）→ `8107832`（chore 升版 2.6.2 与发版说明）→ 本核验提交；Release APK CI run `53222806008` completed success；Pages 部署 run `53222803865` completed success（`8107832`）。
- Release：[`v2.6.2`](https://github.com/qqq80/random-picker/releases/tag/v2.6.2)（Release ID `507066366`），资产 3 件：`random-picker-v2.6.2.apk`（268,219 B）、`random-picker-v2.6.2.apk.sha256`、`random-picker.html`（390,356 B）；资产 digest 与本地实算一致，Release 说明与 `docs/release-v2.6.2.md` 逐字节一致。
- APK：SHA-256 `9747d71508434cc73adf948e9e211b79e8ac5dc0d3339e92d9cd6269ee382e92`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signing Block 含 v2 / v3 签名方案（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`）；`jarsigner -verify` 输出 `jar verified.`；与 v2.6.1 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionCode=16` / `versionName=2.6.2`（与 `android/version.env` 一致）。
- 页面一致性：tag `v2.6.2:random-picker.html`、Release `random-picker.html`、APK 内 `assets/random-picker.html` 与线上 Pages 页面四者 SHA-256 均为 `d28f7742fe2a089b1bf9c419de2c7634f08760c3b86fa596636e448d542a1a91`（390,356 B）；线上 `sw.js` 缓存版本为 `rp-v2.6.2`。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。
