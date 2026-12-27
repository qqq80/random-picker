# -*- coding: utf-8 -*-
"""把 random-picker.html 改造成可安装的 PWA 外壳（幂等）。

四处改动，每处都带断言，重复执行不会叠加：
1. <head> 增加 manifest / theme-color / iOS 独立窗口 meta
2. 偏好面板增加「安装到桌面」入口行
3. 脚本尾部插入 tools/app-shell.js（状态栏配色、安装提示、Service Worker 注册）
4. README 增加「安装成 App（PWA）」章节与项目结构说明

用法：python3 tools/patch_pwa_shell.py [html 路径]
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "random-picker.html")
if not os.path.exists(path):
    raise SystemExit("找不到 " + path)

src = io.open(path, encoding="utf-8").read()
before = len(src.encode("utf-8"))

if '<link rel="manifest"' in src:
    print("html 已是 PWA 外壳，跳过")
else:
    def rep(old, new, label):
        global src
        n = src.count(old)
        if n != 1:
            raise SystemExit("%s 锚点数量异常：%d" % (label, n))
        src = src.replace(old, new, 1)
        print("ok", label)

    rep(
        '<meta name="color-scheme" content="light dark">',
        '<meta name="color-scheme" content="light dark">\n'
        '<meta name="theme-color" content="#F4F6F5">\n'
        '<meta name="mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-capable" content="yes">\n'
        '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n'
        '<meta name="apple-mobile-web-app-title" content="随机抽取">\n'
        '<link rel="manifest" href="manifest.webmanifest">',
        "head",
    )

    rep(
        '          <div class="rp-setting">\n'
        '            <span>自动保存名单</span>\n'
        '            <button class="sc-switch" id="swSave" type="button" role="switch" aria-checked="true" aria-label="自动保存名单"></button>\n'
        '          </div>',
        '          <div class="rp-setting">\n'
        '            <span>自动保存名单</span>\n'
        '            <button class="sc-switch" id="swSave" type="button" role="switch" aria-checked="true" aria-label="自动保存名单"></button>\n'
        '          </div>\n'
        '          <div class="rp-setting hidden" id="installRow">\n'
        '            <span>安装到桌面</span>\n'
        '            <button class="sc-btn-ghost rp-mini-btn" id="btnInstall" type="button">安装</button>\n'
        '          </div>',
        "install-row",
    )

    block = io.open(os.path.join(HERE, "app-shell.js"), encoding="utf-8").read().rstrip()
    anchor = ("  requestAnimationFrame(()=>{ placeIndicator($('tabbar').querySelector('.active'),false); "
              "placeSegPill(false); });\n})();")
    rep(anchor, anchor.replace("\n})();", "\n\n" + block + "\n  })();\n})();"), "app-shell")

    io.open(path, "w", encoding="utf-8", newline="").write(src)
    print("html size %d -> %d" % (before, len(src.encode("utf-8"))))

# ---------- README ----------
readme = os.path.join(ROOT, "README.md")
if os.path.exists(readme):
    r = io.open(readme, encoding="utf-8").read()
    if "## 安装成 App" in r:
        print("README 已含安装章节，跳过")
    else:
        def rrep(old, new, label):
            global r
            n = r.count(old)
            if n != 1:
                raise SystemExit("README %s 锚点数量异常：%d" % (label, n))
            r = r.replace(old, new, 1)
            print("ok readme", label)

        rrep(
            "**直接下载**：`random-picker.html`（约 220 KB，双击打开即可，可微信/网盘直接分享）",
            "**直接下载**：`random-picker.html`（约 220 KB，双击打开即可，可微信/网盘直接分享）\n"
            "**装成 App**：在线地址支持「安装到桌面」，独立窗口 + 离线可用，见[下文](#安装成-apppwa)",
            "intro",
        )
        rrep(
            "## 使用\n\n离线使用：下载 `random-picker.html`，用任意现代浏览器（Chrome / Edge / Safari / 微信内置浏览器等）打开即可，无需联网、无需构建。",
            "## 使用\n\n离线使用：下载 `random-picker.html`，用任意现代浏览器（Chrome / Edge / Safari / 微信内置浏览器等）打开即可，无需联网、无需构建。\n\n"
            "## 安装成 App（PWA）\n\n"
            "在线地址 https://qqq80.github.io/random-picker/ 带 Manifest 与 Service Worker，可装成独立应用：没有地址栏、有自己的图标、断网也能用。\n\n"
            "| 平台 | 操作 |\n|---|---|\n"
            "| Android Chrome / Edge | 打开页面 → 「安装应用 / 添加到主屏幕」→ 确认 |\n"
            "| iOS Safari | 「分享」→「添加到主屏幕」（Safari 不支持自动安装提示） |\n"
            "| 桌面 Chrome / Edge | 地址栏右侧安装图标，或菜单 →「安装 随机抽取」 |\n\n"
            "装好后从桌面图标启动即为独立窗口；「偏好设置 → 安装到桌面」里也有入口，浏览器不支持时给提示，不出现僵尸按钮。Service Worker 只缓存外壳，数据仍只存本机 `localStorage`，不上传任何服务器。",
            "section",
        )
        rrep(
            "├── random-picker.html   # 应用本体（单文件，含内联的设计令牌与开源库）\n"
            "├── index.html           # GitHub Pages 入口，跳转到 random-picker.html\n"
            "├── docs/                # README 预览图",
            "├── random-picker.html     # 应用本体（单文件，含内联的设计令牌与开源库）\n"
            "├── index.html             # GitHub Pages 入口，跳转到 random-picker.html\n"
            "├── manifest.webmanifest   # PWA 清单：名称、图标、独立窗口、主题色\n"
            "├── sw.js                  # Service Worker：外壳离线缓存（版本号 rp-vN）\n"
            "├── icons/                 # 应用图标（SVG，any + maskable 两种用途）\n"
            "├── docs/                  # README 预览图与发版说明",
            "tree",
        )
        rrep(
            "Chrome / Edge / Safari / Firefox 近两年版本，以及主流 Android / iOS 内置浏览器。",
            "Chrome / Edge / Safari / Firefox 近两年版本，以及主流 Android / iOS 内置浏览器。安装成 App 依赖 Manifest 与 Service Worker（HTTPS 下可用，`file://` 打开自动跳过，功能不受影响）。",
            "browser",
        )
        io.open(readme, "w", encoding="utf-8", newline="").write(r)
        print("readme size", len(r.encode("utf-8")))
