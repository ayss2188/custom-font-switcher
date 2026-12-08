#!/usr/bin/env python3
import datetime as dt
import html
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "DONORS.md"
OUT_EN = ROOT / "DONORS_en.md"
URLS = [
    "https://fontadapt-prod.oss-cn-hangzhou.aliyuncs.com/fontadapt/donors.json",
    "https://fontadapt-api.2188366745q.workers.dev/v1/donors",
]


def fetch(url: str) -> dict:
    sep = "&" if "?" in url else "?"
    req = urllib.request.Request(
        url + sep + "t=" + str(int(dt.datetime.now().timestamp())),
        headers={"User-Agent": "cfs-donors-sync"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def esc(value) -> str:
    return html.escape(str(value or ""), quote=False)


def main() -> None:
    data = None
    for url in URLS:
        try:
            data = fetch(url)
            if isinstance(data, dict):
                break
        except Exception as e:
            print("fetch failed:", url, e)

    if not isinstance(data, dict):
        raise SystemExit("no donor data")

    rows = sorted(
        [x for x in (data.get("list") or []) if isinstance(x, dict)],
        key=lambda x: (str(x.get("date") or ""), str(x.get("name") or "")),
        reverse=True,
    )
    total = float(data.get("total") or 0)
    count = len(rows)
    updated = str(data.get("updatedAt") or "")[:10] or "—"

    table = []
    for x in rows:
        amount = float(x.get("amount") or 0)
        table.append(
            "| %s | %s | ¥%.2f | %s |"
            % (
                esc(x.get("date") or "—"),
                esc(x.get("name") or "匿名"),
                amount,
                esc(x.get("note") or "—"),
            )
        )
    if not table:
        table = ["| — | 暂无公开捐赠 | — | — |"]

    md = f"""# ❤️ 捐赠名单

> 感谢每一位支持本项目的用户。  
> 数据由管理端公开记录同步，金额与留言以管理端为准。

<p align="center">
<a href="README.md"><img src="https://img.shields.io/badge/返回-README-7c3aed?style=for-the-badge&logo=github&logoColor=white" alt="返回 README"></a>
<a href="https://github.com/ayss2188/custom-font-switcher/stargazers"><img src="https://img.shields.io/badge/Star-支持项目-f59e0b?style=for-the-badge&logo=github&logoColor=white" alt="Star"></a>
</p>

## 汇总

| 项目 | 数值 |
|---|---:|
| 公开捐赠人数 | **{count}** |
| 累计金额 | **¥{total:.2f}** |
| 最近同步 | {esc(updated)} |

> 人数和金额的 README 徽章会在 GitHub 页面加载时实时读取 `donors.json`；  
> 本页由 [`.github/workflows/sync-donors.yml`](.github/workflows/sync-donors.yml) 每 5 分钟自动同步。

## 名单

| 日期 | 昵称 | 金额 | 留言 |
|---|---|---:|---|
{chr(10).join(table)}

---

<p align="center">
<sub>只想安静地支持，不想公开名字？联系作者移除即可。</sub>
</p>
"""
    OUT.write_text(md, encoding="utf-8", newline="\n")

    en_rows = []
    for x in rows:
        amount = float(x.get("amount") or 0)
        en_rows.append(
            "| %s | %s | ¥%.2f | %s |"
            % (
                esc(x.get("date") or "—"),
                esc(x.get("name") or "Anonymous"),
                amount,
                esc(x.get("note") or "—"),
            )
        )
    if not en_rows:
        en_rows = ["| — | No public donations yet | — | — |"]

    md_en = f"""# ❤️ Donor List

> Thank you for supporting this project.  
> Public records are synced from the admin backend.

<p align="center">
<a href="README_en.md"><img src="https://img.shields.io/badge/Back-README-7c3aed?style=for-the-badge&logo=github&logoColor=white" alt="Back to README"></a>
<a href="https://github.com/ayss2188/custom-font-switcher/stargazers"><img src="https://img.shields.io/badge/Star-Support-f59e0b?style=for-the-badge&logo=github&logoColor=white" alt="Star"></a>
</p>

## Summary

| Item | Value |
|---|---:|
| Public donors | **{count}** |
| Total | **¥{total:.2f}** |
| Last sync | {esc(updated)} |

> README badges read `donors.json` directly.  
> This page is synced by [`.github/workflows/sync-donors.yml`](.github/workflows/sync-donors.yml) every 5 minutes.

## Donors

| Date | Name | Amount | Note |
|---|---|---:|---|
{chr(10).join(en_rows)}

---

<p align="center">
<sub>Prefer to stay anonymous? Ask the author to remove your entry.</sub>
</p>
"""
    OUT_EN.write_text(md_en, encoding="utf-8", newline="\n")
    print("donors:", count, total)


if __name__ == "__main__":
    main()
