"""
AX Smart Factory Multimodal Chatbot
Streamlit app with chat UI, interactive charts, and AX metrics knowledge base.
"""

import streamlit as st
import pandas as pd
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chatbot.engine import process_message
from charts import ax_metrics_charts as axc
from charts import quality_charts as qc

# ── Page Config ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AX Smart Factory Chatbot",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Data Loading ──────────────────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(__file__), "data", "generated")


@st.cache_data
def load_data():
    """Load or generate all datasets."""
    batch_path = os.path.join(DATA_DIR, "batch_production.csv")
    if not os.path.exists(batch_path):
        st.info("Generating factory data for the first time... ⏳")
        from data.pseudo_factory_data import generate_all as gen_factory
        from data.defect_anomaly_data import generate_all as gen_defect
        gen_factory()
        gen_defect()

    return {
        "batch": pd.read_csv(os.path.join(DATA_DIR, "batch_production.csv")),
        "ccp": pd.read_csv(os.path.join(DATA_DIR, "ccp_compliance.csv")),
        "agent": pd.read_csv(os.path.join(DATA_DIR, "agent_performance.csv")),
        "quality": pd.read_csv(os.path.join(DATA_DIR, "quality_metrics.csv")),
        "energy": pd.read_csv(os.path.join(DATA_DIR, "energy_usage.csv")),
        "defects": pd.read_csv(os.path.join(DATA_DIR, "defect_records.csv")),
        "anomalies": pd.read_csv(os.path.join(DATA_DIR, "anomaly_events.csv")),
        "summary": pd.read_csv(os.path.join(DATA_DIR, "defect_summary_public.csv")),
    }


data = load_data()


# ── Chart Rendering ───────────────────────────────────────────────────────
def render_chart(chart_key: str):
    """Render the appropriate chart based on chart_key."""
    chart_map = {
        "productivity_index": lambda: axc.productivity_index_chart(data["agent"]),
        "aht_comparison": lambda: axc.aht_comparison_chart(data["agent"]),
        "fte_savings": lambda: axc.fte_savings_chart(data["agent"]),
        "ccp_compliance": lambda: axc.ccp_compliance_timeline(data["ccp"]),
        "haccp_automation": lambda: axc.haccp_automation_chart(data["ccp"]),
        "energy_heatmap": lambda: axc.energy_heatmap(data["energy"]),
        "phase_roadmap": lambda: axc.phase_roadmap_chart(),
        "defect_vs_yield": lambda: qc.defect_rate_vs_yield(data["quality"]),
        "dci_vs_yield": lambda: qc.dci_vs_yield(data["quality"]),
        "vqa_stability": lambda: qc.vqa_vs_yield_stability(data["quality"]),
        "qpi_cost": lambda: qc.qpi_vs_yield_cost(data["quality"]),
        "qai_trend": lambda: qc.qai_trend_chart(data["quality"]),
        "quality_dashboard": lambda: qc.weekly_quality_dashboard(data["quality"]),
        "defect_category": lambda: axc.defect_by_category_chart(data["defects"]),
        "defect_severity": lambda: axc.defect_severity_chart(data["defects"]),
        "anomaly_timeline": lambda: axc.anomaly_timeline_chart(data["anomalies"]),
    }
    if chart_key in chart_map:
        fig = chart_map[chart_key]()
        st.plotly_chart(fig, use_container_width=True)


# ── Sidebar ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🏭 AX Smart Factory")
    st.markdown("---")

    st.subheader("📊 Quick Charts")
    quick_charts = {
        "Productivity Index": "productivity_index",
        "AHT Before/After": "aht_comparison",
        "FTE Savings": "fte_savings",
        "CCP Compliance": "ccp_compliance",
        "HACCP Automation": "haccp_automation",
        "Energy Heatmap": "energy_heatmap",
        "Phase Roadmap": "phase_roadmap",
        "---": None,
        "Defect vs Yield": "defect_vs_yield",
        "DCI vs Yield (S-curve)": "dci_vs_yield",
        "VQA vs Stability": "vqa_stability",
        "QPI vs Yield & Cost": "qpi_cost",
        "QAI Trend": "qai_trend",
        "Quality Dashboard": "quality_dashboard",
        "----": None,
        "Defect Categories": "defect_category",
        "Defect Severity": "defect_severity",
        "Anomaly Timeline": "anomaly_timeline",
    }
    for label, key in quick_charts.items():
        if key is None:
            st.markdown("---")
        elif st.button(label, key=f"btn_{key}", use_container_width=True):
            st.session_state["sidebar_chart"] = key

    st.markdown("---")
    st.subheader("📁 Data Explorer")
    dataset_choice = st.selectbox("Select Dataset", [
        "batch", "ccp", "agent", "quality", "energy",
        "defects", "anomalies", "summary",
    ])
    if st.button("Show Data Table", use_container_width=True):
        st.session_state["show_data"] = dataset_choice

    st.markdown("---")
    st.caption("Based on AX Key Metrics PDF")
    st.caption("Pseudo factory data + public defect patterns")


# ── Main Content ──────────────────────────────────────────────────────────
st.title("🏭 AX Smart Factory Multimodal Chatbot")
st.caption("AX 핵심 지표 기반 스마트 팩토리 분석 챗봇 | Chat + Charts + Data")

# Show sidebar-triggered chart
if "sidebar_chart" in st.session_state:
    render_chart(st.session_state["sidebar_chart"])
    del st.session_state["sidebar_chart"]

# Show data table if requested
if "show_data" in st.session_state:
    ds = st.session_state["show_data"]
    st.subheader(f"📋 {ds.upper()} Data")
    st.dataframe(data[ds].head(200), use_container_width=True, height=300)
    st.caption(f"Showing first 200 of {len(data[ds])} rows")
    del st.session_state["show_data"]

# ── Chat Interface ────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "👋 **AX Smart Factory Chatbot**에 오신 것을 환영합니다!\n\n"
                "AX 핵심 지표를 기반으로 스마트 팩토리 데이터를 분석하고 시각화합니다.\n\n"
                "**Try:** `productivity index 보여줘`, `불량률 추이`, `help`"
            ),
            "chart": None,
        }
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("chart"):
            render_chart(msg["chart"])

# Chat input
if prompt := st.chat_input("AX 지표나 차트에 대해 물어보세요... (예: productivity index 보여줘)"):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt, "chart": None})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process and respond
    response_text, chart_key = process_message(prompt)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response_text,
        "chart": chart_key,
    })
    with st.chat_message("assistant"):
        st.markdown(response_text)
        if chart_key:
            render_chart(chart_key)

# ── Footer KPI Cards ──────────────────────────────────────────────────────
st.markdown("---")
st.subheader("📈 Key Metrics Summary")

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    latest_yield = data["quality"]["yield_ratio"].iloc[-1]
    first_yield = data["quality"]["yield_ratio"].iloc[0]
    st.metric("Yield Ratio", f"{latest_yield:.1%}",
              f"{(latest_yield - first_yield) * 100:+.1f}%p")
with col2:
    latest_dci = data["quality"]["dci"].iloc[-1]
    st.metric("DCI (Recall)", f"{latest_dci:.1%}")
with col3:
    latest_vqa = data["quality"]["vqa"].iloc[-1]
    st.metric("VQA", f"{latest_vqa:.2f}")
with col4:
    latest_qai = data["quality"]["qai"].iloc[-1]
    st.metric("QAI", f"{latest_qai:.1%}")
with col5:
    compliance = data["ccp"]["is_compliant"].mean()
    st.metric("CCP Compliance", f"{compliance:.1%}")
with col6:
    auto_rate = data["ccp"]["auto_recorded"].mean()
    st.metric("HACCP Auto Rate", f"{auto_rate:.1%}")
