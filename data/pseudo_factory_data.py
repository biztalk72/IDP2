"""
Pseudo Factory Data Generator
Generates realistic manufacturing data for AX-metric smart factory chatbot.
Covers: batch production, CCP compliance, agent performance, energy usage.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os

SEED = 42
np.random.seed(SEED)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "generated")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Constants ──────────────────────────────────────────────────────────────
LINES = [f"LINE-{i:02d}" for i in range(1, 11)]
RECIPES = [f"RCP-{i:03d}" for i in range(1, 191)]
CCP_STAGES = ["CCP-2_Mixing", "CCP-3_Steam", "CCP-4_Freezing", "CCP-5_Packaging"]
AGENT_TYPES = ["Monitoring", "Prediction", "Control", "Inspection", "Record"]
AGENT_DOMAINS = ["CX", "Finance", "AutoBE", "AutoView"]
START_DATE = datetime(2025, 1, 1)
N_DAYS = 365


def generate_batch_production(n_days: int = N_DAYS) -> pd.DataFrame:
    """Generate daily batch production records across all lines."""
    rows = []
    for day_offset in range(n_days):
        date = START_DATE + timedelta(days=day_offset)
        for line in LINES:
            n_batches = np.random.randint(8, 16)
            for batch_idx in range(n_batches):
                recipe = np.random.choice(RECIPES)
                total_units = np.random.randint(800, 2500)
                # Defect rate: base 3-6%, improves over time (AX effect)
                phase_factor = max(0.4, 1.0 - day_offset / (n_days * 1.5))
                defect_rate = np.clip(
                    np.random.normal(0.045 * phase_factor, 0.012), 0.002, 0.15
                )
                defect_count = int(total_units * defect_rate)
                good_units = total_units - defect_count
                cycle_time_min = np.random.normal(25, 5)
                energy_kwh = np.random.normal(350, 80) * (total_units / 1500)
                rows.append({
                    "date": date.strftime("%Y-%m-%d"),
                    "line": line,
                    "batch_id": f"{line}-{date.strftime('%m%d')}-{batch_idx:02d}",
                    "recipe": recipe,
                    "total_units": total_units,
                    "good_units": good_units,
                    "defect_count": defect_count,
                    "defect_rate": round(defect_rate, 5),
                    "yield_ratio": round(good_units / total_units, 5),
                    "cycle_time_min": round(max(10, cycle_time_min), 2),
                    "energy_kwh": round(max(50, energy_kwh), 2),
                })
    return pd.DataFrame(rows)


def generate_ccp_records(batch_df: pd.DataFrame) -> pd.DataFrame:
    """Generate CCP compliance records for each batch."""
    rows = []
    for _, batch in batch_df.iterrows():
        for ccp in CCP_STAGES:
            if ccp == "CCP-2_Mixing":
                target_temp, temp_std = 45, 5
                limit_lo, limit_hi = 35, 55
            elif ccp == "CCP-3_Steam":
                target_temp, temp_std = 97, 4
                limit_lo, limit_hi = 90, 105
            elif ccp == "CCP-4_Freezing":
                target_temp, temp_std = -38, 3
                limit_lo, limit_hi = -45, -30
            else:  # CCP-5_Packaging
                target_temp, temp_std = 5, 2
                limit_lo, limit_hi = 0, 10

            actual_temp = np.random.normal(target_temp, temp_std)
            is_compliant = limit_lo <= actual_temp <= limit_hi
            # AX agents improve compliance over time
            day_num = (
                pd.to_datetime(batch["date"]) - pd.Timestamp(START_DATE)
            ).days
            if not is_compliant and np.random.random() < min(0.7, day_num / 400):
                actual_temp = np.clip(actual_temp, limit_lo + 1, limit_hi - 1)
                is_compliant = True

            rows.append({
                "batch_id": batch["batch_id"],
                "date": batch["date"],
                "line": batch["line"],
                "ccp_stage": ccp,
                "target_temp": target_temp,
                "actual_temp": round(actual_temp, 2),
                "limit_lo": limit_lo,
                "limit_hi": limit_hi,
                "is_compliant": is_compliant,
                "auto_recorded": np.random.random() < (0.3 + 0.6 * day_num / N_DAYS),
            })
    return pd.DataFrame(rows)


def generate_agent_performance() -> pd.DataFrame:
    """Generate AX agent performance metrics (Productivity Index, FTE, AHT)."""
    rows = []
    phases = [
        ("Phase1_2025H1", 1.0),
        ("Phase2_2025H2", 1.3),
        ("Phase3_2026H1", 1.6),
    ]
    base_metrics = {
        "CX":       {"pi": 1.35, "fte": 73, "aht_before": 46.3, "aht_after": 12.7},
        "Finance":  {"pi": 1.21, "fte": 40, "aht_before": 15.0, "aht_after": 10.0},
        "AutoBE":   {"pi": 1.28, "fte": 55, "aht_before": 30.0, "aht_after": 18.0},
        "AutoView": {"pi": 1.15, "fte": 28, "aht_before": 20.0, "aht_after": 14.0},
    }
    for phase, multiplier in phases:
        for domain, base in base_metrics.items():
            pi = round(base["pi"] * multiplier, 2)
            fte_saved = int(base["fte"] * multiplier * 0.15)
            aht_after = round(base["aht_after"] / multiplier, 2)
            rows.append({
                "phase": phase,
                "domain": domain,
                "productivity_index": pi,
                "fte_total": base["fte"],
                "fte_saved": fte_saved,
                "aht_before_min": base["aht_before"],
                "aht_after_min": aht_after,
                "aht_reduction_pct": round(
                    (1 - aht_after / base["aht_before"]) * 100, 1
                ),
            })
    return pd.DataFrame(rows)


def generate_quality_metrics(batch_df: pd.DataFrame) -> pd.DataFrame:
    """Generate quality AX metrics: QPI, DCI, VQA, QAI per week."""
    batch_df = batch_df.copy()
    batch_df["date"] = pd.to_datetime(batch_df["date"])
    batch_df["week"] = batch_df["date"].dt.isocalendar().week.astype(int)
    batch_df["month"] = batch_df["date"].dt.month

    weekly = batch_df.groupby("week").agg(
        total_units=("total_units", "sum"),
        good_units=("good_units", "sum"),
        defect_count=("defect_count", "sum"),
        avg_cycle_time=("cycle_time_min", "mean"),
        total_energy=("energy_kwh", "sum"),
    ).reset_index()

    weekly["defect_rate"] = weekly["defect_count"] / weekly["total_units"]
    weekly["yield_ratio"] = weekly["good_units"] / weekly["total_units"]

    # DCI improves over weeks (simulating Vision Agent improvement)
    weekly["dci"] = np.clip(
        0.80 + (weekly.index / len(weekly)) * 0.18 + np.random.normal(0, 0.02, len(weekly)),
        0.75, 0.99,
    )
    # VQA improves over weeks
    weekly["vqa"] = np.clip(
        0.15 + (weekly.index / len(weekly)) * 0.55 + np.random.normal(0, 0.03, len(weekly)),
        0.05, 0.85,
    )
    # QPI
    baseline_productivity = weekly["good_units"].iloc[0] / weekly["total_units"].iloc[0]
    weekly["qpi"] = (weekly["good_units"] / weekly["total_units"]) / baseline_productivity
    # QAI
    weekly["qai"] = np.clip(
        0.10 + (weekly.index / len(weekly)) * 0.55 + np.random.normal(0, 0.03, len(weekly)),
        0.05, 0.75,
    )

    for col in ["defect_rate", "yield_ratio", "dci", "vqa", "qpi", "qai"]:
        weekly[col] = weekly[col].round(4)

    return weekly


def generate_energy_data(batch_df: pd.DataFrame) -> pd.DataFrame:
    """Generate monthly energy usage per line."""
    batch_df = batch_df.copy()
    batch_df["date"] = pd.to_datetime(batch_df["date"])
    batch_df["month"] = batch_df["date"].dt.month
    monthly = batch_df.groupby(["month", "line"]).agg(
        total_energy_kwh=("energy_kwh", "sum"),
        total_units=("total_units", "sum"),
        n_batches=("batch_id", "count"),
    ).reset_index()
    monthly["kwh_per_unit"] = (
        monthly["total_energy_kwh"] / monthly["total_units"]
    ).round(4)
    return monthly


def generate_all() -> dict[str, pd.DataFrame]:
    """Generate all datasets and save to CSV."""
    print("Generating batch production data...")
    batch_df = generate_batch_production()
    batch_df.to_csv(os.path.join(OUTPUT_DIR, "batch_production.csv"), index=False)

    print("Generating CCP compliance records...")
    ccp_df = generate_ccp_records(batch_df)
    ccp_df.to_csv(os.path.join(OUTPUT_DIR, "ccp_compliance.csv"), index=False)

    print("Generating agent performance data...")
    agent_df = generate_agent_performance()
    agent_df.to_csv(os.path.join(OUTPUT_DIR, "agent_performance.csv"), index=False)

    print("Generating quality metrics...")
    quality_df = generate_quality_metrics(batch_df)
    quality_df.to_csv(os.path.join(OUTPUT_DIR, "quality_metrics.csv"), index=False)

    print("Generating energy data...")
    energy_df = generate_energy_data(batch_df)
    energy_df.to_csv(os.path.join(OUTPUT_DIR, "energy_usage.csv"), index=False)

    print(f"All data saved to {OUTPUT_DIR}/")
    return {
        "batch": batch_df,
        "ccp": ccp_df,
        "agent": agent_df,
        "quality": quality_df,
        "energy": energy_df,
    }


if __name__ == "__main__":
    dfs = generate_all()
    for name, df in dfs.items():
        print(f"  {name}: {len(df)} rows, columns: {list(df.columns)}")
