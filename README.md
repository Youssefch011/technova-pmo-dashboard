# Technova Project Prioritization Dashboard

This workspace includes an interactive Streamlit dashboard built from the provided project prioritization data.

## Files

- `Technova_Project_Prioritization.csv` — source data for the dashboard
- `dashboard.py` — Streamlit app with interactive charts and statistics
- `requirements.txt` — Python dependencies

## Run the dashboard

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run Streamlit:
   ```bash
   streamlit run dashboard.py
   ```

## What the dashboard shows

- Key KPI metrics for selected projects
- Project rank and total score visualization
- ROI vs cost scatter plot
- Risk and strategic alignment sunburst
- ROI distribution and score box plots
- Filter controls for risk, alignment, urgency, ROI range, and cost range
