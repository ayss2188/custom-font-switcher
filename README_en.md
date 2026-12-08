<a id="top"></a>

<div align="center">

<a href="https://github.com/ayss2188/custom-font-switcher/releases/latest">
  <img src="docs/assets/en/01-cover.png" alt="Custom Font Switcher" width="100%">
</a>

# Custom Font Switcher

**Bring your own font. Switch the whole system with one tap.**

Magisk · KernelSU · SukiSU · APatch  
Self mount · Real font slots · Atomic switching · Google compatibility · FontBridge Hook

<a href="README.md"><img src="https://img.shields.io/badge/简体中文-Read-7c3aed?style=flat-square" alt="简体中文"></a>
<a href="README_en.md"><img src="https://img.shields.io/badge/English-Current-111827?style=flat-square&logo=googletranslate&logoColor=white" alt="English"></a>

<br><br>

<a href="https://github.com/ayss2188/custom-font-switcher/releases/latest"><img src="https://img.shields.io/github/v/release/ayss2188/custom-font-switcher?style=flat-square&label=Release&color=7c3aed&logo=github&logoColor=white" alt="Release"></a>
<a href="https://github.com/ayss2188/custom-font-switcher/stargazers"><img src="https://img.shields.io/github/stars/ayss2188/custom-font-switcher?style=flat-square&label=Stars&color=0ea5e9&logo=github&logoColor=white" alt="Stars"></a>
<a href="https://github.com/ayss2188/custom-font-switcher/releases"><img src="https://img.shields.io/github/downloads/ayss2188/custom-font-switcher/total?style=flat-square&label=Downloads&color=22c55e&logo=github&logoColor=white" alt="Downloads"></a>
<img src="https://img.shields.io/badge/Magisk%20%7C%20KernelSU%20%7C%20APatch-✓-22c55e?style=flat-square&logo=android&logoColor=white" alt="Platform">
<img src="https://img.shields.io/badge/WebUI-KsuWebUI%20%2F%20WebUI%20X-7c3aed?style=flat-square" alt="WebUI">
<img src="https://img.shields.io/badge/FontBridge%20Hook-Optional-0ea5e9?style=flat-square" alt="Hook">

<br><br>

<a href="#features"><img src="https://img.shields.io/badge/✨_Features-0f172a?style=for-the-badge" alt="Features"></a>
<a href="#quickstart"><img src="https://img.shields.io/badge/🚀_Quick_Start-0f172a?style=for-the-badge" alt="Quick Start"></a>
<a href="#core"><img src="https://img.shields.io/badge/🧩_How_It_Works-0f172a?style=for-the-badge" alt="How It Works"></a>
<a href="#compatibility"><img src="https://img.shields.io/badge/📱_Compatibility-0f172a?style=for-the-badge" alt="Compatibility"></a>
<a href="#toolbox"><img src="https://img.shields.io/badge/🧰_Font_Toolbox-0f172a?style=for-the-badge" alt="Font Toolbox"></a>
<a href="#faq"><img src="https://img.shields.io/badge/❓_FAQ-0f172a?style=for-the-badge" alt="FAQ"></a>
<a href="#donate"><img src="https://img.shields.io/badge/❤️_Support-0f172a?style=for-the-badge" alt="Support"></a>
<a href="#download"><img src="https://img.shields.io/badge/⬇️_Download-0f172a?style=for-the-badge" alt="Download"></a>

</div>

---

> [!TIP]
> The module contains **no fonts**. It ships with “No font” selected and does not modify your system.
> Import a font, select it, reboot, done. Select “No font” to restore the stock font.
>
> New users: jump to [Quick Start](#quickstart).  
> Why only half of the UI changed, or why Play Store ignores the font? See [How It Works](#core).

<a id="features"></a>

## ✨ Features

<table>
<tr>
<td width="50%" align="left" valign="top">
<a href="#mount"><b>🛡️ Self Mount</b></a><br>
<sub>Magisk / KernelSU / APatch, no meta-module required</sub>
</td>
<td width="50%" align="left" valign="top">
<a href="#slots"><b>🎯 Real Slots</b></a><br>
<sub>Only replace files that actually exist on this device</sub>
</td>
</tr>
<tr>
<td align="left" valign="top">
<a href="#atomic"><b>⚛️ Atomic Switch</b></a><br>
<sub>Generate → verify → commit, keep the old font on failure</sub>
</td>
<td align="left" valign="top">
<a href="#boot"><b>🪂 Boot Guard</b></a><br>
<sub>Detect an unfinished boot and roll back automatically</sub>
</td>
</tr>
<tr>
<td align="left" valign="top">
<a href="#google"><b>🌐 Google Support</b></a><br>
<sub>Make Play Store / Chrome / Gmail follow</sub>
</td>
<td align="left" valign="top">
<a href="#hook"><b>🪝 FontBridge Hook</b></a><br>
<sub>Take over in-app font loading</sub>
</td>
</tr>
<tr>
<td align="left" valign="top">
<a href="#adapt"><b>🧩 App Profiles</b></a><br>
<sub>Official / Community / Local, vote and correct</sub>
</td>
<td align="left" valign="top">
<a href="#update"><b>🔄 OTA Updates</b></a><br>
<sub>GitHub + Aliyun OSS, same ZIP and SHA256</sub>
</td>
</tr>
</table>

> **One job, done end to end:**  
> System font slot replacement + Google compatibility + FontBridge in-app injection + official / community / local app profiles.

<a id="quickstart"></a>

## 🚀 Quick Start

### 1. Install

| Environment | Install | WebUI |
|---|---|---|
| **KernelSU / SukiSU / APatch** | Manager → Install from storage → Reboot | Open from module card |
| **Magisk v20.4+** | Magisk → Modules → Install from storage → Reboot | Requires KsuWebUI / WebUI X |

Recommended flow:

```text
Disable other font modules
→ Disable “Default unmount modules” in KernelSU / APatch
→ Install this module
→ Reboot
→ Open WebUI
→ Import a font
→ Select the font
→ Reboot
```

### 2. Import

```text
TTF / OTF / WOFF / WOFF2 / ZIP
TTC must be extracted first with the Font Toolbox or tools/optimize_font.py
```

You can multi-select, rename, back up and restore the font library.  
Variable Fonts (`wght`) are supported.

### 3. Apply

```text
Font library → tap a font card → Apply
→ “Pending reboot” appears
→ reboot
```

Select “No font” and reboot to restore the stock font.

### 4. Optional: FontBridge Hook

Only needed for **Play Store / Chrome / Gmail / in-app fonts**.

```text
Module → Hook card → Install / Update
→ Local ZIP / Aliyun OSS / GitHub
→ Reboot
→ Enable FontBridge in LSPosed
→ Scope: Play Store + Google Play services
→ Add the target app only when adapting a third-party app
```

The Hook is a separate ZIP and is not flashed as a module.

<details>
<summary><b>Magisk: no WebUI entry?</b></summary>

<br>

Install either:

- [KsuWebUIStandalone](https://github.com/5ec1cff/KsuWebUIStandalone)
- WebUI X

Then open the module card → **Action**.

</details>

<details>
<summary><b>KernelSU / APatch: why disable “Default unmount modules”?</b></summary>

<br>

Some managers isolate module mounts per app, which causes:

```text
Launcher changed, some apps did not
```

Open the manager settings and disable:

```text
Default unmount modules
```

You can also disable “unmount modules” for one app only.

</details>

<a id="core"></a>

## 🧩 How It Works

### 1. Self mount, not system partition writes <a id="mount"></a>

This module uses **bind mount**:

```text
font file in the library
→ bind-mounted to a real font slot
→ /system/fonts/xxx.ttf reads the library file
→ the physical partition is untouched
```

The mount is immediately set to read-only:

```text
remount,bind,ro
```

So:

- `/system` is never written
- `fonts.xml` is never modified
- no runtime writes
- every slot shares one font file
- mounts disappear on reboot

Covered partitions include:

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

Extra mounts:

```text
/data/system/fonts/theme_webview
/data/system/theme/fonts
```

That makes WebView and theme fonts follow as well.

### 2. No hard-coded slot list <a id="slots"></a>

Font slots differ wildly:

```text
HyperOS: dozens
ColorOS: over a hundred
OriginOS / Flyme / AOSP: different again
```

The module reads `fonts.xml`, built-in verified lists and vendor naming rules, discovers unknown vendor partitions, then keeps only files that actually exist.

It excludes symlinks, system directories and risky slots.  
By default it **keeps** Japanese/Korean, emoji, symbols, serif, mono, clock, display and italic slots. Change this in **Replacement scope (advanced)**.

<p align="center">
<img src="docs/assets/en/04-slot-discovery.png" alt="Slot discovery" width="88%">
</p>

### 3. Atomic switching <a id="atomic"></a>

```text
Generate → Verify → Commit
```

If any step fails:

```text
old font is kept
temporary files are removed
no half-applied state
```

Font files get:

```text
mode 644
system_file SELinux context
```

<p align="center">
<img src="docs/assets/en/05-atomic-switch.png" alt="Atomic switching" width="88%">
</p>

### 4. Verified, not just displayed <a id="actual"></a>

- Self mount: compare device ID + inode with the library source;
- Manager mode: compare file size;
- Every boot records mounted / effective / skipped counts;
- The UI clearly says “written, waiting for reboot” when the plan is newer than the boot;
- Diagnostics list failed slots and reasons.

### 5. Boot guard <a id="boot"></a>

After selecting a font, a `.booting` sentinel is written.

```text
Next boot: sentinel still present?
→ roll back font files
→ clear the mapping
→ restore “No font”
→ leave a rescued marker
```

No sentinel, no overhead.  
In extreme cases one more reboot may be required.

<p align="center">
<img src="docs/assets/en/11-boot-protection.png" alt="Boot guard" width="88%">
</p>

### 6. Google font compatibility <a id="google"></a>

A normal module can only replace system slots.  
Play Store downloads Google Sans / ProductSans through GMS `FontsProvider`, so the system font changes but the store does not.

The module uses three layers:

```text
Module          → system font slots
Google support  → GMS FontsProvider / cache
FontBridge      → in-process font loading
```

Google support disables the GMS `FontsProvider` component, then stops GMS, Play Store, Chrome, Gmail, Maps, Gemini and Google Search processes. It does not uninstall, clear data or touch accounts.

Without the Hook it does not pretend to work. If Hook / LSPosed state is incomplete, compatibility is disabled automatically.

<p align="center">
<img src="docs/assets/en/02-google-layers.png" alt="Google compatibility" width="88%">
</p>

### 7. FontBridge Hook <a id="hook"></a>

When an app bundles fonts in its APK, assets or private files, or builds `Typeface` in Java, system replacement cannot reach it.

The Hook intercepts:

```text
Typeface.create
Typeface.Builder
FontsContract
Resources.getFont
ContentResolver.query
WebView CSS
```

It is installed as a separate ZIP from the module UI. The card shows current version, latest version and LSPosed state. When already up to date, it opens the local ZIP picker instead of downloading again.

<p align="center">
<img src="docs/assets/en/06-hook-injection.png" alt="FontBridge Hook" width="88%">
</p>

LSPosed scope:

```text
Play Store
Google Play services
Target third-party apps when adapting
```

### 8. App font profiles <a id="adapt"></a>

```text
Official / Community / Local / Unadapted
```

- **Official**: suggestions only, cannot be overwritten by community;
- **Community**: agree / correct, one vote per device;
- **Local**: delete the profile only, never the app;
- **Unadapted**: enable the app in LSPosed → scan → open the app → wait a few seconds;
- **Upload**: success moves to community; failure stays local.

<p align="center">
<img src="docs/assets/en/07-app-adaptation.png" alt="App profiles" width="88%">
</p>

### 9. Updates <a id="update"></a>

```text
Check update
View changelog
Download and install
```

Sources:

- GitHub Release
- Aliyun OSS mirror

Same ZIP, same SHA256. Size, SHA256, extraction and module ID are verified before install.

<a id="compatibility"></a>

## 📱 Compatibility

| System | Status |
|---|---|
| HyperOS / MIUI | Primary |
| ColorOS (OPPO / OnePlus / realme) | Primary |
| OriginOS (vivo / iQOO) | Primary |
| Flyme | Primary |
| One UI / MagicOS / EMUI / HarmonyOS AOSP | General |
| Nothing OS / RedMagic / AOSP / Pixel / GSI | Fallback |

Root managers:

| Manager | Support |
|---|---|
| Magisk v20.4+ | Yes; WebUI needs KsuWebUI / WebUI X |
| KernelSU / SukiSU / APatch | Yes; no meta-module |
| Temporary root | Works; mount disappears when root disappears |

Known limits:

- Play Store requires Hook + LSPosed;
- Gemini and some apps may malfunction; disable compatibility and reboot;
- Flutter / native custom rendering is out of scope;
- Some QQ / WeChat pages keep their own font;
- Games, readers, CSS fonts and text inside images are unaffected;
- TTC must be extracted first;
- Work profiles / cloned users may not work;
- A few strict apps may crash with self mount; switch to manager mount;
- Non-standard slots need reports.

<a id="toolbox"></a>

## 🧰 Font Toolbox

Optional plugin, updated separately.

```text
engine 1.3.2 / 13002
```

Features:

```text
Merge static weights into a variable font
Extract static weights from a variable font
Trim / change the wght default
Subset fonts
TTF ↔ OTF / WOFF
Build / split TTC
Inspect, analyze size, diff, dedupe
Batch repair
Colon position
Per-character colors
```

New in 1.3.2:

```text
Every font picker has “Local file”
No need to import into the font library first
Single or multi-select
Choose an export folder after picking
Exports do not enter the import flow
Close the toolbox and show the path when finished
```

Plugins are installed, updated and removed inside the module, with Ed25519 signature verification.

<a id="faq"></a>

## ❓ FAQ

<details>
<summary><b>Why didn't the font change immediately?</b></summary>

<br>

Fonts are applied by mount. Select the font, then reboot.  
Check **Mounted / Effective** after reboot.

</details>

<details>
<summary><b>Launcher changed, some apps did not</b></summary>

<br>

1. Reboot;
2. Disable “Default unmount modules” in KernelSU / APatch;
3. Remove other font modules / theme font cache;
4. Check whether the app bundles its own font.

Play Store / Chrome / Gmail need the Hook and Google compatibility.

</details>

<details>
<summary><b>Play Store still uses its own font</b></summary>

<br>

1. Install FontBridge Hook;
2. Enable FontBridge in LSPosed;
3. Scope Play Store + Google Play services;
4. Enable Google compatibility in the module;
5. Force-stop the store / reboot.

Without the Hook, compatibility does not pretend to work.

</details>

<details>
<summary><b>Why only half of the UI changed?</b></summary>

<br>

Common causes:

- hard-coded slot lists missed vendor partitions;
- theme fonts have higher priority;
- the app bundles its own font;
- the manager isolates module mounts per app.

Read the **effective font directories** and **font source** sections in diagnostics.

</details>

<details>
<summary><b>Why can't I import a TTC?</b></summary>

<br>

TTC is a collection, not a single font. Extract one face first:

```bash
python tools/optimize_font.py --face 0 font.ttc
```

</details>

<details>
<summary><b>Temporary root: font reverts after reboot</b></summary>

<br>

Temporary root disappears on reboot, so the bind mount disappears too.  
The stock font returning is normal.

</details>

<details>
<summary><b>Font is still the module font after uninstall</b></summary>

<br>

1. Reboot normally;
2. Settings → Display → Font → default;
3. Theme store → reset theme font;
4. If it still happens, report device, ROM, module version and diagnostics.

Do not reflash the module repeatedly. Reboot first.

</details>

<a id="donate"></a>

## ❤️ Support the Project

This is a one-person project. Servers, OSS storage, traffic, Cloudflare Worker / D1 / R2, domains and test devices all cost money.  
The module stays free, with no ads, no data selling and no basic-feature paywall.

If it helps you, you can buy me a cup of tea. Donations are voluntary and do not affect features or updates.

<p align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/en/support-dark-en.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/en/support-light-en.png">
  <img src="docs/assets/en/support-light-en.png" alt="WeChat support QR" width="300">
</picture>

<br>
<sub>WeChat support QR · thank you</sub>

</p>

### 💝 Donor List

The amount/count badges read the live `donors.json` published by the admin backend.  
The full list is synced by GitHub Actions every 5 minutes:

<p align="center">

<a href="DONORS_en.md">
<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ffontadapt-prod.oss-cn-hangzhou.aliyuncs.com%2Ffontadapt%2Fdonors.json&query=%24.count&label=Donors&color=ec4899&style=for-the-badge&logo=heart&logoColor=white&cacheSeconds=300" alt="Donors">
</a>
<a href="DONORS_en.md">
<img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ffontadapt-prod.oss-cn-hangzhou.aliyuncs.com%2Ffontadapt%2Fdonors.json&query=%24.total&label=Total&prefix=%C2%A5&color=f59e0b&style=for-the-badge&logo=buymeacoffee&logoColor=white&cacheSeconds=300" alt="Total">
</a>
<a href="DONORS_en.md">
<img src="https://img.shields.io/badge/Full_List-DONORS.md-7c3aed?style=for-the-badge&logo=github&logoColor=white" alt="Donor list">
</a>

</p>

> Only public records are shown. Amounts and messages are controlled by the admin backend.

<a id="download"></a>

## ⬇️ Download

<p align="center">

<a href="https://github.com/ayss2188/custom-font-switcher/releases/latest">
<img src="https://img.shields.io/badge/GitHub-Latest-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
</a>
<a href="https://cfs-downloads-q2188366745.oss-cn-hangzhou.aliyuncs.com/module/custom-font-switcher-v1.6.4.zip">
<img src="https://img.shields.io/badge/Aliyun_OSS-Mirror-ff6a00?style=for-the-badge&logo=alibabacloud&logoColor=white" alt="Aliyun OSS">
</a>
<a href="CHANGELOG.md">
<img src="https://img.shields.io/badge/Changelog-View-0ea5e9?style=for-the-badge&logo=gitbook&logoColor=white" alt="Changelog">
</a>

</p>

When reporting a problem, include:

```text
Device / ROM / module version
Diagnostics report
Reproduction steps
Hook / LSPosed state
Target app and LSPosed scope
```

## 🙏 Related

- [Porsche Font Module](https://github.com/ayss2188/porsche-font)：718 / 911 / GT3 built in
- [FontBridge](https://github.com/ayss2188/custom-font-switcher)：in-app font Hook
- [KsuWebUIStandalone](https://github.com/5ec1cff/KsuWebUIStandalone)：WebUI entry for Magisk

The main project and the Porsche sub-project cannot be installed together.

## 📌 Status

```text
Module: v1.6.4 / 160400
Font Toolbox: 1.3.2 / 13002
Maintenance: personal project, built with love
```

<p align="center">
<a href="https://github.com/ayss2188/custom-font-switcher/stargazers">
<img src="https://api.star-history.com/svg?repos=ayss2188/custom-font-switcher&type=Date" alt="Star History" width="80%">
</a>
</p>

## ⚠️ Disclaimer

This module is for learning, testing and personal customization.  
Do not use it commercially. The module ships no fonts; verify each font's license yourself.  
Root modules carry risk. Make sure you can enter safe mode or disable the module from your manager.

<div align="center">

**Made with ❤️ by 暗影双生**

<a href="#top">Back to top</a>

</div>
