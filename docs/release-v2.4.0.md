# 随机抽取 v2.4.0 发版说明

界面花哨化：六个模式各配一个线性图标，模式弹层改成 2×3 图标卡片网格，结果落定时加一点俏皮动效。抽取算法、数据结构、公信力凭证与 v2.3.0 完全一致。

## 本版变更

### 一模式一图标
- 六个模式各有一个内联 SVG 线性图标（24 视窗、1.9 笔触、圆头圆角，颜色走 `currentColor`）：抽奖 = 星标、选择困难 = 分岔路箭头、抛硬币 = 硬币（¥）、摇骰子 = 骰子、随机排序 = 交叉箭头、随机分组 = 四宫格。
- 图标全部写在页面里，零外链，离线可用。

### 当前模式按钮带图标块
- 抽取页顶部模式按钮左侧多了一枚图标块，直接借用 soft-card-design-system Expressive 规范里 `.sc-r-ico` 的样式：28×28、圆角 12、`primary-soft` 底 + 主色笔触。
- 切模式（点选、左右滑动、键盘 `1`–`6`）时图标随模式换图，并轻弹一次（`--ex-ease-pop`，0.55 → 1）。

### 模式弹层：2 列 × 3 行图标卡片
- 原来单列六行列表改成 2 列 × 3 行图标卡片：每张卡片为 34×34 图标块（`.sc-r-ico` 同款）+ 模式名 + 一句短说明（说明压到一行内，320px 也放得下）。
- 选中卡片：整卡主色浅底 + 描边，图标块反色为实心主色；右上角骑一枚贴纸式对勾角标（不占文字宽度）。
- 每次打开卡片按 `--ex-stagger` 70ms 错峰入场（位移 + 轻微缩放 + 淡入）。
- 点击 / 键盘 / 焦点行为、`role="listbox"` 语义与原有选择器（`.rp-pick-opt[data-mode]`、`.on`、`aria-selected`）保持不变。

### 结果落定的俏皮动效（单次、不循环）
- **文字扫光**：抽奖 / 选择困难 / 抛硬币 / 摇骰子落定时，结果文字一次单程扫光（`--ex-dur-hero` 0.76s、`--ex-ease-sweep`，只动 `background-position`），结束即摘掉 `.sheen` 回到纯 `--ui-gold-ink`。
- **徽标弹入**：中奖徽标转金时弹入一次（`--ex-ease-pop` / `--ex-dur-scene`），连续两轮中奖也能重新触发。
- **中奖贴纸微倾**：多人中奖 chips 在错峰落位后带 ±2° 上下的微倾（3 个一组循环），落定后保持微倾，像随手贴上去的贴纸；原来重复叠加的 GSAP 淡入已移除，统一由 CSS 一条动画完成。

### 减弱动态与降级
- `prefers-reduced-motion: reduce`：卡片直接是终态（无动画、立即可见），不切图标弹动、不扫光、不弹徽标、贴纸不倾斜、文字保持实色可读。
- 不支持 `background-clip: text` 的旧内核直接不启用扫光，文字始终实色可读（`@supports` 保护）。

### 尺寸适配
- 390 / 360 / 320px、大字模式、深色模式与大屏演示模式下按钮与卡片都不折行、不溢出；320px 下卡片自动收紧内边距并把图标块 34 → 30。
- 抽取页高度不变（390px 下 438px）；大屏模式下模式按钮居中、图标块放大到 34×34。

## 兼容与升级
- **Android**：与 v2.0.0 / v2.1.x / v2.2.x / v2.3.0 使用同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.3.0 可直接覆盖安装并继承本机数据；v1.4.1 及更早版本仍须先卸载重装，详见 `docs/release-v2.0.0.md`。
- **数据**：`schema_version=2.0` 不变，无字段增删，历史名单、审计事件与本地快照完整兼容。

## 下载与核验
- 单文件网页版：`random-picker.html`（371,084 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.4.0.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布后核验记录（2026-12-27）

- tag `v2.4.0`（附注标签，对象 `ee24186a`）→ `19ff4946`；提交链 `c58d8ba5`（feat 图标卡片）→ `82213aa7`（docs README）→ `19ff4946`（chore 升版与发版说明）；Release APK CI run `52110503427` completed success；Release ID `499543671`。
- APK：`random-picker-v2.4.0.apk`，181,104 B，SHA-256 `ab3c8a342b30afd125afd105901b3fbe369c9a92016c7ea4e9bb56a331975d84`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signature Scheme v2 块存在；v1 `MANIFEST.MF` 中 `assets/random-picker.html` 摘要 `OF2WdlafzoNva6cwubZIo9gnK4c1rnVYJ4uqParTYWo=` 与实算一致；签名证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`，与 v2.3.0 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionName=2.4.0`（`android/version.env` 中 `VERSION_CODE=10` / `VERSION_NAME=2.4.0`）。
- 页面一致性：tag `v2.4.0:random-picker.html`、Release `random-picker.html`（371,084 B）与 APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `385d9676569fce836f6ba730b9b648a3d8272b8735ae7558278baa3daad3616a`。
- 发布前门禁：`_smoke4.py` 16 项全通过（按钮图标块 28×28/圆角 12/`primary-soft`、切模式换图并弹动、弹层 6 张 2×3 图标卡片且图标块 34×34、选中唯一 + 角标勾可见 + 入场类生效、320px 卡片两列且文字不溢出、落定扫光与徽标弹入同时触发、扫光 820ms 后摘除 `.sheen`、3 枚贴纸 3 个不同倾角、第二轮徽标再次弹入；减弱动态上下文下卡片立即可见无动画、不弹图标 / 徽标、不扫光且文字实色可读、贴纸不倾斜，均无 JS 错误）；回归 `_smoke.py` 37 项、`_smoke2.py` 11 项、`_smoke3.py` 20 项、`_smoke_p1.py` 9 项全通过，共 93 项；目视核验 390/320 弹层、大字、深色、大屏（1280×800 模式按钮居中、图标块 34×34）、3 人中奖；静态门禁 ID 无重复、`$()` 引用完整、纯 LF 无 BOM（371,084 B）；未跑 E1–E6 全量回归与真机覆盖安装演练。
