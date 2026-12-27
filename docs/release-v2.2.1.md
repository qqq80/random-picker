# 随机抽取 v2.2.1 发版说明

两个抽取正确性修复：不放回池不再放回缺席者、加权 / 标签抽法按唯一键结算。界面、数据格式、公信力凭证结构与 v2.2.0 一致。

## 本版修复

### 缺席者不再回到不放回池
- 开了「抽过不再抽」后，点「重置不放回」时池子与抽样引擎都会排除当前缺席名单；重新载入 / 导入 / 清空重填名单时同样排除。以前重置会把缺席者一起放回池里，重置后可能抽到已标缺席的人，且与凭证里的「有效池人数」不一致。
- 「重置不放回」后即刻再抽，有效池 = 实抽池，凭证规则快照里的池人数与实际抽样一致。

### 加权 / 带标签抽法的不放回记名修正
- 以前用权重或「每个标签最多 N 人」时，不放回只按姓名记已抽，已抽中的人仍留在池里，可能被重复抽中；现在与普通不放回一致按唯一键记已抽，抽完即止并提示「本轮已抽完，点重置不放回」，撤销后正确回到池中。

### 同名候选项各算各的
- 加权抽样与标签名额改为按「姓名 + #标签」唯一键查表：
  - `张三#技术部` 与 `张三#产品部` 各占各自部门名额（「每个标签最多 1 人」时两人可在同一轮同时抽中；同一标签的 `张三#技术部` 与 `李四#技术部` 仍只出 1 人）。
  - 同名不同权重的候选项不再互相覆盖权重。
  - 凭证里的结果键对应到具体条目，而不是只对应姓名。

### 离线下发
- Service Worker 缓存版本升至 `rp-v2.2.1`，确保 PWA 已安装用户拿到新页面。

## 兼容与升级
- **Android**：与 v2.0.0 / v2.1.x / v2.2.0 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.2.0 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（357,523 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.2.1.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布后核验记录（2026-12-27）

- tag `v2.2.1`（附注标签，对象 `c471a2e8`）→ `dcb0fc2e`；提交链 `f81d002a`（fix 抽取逻辑）→ `708a8ee1`（docs README）→ `dcb0fc2e`（chore 升版与发版说明）；Release APK CI run `52105814145` completed success；Release ID `499507687`。
- APK：`random-picker-v2.2.1.apk`，177,008 B，SHA-256 `58391dad5a8dc4d45e5c99ebcd429489a3987e4d320bf667b17ca29e19b62160`（与 Release asset digest 一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `dRSSUfrNmni8tqut5Bw7PAJSnrCT2Xorr25483m2HNg=` 与实算一致；证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.2.0 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.2.1`（`android/version.env` 中 `VERSION_CODE=8` / `VERSION_NAME=2.2.1`）。
- 页面一致性：tag `v2.2.1:random-picker.html`、Release `random-picker.html`（357,523 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `75149251facd9a78bcb6abade41c3b3c02529eb093d97a2baf6e78f379b61cd8`。
- 修复专项回归（`_smoke_p1.py` 9 项全通过）：缺席者 + 重置不放回连抽 15 次不出缺席者；加权不放回 3 次抽满 3 个不同的人、第 4 次提示抽完、名单标已抽 3 项、撤销后该人回池并可再抽；同名不同标签 `cap=1` 时同一轮可同时抽中「张三/张三」；同名同标签跨轮各自占名额（6 轮均为 2 人，技术部 + 产品部各 1）。
- 发布前门禁：原有 `_smoke.py` 38 项与 `_smoke2.py` 8 项仍全通过，共 55 项；静态门禁 149 个 ID 无重复、`$()` 引用无缺失、纯 LF 无 BOM；未跑 E1–E6 全量回归与真机覆盖安装演练。
