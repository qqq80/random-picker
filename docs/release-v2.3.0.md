# 随机抽取 v2.3.0 发版说明

模式切换重做：六个模式不再挤在一条分段里，改为「当前模式按钮点开六选一」+「舞台左右滑动切换」。抽取算法、数据格式、公信力凭证与 v2.2.1 完全一致。

## 本版变更

### 六选一：点一下当前模式
- 抽取页顶部只留一个当前模式按钮（如「摇骰子 ⌄」），点开从底部弹出六选一列表：抽奖 / 选择困难 / 抛硬币 / 摇骰子 / 随机排序 / 随机分组，每项带一句说明，当前项主色高亮并打勾，选完自动收起。
- 右侧 6 个小圆点指示当前在第几个模式（当前项拉长为主色胶囊）。
- 原来六个分段按钮在 360px 手机上每项只剩 47px 宽，现在不再折行、不再挤字，大字模式与 320px 超窄屏同样宽松。

### 左右滑动切模式
- 在抽取舞台上左滑切下一个模式、右滑切上一个，切到首尾会自动绕回。
- 只在横向位移超过 56px 且以横向为主、且在 0.8 秒内完成时才触发；纵向滚动、点按按钮、在结果列表里滑动都不会误切。
- 切换时结果区有一小段位移过渡，并轻提示当前模式名；设置抽屉 / 模式弹层打开时滑动不生效。

### 其它
- 大屏演示模式：当前模式按钮居中显示，仍可点开切换。
- 键盘 `1`–`6` 直接切六种模式、`Esc` 关闭模式弹层（与其他弹层一致）保持不变。
- Service Worker 缓存版本升至 `rp-v2.3.0`，确保 PWA 已安装用户拿到新页面。

## 兼容与升级
- **Android**：与 v2.0.0 / v2.1.x / v2.2.x 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.2.1 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（362,698 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.3.0.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布后核验记录（2026-12-27）

- tag `v2.3.0`（附注标签，对象 `87cd9cd1`）→ `3eb9a619`；提交链 `5a46f061`（feat 模式切换）→ `b0462517`（docs README）→ `3eb9a619`（chore 升版与发版说明）；Release APK CI run `52107810852` completed success；Release ID `499522623`。
- APK：`random-picker-v2.3.0.apk`，181,104 B，SHA-256 `490e1e6c4845961b2940f3d4547f1fa54cc67a94e6ae4ef2f0b39f585b581c89`（与 Release asset digest 一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `1Beg6woRO4HWS0wUOQTtZE7g6E4HiT6xjSkxjlrVFL4=` 与实算一致；证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.2.1 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.3.0`（`android/version.env` 中 `VERSION_CODE=9` / `VERSION_NAME=2.3.0`）。
- 页面一致性：tag `v2.3.0:random-picker.html`、Release `random-picker.html`（362,698 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `d417a0eb0a113b81d64b4c143904ed644ee0e84e07893eb18d29318e5ad514be`。
- 发布前门禁：`_smoke3.py` 20 项全通过（旧六段移除、模式按钮显示抽奖、6 个指示点、点开弹层 6 项且当前项高亮、点选摇骰子后按钮/指示点/弹层同步收起、左滑两次 抽奖→选择困难→抛硬币、右滑返回、纵向/短距离/按钮上划过不误切、键盘 1 与 6、Esc 关闭、抽取页高 438px、360/320px 与大字模式模式条不溢出）；`_smoke.py` 37 项、`_smoke2.py` 11 项（320px 弹层 6 项不出屏、多选提示条与批量条位置）、`_smoke_p1.py` 9 项全通过，共 77 项；大屏模式模式按钮居中、可点开切换（截图核验）；静态门禁 ID 无重复、`$()` 引用完整、纯 LF 无 BOM；未跑 E1–E6 全量回归与真机覆盖安装演练。
