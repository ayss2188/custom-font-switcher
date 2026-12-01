## v1.6.1

### 修复

- 修复部分机型明明安装了 LSPosed，界面却显示“LSPosed 未安装”的问题。
  - 不再只检查 `org.lsposed.manager`。
  - 同时检查 `com.android.lsposed.manager`、`/data/adb/lspd`、LSPosed 模块目录和已安装包列表。
- 修复应用字体适配只加载前几个图标的问题，改为分批加载全部应用图标。
- 官方 / 社区适配只显示本机已安装的应用；本机没有安装的包不再占用适配列表。
- 修复检测到 LSPosed 但“打开 LSPosed”报没有管理器的问题：自动识别不同 manager 包名，并增加 LAUNCHER 兜底。
- 打开 LSPosed 增加直接启动兜底：即使管理器被 pm 隐藏，也会尝试标准包名、MAIN/LAUNCHER 和 monkey 启动。
- 打开 LSPosed 时，如果只有 zygisk_lsposed 运行环境、没有管理器，会自动安装模块自带的 manager.apk 再打开。
- 优化 LSPosed 打开流程：先安装 zygisk_lsposed 自带的 manager.apk，再按标准包名直接启动，避免管理器被 pm 隐藏时误报。
- 修复当前 shell 落在 XSpace/分身用户 999、LSPosed 管理器只装在主用户 0 时，“打开 LSPosed”报 Activity 不存在；安装、启用和 am start 现在都显式 --user 0。
- 打开 LSPosed 增加官方 secret code 广播兜底（android_secret_code://5776733），绕过部分 ROM 对显式 Activity 启动的限制。
- 优化应用字体适配搜索：输入时只更新列表，不再重建搜索框；增加 120ms 防抖，输入法不会自动收起。
- 优化适配列表性能：只加载当前展示行的图标，展开/搜索时再补，不再一次生成全部应用图标。
- 官方适配不再显示认同 / 闪退 / 不生效 / 路径错计数，只保留“建议”入口。
- Hook 本地安装新增系统文件选择器“本地选择 ZIP”。
  - 只接受 ZIP。
  - 选不到 ZIP 时仍可使用模块文件浏览器。
- Hook 文件浏览器默认打开 `/sdcard/Download`，不再从上一次字体目录开始。
- Hook 安装弹窗改为“最新版本”，不再显示容易误解的“模块内置”。
- 保留 v1.6.0 的 Google Play 商店兼容和 Hook 注入层改动。
