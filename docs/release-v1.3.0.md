## 这次更新：装成 App

在线地址 https://qqq80.github.io/random-picker/ 现在是一个可安装的 Web App：独立窗口、自带图标、断网也能用。

### 安装方式

- **Android Chrome / Edge**：打开页面 → 「安装应用」/「添加到主屏幕」
- **iOS Safari**：「分享」→「添加到主屏幕」（Safari 不会弹自动安装提示）
- **桌面 Chrome / Edge**：地址栏右侧安装图标，或菜单 →「安装 随机抽取」

装好后从桌面图标启动，没有地址栏，跟原生应用一样；「偏好设置 → 安装到桌面」里也放了入口，浏览器不支持时给提示，不做僵尸按钮。

### 技术细节

- `manifest.webmanifest`：名称、图标（SVG，`any` + `maskable` 两种用途）、`display: standalone`、主题色
- `sw.js`：Service Worker 缓存应用外壳，页面导航网络优先、断网回落缓存；版本号 `rp-vN`，升级即换新
- 状态栏配色跟随深浅色主题（`theme-color` 随 `data-theme` 同步更新）
- 数据仍然只存在本机 `localStorage`，不上传任何服务器
- `file://` 本地打开时自动跳过 Service Worker，功能与之前完全一致

### 说明

页面本体仍是单文件：`random-picker.html` 可以直接下载、微信/网盘分享，双击即开；PWA 的三个附属文件只在上线安装时用到。
