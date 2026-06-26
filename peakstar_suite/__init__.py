"""peakstar-suite: Peakstar AI 準備度總覽 (combined overview).

把三個工具（DataReady 資料準備度、TrustLens 可信賴度、MCPGuard Agent 資安）各自
產出的 report.json 合成一份 board-ready 的「AI 準備度總覽」，當成客戶諮詢的單一切入點。

零相依（純標準庫）。只讀工具產出的報告，不碰原始資料，維持「原始資料留客戶端」原則。
共用報告外觀見 _vendor/。
"""

__version__ = "0.1.0"
