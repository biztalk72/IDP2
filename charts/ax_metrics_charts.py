"""
AX Metrics Chart Functions
Interactive Plotly charts for AX productivity, FTE, AHT, CCP, energy metrics.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np


def productivity_index_chart(agent_df: pd.DataFrame) -> go.Figure:
    """Bar chart: Productivity Index by domain across phases."""
    fig = px.bar(
        agent_df,
        x="domain",
        y="productivity_index",
        color="phase",
        barmode="group",
        title="AX Productivity Index by Agent Domain & Phase",
        labels={"productivity_index": "Productivity Index", "domain": "Agent Domain"},
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    fig.add_hline(y=1.0, line_dash="dash", line_color="red",
                  annotation_text="Baseline (1.0)")
    fig.update_layout(height=450, template="plotly_white")
    return fig


def aht_comparison_chart(agent_df: pd.DataFrame) -> go.Figure:
    """Grouped bar: AHT before vs after by domain (Phase 1)."""
    phase1 = agent_df[agent_df["phase"] == "Phase1_2025H1"]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="AHT Before (min)",
        x=phase1["domain"],
        y=phase1["aht_before_min"],
        marker_color="#ef553b",
    ))
    fig.add_trace(go.Bar(
        name="AHT After (min)",
        x=phase1["domain"],
        y=phase1["aht_after_min"],
        marker_color="#00cc96",
    ))
    fig.update_layout(
        barmode="group",
        title="Average Handling Time: Before vs After AX (Phase 1)",
        yaxis_title="AHT (minutes)",
        height=400,
        template="plotly_white",
    )
    return fig


def fte_savings_chart(agent_df: pd.DataFrame) -> go.Figure:
    """Stacked bar: FTE total vs saved by domain across phases."""
    fig = go.Figure()
    for phase in agent_df["phase"].unique():
        phase_data = agent_df[agent_df["phase"] == phase]
        fig.add_trace(go.Bar(
            name=f"{phase} - FTE Saved",
            x=phase_data["domain"],
            y=phase_data["fte_saved"],
        ))
    fig.update_layout(
        barmode="stack",
        title="FTE Savings by Agent Domain & Phase",
        yaxis_title="FTE Saved",
        height=400,
        template="plotly_white",
    )
    return fig


def ccp_compliance_timeline(ccp_df: pd.DataFrame) -> go.Figure:
    """Area chart: CCP compliance rate over time by CCP stage."""
    ccp_df = ccp_df.copy()
    ccp_df["date"] = pd.to_datetime(ccp_df["date"])
    ccp_df["month"] = ccp_df["date"].dt.to_period("M").astype(str)

    monthly = ccp_df.groupby(["month", "ccp_stage"]).agg(
        compliance_rate=("is_compliant", "mean"),
        auto_record_rate=("auto_recorded", "mean"),
    ).reset_index()

    fig = px.line(
        monthly,
        x="month",
        y="compliance_rate",
        color="ccp_stage",
        title="CCP Compliance Rate Over Time",
        labels={"compliance_rate": "Compliance Rate", "month": "Month"},
    )
    fig.add_hline(y=0.95, line_dash="dash", line_color="green",
                  annotation_text="Target 95%")
    fig.update_layout(height=450, template="plotly_white", xaxis_tickangle=-45)
    return fig


def haccp_automation_chart(ccp_df: pd.DataFrame) -> go.Figure:
    """Line chart: HACCP auto-recording rate over time."""
    ccp_df = ccp_df.copy()
    ccp_df["date"] = pd.to_datetime(ccp_df["date"])
    ccp_df["month"] = ccp_df["date"].dt.to_period("M").astype(str)

    monthly = ccp_df.groupby("month").agg(
        auto_record_rate=("auto_recorded", "mean"),
    ).reset_index()

    fig = px.area(
        monthly,
        x="month",
        y="auto_record_rate",
        title="HACCP Record Automation Rate Over Time",
        labels={"auto_record_rate": "Auto-Record Rate", "month": "Month"},
        color_discrete_sequence=["#636efa"],
    )
    fig.add_hline(y=0.90, line_dash="dash", line_color="orange",
                  annotation_text="PoC Target 90%")
    fig.update_layout(height=400, template="plotly_white", xaxis_tickangle=-45)
    return fig


def energy_heatmap(energy_df: pd.DataFrame) -> go.Figure:
    """Heatmap: Energy usage (kWh/unit) by month and line."""
    pivot = energy_df.pivot_table(
        index="line", columns="month", values="kwh_per_unit", aggfunc="mean"
    )
    fig = go.Figure(data=go.Heatmap(
        z=pivot.values,
        x=[f"M{m:02d}" for m in pivot.columns],
        y=pivot.index,
        colorscale="YlOrRd",
        colorbar_title="kWh/unit",
    ))
    fig.update_layout(
        title="Energy Efficiency Heatmap: kWh per Unit (by Line × Month)",
        xaxis_title="Month",
        yaxis_title="Production Line",
        height=450,
        template="plotly_white",
    )
    return fig


def phase_roadmap_chart() -> go.Figure:
    """Gantt-style chart showing AX phase roadmap."""
    phases = [
        dict(Task="Phase 1 - PoC/MVP", Start="2025-01-01", Finish="2025-06-30",
             Description="CX 1.35, Finance 1.21, AutoBE 1.28, AutoView 1.15"),
        dict(Task="Phase 2 - Scale 100 AX", Start="2025-07-01", Finish="2026-06-30",
             Description="AHT 40-60% further reduction, L3 Actions"),
        dict(Task="Phase 3 - AI-native", Start="2026-07-01", Finish="2027-06-30",
             Description="Full AI-native org, Agent handles primary ops"),
    ]
    df = pd.DataFrame(phases)
    colors = ["#00cc96", "#636efa", "#ef553b"]
    fig = go.Figure()
    for i, row in df.iterrows():
        fig.add_trace(go.Bar(
            x=[(pd.to_datetime(row["Finish"]) - pd.to_datetime(row["Start"])).days],
            y=[row["Task"]],
            base=row["Start"],
            orientation="h",
            marker_color=colors[i],
            text=row["Description"],
            textposition="inside",
            name=row["Task"],
        ))
    fig.update_layout(
        title="AX Phase Roadmap",
        xaxis_title="Timeline",
        height=300,
        template="plotly_white",
        showlegend=False,
        xaxis_type="date",
    )
    return fig


def defect_by_category_chart(defect_df: pd.DataFrame) -> go.Figure:
    """Pie chart: Defect distribution by category."""
    counts = defect_df["defect_category"].value_counts()
    fig = px.pie(
        values=counts.values,
        names=counts.index,
        title="Defect Distribution by Category",
        color_discrete_sequence=px.colors.qualitative.Pastel,
    )
    fig.update_layout(height=400)
    return fig


def defect_severity_chart(defect_df: pd.DataFrame) -> go.Figure:
    """Stacked bar: Defect severity by category."""
    cross = pd.crosstab(defect_df["defect_category"], defect_df["severity"])
    fig = go.Figure()
    colors = {"minor": "#00cc96", "moderate": "#ffa15a", "critical": "#ef553b"}
    for severity in ["minor", "moderate", "critical"]:
        if severity in cross.columns:
            fig.add_trace(go.Bar(
                name=severity.capitalize(),
                x=cross.index,
                y=cross[severity],
                marker_color=colors[severity],
            ))
    fig.update_layout(
        barmode="stack",
        title="Defect Severity by Category",
        yaxis_title="Count",
        height=400,
        template="plotly_white",
    )
    return fig


def anomaly_timeline_chart(anomaly_df: pd.DataFrame) -> go.Figure:
    """Line chart: Anomaly events over time with AI detection overlay."""
    anomaly_df = anomaly_df.copy()
    anomaly_df["date"] = pd.to_datetime(anomaly_df["date"])
    anomaly_df["month"] = anomaly_df["date"].dt.to_period("M").astype(str)

    monthly = anomaly_df.groupby("month").agg(
        total_events=("event_id", "count"),
        ai_detected_count=("ai_detected", "sum"),
    ).reset_index()
    monthly["ai_detection_rate"] = monthly["ai_detected_count"] / monthly["total_events"]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=monthly["month"], y=monthly["total_events"],
        name="Total Anomalies", marker_color="#636efa", opacity=0.6,
    ))
    fig.add_trace(go.Scatter(
        x=monthly["month"], y=monthly["ai_detection_rate"] * 100,
        name="AI Detection Rate (%)", yaxis="y2",
        line=dict(color="#ef553b", width=3),
    ))
    fig.update_layout(
        title="Anomaly Events & AI Detection Rate Over Time",
        yaxis_title="Event Count",
        yaxis2=dict(title="AI Detection Rate (%)", overlaying="y", side="right", range=[0, 100]),
        height=450,
        template="plotly_white",
        xaxis_tickangle=-45,
    )
    return fig
