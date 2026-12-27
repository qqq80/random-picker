# 随机抽取 v2.1.0 发版说明

基于 v2.0.0 的界面升级与候选项交互改造；底层公信力凭证、大名单清洗与双场景能力保持不变。

## 本版新增

### 名册卡阵（界面升级，选定方向 A）
- 候选项从散落药丸改为等高卡片网格，桌面 3 列、手机 2 列，深浅色与大字模式令牌化适配。
- 虚拟列表（>200 项）同步状态点、标签与缺席样式；桌面抽取台吸顶。

### 候选项卡片直接操作
- **点卡片 = 选中并展开快捷操作条，不再直接删除**。
- 卡片上可直接切「缺席 / 返场」、调「权重 − / +」；缺席与「名单锁定与缺席」面板共用状态，写入 `ABSENT` 审计事件并重算有效名单指纹。
- 移除改二次确认（3 秒自动解除武装）；按规范化唯一键「姓名 + #标签」精确匹配，不误伤同名不同标签。
- 名单锁定态禁止改权重与移除，但仍允许临时缺席切换。
- >200 项虚拟列表行内提供「缺席 / 返场」与「权 +1」。

### 离线下发
- Service Worker 缓存版本升至 `rp-v2.1.1`，确保 PWA 已安装用户拿到新页面。

## 兼容与升级
- **Android**：与 v2.0.0 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），v2.0.0 用户可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，只增字段，历史名单、审计事件与本地快照完整兼容。
- **三端 origin 隔离**：`file://`、GitHub Pages、`https://localhost/` 数据仍各自独立，跨端迁移请用 JSON 审计包或名单复制。

## 下载与核验
- 单文件网页版：`random-picker.html`（332,239 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.1.0.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布后核验记录（2026-12-27）

- tag `v2.1.0` → `fba7fb0`；Release APK CI run `52093958776` completed success；Release ID `499420390`。
- APK：`random-picker-v2.1.0.apk`，172,912 B，SHA-256 `e1f74d67e43bb74b4becbe6ded1873cc197c107a766872342879353874c3b9cf`（与 Release asset digest 一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `DtT0eO63YfHElD4VVTPl9GqpFXErqQJe6SEjEatAjaw=` 与实算一致；证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.0.0 同一密钥，可覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.1.0`（`android/version.env` 中 `VERSION_CODE=5` / `VERSION_NAME=2.1.0`）。
- 页面一致性：tag `v2.1.0:random-picker.html`、Release `random-picker.html`（332,239 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `0ed4f478eeb761f1c4943e155533e5f46aa915712ba9025ee9212311ab408dac`。
- 发布前门禁：静态门禁 PASS（纯 LF 4,408 行、外链 0、内联 JS 8 块）；E1–E6 回归全 PASS；Playwright 桌面浅色/深色/手机浅色零溢出零 JS 错误，卡片选中展开、缺席返场+审计、权重±保留标签、二次确认与 3 秒解除、锁定态限制、虚拟列表行内操作全通过。
- 仍待补做：真机 30 分钟基准 + 200 次连续抽取（崩溃/ANR/白屏 = 0）与 `TC-F10-N04` 覆盖安装演练实跑记录；一次性 PAT 吊销；签名密钥离线介质备份。
