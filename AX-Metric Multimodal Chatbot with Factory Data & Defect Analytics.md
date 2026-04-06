# AX-Metric Multimodal Chatbot
## Problem
Build a multimodal chatbot based on the AX Key Metrics PDF (FTE/AHT, Productivity Index, CCP compliance, defect rate, HACCP automation, quality metrics like QPI/DCI/VQA/QAI). The chatbot should draw graphs/charts, use pseudo factory data, and incorporate defect/anomaly data from public sources.
## Current State
* Empty project at `/Users/brian-work/Works/IDP2/` with only `AX-metric/KeyMetric.pdf`
* Python 3.14 available, Streamlit not installed
* Node.js available
## Proposed Changes
### 1. Tech Stack
* **Streamlit** for chatbot UI (multimodal: text + charts)
* **Plotly** for interactive graphs/charts
* **Pandas/Numpy** for pseudo factory data generation
* **OpenAI API** (optional) or rule-based responses for chatbot logic
### 2. Project Structure
```warp-runnable-command
IDP2/
├── app.py                    # Streamlit chatbot main
├── requirements.txt
├── data/
│   ├── pseudo_factory_data.py   # Generate pseudo factory data
│   ├── defect_anomaly_data.py   # Fetch/generate defect datasets
│   └── generated/               # CSV outputs
├── charts/
│   ├── ax_metrics_charts.py     # AX metric visualization functions
│   └── quality_charts.py        # Quality/Yield/DCI/VQA charts
├── chatbot/
│   ├── engine.py                # Chatbot response engine
│   └── prompts.py               # Domain knowledge from PDF
└── AX-metric/
    └── KeyMetric.pdf
```
### 3. Pseudo Factory Data
Generate realistic manufacturing data covering:
* 10 production lines, 190 product recipes, 365 days
* Per-batch: temperature, pressure, cycle time, defect count, energy kWh
* CCP compliance records (CCP-2 mixing, CCP-3 steam, CCP-4 freezing, CCP-5 packaging)
* Agent performance logs (Monitoring/Prediction/Control/Inspection/Record)
### 4. Defect & Anomaly Data
* Generate synthetic defect data modeled after public manufacturing defect datasets (Kaggle style)
* Categories: shape defect, sealing defect, weight deviation, foreign object, surface crack, temperature anomaly
* Include severity, timestamp, line, product, detection method
### 5. Charts & Graphs (Key Visualizations)
* Productivity Index by Agent (bar chart)
* AHT before/after comparison (grouped bar)
* Defect Rate vs Yield Ratio (line + scatter)
* DCI vs Yield (S-curve)
* VQA vs Yield Stability (scatter)
* QPI vs Yield & Cost (dual-axis)
* CCP Compliance timeline (area chart)
* Energy consumption heatmap
* Phase roadmap Gantt chart
### 6. Chatbot Features
* Natural language Q&A about AX metrics (rule-based with keyword matching)
* "Show me defect rate trend" → renders Plotly chart
* "Compare productivity across agents" → bar chart
* "What is the current yield ratio?" → computes from data + chart
* Multimodal: text responses + embedded interactive charts
