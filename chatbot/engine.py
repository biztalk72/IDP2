"""
Chatbot Engine
Keyword-based routing for AX metrics Q&A and chart generation.
Returns (text_response, chart_key) tuples.
"""

from chatbot.prompts import AX_KNOWLEDGE, CHART_KEYWORDS


def process_message(user_input: str) -> tuple[str, str | None]:
    """
    Process user message and return (response_text, chart_key_or_none).
    chart_key maps to specific chart functions in the app.
    """
    query = user_input.lower().strip()

    # ── Check for chart requests ──────────────────────────────────────
    chart_triggers = [
        "show", "chart", "graph", "그래프", "차트", "보여", "그려",
        "visualize", "plot", "display", "trend", "추이", "변화",
        "compare", "비교", "dashboard", "대시보드", "heatmap", "히트맵",
    ]
    wants_chart = any(trigger in query for trigger in chart_triggers)

    # Find matching chart keyword
    matched_chart = None
    for keyword, chart_key in CHART_KEYWORDS.items():
        if keyword in query:
            matched_chart = chart_key
            break

    # ── Check for knowledge queries ───────────────────────────────────
    knowledge_match = _find_knowledge_match(query)

    # ── Build response ────────────────────────────────────────────────
    if wants_chart and matched_chart:
        text = _get_chart_description(matched_chart)
        if knowledge_match:
            text = knowledge_match + "\n\n---\n" + text
        return text, matched_chart

    if matched_chart and not wants_chart:
        # User might be asking about the concept, show knowledge + offer chart
        if knowledge_match:
            text = knowledge_match + "\n\n📊 *차트를 보려면 '그래프 보여줘'를 입력하세요.*"
            return text, matched_chart
        return _get_chart_description(matched_chart), matched_chart

    if knowledge_match:
        return knowledge_match, None

    # ── Fallback: show all available commands ──────────────────────────
    if any(w in query for w in ["help", "도움", "명령", "command", "메뉴", "?"]):
        return _help_text(), None

    if any(w in query for w in ["data", "데이터", "summary", "요약", "현황"]):
        return _data_summary_text(), "quality_dashboard"

    if any(w in query for w in ["hello", "hi", "안녕", "시작"]):
        return _welcome_text(), None

    # Default
    return _default_response(user_input), None


def _find_knowledge_match(query: str) -> str | None:
    """Find the best matching AX knowledge entry."""
    # Priority mapping: keyword -> knowledge key
    mappings = [
        (["ax metric", "ax 지표", "핵심 지표", "key metric"], "overview"),
        (["metric 1", "fte/aht", "fte 기반"], "metric1"),
        (["metric 2", "productivity index", "생산성 지수"], "metric2"),
        (["ccp", "준수율", "compliance rate"], "ccp_compliance"),
        (["defect", "불량", "defect rate"], "defect_rate"),
        (["yield", "수율"], "yield"),
        (["qpi", "quality productivity", "품질 생산성"], "qpi"),
        (["dci", "detection recall", "검출율", "defect capture"], "dci"),
        (["vqa", "virtual quality", "가상 품질", "예측 정확도"], "vqa"),
        (["qai", "autonomy", "자율화", "자동 판단"], "qai"),
        (["haccp", "기록 자동화"], "haccp"),
        (["energy", "에너지", "절감"], "energy"),
        (["phase", "로드맵", "roadmap", "단계"], "phase"),
        (["agent", "에이전트", "7-layer", "micro agent"], "agents"),
    ]
    for keywords, key in mappings:
        if any(kw in query for kw in keywords):
            return AX_KNOWLEDGE.get(key, "")
    return None


def _get_chart_description(chart_key: str) -> str:
    """Return a description for the chart being shown."""
    descriptions = {
        "productivity_index": "📊 **Productivity Index** 차트를 표시합니다.\nAgent 도메인별, Phase별 생산성 향상 지수를 비교합니다.",
        "aht_comparison": "📊 **AHT 비교** 차트를 표시합니다.\nAI Agent 도입 전/후 평균 처리시간(AHT) 변화를 보여줍니다.",
        "fte_savings": "📊 **FTE 절감** 차트를 표시합니다.\n도메인별, Phase별 절감된 인력 규모를 보여줍니다.",
        "ccp_compliance": "📊 **CCP 준수율** 타임라인을 표시합니다.\n4개 CCP 공정별 월간 준수율 추이를 보여줍니다.",
        "haccp_automation": "📊 **HACCP 자동화율** 차트를 표시합니다.\nHACCP 기록의 자동 기록 비율 추이를 보여줍니다.",
        "energy_heatmap": "📊 **에너지 효율** 히트맵을 표시합니다.\n라인별, 월별 단위당 에너지 사용량(kWh/unit)을 보여줍니다.",
        "phase_roadmap": "📊 **Phase 로드맵**을 표시합니다.\nPhase 1~3의 일정과 주요 목표를 보여줍니다.",
        "defect_vs_yield": "📊 **불량률 vs 수율** 차트를 표시합니다.\nDefect Rate와 Yield Ratio의 역관계를 보여줍니다.",
        "dci_vs_yield": "📊 **DCI vs 수율** S-커브 차트를 표시합니다.\n검출율(DCI) 향상에 따른 수율 개선 곡선을 보여줍니다.",
        "vqa_stability": "📊 **VQA vs 수율 안정성** 차트를 표시합니다.\n가상 품질 정확도와 수율 변동성의 관계를 보여줍니다.",
        "qpi_cost": "📊 **QPI vs 수율·비용** 이중축 차트를 표시합니다.\n품질 생산성 지수와 수율/비용의 관계를 보여줍니다.",
        "qai_trend": "📊 **QAI 추이** 차트를 표시합니다.\n품질 자율화 지수(QAI)의 주간 변화를 보여줍니다.",
        "quality_dashboard": "📊 **품질 대시보드**를 표시합니다.\nYield, DCI, VQA, QAI 전체 추이를 한눈에 보여줍니다.",
        "defect_category": "📊 **불량 유형** 분포 차트를 표시합니다.\n카테고리별 불량 비율을 보여줍니다.",
        "defect_severity": "📊 **불량 심각도** 차트를 표시합니다.\n카테고리별 심각도(minor/moderate/critical) 분포를 보여줍니다.",
        "anomaly_timeline": "📊 **이상 이벤트** 타임라인을 표시합니다.\n월별 이상 이벤트 수와 AI 탐지율을 보여줍니다.",
    }
    return descriptions.get(chart_key, "📊 차트를 표시합니다.")


def _welcome_text() -> str:
    return (
        "👋 **AX Smart Factory Chatbot**에 오신 것을 환영합니다!\n\n"
        "이 챗봇은 AX(AI Transformation) 핵심 지표를 기반으로 "
        "스마트 팩토리 데이터를 분석하고 시각화합니다.\n\n"
        "**사용 예시:**\n"
        "- `productivity index 보여줘` → 생산성 차트\n"
        "- `불량률 추이` → Defect Rate vs Yield 차트\n"
        "- `CCP 준수율` → CCP Compliance 정보 + 차트\n"
        "- `에너지 히트맵` → 라인별 에너지 효율\n"
        "- `품질 대시보드` → 전체 품질 지표 추이\n"
        "- `help` → 전체 명령어 목록\n\n"
        "무엇을 알고 싶으신가요? "
    )


def _help_text() -> str:
    return (
        "📋 **사용 가능한 명령어 / Available Commands**\n\n"
        "**AX 지표 조회:**\n"
        "- `AX metric`, `핵심 지표`, `overview`\n"
        "- `Metric 1`, `FTE/AHT`, `Productivity Index`\n"
        "- `CCP`, `준수율`, `HACCP`, `에너지`\n"
        "- `DCI`, `VQA`, `QPI`, `QAI`\n"
        "- `Phase`, `로드맵`, `Agent`\n\n"
        "**차트 보기** (키워드 + '보여줘/chart/graph'):\n"
        "- `productivity chart` → 생산성 지수\n"
        "- `AHT 비교 그래프` → 처리시간 비교\n"
        "- `불량률 추이` → Defect vs Yield\n"
        "- `DCI 그래프` → S-curve\n"
        "- `에너지 히트맵` → 라인별 에너지\n"
        "- `품질 대시보드` → 전체 지표\n"
        "- `anomaly 차트` → 이상 이벤트\n"
        "- `불량 유형 차트` → 카테고리 분포\n\n"
        "**데이터:**\n"
        "- `데이터 요약`, `data summary` → 현황 "
    )


def _data_summary_text() -> str:
    return (
        "📊 **데이터 현황 요약**\n\n"
        "현재 로드된 데이터셋:\n"
        "- **Batch Production**: 10개 라인, 190개 레시피, 365일 생산 기록\n"
        "- **CCP Compliance**: 4개 CCP 공정별 준수 기록\n"
        "- **Agent Performance**: CX/Finance/AutoBE/AutoView × 3 Phase\n"
        "- **Quality Metrics**: 주간 QPI/DCI/VQA/QAI 지표\n"
        "- **Defect Records**: 15,000건 불량 기록 (6개 카테고리)\n"
        "- **Anomaly Events**: 5,000건 이상 이벤트\n"
        "- **Energy Usage**: 월별/라인별 에너지 사용량\n\n"
        "아래에 전체 품질 대시보드를 표시합니다. "
    )


def _default_response(user_input: str) -> str:
    return (
        f"'{user_input}'에 대한 정확한 매칭을 찾지 못했습니다.\n\n"
        "`help`를 입력하면 사용 가능한 명령어를 확인할 수 있습니다.\n\n"
        "**예시:** `productivity index 보여줘`, `불량률 추이`, `CCP 준수율 차트` "
    )
