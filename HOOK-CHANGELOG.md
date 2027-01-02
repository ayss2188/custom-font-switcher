# FontBridge Hook 更新日志

> 2027-01-02 配套说明（版本未变）：本轮没有修改 FontBridge Hook 代码，Hook 仍为 v1.2（versionCode 8）。本次更新涉及 FontBridge Native（Zygisk）v1.2 的 CDP 守护进程修复、字体测试 v1.0（versionCode 2）的外观切换，以及测试软件 WebUI / Hook 示例改为数字 + 中文两行并补齐 WebUI 示例的背景框；Hook 1.2 与以上更新配合验证正常。

## v1.2

本次更新重点修复应用内中文回退和 Android 17 上的默认字体替换。

### 修复

- 修复微信等应用出现“拉丁字母正常、中文和中文标点全部显示成方框”的问题：旧版自定义回退字体写死 `/system/fonts/NotoSansCJK-Regular.ttc`，设备上没有这个文件或回退字体构建失败时，会退到只有拉丁字形的 `Roboto-Regular.ttf`。现在改用模块同步到应用私有目录的 `fontbridge.ttf` 作为主字体（文件缺失时使用系统 `Roboto-Regular.ttf`），再通过设备自己的系统回退链（`sans-serif`）补齐中文、emoji 等字形；自建字体构建失败时保留应用原来的 Typeface，不再用只有拉丁字形的单字体顶替。
- 修正 `Typeface.create(String)` 接管读取原字体的顺序，并为 `systemForStyle` 增加空值保护，避免个别应用文字丢失或异常。
- 修复 Android 17 上 Google 设置页等 Compose 页面仍显示系统默认字体的问题：`Typeface.DEFAULT`、`Typeface.DEFAULT_BOLD`、`Typeface.SANS_SERIF` 在这些系统上是 `public static final` 字段，旧版普通反射写入会失败，且异常被吞掉。v1.2 改用 Android 内部 Unsafe 写入这些 final 静态字段（优先 `jdk.internal.misc.Unsafe`，不可用时回退尝试 `sun.misc.Unsafe`）；写入失败时保留原字体，并在日志中明确记录结果。

### 兼容与说明

- 保留 v1.1 的应用字体扫描和接管入口：`ResourcesCompat.getFont`、`Typeface.Builder`、`Typeface.CustomFallbackBuilder`、`FontFamily.Builder` 等；“强制接管”继续作为兜底。
- 本版只修改 Hook 内部的字体回退与默认字体处理，不改变系统字体挂载、FontBridge Native、LSPosed 作用域、模块脚本或 Google 组件状态。
- Google 字体替换（Google 设置页、Play 商店等）仍需要在字体模块里开启“Google 应用兼容”，并在 LSPosed 中确认对应作用域。
- 安装或更新 Hook 后请重启目标应用；需要全系统生效时重启手机一次。字体模块更新 / 卸载 Hook 或切换字体后，会自动重启已启用适配的应用。
- 微信等应用如果仍有中文方框，请先确认已安装 Hook 1.2 并重启微信，再上传完整报告；报告中请注明设备 ROM、Hook 版本，以及该应用是否开启适配或被排除。
- 从 v1.1 升级：在字体模块的 FontBridge（Hook）卡片中选择在线安装或本地 ZIP 更新，安装前会校验包签名。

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
