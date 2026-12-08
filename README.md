<a id="top"></a>

<div align="center">

<a href="https://github.com/ayss2188/custom-font-switcher/releases/latest">
  <img src="docs/assets/01-cover.png" alt="自定义字体切换模块" width="100%">
</a>

# 自定义字体切换模块

**导入自己的字体，一键切换全局系统字体。**

Magisk · KernelSU · SukiSU · APatch 通用  
自带挂载 · 真实槽位替换 · 原子切换 · Google 兼容 · FontBridge Hook

<a href="README.md"><img src="https://img.shields.io/badge/简体中文-当前-7c3aed?style=flat-square" alt="简体中文"></a>
<a href="README_en.md"><img src="https://img.shields.io/badge/English-Read-111827?style=flat-square&logo=googletranslate&logoColor=white" alt="English"></a>

<br><br>

<a href="https://github.com/ayss2188/custom-font-switcher/releases/latest"><img src="https://img.shields.io/github/v/release/ayss2188/custom-font-switcher?style=flat-square&label=Release&color=7c3aed&logo=github&logoColor=white" alt="Release"></a>
<a href="https://github.com/ayss2188/custom-font-switcher/stargazers"><img src="https://img.shields.io/github/stars/ayss2188/custom-font-switcher?style=flat-square&label=Stars&color=0ea5e9&logo=github&logoColor=white" alt="Stars"></a>
<a href="https://github.com/ayss2188/custom-font-switcher/releases"><img src="https://img.shields.io/github/downloads/ayss2188/custom-font-switcher/total?style=flat-square&label=Downloads&color=22c55e&logo=github&logoColor=white" alt="Downloads"></a>
<img src="https://img.shields.io/badge/Magisk%20%7C%20KernelSU%20%7C%20APatch-✓-22c55e?style=flat-square&logo=android&logoColor=white" alt="Platform">
<img src="https://img.shields.io/badge/WebUI-KsuWebUI%20%2F%20WebUI%20X-7c3aed?style=flat-square" alt="WebUI">
<img src="https://img.shields.io/badge/FontBridge%20Hook-可选-0ea5e9?style=flat-square" alt="Hook">

<br><br>

<a href="#features"><img src="https://img.shields.io/badge/✨_功能特性-0f172a?style=for-the-badge" alt="功能特性"></a>
<a href="#quickstart"><img src="https://img.shields.io/badge/🚀_快速开始-0f172a?style=for-the-badge" alt="快速开始"></a>
<a href="#core"><img src="https://img.shields.io/badge/🧩_核心机制-0f172a?style=for-the-badge" alt="核心机制"></a>
<a href="#toolbox"><img src="https://img.shields.io/badge/🧰_字体工具箱-0f172a?style=for-the-badge" alt="字体工具箱"></a>
<a href="#compatibility"><img src="https://img.shields.io/badge/📱_兼容性-0f172a?style=for-the-badge" alt="兼容性"></a>
<a href="#faq"><img src="https://img.shields.io/badge/❓_常见问题-0f172a?style=for-the-badge" alt="常见问题"></a>
<a href="#donate"><img src="https://img.shields.io/badge/❤️_支持-0f172a?style=for-the-badge" alt="支持"></a>
<a href="#download"><img src="https://img.shields.io/badge/⬇️_下载-0f172a?style=for-the-badge" alt="下载"></a>

</div>

---

> [!TIP]
> 模块本体不内置任何字体。刷入后默认「无字体」，不会改动系统。
> 导入字体、选择字体、重启生效；选「无字体」即可恢复系统默认。
>
> 普通用户只需要看 [快速开始](#quickstart)。  
> 想了解为什么换字体只变一半、为什么 Play 商店不跟随，直接看 [核心机制](#core)。

<a id="features"></a>

## ✨ 功能特性

<table>
<tr>
<td width="50%" align="left" valign="top">
<a href="#mount"><b>🛡️ 自带挂载</b></a><br>
<sub>Magisk / KernelSU / APatch 通用，KSU 系不需要元模块</sub>
</td>
<td width="50%" align="left" valign="top">
<a href="#slots"><b>🎯 真实槽位</b></a><br>
<sub>按本机实际字体文件替换，不套固定清单，不漏槽</sub>
</td>
</tr>
<tr>
<td align="left" valign="top">
<a href="#atomic"><b>⚛️ 原子切换</b></a><br>
<sub>先生成、再校验、最后提交，失败保留原字体</sub>
</td>
<td align="left" valign="top">
<a href="#boot"><b>🪂 开机保护</b></a><br>
<sub>检测到开机未完成，自动撤回字体并恢复</sub>
</td>
</tr>
<tr>
<td align="left" valign="top">
<a href="#google"><b>🌐 Google 兼容</b></a><br>
<sub>找回 Play 商店 / Chrome / Gmail 字体</sub>
</td>
<td align="left" valign="top">
<a href="#hook"><b>🪝 FontBridge Hook</b></a><br>
<sub>在目标应用内接管字体读取</sub>
</td>
</tr>
<tr>
<td align="left" valign="top">
<a href="#adapt"><b>🧩 应用适配</b></a><br>
<sub>官方 / 社区 / 本地，可投票、纠错、上传</sub>
</td>
<td align="left" valign="top">
<a href="#update"><b>🔄 在线更新</b></a><br>
<sub>GitHub + 阿里云 OSS，同一包、同一 SHA256</sub>
</td>
</tr>
</table>

> **只做一件事，但做完整：**  
> 系统字体槽位替换 + Google 兼容 + FontBridge Hook 应用内注入 + 官方 / 社区 / 本地适配。

## 🖼️ 一眼看懂

<p align="center">
<img src="docs/assets/03-mount-modes.png" alt="挂载方式" width="88%">
</p>

<p align="center">
<img src="docs/assets/04-slot-discovery.png" alt="槽位发现" width="88%">
</p>

<a id="quickstart"></a>

## 🚀 快速开始

### 1. 选择安装方式

| 环境 | 安装 | WebUI |
|---|---|---|
| **KernelSU / SukiSU / APatch** | 管理器 → 从存储安装 → 重启 | 模块卡片直接打开 |
| **Magisk v20.4+** | Magisk → 模块 → 本地安装 → 重启 | 需要 KsuWebUI / WebUI X |

推荐流程：

```text
停用其他字体模块
→ 关闭 KernelSU / APatch 的「默认卸载模块」
→ 安装本模块
→ 重启
→ 打开 WebUI
→ 导入字体
→ 选字体
→ 重启生效
```

### 2. 导入字体

支持：

```text
TTF / OTF / WOFF / WOFF2 / ZIP
TTC 需要先用字体工具箱或 tools/optimize_font.py 拆开
```

导入后：

```text
可以多选
可以重命名
可以备份 / 恢复字体库
支持可变字体（Variable Font）
```

### 3. 应用字体

```text
字体库 → 点字体卡片 → 点「应用」
→ 页面显示待生效
→ 重启
```

不想换的时候选「无字体」，重启即可恢复系统默认。

### 4. 可选：安装 FontBridge Hook

只有需要 **Play 商店 / Chrome / Gmail / 应用内字体** 时才需要。

```text
模块 → Hook 卡片 → 安装 / 更新
→ 选择本地 ZIP / 阿里云 OSS / GitHub
→ 重启
→ LSPosed 启用 FontBridge
→ 勾选 Play 商店 + Google Play 服务
→ 需要适配第三方 App 时再勾目标 App
```

Hook 是独立 ZIP，不会被管理器当作模块刷入。

<details>
<summary><b>Magisk 用户：没有 WebUI 入口怎么办？</b></summary>

<br>

先安装以下任意一个：

- [KsuWebUIStandalone](https://github.com/5ec1cff/KsuWebUIStandalone)
- WebUI X

然后：

```text
Magisk → 模块 → 本模块卡片「操作」
→ 导入字体 → 选字体 → 重启
```

</details>

<details>
<summary><b>KernelSU / APatch 用户：为什么建议关闭「默认卸载模块」？</b></summary>

<br>

部分系统 / 管理器会按应用隔离模块挂载，导致：

```text
桌面字体变了，某些 App 里没变
```

到管理器设置里关闭：

```text
默认卸载模块
```

再重启检查。  
也可以只给单个应用关闭「卸载模块」。

</details>

<a id="core"></a>

## 🧩 核心机制

### 1. 自带挂载，而不是改系统分区 <a id="mount"></a>

本模块使用 **bind mount**：

```text
字体库文件
→ 绑定挂载到真实字体槽
→ 系统读取 /system/fonts/xxx.ttf 时读到字体库文件
→ 物理分区一个字节都不改
```

挂载后立即设为只读：

```text
remount,bind,ro
```

所以：

- 不写 `/system`
- 不改 `fonts.xml`
- 运行期不可写
- 所有槽位共用同一份字体，不重复占空间
- 重启自动还原，不存在残留

覆盖范围包括：

```text
/system
/product
/my_product
/my_stock
/odm
/vendor
/oplus_product
/prism
```

还会补挂：

```text
/data/system/fonts/theme_webview
/data/system/theme/fonts
```

这样 WebView、主题字体也会一起变化。

### 2. 为什么不用固定槽位清单 <a id="slots"></a>

不同 ROM 的字体槽差异很大：

```text
HyperOS 几十个
ColorOS 上百个
OriginOS / Flyme / AOSP 各不相同
同一系统升级后还会变
```

固定清单会漏槽或乱铺。模块会：

```text
读取 fonts.xml 等主文字族
+ 内置 HyperOS / ColorOS / OriginOS / Flyme / AOSP 已验证清单
+ 厂商命名规则扫描
+ 自动发现未知厂商分区
```

最后只保留**真实存在的文件**，排除符号链接、系统目录和高风险槽位。

默认保留：

```text
日韩 / Emoji / 符号 / 衬线 / 等宽 / 时钟 / 展示 / 斜体
```

想全换，到「替换范围（高级）」关闭对应保留开关。

<p align="center">
<img src="docs/assets/04-slot-discovery.png" alt="槽位发现" width="88%">
</p>

### 3. 原子切换 <a id="atomic"></a>

切换分三步：

```text
生成 → 校验 → 提交
```

任何一步失败：

```text
保留旧字体
清掉临时文件
不会留下半套字体
```

字体统一设置：

```text
644 权限
system_file SELinux 上下文
```

<p align="center">
<img src="docs/assets/05-atomic-switch.png" alt="原子切换" width="88%">
</p>

### 4. 实际挂载是“实测”的 <a id="actual"></a>

不是 UI 显示切换了就算成功。

- 自带挂载：比对设备号 + inode，必须和字体库源文件一致；
- manager 模式：逐文件比对大小；
- 每次开机记录：实际挂载、实际生效、跳过数量；
- 计划比开机新时明确提示「已写入，等重启挂载」；
- 诊断报告会列出失败槽位和原因。

### 5. 开机保护 <a id="boot"></a>

选完字体后的第一次重启最危险。

模块会写 `.booting` 哨兵：

```text
选字体 → 写哨兵
下次开机
→ 哨兵还在？
→ 自动撤销字体文件
→ 清空映射
→ 恢复「无字体」
→ 留下 rescued 标记
```

只有选过字体才看守，平时零开销。  
极端情况可能还需再重启一次。

<p align="center">
<img src="docs/assets/11-boot-protection.png" alt="开机保护" width="88%">
</p>

### 6. Google 字体兼容 <a id="google"></a>

普通模块只能换系统槽位。  
Play 商店通过 GMS 字体提供器、缓存 Google Sans / ProductSans，部分版本还在 APK 或私有缓存里，所以会出现：

```text
系统字体换了，Play 商店还是原样
```

本模块分三层：

```text
普通模块       → 系统字体槽位
Google 兼容   → GMS FontsProvider / 缓存
FontBridge    → 应用进程内接管字体读取
```

Google 兼容会：

- 停用 GMS 的 `FontsProvider` 组件；
- 结束 GMS、Play 商店、Chrome、Gmail、Maps、Gemini、Google 搜索等进程；
- 不卸载、不清数据、不动账号；
- 没有 Hook 时不假装可用；Hook / LSPosed 状态不完整会自动关闭。

<p align="center">
<img src="docs/assets/02-google-layers.png" alt="Google 兼容" width="88%">
</p>

### 7. FontBridge Hook <a id="hook"></a>

App 把字体放进 APK、assets、私有文件，或在 Java 里自建 `Typeface` 时，系统级替换碰不到。

Hook 在目标进程内接管：

```text
Typeface.create
Typeface.Builder
FontsContract
Resources.getFont
ContentResolver.query
WebView CSS
```

特性：

- 独立 ZIP，不内置 APK；
- 本地 ZIP / 阿里云 OSS / GitHub 安装；
- 解压、找 APK、`pm install -r`、清理临时目录；
- 卡片显示当前版本、最新版本、LSPosed 状态；
- 已是最新时，不再重复下载，直接让你选本地 ZIP。

<p align="center">
<img src="docs/assets/06-hook-injection.png" alt="FontBridge Hook" width="88%">
</p>

LSPosed 作用域：

```text
Play 商店
Google Play 服务
需要适配的第三方 App
```

### 8. 应用字体适配 <a id="adapt"></a>

分类固定：

```text
官方适配 / 社区适配 / 本地适配 / 未适配
```

- **官方**：只收建议，不显示投票计数，不能被社区覆盖；
- **社区**：认同 / 纠正；一设备一票，可改票；
- **本地**：可删除，只删 FontBridge 配置，不删应用；
- **未适配**：LSPosed 勾选目标 App → 开始扫描 → 自动打开 App → 操作几秒 → 完成；
- **上传**：成功自动迁移到社区，失败保持本地；
- **下架 / 移除** 都归本地适配，本地配置不会消失。

<p align="center">
<img src="docs/assets/07-app-adaptation.png" alt="应用字体适配" width="88%">
</p>

### 9. 更新与镜像 <a id="update"></a>

更新页支持：

```text
检查更新
更新日志
下载并安装
```

下载源：

- GitHub Release
- 阿里云 OSS 国内镜像

同一个 zip、同一个 SHA256。  
下载后仍会校验大小、SHA256、解包、安装，再提示重启。

Root 管理器的 `updateJson` 仍指向 GitHub；Hook 更新检测优先阿里云，3 秒失败回退 GitHub，再失败回退本地。

<a id="toolbox"></a>

## 🧰 字体工具箱

字体工具箱是**可选插件**，独立更新，不装也能正常用模块本体。

当前版本：

```text
engine 1.3.2 / 13002
```

能做什么：

```text
静态多字重合成可变字体
可变字体拆静态
字重裁剪 / 改默认值
字体瘦身
TTF ↔ OTF / WOFF
TTC 打包 / 拆分
字体体检 / 体积分析 / 字体差分 / 查重
整库修复
冒号位置调整
字符颜色
```

新版工具箱还支持：

```text
所有选字体列表都可以「本地选择」
不需要先导入字体库
单选 / 多选
选完字体后选择导出目录
产物直接导出，不导入字体库
生成完成自动关闭工具箱并提示路径
```

插件安装、更新、卸载都在模块内完成，带 Ed25519 签名校验，篡改包会被拒绝。

<p align="center">
<img src="docs/assets/09-temp-root.png" alt="临时 root 排障" width="88%">
</p>

<a id="compatibility"></a>

## 📱 兼容性

### 系统

| 系统 | 状态 |
|---|---|
| HyperOS / MIUI / 澎湃 OS | 重点适配 |
| ColorOS（OPPO / 一加 / realme） | 重点适配 |
| OriginOS（vivo / iQOO） | 重点适配 |
| Flyme | 重点适配 |
| One UI / MagicOS / EMUI / HarmonyOS AOSP | 通用适配 |
| Nothing OS / 红魔 / 原生 / Pixel / GSI | 兜底通用 |

不同 ROM 的字体目录差异很大，例如：

```text
HyperOS：MiSans / Mitype
ColorOS：OSans
Flyme：FlymeNumber
红魔：RedMagicDigit
```

模块按本机实际存在的文件生成槽位，不会硬套别的机型清单。

### Root 管理器

| 管理器 | 支持 |
|---|---|
| Magisk v20.4+ | 支持，WebUI 需 KsuWebUI / WebUI X |
| KernelSU / SukiSU / APatch | 支持，不需要元模块 |
| 临时 root | 可用；重启后 root 消失，字体恢复属正常 |

### 已知限制

- Play 商店依赖 Hook + LSPosed，没 Hook 不保证；
- Gemini 等应用可能异常，关闭兼容并重启；
- Flutter / native 自绘字体不在 Hook 范围；
- QQ / 微信个别页面不跟随系统；
- 游戏、阅读器、网页指定字体、图片文字不受影响；
- TTC 不能直接导入，需要先拆；
- 工作资料 / 分身用户可能不生效；
- 部分严格应用在自带挂载下可能闪退，可切元模块挂载；
- 非标准字体槽需要反馈补充；
- 切换字体需要重启后才会更新实际挂载。

## 🔐 安全与隐私

```text
只做挂载和字体管理
只读挂载，不写系统分区
不改 fonts.xml
除更新 / 下载 / 社区上传 / 投票 / 建议 / 诊断报告外不联网
不收集手机号、账号、通讯录、IMEI、App 列表、照片、聊天、位置
不卖数据，没有广告
```

卸载时会：

```text
停止字体替换
恢复本模块停用的 Google 组件
删除字体库 / 适配目录 / 图标缓存 / manifest
卸载 Hook APK 并清数据
```

如果还装着子项目，会保留共享字库。

<a id="faq"></a>

## ❓ 常见问题

<details>
<summary><b>刷入后为什么没有立即变化？</b></summary>

<br>

字体是挂载生效的。  
选完字体后需要重启，页面会显示「待生效」。  
重启后看「实际挂载 / 实际生效」数字。

</details>

<details>
<summary><b>桌面变了，某些 App 没变？</b></summary>

<br>

先检查：

1. 是否重启；
2. KernelSU / APatch 是否关闭「默认卸载模块」；
3. 是否还有别的字体模块 / 主题字体缓存；
4. 目标 App 是否把字体打进 APK 或自绘字体。

Play 商店 / Chrome / Gmail 需要 Hook + Google 兼容。

</details>

<details>
<summary><b>字体换了，但 Play 商店没变？</b></summary>

<br>

1. 安装 FontBridge Hook；
2. LSPosed 启用 FontBridge；
3. 勾选 Play 商店 + Google Play 服务；
4. 模块内开启 Google 兼容；
5. 强制停止商店 / 重启。

没有 Hook 时，Google 兼容不会假装生效。

</details>

<details>
<summary><b>为什么只换了一半界面？</b></summary>

<br>

常见原因：

- 只替换了固定清单，漏掉厂商分区；
- 系统把字体放在主题目录，优先级更高；
- 应用自带字体或使用独立渲染；
- 管理器按应用隔离了模块挂载。

先看诊断报告的「实际生效字体目录」和「字体来源排查」。

</details>

<details>
<summary><b>TTC 为什么不能直接导入？</b></summary>

<br>

TTC 是字体合集，不是一个字体文件。  
请先用字体工具箱「拆 TTC」或：

```bash
python tools/optimize_font.py --face 0 字体.ttc
```

再导入拆出来的单字体。

</details>

<details>
<summary><b>临时 root 重启后字体为什么恢复？</b></summary>

<br>

临时 root 重启后 root 消失，bind mount 也消失。  
字体恢复系统默认是正常现象，不需要额外卸载或清数据。

</details>

<details>
<summary><b>卸载模块后字体还没恢复？</b></summary>

<br>

按顺序：

1. 正常重启一次；
2. 系统设置 → 字体 → 切回默认；
3. 主题商店 → 恢复默认主题字体；
4. 仍异常再反馈机型、系统版本、诊断报告。

不要反复刷模块，先重启。

</details>

<a id="donate"></a>

## ❤️ 为爱发电

这个项目是一个人维护的，服务器、OSS 存储、流量、Cloudflare Worker / D1 / R2、域名和测试设备都要成本。  
功能一直免费，没有广告，不卖数据，也不会把基础功能放进付费墙。

如果这个模块帮到了你，可以请我喝杯奶茶；赞赏完全自愿，不影响任何功能，也不影响更新。

<p align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/support-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/support-light.png">
  <img src="docs/assets/support-light.png" alt="微信赞赏码" width="300">
</picture>

<br>
<sub>微信扫码赞赏 · 感谢每一位支持者</sub>

</p>

### 💝 捐赠名单

金额和人数徽章直接读取线上 `donors.json`，管理端新增记录后会同步到这里。  
完整名单由 GitHub Action 每 5 分钟同步一次：

<p align="center">

<a href="DONORS.md">
<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ffontadapt-prod.oss-cn-hangzhou.aliyuncs.com%2Ffontadapt%2Fdonors.json&query=%24.count&label=%E6%8D%90%E8%B5%A0%E4%BA%BA%E6%95%B0&color=ec4899&style=for-the-badge&logo=heart&logoColor=white&cacheSeconds=300" alt="捐赠人数">
</a>
<a href="DONORS.md">
<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ffontadapt-prod.oss-cn-hangzhou.aliyuncs.com%2Ffontadapt%2Fdonors.json&query=%24.total&label=%E7%B4%AF%E8%AE%A1&prefix=%C2%A5&color=f59e0b&style=for-the-badge&logo=buymeacoffee&logoColor=white&cacheSeconds=300" alt="累计赞赏">
</a>
<a href="DONORS.md">
<img src="https://img.shields.io/badge/%E6%9F%A5%E7%9C%8B%E5%AE%8C%E6%95%B4%E5%90%8D%E5%8D%95-DONORS.md-7c3aed?style=for-the-badge&logo=github&logoColor=white" alt="捐赠名单">
</a>

</p>

> 名单只显示公开记录；金额、留言和日期以管理端为准。  
> 不想公开的话可以联系我移除。

<a id="download"></a>

## ⬇️ 下载

<p align="center">

<a href="https://github.com/ayss2188/custom-font-switcher/releases/latest">
<img src="https://img.shields.io/badge/GitHub-下载最新版-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub 下载">
</a>
<a href="https://cfs-downloads-q2188366745.oss-cn-hangzhou.aliyuncs.com/module/custom-font-switcher-v1.6.4.zip">
<img src="https://img.shields.io/badge/阿里云OSS-国内镜像-ff6a00?style=for-the-badge&logo=alibabacloud&logoColor=white" alt="阿里云 OSS">
</a>
<a href="CHANGELOG.md">
<img src="https://img.shields.io/badge/更新日志-查看-0ea5e9?style=for-the-badge&logo=gitbook&logoColor=white" alt="更新日志">
</a>

</p>

反馈问题时请带上：

```text
机型 / 系统版本 / 模块版本
诊断报告
是否能复现
是否安装 Hook / LSPosed
目标 App 名称与 LSPosed 作用域
```

只发一句「不能用」很难定位；有报告和复现步骤会快很多。

## 🙏 相关项目

- [保时捷字体模块](https://github.com/ayss2188/porsche-font)：内置 718 / 911 / GT3 三套配色，装完即用
- [FontBridge](https://github.com/ayss2188/custom-font-switcher)：应用内字体 Hook
- [KsuWebUIStandalone](https://github.com/5ec1cff/KsuWebUIStandalone)：Magisk WebUI 入口

主项目和保时捷子项目不能同时安装。  
想自己挑字体 → 自定义字体切换；想装完就用 → 保时捷字体。

## 📌 项目状态

```text
主项目：v1.6.4 / 160400
字体工具箱：1.3.2 / 13002
维护：个人项目，为爱发电
```

如果这个项目帮到了你，点一个 Star 就是最大的支持。

<p align="center">
<a href="https://github.com/ayss2188/custom-font-switcher/stargazers">
<img src="https://api.star-history.com/svg?repos=ayss2188/custom-font-switcher&type=Date" alt="Star History" width="80%">
</a>
</p>

## ⚠️ 免责声明

本模块仅供机友交流学习与美化测试，请勿用于任何商业用途。  
模块不附带任何字体，请自行确认所用字体的版权与授权。  
使用 Root 模块存在风险，请确保自己能进安全模式或在管理器中禁用模块。

<div align="center">

**Made with ❤️ by 暗影双生**

<a href="#top">回到顶部</a>

</div>
