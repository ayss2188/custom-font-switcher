## v1.6.1.3

### Hook 字体切换修复

- 修复切换字体重启后 FontBridge Hook 仍使用旧字体的问题。
- 启动时把 `fontctl.sh sync`（确认 pending_font）放在 `fontbridge.sh sync-font` 之前。
- Hook 同步优先读取 `pending_font`，不再只读可能还是旧值的 `active_font`。
- 切换字体成功后立即同步 `fontbridge.ttf`，不再只等开机 service。
- 同步范围扩展到所有带 `fontbridge_allow` / `fontbridge_profile.conf` 的适配应用，不只 Google 和硬编码应用。
