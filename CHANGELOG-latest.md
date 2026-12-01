## v1.6.0

### 本版最重要的两个突破

#### 一、终于解决了 Google Play 商店的字体问题

这是本版最核心的突破，不是普通功能更新。

以前普通字体模块只能替换系统字体槽位：

```text
/system/fonts
/product/fonts
/data 主题字体
```

但 Google Play 商店并不是完全从系统字体槽位读字体：

- 它通过 GMS 字体提供器获取字体；
- 它会缓存 Google Sans / ProductSans 相关字体；
- 部分版本把字体直接打包在 APK 或私有缓存里。

所以以前会出现：

- 系统字体已经换了，Play 商店还是原来的字体；
- 强行停用 GMS 字体提供器，Play 商店直接拿不到字体，出现空白、异常或闪退；
- 只换系统槽位，对 Play 商店没有真正生效；
- 只停 GMS provider，不算解决 Play 商店，只是把问题转移了。

v1.6.0 改成三层配合：

```text
普通字体模块    → 系统字体槽位
Google 兼容     → 处理 GMS 字体提供器
FontBridge Hook → 在 Play 商店进程内接管字体读取
```

关键实现：

- Hook 在 Play 商店进程内接管 `Typeface.create`、`FontsContract`、`ContentResolver.query` 等字体读取路径。
- 静态 Typeface 字段一起替换。
- 模块把当前字体同步到目标应用私有目录，Hook 从那里读取。
- 保留 NotoSansCJK 作为中文 fallback，避免 Play 商店整屏方框。
- Google 兼容不再孤立存在：
  - 没装 Hook 时不会假装能用；
  - 没勾选 Play 商店 / Google Play 服务时不能开启；
  - Hook 或 LSPosed 状态不完整时自动关闭兼容，避免 Play 商店停留在坏状态；
  - 卸载 Hook 时自动关闭兼容。

这是 Play 商店字体问题第一次被真正解决，而不是绕过。

#### 二、Hook 注入层解决了“应用内置字体替换不了”的问题

普通字体模块有一个天然上限：

```text
它只能替换系统字体槽位。
```

如果应用：

- 把字体打包在自己的 APK 里；
- 从 assets / res 读字体；
- 使用自己的私有字体文件；
- 在 Java 层自己创建 Typeface；
- 在 WebView 里用 CSS 指定字体；

那么系统槽位替换再彻底，也碰不到它。

这就是为什么以前很多 App：

```text
系统字体已经换了
但这个 App 里面还是它自己的字体
```

FontBridge Hook 走的是完全不同的路线：

```text
不修改 APK
不修改应用私有字体文件
不依赖系统字体槽位
在目标应用进程内注入
直接接管 Java 层字体读取 API
```

Hook 覆盖：

- `Typeface.create` 系列；
- `Typeface.createFromAsset`；
- `Typeface.createFromFile`；
- `Typeface.Builder`；
- `Resources.getFont`；
- `FontsContract`；
- `ContentResolver.query`；
- static Typeface 字段；
- WebView CSS 字体替换。

效果：

- 应用即使使用内置字体，也会被重定向到模块同步的字体。
- Google 应用、Play 商店字体缓存、第三方 App 自带字体，都能走同一条路。
- 不需要拆 APK、不需要改签名、不需要重打包。
- 作用域由 LSPosed 控制，只注入勾选的应用。
- Flutter / native 自绘字体仍不在本版范围。

这就是本版第二个真正解决实际问题的突破。

### Google 应用兼容

- 新增 LSPosed 状态显示：
  - 未安装
  - 未启用
  - 未勾选 Play/GMS
  - 已就绪
- 状态读取 LSPosed 实际配置，不只看 Hook 是否安装。
- 只要求手机实际安装的 Play 商店和 Google Play 服务被勾选。
- Chrome 不再作为硬性要求。
- 进入界面自动检测 Hook、LSPosed、Google 作用域。
- Hook 或 LSPosed 不完整而 Google 兼容仍开启时，自动关闭兼容。
- “开启兼容”始终可以点击：
  - 条件不满足时弹出中文说明；
  - 明确提示缺 Hook、缺 LSPosed、未启用还是未勾选作用域；
  - 提示里可以直接打开 LSPosed 或去安装 Hook。
- “修复兼容”保留真实底层动作：
  - 重新停用 GMS 字体 provider；
  - 封堵缓存；
  - 停用 Scheduler；
  - 结束相关应用。
- 卸载 FontBridge 时自动关闭 Google 兼容。
- 增加“打开 LSPosed”入口。
- 明确说明：
  - 必须先安装 FontBridge Hook；
  - 只开兼容不装 Hook，部分应用不会生效；
  - Gemini 等应用可能因为拿不到字体而闪退或排版异常；
  - Play 商店由 Hook 接管，关闭兼容会恢复原字体。

### FontBridge Hook

- 模块不再内置 FontBridge APK，Hook 独立成 ZIP 安装包。
- Hook 卡片新增：
  - 当前版本
  - 最新版本
  - LSPosed 状态
- 支持：
  - 检测更新
  - 更新日志
  - 安装 / 更新
  - 检测 LSPosed
  - 打开 LSPosed
  - 卸载 FontBridge
- 安装来源：
  - 本地文件管理器选择 ZIP
  - 阿里云 OSS
  - GitHub Release
- 已是最新版本也打开本地文件选择器，不再直接后台安装。
- ZIP 安装流程：
  - 解压到临时目录；
  - 找到 APK；
  - `pm install -r`；
  - 安装完成删除临时解压目录；
  - 原始 ZIP 不删除。
- 下载来源安装：
  - 下载临时 ZIP；
  - 安装；
  - 删除临时 ZIP。
- 安装完成后按钮变红：
  - 重启生效
- 推荐作用域：
  - Play 商店
  - Google Play 服务
- Hook ZIP 带中英文拦截，防止被 KernelSU / Magisk / APatch 当模块刷入。
- FontBridge APK 使用主项目密钥签名。
- 更新检测和更新日志：
  - 阿里云优先；
  - 3 秒失败回退 GitHub；
  - 再失败回退本地。
- 开始扫描、使用社区/官方适配、开启本地适配前都会检查目标应用是否被 LSPosed 勾选。
- 没勾选会提示，不会直接开始。
- 卸载 Hook 后隐藏“应用字体适配”入口。

### 应用字体适配

- 分类顺序固定：
  1. 官方适配
  2. 社区适配
  3. 本地适配
  4. 未适配
- 一个应用只会出现在一个分类。
- 未适配先“打开 LSPosed”勾选目标 App，再开始扫描。
- 扫描改成单按钮：
  - 开始扫描自动打开目标 App；
  - 完成扫描切回模块点同一个按钮。
- 不再询问“开启后是否正常”，扫描到数据直接保存。
- 本地适配新增“删除本地适配”：
  - 只删除 FontBridge 配置和开关；
  - 不删除应用；
  - 删除后可以重新扫描。
- 显示应用真实名称和图标。
- 长应用名、长包名自动换行。
- 分类支持展开/收起。
- 搜索改成实时过滤。
- 上传使用模块统一 device ID，不再使用随机 UI ID。
- 上传带应用名称。
- 上传前提示需要访问 Workers，网络不通时需要 VPN。
- 官方适配只能提交文字建议，不能投票、纠正或覆盖上传。
- 社区适配保留认同和纠正。
- 纠正改成平铺原因列表。
- 移除过的社区配置重新上传会恢复 active。
- 官方配置仍然不能被社区上传覆盖。
- manifest 发布失败增加重试。

### 界面与交互

- 应用字体适配改成独立二级页面。
- 去掉左上角返回按钮，只保留关闭。
- 分类展开/收起按钮加大。
- 上传、投票、同步改成异步 fetch，避免界面卡死。
- 上传、投票、建议、错误提示全部改成模块风格弹窗。
- 长英文 JSON / curl 输出改成短中文提示。
- Google 兼容、Hook、应用字体适配重新排版，主次更清楚。
- 高级设置新增隐藏“应用字体适配”卡片，连同分割线一起隐藏。
- 使用说明书新增 Hook、Google 兼容、本地扫描、上传/VPN、隐藏卡片章节。

### 服务端与管理端

- Cloudflare Worker + D1：上传、投票、建议、审核。
- 阿里云 OSS：manifest、profile、Hook 镜像。
- manifest 发布失败自动重试。
- 管理端 removed 配置不再显示。
- 社区配置可以转官方。
- 官方配置只收建议，不被社区覆盖。
- 管理端 JWT 轮换后需要重新登录一次。

### 升级说明

1. 更新模块到 v1.6.0 后重启。
2. 从 FontBridge（Hook）卡片单独安装/更新 Hook ZIP。
3. 打开 LSPosed：
   - 启用 FontBridge；
   - 勾选 Play 商店；
   - 勾选 Google Play 服务。
4. 回模块点“检测 LSPosed”，确认显示“已就绪”。
5. 需要时再开启 Google 兼容。
6. 管理端重新登录。

### 已知限制

- Google 兼容依赖 FontBridge Hook 和 LSPosed；没有 Hook 只能提示，不能真正覆盖所有 Google 应用。
- Flutter / native 自绘字体仍不在本版 Hook 覆盖范围内。
- Gemini 等个别 Google 应用可能异常，遇到时关闭兼容并重启。
- 当前路径以主用户 `/data/user/0/<包名>/files` 为准；工作资料、分身用户可能不生效。
- Hook 安装/更新后，系统进程、GMS、Play 商店建议重启手机后再验证。
- 上传/投票/建议依赖 Workers，网络不通时需要 VPN；同步 manifest 走阿里云 OSS，不需要 VPN。
