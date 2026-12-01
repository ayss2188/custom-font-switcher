## v1.6.1.5

### 修复与优化

- LSPosed 检测改为一次 shell 查询，点“检测 LSPosed”会先显示“检测中…”，结束后显示实际状态。
- 进入 UI 时自动读取 FontBridge / LSPosed / Google 兼容状态，不再停留在“正在读取文件列表…”。
- FontBridge 最新版本显示与模块更新一致：`（已是最新）`、`（可更新）`、`（未安装）`。
- 已是最新版本时，安装/更新直接打开本地 ZIP 选择器，不再显示阿里云 / GitHub 下载源。
- FontBridge 提示改为“FontBridge 更新”，不再写“模块更新”。
- 开启/关闭 Google 兼容都会强制结束 GMS、Play 商店、Chrome、Gmail、Maps、Gemini、Google 搜索等字体消费者，并取消频率限制。
- 切换字体后同步 `fontbridge.ttf` 并强制结束所有已适配应用，保证下一次打开读取新字体。
- 修复启动时先同步 Hook、后确认 `pending_font` 的顺序问题。
- 应用字体适配说明改为卡片样式。
- 修复有壁纸时适配面板 `g-hint` 重复套背景造成的叠层。
- 下架和移除继续归在“本地适配”，不新增单独分区，避免应用消失。
