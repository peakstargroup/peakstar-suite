"""繁中 / English strings for the combined overview. 預設繁中。"""

PILLAR_ORDER = ["dataready", "trustlens", "mcpguard"]

PILLAR_NAMES = {
    "zh": {
        "dataready": "資料準備度",
        "trustlens": "AI 可信賴度",
        "mcpguard": "Agent 資安治理",
    },
    "en": {
        "dataready": "Data Readiness",
        "trustlens": "AI Trustworthiness",
        "mcpguard": "Agent Security",
    },
}

PILLAR_DESC = {
    "zh": {
        "dataready": "你的資料夠不夠格餵 AI（DataReady）",
        "trustlens": "你的 AI 回答準不準（TrustLens）",
        "mcpguard": "你的 Agent 接系統前安不安全（MCPGuard）",
    },
    "en": {
        "dataready": "Whether your data is ready to feed AI (DataReady)",
        "trustlens": "Whether your AI answers are accurate (TrustLens)",
        "mcpguard": "Whether your agent is safe to connect (MCPGuard)",
    },
}

LIGHT_WORD = {
    "zh": {"green": "綠燈", "yellow": "黃燈", "red": "紅燈"},
    "en": {"green": "Green", "yellow": "Yellow", "red": "Red"},
}

UI = {
    "zh": {
        "title": "Peakstar AI 準備度總覽",
        "subtitle": "三項健檢，一張總覽：你的資料、你的 AI、你的 Agent 治理",
        "assessed_label": "已評估支柱",
        "generated": "產生時間",
        "total": "AI 準備度總分",
        "dimensions": "三大支柱",
        "findings": "跨支柱重點",
        "no_findings": "三大支柱皆無重大紅旗。AI 落地的基礎良好，建議進入場景設計。",
        "means": "這代表什麼",
        "red_label": "紅燈支柱數（需優先處理）",
        "not_assessed": "未評估",
        "cta_title": "下一步：把總分變成可落地的 AI 藍圖",
        "disclaimer": "本總覽彙整三項自動化健檢，採保守估計，僅供參考，不構成保證。各項健檢皆於本機執行，未上傳原始資料。",
        "about": "Peakstar（品得網絡數位）：AI 顧問與工程交付，專注台灣與日本中小企業數位轉型。",
        "missing_finding": "尚未評估「{pillar}」。跑一次對應工具即可補上，取得完整總覽。",
    },
    "en": {
        "title": "Peakstar AI Readiness Overview",
        "subtitle": "Three check-ups, one overview: your data, your AI, your agent governance",
        "assessed_label": "Pillars assessed",
        "generated": "Generated",
        "total": "AI Readiness Score",
        "dimensions": "Three Pillars",
        "findings": "Cross-pillar Highlights",
        "no_findings": "No major red flags across the three pillars. A solid base for AI; proceed to scenario design.",
        "means": "What this means",
        "red_label": "Red pillars (address first)",
        "not_assessed": "Not assessed",
        "cta_title": "Next step: turn the score into an actionable AI roadmap",
        "disclaimer": "This overview aggregates three automated check-ups, conservatively estimated, for reference only and not a guarantee. Each check-up runs locally; no raw data is uploaded.",
        "about": "Peakstar: AI consulting and engineering delivery, focused on SME digital transformation in Taiwan and Japan.",
        "missing_finding": "\"{pillar}\" not yet assessed. Run the matching tool once to complete the overview.",
    },
}

CTA_BODY = {
    "zh": {
        "red": "你的 AI 準備度為紅燈。三大支柱中有明顯短板，貿然投入 AI 風險高。Peakstar 把這份總覽轉成排序好的落地藍圖，從最痛的一塊開始。",
        "yellow": "你的 AI 準備度為黃燈，有基礎但仍有缺口。在擴大投入前補強最弱支柱，能大幅提高 AI 成功率。歡迎讓 Peakstar 解讀這份總覽。",
        "green": "你的 AI 準備度為綠燈，基礎良好。下一步是把優勢轉成可驗收的 AI 場景，這正是 Peakstar 的專長。",
    },
    "en": {
        "red": "Your AI readiness is Red, with clear weak pillars; investing now is risky. Peakstar turns this overview into a prioritized roadmap, starting from the most painful gap.",
        "yellow": "Your AI readiness is Yellow: a base exists but with gaps. Strengthening the weakest pillar before scaling sharply raises your odds. Let Peakstar read this overview with you.",
        "green": "Your AI readiness is Green, a solid base. The next step is turning the advantage into verifiable AI use cases, which is exactly what Peakstar does.",
    },
}

CTA_BUTTON = {"zh": "預約 Peakstar 解讀諮詢", "en": "Book a Peakstar review"}


def consult_url(light: str) -> str:
    return "https://www.peakstargroup.com/?ref=suite"
