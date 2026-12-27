# 随机抽取 v2.5.0 发版说明

桌面图标重设计：参照音乐项目 [Melody](https://github.com/Haif-07/Melody) 的图标语言（纯黑底 + 半调点阵字母 + 荧绿渐变），把应用图标从「绿底三白点」换成「黑底点阵 R，碗中一颗金球、笔尖散成粒子」。应用界面、抽取算法、数据结构与 v2.4.1 完全一致。

## 本版变更

### 黑底点阵 R
- 纯黑 `#030504` 打底；大写 R 由 500 余颗半调圆点沿一条连续笔画铺成 —— 竖（直线）、碗上弧、碗下弧、右腿（三段三次贝塞尔）四段笔画按弧长等距重采样，网格上的每个点按「到笔画中心线的距离 ÷ 当地笔画半宽」决定半径：笔画内部是几乎相接的大点、边界处收成小点，边缘自然变柔。
- 点色沿对角线一支渐变铺满整枚标记：右上亮黄绿 `#E4FFA6` → `#93F2A2` → `#46C08E` → `#1F8E69` → 左下深翡翠 `#0F6249`，右上起光、左下收暗；笔画按 -6° 倾斜，字身站得稳、右腿带一点冲势。
- 点径还沿「右上 → 左下」做了 0.84 → 1.14 的尺寸扫掠，亮处点更大、暗处更细，整体读起来像一条有厚度的丝带而不是排字。

### 碗里一颗金球
- R 的字腔正好是一只「碗」。把主色板里已有的金（`--ui-gold` 一系：`#FFF0BE → #F6C868 → #C98F2C`）做成一颗带柔光与高光的金球放在碗中：既是抽奖碗里那颗被抽中的球，也是整张图唯一的暖色，冷绿底上一眼就落在它身上。
- 这是整枚图标唯一的「实体」色块，其余全是点阵，主次因此非常清楚。

### 笔尖散粒
- 右腿从肩部 42 半宽一路收到笔尖 14 半宽，最后约 7.5% 的弧长进入「溶解区」：区内点径按确定性随机衰减、位置沿法线漂移、随机丢点，再沿尾部外侧洒一把游离小粒子（最多 72 颗、越远越小、过小的直接丢弃）。远看是 R 的尖脚散成一把火星，近看每颗点的位置都固定可复现。

### 全平台落地
- **Android 自适应图标**：新增 `android/app/res/mipmap-anydpi-v26/ic_launcher.xml`（背景 `@color/ic_launcher_background = #030504`、前景 `@mipmap/ic_launcher_foreground`、Android 13+ 主题图标用的 `@mipmap/ic_launcher_monochrome`）。项目 `minSdk 26`，所有设备都走自适应图标：圆形、圆角方形、squircle 遮罩下字都不被裁切。
- **前景 / 单色 PNG**：5 个密度（108 / 162 / 216 / 324 / 432 px，对应 108dp 画布）各补 `ic_launcher_foreground.png` 与 `ic_launcher_monochrome.png`；前景内容按包围盒居中、按最远点收进 72dp 安全圆（缩放 0.625），单色版为白色点阵 + 白色金球（外加一圈细环，主题取色后仍分得清球与碗）。
- **旧版 PNG**：5 个密度 `ic_launcher.png`（48 / 72 / 96 / 144 / 192）同步换成新版点阵 R，圆角 22.6%、四角透明，作为非自适应场景的回退。
- **网页 / PWA**：`icons/app-icon.svg` 改为圆角黑底（rx 116，与旧图标同圆角，另加一圈 10% 白描边收边）；`icons/app-icon-maskable.svg` 改为满幅黑底，内容按包围盒居中、收进半径 200 的安全圆（缩放 0.767）。
- **favicon**：`random-picker.html` 内联 favicon 换成 32 视窗的简化版 —— 黑底圆角方块 + 4.4 宽的实心 R 三笔（同样的右上亮、左下暗渐变）+ 金球，16px 仍读得出 R 与金球。

### 兼容
- 页面本体只改了 `<link rel="icon">` 一行（第 14 行，内联 data URI，仍零外链），界面、算法、数据结构、凭证均未改。

## 兼容与升级
- **Android**：与 v2.0.0 / v2.1.x / v2.2.x / v2.3.x / v2.4.x 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.4.1 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（372,294 B，纯 LF、UTF-8 无 BOM、零外链，SHA-256 `45617f62bf7051d4ea58200ce59455a3743353d613fdf1e273ae0315620a13d2`）
- Android APK：`random-picker-v2.5.0.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布前门禁
- `_smoke.py` 37 项、`_smoke5.py` 12 项在改 favicon 后重跑全通过（含无 JS 错误），页面其余部分未动。
- 图标资产核验：`icons/app-icon.svg` 22,312 B、`icons/app-icon-maskable.svg` 22,220 B，均为纯 LF 无 BOM；Chromium 以 `file://` 实渲染核验 40 / 48 / 56 / 72 / 96 / 120 / 150 / 220 px 在浅色、深色、浅壁纸、深壁纸下的观感；自适应前景在 72dp 圆形与圆角方形遮罩、单色前景在深绿主题底上合成核验，均无裁切；15 张 PNG 尺寸 / 通道（RGBA，alpha 0–255）逐一核对。
- 未跑真机安装与启动器实机观感确认（待安装 APK 后在系统桌面复核）。

## 发布后核验记录（2026-12-27）

- tag `v2.5.0`（附注标签，对象 `97660814`）→ `11544f2d`；提交链 `f33bf5dc`（design 图标重设计 + 安卓自适应图标 + favicon）→ `c8c24a5f`（docs README）→ `11544f2d`（chore 升版与发版说明）；Release APK CI run `52115153492` completed success；Release ID `499579029`；Pages 部署 `11544f2d` built。
- APK：`random-picker-v2.5.0.apk`，378,717 B，SHA-256 `a6bd16f192aebea1b17265f766445bf89a50affcbbcc03d15e798441b07961bd`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `RWF/Yr9wUdTqWCAM5ZRVo3QzU9YT/fHic64DFWIKE9I=` 与实算一致；签名证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.3.0 / v2.4.x 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.5.0`（`android/version.env` 中 `VERSION_CODE=12` / `VERSION_NAME=2.5.0`）。
- APK 资源核对：`res/mipmap-anydpi-v26/ic_launcher.xml` 在包内；`mipmap-{m,h,xh,xxh,xxxh}dpi-v4/` 下 `ic_launcher.png`、`ic_launcher_foreground.png`、`ic_launcher_monochrome.png` 共 15 张全部在包内（aapt2 对 foreground / monochrome 做了 PNG 重压缩，尺寸略小于源文件）。
- 页面一致性：tag `v2.5.0:random-picker.html`、Release `random-picker.html`（372,294 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `45617f62bf7051d4ea58200ce59455a3743353d613fdf1e273ae0315620a13d2`；线上 `https://qqq80.github.io/random-picker/random-picker.html` 实测 200 / 372,294 B / 同哈希；线上 `icons/app-icon.svg`（22,312 B，`3b9c3f0c…`）、`icons/app-icon-maskable.svg`（22,220 B，`5b59fc75…`）与本地一致。
- 发布前门禁：改 favicon 后重跑 `_smoke.py` 37 项、`_smoke5.py` 12 项全通过（含无 JS 错误）；图标实渲染核验（40–220px、浅 / 深 / 两种壁纸、maskable 圆形与圆角方形、自适应 72dp 圆形与圆角方形遮罩、单色主题底）无裁切；15 张 PNG 尺寸与 RGBA 通道核对通过；纯 LF 无 BOM。未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。
