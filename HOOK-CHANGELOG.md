# FontBridge Hook 更新日志

## v1.1

本次更新重点提升应用字体扫描和本地适配能力。

### 重点改进

- 本地扫描新增识别更多字体加载入口：`ResourcesCompat.getFont`、`Typeface.Builder`、`CustomFallbackBuilder`、Compose `FontFamily` 等，扫描结果不再漏掉 family / 字体路径。
- 修复扫描漏掉 family / 路径、保存后只能使用“强制接管”的问题；现在扫描到入口后会保存为正常的本地适配。
- X、Telegram 等此前会显示“扫描不到 family”的应用，现在可以正常扫描并支持替换；这类应用是本次更新的重点覆盖范围。
- 强制接管仍保留作为兜底，但普通应用优先使用扫描得到的本地适配。

### 兼容与说明

- Hook 只处理应用内 Java 字体；WebView 网页字体由 WebUI 替换（Native 调试 + CDP）独立处理。
- 同时安装 FontBridge Hook 和 FontBridge Native（Zygisk）后进入增强模式，额外启用系统字体文件重定向。
- 保留 Google 字体兼容和现有的 LSPosed / libxposed 接入。

### 升级建议

- 在字体模块的 FontBridge（Hook）卡片中选择在线安装或本地 ZIP 更新。
- 更新后重启目标 App 或手机。
- 个别应用如果扫描仍不完整，可以先使用“强制接管”作为兜底。

## v1.0

- 首个公开版本：通过 LSPosed / libxposed 在应用进程内接管 Java 字体读取。
- 支持 `Typeface.create` 系列、`Typeface.Builder`、`Resources.getFont`、`FontsContract`、`ContentResolver.query` 等入口。
- 支持应用字体适配、Google 字体兼容和本地字体扫描。
