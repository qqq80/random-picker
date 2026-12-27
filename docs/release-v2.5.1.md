# 随机抽取 v2.5.1 发版说明

图标返工：v2.5.0 的黑底点阵 R 上线后观感偏花，字腔里的金球被读成「一只眼睛」。本版把桌面图标整体换回「一块底色 + 一个记号」的极简做法 —— 翡翠绿渐变圆角方 + 白色单线 R，不再用点阵、球、星芒、粒子。应用界面、抽取算法、数据结构与 v2.5.0 / v2.4.1 完全一致。

## 本版变更

### 翡翠渐变底
- 圆角方（rx 116 / 512）铺一支对角渐变：`#5CD4A7 → #2FA07A（48%）→ #186D53`，沿用主色 `--ui-primary` 一系。
- 左上 18% 处打一层 36% 白光（`radialGradient`），右下压一层 26% 深绿暗角，顶部与右下有轻微明暗层次，但没有任何纹理、噪点或装饰图形。
- 外缘一圈 2px、16% 白描边收边，与 v2.4.x 旧图标同样的收边做法。

### 白色单线 R
- 笔画 56 / 512（约 11%），圆头圆角；三段几何一笔连成：竖（中心线 x=170，y 132→384）、半圆碗（自 (262,132) 经半径 88 的右半圆回到 (262,308)，再水平回到竖）、斜腿（(236,310) → (350,402)）。
- 碗里是空的 —— 整张图只有「一块绿 + 一个白 R」两个元素，没有金球。
- 笔触用白到浅薄荷的纵向渐变 `#FFFFFF → #DBF5E9`，下垫一层 dy=12 / 112 标准差的深绿落影（`#0A4433` 34%），让白字在渐变底上有一点浮起的厚度。
- 字形按包围盒光学居中（含笔画半径，偏移 dx=-4、dy=-13），四边留白均衡；32px 仍能一眼读出 R，40 / 48 / 72 / 96 / 120 / 220px 均核验过。

### 全平台落地
- **网页图标**：`icons/app-icon.svg`（圆角底，1,610 B）、`icons/app-icon-maskable.svg`（满幅底，1,496 B）；字形最远点距中心 191.9，已在 maskable 安全圆半径 204.8 内，不再额外缩放。两张 SVG 由 22 KB 级别降到 1.6 KB 以内。
- **favicon**：`random-picker.html` 仅第 14 行换成同款极简 R（32 视窗、3.5 笔触、绿底白字），仍为内联 data URI、零外链。
- **Android 自适应图标**：`mipmap-anydpi-v26/ic_launcher.xml` 改为 `background=@drawable/ic_launcher_background`（新增 `drawable-nodpi/ic_launcher_background.png`，432×432 满幅渐变含光泽与暗角）、`foreground=@mipmap/ic_launcher_foreground`、`monochrome=@mipmap/ic_launcher_monochrome`；删除不再使用的 `values/colors.xml`。
- **Android PNG**：5 个密度 `ic_launcher.png`（48–192px，圆角 22.6%、四角透明）；`ic_launcher_foreground.png`（108dp 画布，透明底白色 R + 落影，按安全圆缩 0.808）；`ic_launcher_monochrome.png`（108dp 画布，纯白 R、不带阴影，供 Android 13+ 主题图标取色）。

## 兼容与升级
- **Android**：与 v2.0.0 以来各版同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.4.x / v2.5.0 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（372,034 B，纯 LF、UTF-8 无 BOM、零外链，SHA-256 `b1be8b6b711d047bc77cd142d931d4d9714d7bd7db127179a66b32c53ea98fb9`）
- Android APK：`random-picker-v2.5.1.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布前门禁
- 改 favicon 后重跑 `_smoke.py` 37 项、`_smoke5.py` 12 项全通过（含无 JS 错误）。
- 图标实渲染核验：圆角底 32 / 40 / 48 / 64 / 72 / 120 / 150 / 220px 在浅底、深底、浅壁纸、深壁纸下观感；maskable 满幅在圆形 33 / 40 / 56 / 112 / 120px 与圆角方形 96px 下无裁切；自适应前景与背景位图按 72dp 圆形、圆角方形遮罩 1:1 合成核验；单色层在深绿主题底上合成核验；favicon 16 / 24 / 32 / 48 / 128px 核验。
- 16 张 PNG（5 密度 × 3 类 + 1 张 432 背景）尺寸 / 通道逐一核对（前景与单色 RGBA alpha 0–255，背景 432×432 不透明）。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。

## 发布后核验记录（2026-12-27）

- tag `v2.5.1`（附注标签，对象 `2c661bc0`）→ `fe221e54`；提交链 `f622069d`（design 图标返工 + favicon + 安卓资源）→ `29694050`（docs README）→ `fe221e54`（chore 升版与发版说明）→ 核验提交；Release APK CI run `52116195023` completed success；Release ID `499587098`；Pages 部署 `fe221e54` built。
- APK：`random-picker-v2.5.1.apk`，350,139 B，SHA-256 `1cb242ea8dae85f5714c1a4b293fe2c16038c2286a7e3a3b64841f2ed8687ea4`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `sb6La3EdBHvHfNFC2THU2XFNe9fbEnF5pmsyxT6pj7k=` 与实算一致；签名证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.3.0 以来各版同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.5.1`（`android/version.env` 中 `VERSION_CODE=13` / `VERSION_NAME=2.5.1`）。
- APK 资源核对：`res/mipmap-anydpi-v26/ic_launcher.xml`（548 B）、`res/drawable-nodpi-v4/ic_launcher_background.png`（96,742 B，aapt2 重压缩）、`res/mipmap-{m,h,xh,xxh,xxxh}dpi-v4/` 下 `ic_launcher.png`、`ic_launcher_foreground.png`、`ic_launcher_monochrome.png` 共 15 张全部在包内；`values/colors.xml` 已删除，包内无残留引用（aapt2 link 通过）。
- 页面一致性：tag `v2.5.1:random-picker.html`、Release `random-picker.html`（372,034 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `b1be8b6b711d047bc77cd142d931d4d9714d7bd7db127179a66b32c53ea98fb9`；线上 `https://qqq80.github.io/random-picker/random-picker.html` 实测 200 / 372,034 B / 同哈希；线上 `icons/app-icon.svg`（1,610 B，`a847294d…`）、`icons/app-icon-maskable.svg`（1,496 B，`33753fe9…`）、`sw.js`（1,513 B，`5a63c1dd…`）与本地一致。
- 发布前门禁：改 favicon 后重跑 `_smoke.py` 37 项、`_smoke5.py` 12 项全通过（含无 JS 错误）；图标实渲染核验（32–220px 浅 / 深 / 两种壁纸、maskable 圆形与圆角方形、自适应 72dp 圆与圆角方遮罩、单色主题底、favicon 16–128px）无裁切；16 张 PNG 尺寸与通道核对通过；纯 LF 无 BOM。未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。
