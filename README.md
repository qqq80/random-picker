# 随机抽取 · Random Picker

一个**单文件、零外链、离线可用**的随机抽取器：抽奖、选择困难、抛硬币、摇骰子、随机排序、随机分组，一个 HTML 全搞定。
界面按 [soft-card-design-system](https://github.com/qqq80/soft-card-design-system)（v4.1）实现：浅灰底 + 大圆角白卡片 + 单一翡翠绿主色 + 悬浮毛玻璃胶囊；自带深色模式与大字模式。

**在线体验**：https://qqq80.github.io/random-picker/
**直接下载**：`random-picker.html`（约 170 KB，双击打开即可，可微信/网盘直接分享）

| 抽奖结果 | 摇骰子开盖 | 深色模式 |
|---|---|---|
| ![抽奖结果](docs/preview-draw.jpg) | ![摇骰子](docs/preview-dice.jpg) | ![深色模式](docs/preview-dark.jpg) |

## 功能

**四种模式（顶部胶囊分段切换）**

- **抽奖**：一次抽 1–99 个（`− / 数字 / +` 步进器 + `1 / 2 / 3 / 5 / 10` 快捷预设），支持「抽过的不再抽」不放回池、随时「重置不放回池」；可开启/关闭音效与彩带。
- **选择困难**：从名单里随机挑一个替你拿主意，自动减速停稳。
- **抛硬币**：CSS 3D 金币抛起翻转、落地回弹、金色光环 + 彩带，结果自动累计（正面 / 反面胜场）并写入记录。
- **摇骰子**：可选 1–6 颗骰子；骰盅盖着摇，摇完主按钮变成「打开盖子」，点开才揭晓点数，显示每颗点数与合计，并写入记录。

**名单管理（「名单」页）**

- 粘贴即识别：逗号、顿号、分号、换行等分隔符自动拆分
- 4 套内置模板：部门抽奖 / 聚餐去哪 / 周末计划 / 团队分组（底部弹层选择）
- 支持导入 `.txt` / `.csv`，一键去重
- 随机排序（洗牌）输出完整列表；随机分组 2–50 组
- 每个候选项可单独移除，自动保存在本机

**记录与设置（「记录」页 / 顶栏）**

- 每次结果（含时间、模式）按**随机类型分组**展示：抽奖 / 选择困难 / 抛硬币 / 摇骰子 / 随机列表 / 随机分组，顶部胶囊可按类型筛选，点击分组标题可折叠展开，组内按时间倒序
- 清空记录时同步重置硬币累计（旧记录里的「抽取 / 决定」会自动归入「抽奖 / 选择困难」）
- 结果一键复制
- 顶栏：深浅色切换、大字模式
- 底部悬浮胶囊导航：抽取 / 名单 / 记录，带滑动指示器回弹动效

**无障碍与兼容性**

- 支持 `prefers-reduced-motion`：跳过滚动、抛硬币与摇骰子动画，直接出结果 / 进入待开盖
- 步进器与开关均带 `role` / `aria-*` 标签；硬编码边界（1–99 / 2–50 / 1–6）
- 390px / 320px 移动端无横向溢出，深浅色 × 标准 / 大字六种组合均通过

## 使用

离线使用：下载 `random-picker.html`，用任意现代浏览器（Chrome / Edge / Safari / 微信内置浏览器等）打开即可，无需联网、无需构建。

本地开发：直接编辑 `random-picker.html`，CSS 令牌、设计规范样式与三个开源库均已内联在文件中。

## 技术栈与开源致谢

所有第三方资产均已内联打包进单文件，运行时**不请求任何外部资源**。

| 组件 | 版本 | 许可 | 用途 |
|---|---|---|---|
| [soft-card-design-system](https://github.com/qqq80/soft-card-design-system) | 4.1 | MIT | 设计规范：设计令牌、卡片、按钮、分段、开关、步进器、弹层、底栏胶囊 |
| [random-js](https://github.com/bocianu/random-js) | 2.1.0 | MIT | 随机引擎（优先 `crypto.getRandomValues`，回退 MT19937）：抽样、洗牌、抛硬币、骰子 |
| [GSAP](https://gsap.com) | 3.12.5 | MIT | 滚动减速时间轴、硬币 / 骰盅 / 开盖与入场动效 |
| [canvas-confetti](https://github.com/catdad/canvas-confetti) | 1.9.3 | MIT | 中奖 / 开盖彩带特效 |

## 项目结构

```
random-picker/
├── random-picker.html   # 应用本体（单文件，含内联的设计令牌与开源库）
├── index.html           # GitHub Pages 入口，跳转到 random-picker.html
├── docs/                # README 预览图
├── LICENSE              # MIT
└── README.md
```

## 浏览器支持

Chrome / Edge / Safari / Firefox 近两年版本，以及主流 Android / iOS 内置浏览器。依赖 CSS 自定义属性、`backdrop-filter`、`aspect-ratio`、Web Crypto 与 `localStorage`；数据只保存在本机浏览器，不上传任何服务器。

## License

本仓库代码采用 [MIT License](LICENSE)。内联的第三方库（random-js、GSAP、canvas-confetti、soft-card-design-system）同样为 MIT 许可，版权归各自作者所有。
