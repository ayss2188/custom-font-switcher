# FontBridge Hook 更新日志

## v1.0

- 首个公开版本。
- 接管 Java 层字体读取：`Typeface.create` 系列、`Typeface.Builder`、`Resources.getFont`、`FontsContract`、`ContentResolver.query`。
- 支持 WebView 内 CSS 字体替换。
- Google 兼容：配合字体模块停用 GMS 字体提供器，由 Hook 接管 Play 商店、Google Play 服务等 Google 应用的字体读取。
- LSPosed 推荐作用域：Play 商店、Google Play 服务。
- 安装包为 ZIP 格式，必须从字体模块的 FontBridge（Hook）卡片安装；带内置拦截，防止被 KernelSU / Magisk 当模块刷入。
- 更新包使用主项目密钥签名。
