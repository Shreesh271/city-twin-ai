# Manual test plan

Record the actual result after running the application. Do not mark tests as passed before execution.

| ID | Test | Condition | Expected behaviour | Actual result |
|---|---|---|---|---|
| T01 | Launch app | Install requirements; run `streamlit run app.py` | Dashboard opens without exception | To be completed |
| T02 | Select zone | Select each listed zone | Selected zone and outputs update | To be completed |
| T03 | Baseline | Select Baseline; added traffic 0 | Baseline/scenario estimates appear | To be completed |
| T04 | Road closure | Select Road closure; set closure > 0 | Scenario estimates update | To be completed |
| T05 | Public event | Select Major public event | Event assumptions affect estimates | To be completed |
| T06 | Heavy rainfall | Select Heavy rainfall | Rainfall minimum is applied; flood estimate appears | To be completed |
| T07 | Metrics | Expand model metrics | MAE and R² table appears | To be completed |
| T08 | Range checks | Try low/high slider values | Displayed outputs remain in documented bounds | To be completed |
| T09 | Limitation notice | Inspect dashboard | Synthetic-data notice is visible | To be completed |
