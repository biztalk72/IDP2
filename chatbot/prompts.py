"""
AX Metrics Domain Knowledge
Extracted from KeyMetric.pdf - used by chatbot engine for context-aware responses.
"""

AX_KNOWLEDGE = {
    "overview": (
        "AX(AI Transformation)는 각 조직의 시간을 FTE 기준으로 계량하고, "
        "AI Agent로 줄이는 구조를 수식화한 프로젝트입니다. "
        "공통 핵심 지표는 FTE/AHT 기반 Metric 1과 Wrtn AI Productivity Index(Metric 2) 두 가지입니다."
    ),
    "metric1": (
        "**AX Metric 1 – FTE/AHT 기반 지표**\n"
        "FTE(Full Time Equivalent)와 AHT(Average Handling Time per Ticket)를 기반으로, "
        "'같은 업무량을 처리하는 데 사람 시간과 인원(FTE)이 얼마나 줄었는가'를 보는 지표입니다.\n"
        "- AHT = 총 작업시간 / 처리 건수\n"
        "- Productivity Index = AHT_before / AHT_after"
    ),
    "metric2": (
        "**AX Metric 2 – Wrtn AI Productivity Index**\n"
        "각 Agent(CX, Finance, AutoView, AutoBE)에 대해 "
        "'AI 에이전트 도입 전·후 처리량/시간 개선 비율'을 수치화한 지표입니다.\n"
        "Phase 1 기준:\n"
        "- CX Agent: Index 1.35, FTE 73\n"
        "- Finance Agent: Index 1.21, FTE 40\n"
        "- AutoView Agent: Index 1.15, FTE 28\n"
        "- AutoBE Agent: Index 1.28, FTE 55"
    ),
    "ccp_compliance": (
        "**CCP 기준 준수율 (Safety Metric)**\n"
        "CCP Compliance Rate = 1 - N_violation / N_monitoring\n"
        "- PoC 목표: ~80% → 95% 이상\n"
        "- R&D 최종: 98% 목표\n"
        "CCP-2(배합), CCP-3(스팀), CCP-4(냉동), CCP-5(내포장) 공정별 모니터링"
    ),
    "defect_rate": (
        "**불량률 및 감소율 (Quality Metric)**\n"
        "- Defect Rate = N_defect / N_total\n"
        "- Defect Reduction Rate = (Defect_before - Defect_after) / Defect_before\n"
        "- Yield Ratio = 1 - Defect Rate\n"
        "- PoC 목표: 불량률 25% 감소\n"
        "- R&D 최종: 30% 감소"
    ),
    "yield": (
        "**수율(Yield Ratio)**\n"
        "Yield Ratio = Good Units / Total Units = 1 - Defect Rate\n"
        "불량률이 2%p 줄면 수율은 2%p 오르는 직선 관계입니다.\n"
        "DCI가 올라가면 → 라인 통과 불량(FN) 감소 → 수율 완만 우상향 S-curve"
    ),
    "qpi": (
        "**Quality Productivity Index (QPI)**\n"
        "QPI = (GoodUnits_after / Resource_after) / (GoodUnits_before / Resource_before)\n"
        "'같은 검사/품질 인력·시간으로 더 많은 양품을 안정적으로 생산하는 정도'를 수식화"
    ),
    "dci": (
        "**Defect Capture Index (DCI)**\n"
        "DCI = Captured Defects / Total Defects = TP / (TP + FN) = Detection Recall\n"
        "'나온 불량 중에 AI/검사 시스템이 얼마나 잡았는가'\n"
        "- PoC 목표: 라인 내 DCI 95% 이상"
    ),
    "vqa": (
        "**Virtual Quality Accuracy (VQA)**\n"
        "VQA = 1 - Error / Error_baseline\n"
        "Digital Twin/예측 모델이 실제 QC 결과를 얼마나 정확히 대변하는지\n"
        "예: 기존 룰 RMSE=10, Digital Twin RMSE=6 → VQA = 0.4 (40% 향상)"
    ),
    "qai": (
        "**Quality Autonomy Index (QAI)**\n"
        "QAI = N_auto_decisions / N_total_quality_decisions\n"
        "품질 검출/관리 의사결정 중 Agent가 자동 판단/제어하는 비율"
    ),
    "haccp": (
        "**HACCP 기록 자동화율**\n"
        "HACCP Auto Record Rate = N_auto_record / N_total_record\n"
        "- PoC: ~30% → 90% 목표\n"
        "- R&D: 90% → 98%까지 단계적 상향"
    ),
    "energy": (
        "**에너지 절감율 (Smart Factory Metric)**\n"
        "Energy Saving Rate = (E_before - E_after) / E_before\n"
        "E: 냉동·스팀 설비 에너지 사용량(kWh)\n"
        "R&D 목표: 8% → 12% 절감"
    ),
    "phase": (
        "**Phase별 로드맵**\n"
        "- Phase 1 (2025.1H): 각 도메인별 MVP, Productivity Index >1.1\n"
        "- Phase 2 (2025.2H~2026.1H): 100 AX 커버리지, AHT 40~60% 추가 단축\n"
        "- Phase 3 (2026.2H~2027.1H): AI-native 조직 전환"
    ),
    "agents": (
        "**Multi AI Agent 7-Layer 구조**\n"
        "1. Monitoring Agent: 센서 데이터 수집, 이상 탐지\n"
        "2. Prediction Agent: CCP 이탈 예측, 리드타임\n"
        "3. Control Agent: Closed-loop 제어, PID\n"
        "4. Inspection Agent (Vision): 불량 검출 Recall/Precision\n"
        "5. Record Agent: HACCP 자동 기록\n"
        "6. Orchestrator: 공정 간 제어 조율\n"
        "7. Master Orchestrator: 전 공정 통합"
    ),
}

# Chart keyword mapping
CHART_KEYWORDS = {
    "productivity": "productivity_index",
    "productivity index": "productivity_index",
    "생산성": "productivity_index",
    "aht": "aht_comparison",
    "처리시간": "aht_comparison",
    "handling time": "aht_comparison",
    "fte": "fte_savings",
    "인원": "fte_savings",
    "ccp": "ccp_compliance",
    "준수율": "ccp_compliance",
    "compliance": "ccp_compliance",
    "haccp": "haccp_automation",
    "자동화율": "haccp_automation",
    "energy": "energy_heatmap",
    "에너지": "energy_heatmap",
    "phase": "phase_roadmap",
    "로드맵": "phase_roadmap",
    "roadmap": "phase_roadmap",
    "defect rate": "defect_vs_yield",
    "불량률": "defect_vs_yield",
    "yield": "defect_vs_yield",
    "수율": "defect_vs_yield",
    "dci": "dci_vs_yield",
    "detection recall": "dci_vs_yield",
    "검출": "dci_vs_yield",
    "vqa": "vqa_stability",
    "virtual quality": "vqa_stability",
    "예측 정확도": "vqa_stability",
    "qpi": "qpi_cost",
    "품질 생산성": "qpi_cost",
    "qai": "qai_trend",
    "자율화": "qai_trend",
    "autonomy": "qai_trend",
    "quality dashboard": "quality_dashboard",
    "품질 대시보드": "quality_dashboard",
    "defect category": "defect_category",
    "불량 유형": "defect_category",
    "severity": "defect_severity",
    "심각도": "defect_severity",
    "anomaly": "anomaly_timeline",
    "이상": "anomaly_timeline",
}
