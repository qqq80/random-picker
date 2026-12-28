# 随机抽取 v2.6.0 发版说明

界面改造：设计规范 [soft-card-design-system](https://github.com/qqq80/soft-card-design-system) 从 v4.1 升到 v4.3。v4.3 在表现层（Expressive Tier）放开了霓虹与光谱，本版把这套语言只落在「结果落定」那一刻与大屏暗场上——中奖文字换成光谱渐变字、舞台亮起霓虹环境光、大屏切到暗场投影。核心层 `--ui-*` / `.sc-*`、六种模式的抽取算法、数据结构与 v2.5.1 完全一致。

## 本版变更

### 表现层令牌对齐 v4.3
- 内联的 Expressive 令牌升级到 v4.3：新增 `--ex-neon-lime / cyan / blue / violet / magenta / amber` 色板、`--ex-spectrum`、`--ex-grad-neon-bg`、`--ex-grad-neon-text`、`--ex-grad-spectrum-ink`、`--ex-stage-bg / ink / line / highlight`、`--ex-glow-neon-cyan`、`--ex-shadow-main` 等；保留 5 档时长、3 条曲线、70ms 错峰。
- 霓虹只叠加在舞台与大屏暗场，不进入日常界面；核心层 `--ui-*` 与 `.sc-*` 未改动。

### 中奖霓虹光谱聚光
- 抽取落定时舞台从单层极光聚光变成双层：底层 `--ex-grad-aurora`（主色 + 金色），上层 `--ex-grad-neon-bg`（品红 / 青 / 紫三处霓虹光斑），0.76s 单程淡入、不循环。
- 透明度按场景分级：浅色 .34、深色 .60、大屏 .85；卡片同时保留 1px 主色描边。

### 渐变中奖字
- 抽奖 / 选择困难 / 硬币 / 骰子的结果大字在中奖态改用光谱渐变填充（`background-clip: text`）：浅底用较深的 `--ex-grad-spectrum-ink` 保对比度，深底与大屏用 `--ex-grad-neon-text`；不支持渐变字的内核回退金色实字。
- 扫光仍保留：落定后 0.76s 单程扫光，结束回到渐变字；排序 / 分组列表文字仍为纯色。

### 大屏模式暗场投影
- `html[data-stage]` 整页切到暗场：`--ex-stage-bg` #0C1210 + 霓虹环境光；顶栏、模式按钮、舞台提示、中奖名单、凭证折叠条改用浅色半透明文字与描边。
- 大屏中奖字用 `--ex-grad-neon-text`，舞台光层透明度提到 .85。

### 霓虹彩带与两处样式修复
- canvas-confetti 从 `--ex-neon-*` 与 `--ui-gold` 取色，替代原先写死的旧色板。
- `.rp-modedots i` 过渡的未定义变量 `--ex-dur-fast` 改为 `--ui-dur-fast`（此前该过渡未生效）。
- 破坏性操作二次确认态的未定义变量 `--ui-alert` / `--ui-space-6` 改为 `--ui-warn-ink` / `--ui-on-primary` / `--ui-space-4`；确认态恢复红底反白字，浅色 / 深色对比度 5.81 / 7.32。

### 文档与预览图
- README 标到规范 4.3 并新增 v2.6 变更记录；`docs/preview-{draw,prize,dice,list,dark,stage}.jpg` 六张预览图重拍（2160×1440）。

## 兼容与升级
- **Android**：与 v2.0.0 以来各版同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.4.x / v2.5.x 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。
- **PWA 缓存**：`rp-v2.5.1` → `rp-v2.6.0`，升级后自动切到新外壳。

## 下载与核验
- 单文件网页版：`random-picker.html`（377,465 B，纯 LF、UTF-8 无 BOM、零外链，SHA-256 `18c02f41d24f665275d10beb9cb2f1a1cae09d8ba0e3ec48dbf16957844bd6ab`）
- Android APK：`random-picker-v2.6.0.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布前门禁
- Playwright 六模式回归（浅色 / 深色 / `prefers-reduced-motion` 三组）：抽奖、选择困难、硬币、摇骰子（含开盖）、随机排序、随机分组均正常出结果，无 JS 错误、无控制台报错。
- 390 / 320 宽无横向溢出；二次确认态配色计算核验（浅色 `#A34B35` / `#FFFFFF` 5.81，深色 `#E08B76` / `#08130E` 7.32）。
- 对比度核算：浅底渐变五色 on `#FFFFFF` 5.80 / 6.70 / 5.70 / 5.87 / 5.02；深底霓虹 on `#0C1210` 16.04 / 12.30 / 5.77 / 10.63。
- 六张预览图（1080×720 @2x，2160×1440）逐张目检。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。

## 发布后核验记录（2026-12-28）

- tag `v2.6.0`（附注标签，对象 `e5e2d08f`）→ `f342dbca`；提交链 `b9ca5fe` → `cec2fa5`（feat expressive 改造，原 `feat/v2.6`）→ `f342dbc`（chore 升版与发版说明）→ 本核验提交；Release APK CI run `52313582175` completed success；Pages 部署 run `52313579585` completed success（`f342dbc`）。
- Release：[`v2.6.0`](https://github.com/qqq80/random-picker/releases/tag/v2.6.0)（Release ID `500979980`），资产 3 件：`random-picker-v2.6.0.apk`（354,235 B）、`random-picker-v2.6.0.apk.sha256`、`random-picker.html`（377,465 B）；资产 digest 与本地实算一致。
- APK：SHA-256 `8e85ac83d0fbb69e1f251164c8257ff3ac93ed3317829edd3ba914f4dd9249d1`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signature Scheme v2 块存在（`APK Sig Block 42`）；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `GMAvQdJPZlJ10QvrnLLxocrgnYug4+xI2/FpV4RL1qs=` 与实算一致；签名证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.3.0 以来各版同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.6.0`（`android/version.env` 中 `VERSION_CODE=14` / `VERSION_NAME=2.6.0`）。
- 页面一致性：tag `v2.6.0:random-picker.html`、Release `random-picker.html` 与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `18c02f41d24f665275d10beb9cb2f1a1cae09d8ba0e3ec48dbf16957844bd6ab`；线上 `https://qqq80.github.io/random-picker/random-picker.html` 实测 200 / 377,465 B / 同哈希；线上 `sw.js`（1,513 B）`VER = 'rp-v2.6.0'`。
- 发布前门禁：Playwright 六模式回归（浅色 / 深色 / `prefers-reduced-motion` 三组）全部通过、无 JS 错误；390 / 320 宽无横向溢出；二次确认态与渐变字对比度核算通过；六张预览图目检通过；纯 LF 无 BOM。未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。
