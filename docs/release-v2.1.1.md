# 随机抽取 v2.1.1 发版说明

界面清爽度与设置入口调整；抽取逻辑、数据格式、公信力凭证与 v2.1.0 完全一致。

## 本版变更

### 移除底部常驻提示
- 删掉贴在页面底部的「离线单机」常驻字样，抽奖舞台、名单列表与多中奖人名区不再被这行小字压住。

### 新增「设置」页
- 底部悬浮胶囊导航由 3 个入口变为 4 个：抽取 / 名单 / 记录 / **设置**。
- 设置页三张卡片：
  - **外观与显示**：深色模式、大字模式。与顶栏的同名按钮共用一份状态，任一处切换，另一处文案即时同步。
  - **本机与数据**：原「离线单机」说明迁到这里；数据只存本机浏览器、零外链离线可用。
  - **关于**：项目地址 https://github.com/qqq80/random-picker 。
- 大屏演示模式下设置页随其它非舞台元素一起隐藏，不影响投影。

### 修复：名单页候选项操作条错位
- 点开某个候选项后展开的快捷操作条（缺席 / 返场、权重 − / +）在窄屏上会挤成错位的一团。
- 改为两列等宽网格，「权重 − / +」独占整行居中排布，桌面与手机、浅色与深色、常规与大字模式下都对齐。

### 离线下发
- Service Worker 缓存版本升至 `rp-v2.1.2`，确保 PWA 已安装用户拿到新页面。

## 兼容与升级
- **Android**：与 v2.0.0 / v2.1.0 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.1.0 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（335,615 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.1.1.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布后核验记录（2026-12-27）

- tag `v2.1.1`（附注标签，对象 `d8cec94d`）→ `43343233`；Release APK CI run `52101377541` completed success；Release ID `499470325`。
- APK：`random-picker-v2.1.1.apk`，172,912 B，SHA-256 `d110bded51530d1722c57fa6375fd445809c8453032853f776b7c72f5c6b255c`（与 Release asset digest 一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `GBALSKIRjdHQI2s25H183+9RgoyhkJKPSgcYD10NyJ0=` 与实算一致；证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.1.0 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.1.1`（`android/version.env` 中 `VERSION_CODE=6` / `VERSION_NAME=2.1.1`）。
- 页面一致性：tag `v2.1.1:random-picker.html`、Release `random-picker.html`（335,615 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `18100b48a2118dd1d0236b36e47d7cdfef51828ca190928f4a07180f5d0dc89d`。
- 备注：首次构建 run `52100763105` 对应轻量标签，随后改为附注标签并重建（run `52101377541`），APK 哈希以本次 `d110bded…255c` 为准。
- 发布前门禁：Edge 无头冒烟通过（四页切换、设置页文案与外观联动、设置页项目地址链接、候选项操作条 500px 窄卡无溢出、权重 +1 生效、无横向溢出零 JS 错误）；未跑 E1–E6 全量回归与真机覆盖安装演练。
