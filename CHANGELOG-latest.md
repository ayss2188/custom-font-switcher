## v1.6.0

### 重点

**1. Google Play 商店字体兼容**

- 修复 Play 商店无法跟随系统字体的问题。
- Google 兼容负责停用/修复 GMS 字体提供器。
- FontBridge Hook 接管 Play 商店进程内的字体读取。
- 保留 NotoSansCJK 中文 fallback，避免整屏方框。
- Google 区域新增 LSPosed 状态检查：未安装 / 未启用 / 未勾选 Play/GMS / 已就绪。
- 只要求实际安装的 Play 商店和 Google Play 服务被勾选，Chrome 不再强制。
- Hook 或 LSPosed 不完整时自动关闭 Google 兼容。
- 开启兼容始终可点，条件不满足会明确提示缺什么。
- 卸载 FontBridge 自动关闭 Google 兼容。

**2. FontBridge Hook 注入层**

- 解决应用内置字体、私有字体、assets/res 字体无法被系统槽位替换的问题。
- Hook 在目标应用进程内接管：
  - Typeface.create / createFromAsset / createFromFile / Builder
  - Resources.getFont / FontsContract / ContentResolver.query
  - static Typeface 字段
  - WebView CSS 字体
- 不需要拆 APK、改签名或重打包。
- 作用域由 LSPosed 控制，只注入勾选的应用。
- 仍不支持 Flutter、native 自绘字体。

### 其他更新

- Hook 改为独立 ZIP 安装，模块不再内置 APK。
- Hook 支持本地 ZIP、阿里云 OSS、GitHub Release 安装。
- Hook 安装完成显示“重启生效”。
- Hook ZIP 增加中英文防误刷提示，防止被 KernelSU/Magisk 当模块刷入。
- Hook 更新检测和更新日志优先阿里云，3 秒失败回退 GitHub。
- 应用字体适配分类：官方 / 社区 / 本地 / 未适配，一个应用只出现在一类。
- 新增本地适配删除，删除后可重新扫描。
- 扫描改为单按钮：开始扫描自动打开 App，完成扫描切回模块点同一个按钮。
- 开始扫描、使用社区/官方适配前检查 LSPosed 作用域。
- 适配列表显示应用名称和图标，长文本自动换行。
- 分类支持展开/收起，搜索实时过滤。
- 上传带应用名称，使用模块统一 device ID。
- 官方适配只能提交文字建议，社区适配保留认同/纠正。
- 移除过的社区配置重新上传恢复 active。
- 管理端 removed 配置不再显示。
- manifest 发布失败自动重试。

### 升级说明

1. 更新模块到 v1.6.0 后重启。
2. 从 FontBridge（Hook）卡片单独安装/更新 Hook ZIP。
3. LSPosed 启用 FontBridge，勾选 Play 商店和 Google Play 服务。
4. 回模块点“检测 LSPosed”，确认已就绪。
5. 需要时再开启 Google 兼容。

### 已知限制

- Google 兼容依赖 FontBridge Hook 和 LSPosed。
- Flutter / native 自绘字体不在本版 Hook 范围。
- Gemini 等个别 Google 应用可能异常，遇到时关闭兼容并重启。
- 工作资料、分身用户可能因路径不在 user 0 而不生效。
