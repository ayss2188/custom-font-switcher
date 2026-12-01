## v1.6.1.2

### 卸载清理

- 卸载主模块时一并卸载 FontBridge Hook APK（com.fontswitcher.fontbridge），并清除 APK 应用数据。
- 卸载时继续清理 `/data/adb/custom_font_lib` 下的字体库、适配目录、图标缓存和 manifest。
- 保留共享字库保护：如果还有子项目字体模块在用，不会误删共享字库。
