# FontBridge Native v1.2

## 2027-01-02 更新（versionCode 10005）

- 修复 CDP 守护进程在 WebView target 关闭 / 重建后不再接管新 target，导致测试软件切换主题、重新创建 WebView 后显示“未检测到 CDP 注入”的问题。
- 修复 CDP 本地代理半关闭死锁：WebView 进程退出或 target 断开时现在会关闭双向连接并释放 socket，守护进程可以重新扫描并接入新 target。
- 修复注入脚本在 `<head>` 尚未创建时把样式挂到 Document 根、以及重复写入字体样式的问题；收到 `Inspector.detached` / `target_closed` 时会主动结束旧连接。
- 需配合字体测试 v1.0（versionCode 2）使用；安装 Native 后需要重启手机生效。

# FontBridge Native v1.1

## 2026-12-31 更新（versionCode 10003）

- 新增 Firefox / Fenix 等 Gecko 浏览器的 Native 字体重定向支持：当 WebView 接管已开启，且 Firefox 系应用位于 `webview_packages` 名单中时，启用字体文件 Hook；不再依赖字体 Hook 应用名单或 LSPosed Java Hook。
- 完善 Native 卸载清理：移除 Firefox `user.js` 中的 FBN 配置块，以及运行状态、临时文件和 Native 暂存文件。
- 包含 v1.1 / 10002 的 WebView / XWeb 接管修复；安装或更新后需要重启手机。

## 2026-12-31 线上修复重发（版本号仍为 v1.1，versionCode 10002）

- 修复开启 WebView / XWeb 接管后，界面显示已开启但实际不生效的问题。
- Native 的 WebView / XWeb 注入不再依赖 Native 字体 Hook 的应用名单；即使字体 Hook 关闭、字体名单为空，仍按 `webview_packages` / `xweb_packages` 正常接管。
- 修复 CDP 守护进程忽略 `webview_packages`、错误使用字体 Hook 名单过滤 WebView 目标的问题。
- 已安装旧 v1.1 的用户更新后需要重启一次，重启后生效。

## 2026-12-31 修复

- 字体重定向不再对所有应用生效：开机时按适配页已开启适配的应用（`fontbridge_allow` 且无 `fontbridge_off`）生成 Native 名单，配置固定为 `all=0`，未勾选的应用不注入。
- 没有勾选应用或当前没有活动字体时，不启用 Native 字体 Hook。
- 在适配页勾选或取消勾选应用后，需要重启手机，重启后按新名单注入。
- 包含 v1.0 的 `webview_zygote` 修复、WebView / XWeb 调试和 CDP 接管逻辑。

# FontBridge Native v1.0

## 2026-12-28 线上修复重发（版本号仍为 v1.0）

- 修复开启全局 WebUI 替换后，`webview_zygote` 被 Native 误注入并崩溃，导致 KSU WebUI 白屏、浏览器和 WebView 应用打不开的问题。
- 不再在 child zygote、`webview_zygote`、`app_zygote` 等预 fork 进程中启用字体 Hook 或启动刷新线程。
- WebView / XWeb 调试仍只在目标应用进程中启用，系统字体重定向和 CDP 接管保持不变。
- 安装或更新后需要重启手机。

## 它是什么

FontBridge Native 是一个通过 Zygisk 注入到 App 进程里的原生组件，是 FontBridge 的可选搭配组件。

它和 FontBridge Hook 的分工不同：

```text
Hook：应用内 Java 字体替换
Native：进程级系统字体文件重定向，以及 WebView / XWeb 调试支持
```

Hook 主要处理走 Java Typeface 的字体；有些 App 会直接读取系统字体文件，或者使用原生渲染流程，这时需要 Native 在进程里拦截文件打开操作，把系统字体文件重定向到用户选择的字体。两者同时安装时是增强模式，只安装 Hook 时是基础模式。

## 能做什么

- Zygisk arm64 / armv7 原生组件。
- 系统字体文件重定向：让直接读取系统字体文件的应用也使用用户字体。
- 强制开启 WebView debugging，并尽力开启 XWeb debugging，为网页字体处理提供调试基础。
- 配合 CDP daemon 处理网页字体注入。
- 支持全局开关和本地应用列表。
- 支持本地 ZIP、阿里云 OSS、GitHub 三种安装来源。

## 安装与校验

- 主模块发布包不内置 Native 和 `zygisk/` 文件。
- 只能从模块 UI 选择本地 Native ZIP，或从阿里云 OSS / GitHub 下载 ZIP 后安装。
- 安装前会校验 Native 包的签名和 `native.prop` / `module.prop`。
- 安装完成后需要重启手机才会加载 Zygisk 组件。
- 卸载 Native 后会标记清理，重启时移除 `zygisk/` 和 Native 运行文件。

## Zygisk 依赖

- Magisk：可以开启 Magisk 内置 Zygisk，或使用 Zygisk Next / ReZygisk。
- KernelSU / APatch：没有内置 Zygisk，需要 Zygisk Next 或 ReZygisk 之类的提供者。
- 没有可用的 Zygisk 提供者时，Native 不会注入；Hook 仍可独立工作。

## 本次发布

- 首个公开版本 `v1.0`。
- 精简为系统字体文件重定向和 WebView / XWeb debugging。
- 移除旧版 AAssetManager、Skyline / TxtMeasure、Flutter / wxalite、FreeType 等适配线。
