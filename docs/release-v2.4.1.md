# 随机抽取 v2.4.1 发版说明

两处界面小修：打开「抽取设置」不再自动聚焦数字输入框（手机不会一开抽屉就弹输入法）；名单卡片的移除「×」不再压住状态点。抽取算法、数据结构、公信力凭证与 v2.4.0 完全一致。

## 本版修复

### 打开抽取设置不再弹输入法
- 原因：「每次抽取数量」在数量为 1 时「−」按钮是禁用态，抽屉里第一个可用控件正好是数字输入框；打开抽屉时把焦点给了它，手机上就立刻唤起数字输入法。
- 现在打开抽屉把焦点落在抽屉容器本身（`tabindex="-1"`，不显示焦点框），手机打开设置不再被键盘顶起来。
- 键盘用户按 `Tab` 仍可正常进入抽屉内的控件，`Esc` 关闭后焦点回到「抽取设置」摘要条。

### 名单卡片的移除 × 归位
- 原因：× 原来绝对定位在卡片右上角，与同一位置的候选项状态点（未抽 / 已抽 / 缺席）重叠，看起来像「×」下面挂了个圆点。
- 现在 × 排进名称行：名称（过长照常省略号）→ 状态点 → × 依次靠右对齐，同一行不重叠、不遮名字、不超出卡片。
- 可点区从 24×24 放大到 28×28；点一次进入「确认?」态时按钮在卡内展开，不压住名字与状态点，再点一次才真正移除（3 秒自动解除武装的规则不变）。
- 多选模式仍是勾选圈在卡片上方、不显示 ×；360 / 320px 窄屏与桌面双栏布局同步生效。

## 兼容与升级
- **Android**：与 v2.0.0 / v2.1.x / v2.2.x / v2.3.0 / v2.4.0 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.4.0 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（371,739 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.4.1.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布后核验记录（2026-12-27）

- tag `v2.4.1`（附注标签，对象 `b3122b55`）→ `50b6f109`；提交链 `0ba9ac84`（fix 焦点 + × 归位）→ `8a858c6f`（docs README）→ `50b6f109`（chore 升版与发版说明）；Release APK CI run `52111930259` completed success；Release ID `499554923`。
- APK：`random-picker-v2.4.1.apk`，181,104 B，SHA-256 `a963ca6da21a5f6cb6c4af964a3eca1680b402463395c2affd6dad6524b7405d`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `N89hZaqResVQDHmAtle2wNrGK7JT3jbJwZs34+b6Mb4=` 与实算一致；签名证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.4.0 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.4.1`（`android/version.env` 中 `VERSION_CODE=11` / `VERSION_NAME=2.4.1`）。
- 页面一致性：tag `v2.4.1:random-picker.html`、Release `random-picker.html`（371,739 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `37cf6165aa917ac5500c7980b657b6c0dac62bb253de36c9c19b37e3e6fa31be`。
- 发布前门禁：`_smoke5.py` 12 项全通过（打开设置焦点落在抽屉容器 `#setSheet` 而非数字输入框、容器无焦点框、Tab 进入抽屉内可操作控件、Esc 关闭后焦点回到 `#btnOpenSet`；名单卡片 × 与状态点不重叠 / 在卡内 / 同一行 / 28×28；点 × 进「确认?」态不压名字、不改选中态；再点一次真正移除；360 与 320px 不重叠不横向溢出；桌面 1280 两栏不重叠；多选态无 ×、勾选框保留；无 JS 错误）；回归 `_smoke.py` 37 项、`_smoke2.py` 11 项、`_smoke3.py` 20 项、`_smoke_p1.py` 9 项、`_smoke4.py` 16 项全通过，共 105 项；目视核验设置抽屉、390 / 320px 卡片（普通 / 选中 / 确认态）、长名字省略号截断、标签与权重角标、多选态；静态门禁 ID 无重复、`$()` 引用完整、纯 LF 无 BOM（371,739 B）；未跑 E1–E6 全量回归与真机覆盖安装演练。
