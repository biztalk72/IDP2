"""
Quality Metrics Chart Functions
Charts for Yield, DCI, VQA, QPI, QAI relationships from AX metrics framework.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np


def defect_rate_vs_yield(quality_df: pd.DataFrame) -> go.Figure:
    """Scatter + line: Defect Rate vs Yield Ratio (linear inverse)."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=quality_df["defect_rate"] * 100,
        y=quality_df["yield_ratio"] * 100,
        mode="markers",
        marker=dict(
            size=8,
            color=quality_df["week"],
            colorscale="Viridis",
            colorbar_title="Week",
        ),
        text=[f"Week {w}" for w in quality_df["week"]],
        name="Weekly Data",
    ))
    # Theoretical line: Yield = 100 - Defect
    x_line = np.linspace(0, 10, 100)
    fig.add_trace(go.Scatter(
        x=x_line,
        y=100 - x_line,
        mode="lines",
        line=dict(color="red", dash="dash", width=2),
        name="Theoretical (Yield = 1 - Defect)",
    ))
    fig.update_layout(
        title="Defect Rate vs Yield Ratio",
        xaxis_title="Defect Rate (%)",
        yaxis_title="Yield Ratio (%)",
        height=450,
        template="plotly_white",
    )
    return fig


def dci_vs_yield(quality_df: pd.DataFrame) -> go.Figure:
    """S-curve scatter: DCI (Detection Recall) vs Yield Ratio."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=quality_df["dci"] * 100,
        y=quality_df["yield_ratio"] * 100,
        mode="markers",
        marker=dict(
            size=8,
            color=quality_df["week"],
            colorscale="Plasma",
            colorbar_title="Week",
        ),
        text=[f"Week {w}" for w in quality_df["week"]],
        name="Weekly Data",
    ))
    # Fit S-curve approximation
    x_fit = np.linspace(75, 99, 100)
    y_fit = 93 + 5 / (1 + np.exp(-0.3 * (x_fit - 90)))
    fig.add_trace(go.Scatter(
        x=x_fit, y=y_fit,
        mode="lines",
        line=dict(color="orange", dash="dash", width=2),
        name="S-curve Trend",
    ))
    fig.update_layout(
        title="Defect Capture Index (DCI) vs Yield Ratio",
        xaxis_title="DCI - Detection Recall (%)",
        yaxis_title="Yield Ratio (%)",
        height=450,
        template="plotly_white",
    )
    return fig


def vqa_vs_yield_stability(quality_df: pd.DataFrame) -> go.Figure:
    """Scatter: VQA vs Yield Std (stability indicator)."""
    # Calculate rolling yield std (simulated)
    quality_df = quality_df.copy()
    quality_df["yield_std"] = quality_df["yield_ratio"].rolling(4, min_periods=1).std().fillna(0.005)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=quality_df["vqa"],
        y=quality_df["yield_std"] * 100,
        mode="markers",
        marker=dict(
            size=10,
            color=quality_df["week"],
            colorscale="Cividis",
            colorbar_title="Week",
        ),
        text=[f"Week {w}" for w in quality_df["week"]],
        name="Weekly Data",
    ))
    # Trend line (negative slope)
    x_trend = np.linspace(0.05, 0.85, 50)
    y_trend = 0.8 - 0.7 * x_trend + np.random.normal(0, 0.02, 50)
    fig.add_trace(go.Scatter(
        x=x_trend, y=np.clip(y_trend, 0, 1) * 100,
        mode="lines",
        line=dict(color="red", dash="dot", width=2),
        name="Trend (↑VQA → ↓Variance)",
    ))
    fig.update_layout(
        title="Virtual Quality Accuracy (VQA) vs Yield Stability",
        xaxis_title="VQA Score",
        yaxis_title="Yield Std (%)",
        height=450,
        template="plotly_white",
    )
    return fig


def qpi_vs_yield_cost(quality_df: pd.DataFrame) -> go.Figure:
    """Dual-axis chart: QPI vs Yield Ratio and Cost/Unit."""
    quality_df = quality_df.copy()
    # Simulate cost per unit (decreases as QPI increases)
    quality_df["cost_per_unit"] = 12.0 / quality_df["qpi"] + np.random.normal(0, 0.3, len(quality_df))

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=quality_df["qpi"],
        y=quality_df["yield_ratio"] * 100,
        mode="markers",
        marker=dict(size=8, color="#00cc96"),
        name="Yield Ratio (%)",
    ))
    fig.add_trace(go.Scatter(
        x=quality_df["qpi"],
        y=quality_df["cost_per_unit"],
        mode="markers",
        marker=dict(size=8, color="#ef553b", symbol="diamond"),
        name="Cost/Unit ($)",
        yaxis="y2",
    ))
    fig.update_layout(
        title="Quality Productivity Index (QPI) vs Yield & Cost",
        xaxis_title="QPI",
        yaxis=dict(title="Yield Ratio (%)", side="left"),
        yaxis2=dict(title="Cost per Unit ($)", overlaying="y", side="right"),
        height=450,
        template="plotly_white",
    )
    return fig


def qai_trend_chart(quality_df: pd.DataFrame) -> go.Figure:
    """Line chart: Quality Autonomy Index over weeks."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=quality_df["week"],
        y=quality_df["qai"] * 100,
        mode="lines+markers",
        line=dict(color="#636efa", width=2),
        marker=dict(size=6),
        name="QAI",
    ))
    fig.add_hline(y=50, line_dash="dash", line_color="orange",
                  annotation_text="Intermediate Target 50%")
    fig.add_hline(y=75, line_dash="dash", line_color="green",
                  annotation_text="Advanced Target 75%")
    fig.update_layout(
        title="Quality Autonomy Index (QAI) Over Time",
        xaxis_title="Week",
        yaxis_title="QAI (%)",
        height=400,
        template="plotly_white",
    )
    return fig


def weekly_quality_dashboard(quality_df: pd.DataFrame) -> go.Figure:
    """Multi-line chart: All quality metrics over time."""
    fig = go.Figure()
    metrics = {
        "yield_ratio": ("Yield Ratio", "#00cc96"),
        "dci": ("DCI (Detection Recall)", "#636efa"),
        "vqa": ("VQA (Virtual Quality Accuracy)", "#ffa15a"),
        "qai": ("QAI (Quality Autonomy)", "#ef553b"),
    }
    for col, (label, color) in metrics.items():
        fig.add_trace(go.Scatter(
            x=quality_df["week"],
            y=quality_df[col],
            mode="lines",
            name=label,
            line=dict(color=color, width=2),
        ))
    fig.update_layout(
        title="Weekly Quality Metrics Dashboard",
        xaxis_title="Week",
        yaxis_title="Score (0-1)",
        height=450,
        template="plotly_white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
    )
    return fig
