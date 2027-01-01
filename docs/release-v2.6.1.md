# 随机抽取 v2.6.1 发版说明

应用图标重做：纯黑圆角底 + Twemoji 金币（U+1FA99），纯矢量内联。界面、六种抽取模式、数据结构与 v2.6.0 完全一致，仅替换图标资源与页面里的 favicon 一行。

## 本版变更

### 新图标：纯黑底 + Twemoji 🪙 金币
- **素材**：Twemoji 的 🪙 金币 SVG（`assets/svg/1fa99.svg`，图形 CC-BY 4.0，见 `icons/THIRD_PARTY_NOTICES.md`）；只做等比缩放与黑底合成，不改图形本身。
- **构图**：纯黑圆角方底（rx 116），金币圆面直径占画布 264/512 并居中；橙金圆盘 + 奶油色银行立面（三角山花、四柱、基座），不用渐变、阴影或描边。
- **矢量**：`icons/app-icon.svg` / `icons/app-icon-maskable.svg` 内联 Twemoji 路径，约 2.9 KB，不再内嵌位图；maskable 为满幅黑底，内容放大 1.08 仍在安全圆内。
- **小尺寸**：64 / 32px 大色块清楚，16px favicon 仍可看出金色圆盘与浅色立面（favicon 用同构图 0.84 的内容比例）。

### 资产同步
- `random-picker.html`：仅替换 `<link rel="icon">` 为 64px PNG 内联 favicon。
- Android：432×432 纯黑自适应背景；前景金币按 66dp 安全圆取 228/432；monochrome 单色主题图标取金币亮部（圆环 + 银行立面镂空）；5 个密度的旧版 `ic_launcher.png` 同步；`mipmap-anydpi-v26/ic_launcher.xml` 引用不变。
- `icons/THIRD_PARTY_NOTICES.md`：替换为 Twemoji 的 CC-BY 4.0 署名与许可全文。
- `README.md`：图标说明、项目结构描述更新为 Twemoji 金币方案。

## 兼容与升级
- **Android**：与 v2.0.0 以来各版同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.6.0 可直接覆盖安装并继承本机数据。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。
- **PWA 缓存**：`rp-v2.6.0` → `rp-v2.6.1`，升级后自动切到新外壳与新图标。

## 下载与核验
- 单文件网页版：`random-picker.html`（380,255 B，纯 LF、UTF-8 无 BOM、零外链，SHA-256 `499e5777c921f45feb34dcdb0ac47e13619c14dba4c55414e8e1f6f488ede6c9`）
- Android APK：`random-picker-v2.6.1.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布前门禁
- `icons/app-icon.svg` / `app-icon-maskable.svg` 经 cairosvg 渲染与 512px PNG 母版一致；Android 自适应合成、圆形遮罩与单色主题效果目检通过。
- 图标预览（512px、64 / 32 / 16px、深浅底、Android 与 favicon）逐项目检；`random-picker.html` 相对 v2.6.0 仅 favicon 一行变化，其余字节不变。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。


## 发布后核验记录（2027-01-02）

- tag `v2.6.1`（附注标签，对象 `9a3b2988`）→ `ecc4489`；提交链 `d70ee2e`（图标换 Twemoji 金币）→ `ecc4489`（chore 升版 2.6.1 与发版说明）→ 本核验提交；Release APK CI run `53163231864` completed success；Pages 部署 run `53163229926` completed success（`ecc4489`）。
- Release：[`v2.6.1`](https://github.com/qqq80/random-picker/releases/tag/v2.6.1)（Release ID `506642925`），资产 3 件：`random-picker-v2.6.1.apk`（268,219 B）、`random-picker-v2.6.1.apk.sha256`、`random-picker.html`（380,255 B）；资产 digest 与本地实算一致。
- APK：SHA-256 `a08d3c1b9021afb670d1b998c41fddfd8f5fe0b2f583f2b522abbdcb3cabaa78`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signature Scheme v2 校验通过；签名证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.0.0 以来各版同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionCode=15` / `versionName=2.6.1`（与 `android/version.env` 一致）。
- 页面一致性：tag `v2.6.1:random-picker.html`、Release `random-picker.html` 与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `499e5777c921f45feb34dcdb0ac47e13619c14dba4c55414e8e1f6f488ede6c9`。
- 图标一致性：APK 内 `drawable-nodpi-v4/ic_launcher_background.png`、`mipmap-xxxhdpi-v4/ic_launcher_foreground.png`、`ic_launcher_monochrome.png` 与 `ic_launcher.png` 解码后像素与仓库资产逐字节一致（aapt2 只做了 PNG crunch）。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。
