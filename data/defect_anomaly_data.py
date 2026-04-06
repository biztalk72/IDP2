"""
Defect & Anomaly Data Generator
Generates synthetic manufacturing defect data modeled after public datasets
(Kaggle Manufacturing Defects, MVTec AD, IMDD-1M style).
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os

SEED = 123
np.random.seed(SEED)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "generated")
os.makedirs(OUTPUT_DIR, exist_ok=True)

DEFECT_CATEGORIES = [
    "shape_deformation",
    "sealing_failure",
    "weight_deviation",
    "foreign_object",
    "surface_crack",
    "temperature_anomaly",
]

SEVERITY_LEVELS = ["minor", "moderate", "critical"]
DETECTION_METHODS = ["vision_ai", "x_ray", "metal_detector", "weight_check", "manual_inspection", "temperature_sensor"]
LINES = [f"LINE-{i:02d}" for i in range(1, 11)]
PRODUCTS = [f"RCP-{i:03d}" for i in range(1, 191)]
START_DATE = datetime(2025, 1, 1)


def generate_defect_records(n_records: int = 15000) -> pd.DataFrame:
    """Generate detailed defect records similar to public manufacturing datasets."""
    rows = []
    for i in range(n_records):
        day_offset = np.random.randint(0, 365)
        date = START_DATE + timedelta(days=day_offset)
        hour = np.random.choice(range(6, 23), p=_shift_weights())

        category = np.random.choice(DEFECT_CATEGORIES, p=[0.15, 0.20, 0.18, 0.08, 0.22, 0.17])
        severity = np.random.choice(SEVERITY_LEVELS, p=[0.50, 0.35, 0.15])
        detection = _get_detection_method(category)
        line = np.random.choice(LINES)
        product = np.random.choice(PRODUCTS)

        # Confidence score: higher for AI methods
        if detection in ("vision_ai", "x_ray"):
            confidence = np.clip(np.random.normal(0.92, 0.05), 0.6, 1.0)
        else:
            confidence = np.clip(np.random.normal(0.78, 0.10), 0.4, 1.0)

        # Cost impact by severity
        cost_map = {"minor": (5, 20), "moderate": (20, 80), "critical": (80, 500)}
        cost = np.random.uniform(*cost_map[severity])

        # Root cause
        root_cause = _get_root_cause(category)

        rows.append({
            "defect_id": f"DEF-{i:06d}",
            "timestamp": datetime(date.year, date.month, date.day, hour,
                                  np.random.randint(0, 60)).strftime("%Y-%m-%d %H:%M"),
            "date": date.strftime("%Y-%m-%d"),
            "line": line,
            "product": product,
            "defect_category": category,
            "severity": severity,
            "detection_method": detection,
            "confidence_score": round(confidence, 3),
            "estimated_cost_usd": round(cost, 2),
            "root_cause": root_cause,
            "is_false_positive": np.random.random() < 0.03,
            "rework_possible": severity != "critical" and np.random.random() < 0.7,
            "action_taken": _get_action(severity),
        })
    return pd.DataFrame(rows)


def generate_anomaly_events(n_events: int = 5000) -> pd.DataFrame:
    """Generate process anomaly events (sensor-level)."""
    rows = []
    anomaly_types = [
        "temperature_spike", "pressure_drop", "vibration_excess",
        "power_fluctuation", "conveyor_slowdown", "humidity_deviation",
        "steam_leak", "freezer_defrost_cycle", "mixer_imbalance",
    ]
    for i in range(n_events):
        day_offset = np.random.randint(0, 365)
        date = START_DATE + timedelta(days=day_offset)
        atype = np.random.choice(anomaly_types)
        line = np.random.choice(LINES)

        # Duration in minutes
        duration = np.clip(np.random.exponential(15), 1, 180)
        # Impact score
        impact = np.clip(np.random.normal(0.4, 0.2), 0.05, 1.0)
        # Whether AI agent detected it
        ai_detected = np.random.random() < (0.5 + day_offset / 730)  # Improves over time

        rows.append({
            "event_id": f"ANM-{i:06d}",
            "timestamp": datetime(date.year, date.month, date.day,
                                  np.random.randint(0, 24),
                                  np.random.randint(0, 60)).strftime("%Y-%m-%d %H:%M"),
            "date": date.strftime("%Y-%m-%d"),
            "line": line,
            "anomaly_type": atype,
            "duration_min": round(duration, 1),
            "impact_score": round(impact, 3),
            "ai_detected": ai_detected,
            "response_time_min": round(np.clip(np.random.exponential(8), 0.5, 60), 1),
            "resolved": np.random.random() < 0.92,
            "production_loss_units": int(np.random.exponential(50) * impact),
        })
    return pd.DataFrame(rows)


def generate_public_style_defect_summary() -> pd.DataFrame:
    """
    Generate a summary dataset modeled after public manufacturing defect datasets
    (similar to Kaggle Manufacturing Defects / Opendatabay Production Defect Analysis).
    """
    rows = []
    for day_offset in range(365):
        date = START_DATE + timedelta(days=day_offset)
        production_volume = np.random.randint(100, 1000)
        production_cost = np.random.uniform(5000, 20000)
        supplier_quality = np.clip(np.random.normal(92, 4), 80, 100)
        delivery_delay = np.random.randint(0, 6)
        defect_rate = np.clip(np.random.normal(2.5, 1.2), 0.5, 5.0)
        quality_score = np.clip(np.random.normal(82, 8), 60, 100)
        maintenance_hours = np.random.randint(0, 25)
        downtime_pct = np.clip(np.random.uniform(0, 5), 0, 5)
        worker_productivity = np.clip(np.random.normal(90, 5), 80, 100)
        safety_incidents = np.random.randint(0, 5)
        energy_consumption = np.random.uniform(1000, 5000)
        energy_efficiency = np.clip(np.random.uniform(0.1, 0.5), 0.1, 0.5)

        # AX improvement over time
        ax_factor = max(0.6, 1.0 - day_offset / 500)
        defect_rate *= ax_factor
        quality_score = min(100, quality_score / ax_factor)

        defect_status = 1 if defect_rate > 2.5 else 0

        rows.append({
            "date": date.strftime("%Y-%m-%d"),
            "production_volume": production_volume,
            "production_cost": round(production_cost, 2),
            "supplier_quality": round(supplier_quality, 2),
            "delivery_delay_days": delivery_delay,
            "defect_rate_per_1000": round(defect_rate, 2),
            "quality_score": round(quality_score, 2),
            "maintenance_hours": maintenance_hours,
            "downtime_pct": round(downtime_pct, 2),
            "worker_productivity": round(worker_productivity, 2),
            "safety_incidents": safety_incidents,
            "energy_consumption_kwh": round(energy_consumption, 2),
            "energy_efficiency": round(energy_efficiency, 3),
            "defect_status_high": defect_status,
        })
    return pd.DataFrame(rows)


def _shift_weights():
    """Working hour probability distribution."""
    hours = list(range(6, 23))
    w = [0.02, 0.05, 0.08, 0.10, 0.10, 0.09, 0.08,  # morning
         0.07, 0.08, 0.09, 0.08, 0.06,                # afternoon
         0.04, 0.03, 0.02, 0.01, 0.00]                 # evening
    total = sum(w)
    return [x / total for x in w]


def _get_detection_method(category: str) -> str:
    method_map = {
        "shape_deformation": ["vision_ai", "manual_inspection"],
        "sealing_failure": ["vision_ai", "x_ray"],
        "weight_deviation": ["weight_check", "manual_inspection"],
        "foreign_object": ["x_ray", "metal_detector"],
        "surface_crack": ["vision_ai", "manual_inspection"],
        "temperature_anomaly": ["temperature_sensor", "manual_inspection"],
    }
    return np.random.choice(method_map.get(category, ["manual_inspection"]))


def _get_root_cause(category: str) -> str:
    cause_map = {
        "shape_deformation": ["mold_wear", "pressure_imbalance", "dough_inconsistency", "forming_speed"],
        "sealing_failure": ["film_tension", "heat_bar_temp", "contaminated_seal_area", "film_quality"],
        "weight_deviation": ["filler_calibration", "ingredient_density", "hopper_blockage", "conveyor_speed"],
        "foreign_object": ["ingredient_contamination", "equipment_fragment", "packaging_debris", "raw_material"],
        "surface_crack": ["freezing_speed", "moisture_content", "handling_damage", "thermal_shock"],
        "temperature_anomaly": ["sensor_drift", "equipment_malfunction", "ambient_change", "coolant_issue"],
    }
    return np.random.choice(cause_map.get(category, ["unknown"]))


def _get_action(severity: str) -> str:
    actions = {
        "minor": ["rework", "reclassify", "pass_with_note"],
        "moderate": ["rework", "quarantine", "re_inspect"],
        "critical": ["scrap", "quarantine_lot", "line_stop"],
    }
    return np.random.choice(actions[severity])


def generate_all() -> dict[str, pd.DataFrame]:
    """Generate all defect/anomaly datasets."""
    print("Generating defect records...")
    defect_df = generate_defect_records()
    defect_df.to_csv(os.path.join(OUTPUT_DIR, "defect_records.csv"), index=False)

    print("Generating anomaly events...")
    anomaly_df = generate_anomaly_events()
    anomaly_df.to_csv(os.path.join(OUTPUT_DIR, "anomaly_events.csv"), index=False)

    print("Generating public-style defect summary...")
    summary_df = generate_public_style_defect_summary()
    summary_df.to_csv(os.path.join(OUTPUT_DIR, "defect_summary_public.csv"), index=False)

    print(f"All defect data saved to {OUTPUT_DIR}/")
    return {
        "defects": defect_df,
        "anomalies": anomaly_df,
        "summary": summary_df,
    }


if __name__ == "__main__":
    dfs = generate_all()
    for name, df in dfs.items():
        print(f"  {name}: {len(df)} rows")
