# 随机抽取 v2.7.0 发版说明

新增「抽纸牌」模式（3 种牌堆、每次 1–5 张、放回 / 不放回可选），「选择困难」并入「抽奖」（模式精简为 6 种），界面、组件与布局整体对齐 soft-card-design-system v4.6。仍是单文件、零外链、离线可用。

## 本版变更

### 新增：抽纸牌模式（快捷键 `6`）
- **牌堆三选一**：标准 52 张（A–K）/ 无花牌 40 张（A–10）/ 数字牌 36 张（2–10），均不含大小王；切换牌堆会重洗整副牌并回到待抽状态。
- **每次 1–5 张**：步进器 + 1 / 2 / 3 / 5 快捷预设，多张依次 3D 翻牌，结果按「、」连接，可复制、可撤销；不放回时撤销把整手牌随机插回牌堆，放回时只清空牌面。
- **抽过的不再抽（与抽奖同款开关）**：开（默认）= 不放回，抽过的牌移出牌堆、同一手互不重复、牌堆不足自动重洗；关 = 放回，每张独立从整副牌抽、可重复。开关在抽牌中禁用。
- **牌面**：CardMeister（Unlicense 公有领域）单文件自定义元素 `<playing-card>`，改为内联进页面（花牌描边改中性色、补 `document.currentScript.src` 默认值 2 处最小修改，见 README / `icons/THIRD_PARTY_NOTICES.md`）；牌背与翻牌跟随 8 套主题色。
- **持久化**：写入 `rp_card_v2`（牌堆、张数、不放回、牌堆剩余），旧数据或非法值回退标准 52 张 / 每次 1 张 / 不放回，越界张数夹到 1–5。

### 合并：选择困难并入抽奖，模式精简为 6 种
- 两者共用同一套抽样引擎，差异只有按钮文案与动画时长；现删除「选择困难」，抽 1 个即随机替你拿主意。模式列表、快捷键（`1`–`6`）、摘要、设置、历史分类同步精简。
- 旧历史记录不做标签合并：「选择困难 / 决定 / 抽取」按原标签原样展示，未知标签用「抽奖」图标兜底渲染。

### 对齐设计规范 soft-card v4.6（组件 / 交互 / 布局）
- 内联规范核心样式整块升级到 v4.6，并用规范组件替换此前自拼控件：
  - **步进器** → `.sc-stepper`：键盘 `↑/↓`、`PgUp/PgDn`、`Home/End`，数字过滤与失焦夹紧，`aria-valuenow`，到界禁用，数值变化轻弹（`data-bump`），长按连发按令牌时长、松手即停；
  - **通知** → `.sc-toast-stack`：同屏最多 3 条、逐条关闭、悬停 / 聚焦暂停计时、时长读 `--ui-dur-*` 令牌；弹层打开时移到顶部，不再遮住抽屉底部；
  - **深色切换** → `.sc-theme-toggle`（顶栏 `sm` 尺寸且热区 ≥44，设置页标准尺寸，两处联动）；**大字模式** → `role="switch"` 的 `.sc-switch`；
  - **页头**：删掉与 H1 重复的品牌徽标，演示 / 全屏 / 主题 / 字号并入页头右侧；大屏模式下只保留「退出大屏 / 全屏」。
- 布局与观感：记录页操作区收成一张卡片；桌面端记录页、设置页与抽取页、名单页一致改为 7:5 双栏；工具按钮去描边；清除全部 11px 小字，说明文案改次墨色（对比度 ≥4.5:1）。

### 未改动
- 抽取算法与随机源（random-js，优先 `crypto.getRandomValues`）、加权、标签名额、不放回池、奖项、公信力凭证与 SHA-256 自检、撤销、审计包、CSV、长图导出、8 套主题色预设、应用图标与数据结构（`schema_version=2.0`）与 v2.6.2 一致；页面不含版本号字符串。

## 兼容与升级
- **Android**：与 v2.0.0 以来各版同一签名密钥（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`），已装 v2.6.2 可直接覆盖安装并继承本机数据。
- **数据**：`schema_version=2.0` 不变；新增 `rp_card_v2`；其余存储键（`rp_list_v2` / `rp_hist_v2` / `rp_opts_v2` / `rp_ui_v2` / `rp_coin_v2` / `rp_dice_v2` / `rp_prize_v2` / `rp_lock_v1`）结构不变；旧历史的旧标签原样保留。
- **快捷键**：模式 `1`–`6`，其中 `6` = 抽纸牌。
- **PWA 缓存**：`rp-v2.6.2` → `rp-v2.7.0`，升级后自动切到新外壳。

## 下载与核验
- 单文件网页版：`random-picker.html`（574,478 B，纯 LF、UTF-8 无 BOM、零外链）
- Android APK：`random-picker-v2.7.0.apk`，附 `.apk.sha256`
- 在线体验：https://qqq80.github.io/random-picker/

## 发布前门禁
- 静态门禁：纯 LF（CR 0）、UTF-8 无 BOM、DOM ID 173 个无重复、`$()` 引用 143 个全部可解析、9 段内联脚本 `node --check` 全部通过、唯一外链是「关于 → 项目地址」的 GitHub 链接（不是资源请求）、CSS 变量无未定义引用。
- Playwright v4.6 专项 43 项全过：页头结构、深色 / 大字开关联动、步进器结构与键盘 / 长按 / 输入过滤、通知 3 条上限 / 关闭 / 悬停暂停 / 自动消失、旧历史标签不合并、无控制台错误。
- Playwright 抽纸牌与合并回归全过：牌面解码成功；不放回 5 手共 25 张全部不重复、牌堆 52 → 27；放回模式可重复；6 模式与快捷键；撤销后状态正确。
- 多宽度布局（320 / 390 / 768 / 1440 × 浅 / 深）无横向溢出、触控 ≥44、抽屉与各页无横向滚动、无 JS 报错。
- axe-core（桌面 / 手机 × 抽取页 / 设置抽屉 / 名单 / 记录 / 设置页）serious / critical 0 条。
- 截图目检：桌面 / 手机、浅 / 深、抽取 / 记录 / 设置 / 抽屉 / 大屏。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。

## 发布后核验记录（2027-01-02）

- tag `v2.7.0`（附注标签，对象 `c370ae09`）→ `ecd425f`；提交链 `9b34e09`（抽纸牌模式）→ `dfd0c75` → `e435fcd` → `4a912d8` → `d17804b`（合并选择困难）→ `d3194d5`（对齐 v4.6）→ `ecd425f`（chore 升版 2.7.0 与发版说明）→ 本核验提交；Release APK CI run `53300608292` completed success；Pages 部署 run `53300607271` completed success（`ecd425f`）。
- Release：[`v2.7.0`](https://github.com/qqq80/random-picker/releases/tag/v2.7.0)（Release ID `507618911`），资产 3 件：`random-picker-v2.7.0.apk`（337,851 B）、`random-picker-v2.7.0.apk.sha256`（91 B）、`random-picker.html`（574,478 B）；资产 digest 与本地实算一致，Release 说明与 `docs/release-v2.7.0.md` 逐字节一致（5,588 B）。
- APK：SHA-256 `b9e767d3b905d0e8e3d94bbec57d3d2693c37f0047bb47167ae913b57de20f31`（与 Release asset digest 及 `.sha256` 文件一致）。
- 签名：APK Signing Block 含 v2 / v3 签名方案（证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`）；`jarsigner -verify` 输出 `jar verified.`；与 v2.6.1 / v2.6.2 同一密钥，可直接覆盖安装。
- 包信息：包名 `io.github.qqq80.randompicker`，`versionCode=17` / `versionName=2.7.0`（与 `android/version.env` 一致）。
- 页面一致性：tag `v2.7.0:random-picker.html`、Release `random-picker.html`、APK 内 `assets/random-picker.html` 与线上 Pages 页面四者 SHA-256 均为 `eea3807ac61aa5faafd5138a0a3b9f2e5a2740d603e816f2e1b452a66b167850`（574,478 B，CR 0）；线上 `sw.js` 缓存版本为 `rp-v2.7.0`。
- 未做真机安装与启动器实机观感确认（待装 APK 后在桌面复核）。
