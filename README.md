<div align="center">

# peakstar-suite

### 三項健檢，一張總覽：你的 AI 準備度總分

**把 DataReady、TrustLens、MCPGuard 的報告合成一份 board-ready 總覽 ｜ 零相依 ｜ 只讀報告、不碰原始資料**

[繁體中文](README.md) ｜ [English](README.en.md)

`Python 3.11+` ｜ `MIT License` ｜ `0 dependencies` ｜ by [Peakstar 品得網絡數位](https://www.peakstargroup.com)

</div>

---

## 這是什麼

Peakstar 的三個開源健檢工具各看一個面向：

| 工具 | 看什麼 |
|------|--------|
| [DataReady](https://github.com/peakstargroup/dataready-checker) | 你的資料夠不夠格餵 AI |
| [TrustLens](https://github.com/peakstargroup/peakstar-trustlens) | 你的 AI 回答準不準 |
| [MCPGuard](https://github.com/peakstargroup/peakstar-mcpguard) | 你的 Agent 接系統前安不安全 |

`peakstar-suite` 把這三份 `report.json` 合成**一份「AI 準備度總覽」**：一個總分、三大支柱的燈號、跨支柱的重點，以及一個諮詢切入點。這是把零散健檢變成一張可以放進董事會、也可以拿來找顧問談的總覽。

### 一鍵 DIY（推薦）

裝好三個工具後，一個指令在本機跑完三項健檢再合成總覽：

```bash
peakstar scan --docs ./company-docs --qa ./qa.csv --mcp ./mcp.json --open
```

只給其中一兩個輸入也可以，沒提供的支柱會標「未評估」；某個工具沒安裝就略過該支柱。全程本機執行、零外送。

### 或手動合成

```bash
# 先各自跑三個工具，產出各自的 report.json，然後：
peakstar combine ./dataready/report.json ./trustlens/report.json ./mcpguard/report.json
# 或給一個收齊報告的目錄：
peakstar combine ./reports --open
```

只給其中一兩份也可以，總覽會標出哪些支柱「尚未評估」，提示補做。

---

## 原始資料留客戶端

本工具**只讀各工具產出的 `report.json`，從不接觸你的原始文件、AI 端點或設定**。三個工具本身也都本機執行、零外送。總覽彙整的是「分數與發現」，不是你的資料。

---

## 用法

```bash
peakstar combine <report.json ...> [選項]
```

| 選項 | 說明 | 預設 |
|------|------|------|
| `--out <dir>` | 報告輸出目錄 | `./peakstar-overview` |
| `--lang zh\|en` | 報告語言 | `zh` |
| `--format html,json` | 輸出格式 | `html,json` |
| `--open` | 完成後自動開啟報告 | 關 |

---

## 開發與測試

```bash
py -m unittest discover -s tests -t .
```

共用的報告外觀來自 [peakstar-oss-common](https://github.com/peakstargroup/peakstar-oss-common)，以 vendoring 置於 `peakstar_suite/_vendor/`，故本工具本身仍零相依。更新後執行 `py scripts/sync_common.py`。

---

## 授權

MIT License。見 [LICENSE](LICENSE)。

## 關於 Peakstar

Peakstar（品得網絡數位）：專注台灣與日本中小企業的 AI 顧問與工程交付。商業價值優先、誠實重於承諾。
[www.peakstargroup.com](https://www.peakstargroup.com)
