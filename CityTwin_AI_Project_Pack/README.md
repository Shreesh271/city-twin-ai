# CityTwin AI

**Project title:** CityTwin AI: A Predictive Urban Digital Twin for What-If Simulation and Smart City Decision Support.

## What this prototype demonstrates
- Select an illustrative Pune urban zone.
- Compare baseline estimates with a hypothetical road closure, public event, or heavy-rainfall scenario.
- Display four indicators: traffic index, AQI estimate, flood-risk index, and energy-demand index.
- Visualize zone markers, metric cards, and baseline-versus-scenario charts.
- Inspect MAE and R² metrics for a synthetic hold-out split.

## Important limitations
This is an academic prototype scaffold. Models are trained on synthetic demonstration data, and zone values/map markers are illustrative. The prototype does not ingest live sensors, model a surveyed road network, physically simulate flood propagation, or calculate atmospheric dispersion. Do not present synthetic metrics as real-world accuracy and do not use the prototype for emergency decisions.

## Technology stack
Python, Streamlit, Pandas, NumPy, scikit-learn RandomForestRegressor, PyDeck, pytest.

React, FastAPI, PostgreSQL/PostGIS, live APIs, graph neural networks, and advanced hydrological models are possible future extensions, not currently implemented.

## Run on Windows
Install Python 3.10 or later, then in PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal.

## Evaluation
The application reports MAE and R² on a synthetic hold-out set. These numbers test the prototype pipeline only; they do not demonstrate real-world predictive accuracy. A research-grade evaluation should use documented observed datasets and chronological train/validation/test splits.

## Next implementation steps
1. Select and document a defined Pune study area.
2. Acquire licensed historical traffic, weather, AQI, rainfall, elevation, and energy datasets.
3. Replace synthetic targets with observed labels and document missingness.
4. Compare simple baselines with Random Forest and XGBoost.
5. Validate scenario assumptions; implement a real road graph before claiming traffic redistribution.
6. Add uncertainty estimates, explainability, data provenance, and model-version tracking.

## Files
- `app.py` — runnable Streamlit prototype
- `docs/system_architecture.mmd` — architecture diagram source
- `docs/workflow.mmd` — scenario workflow diagram source
- `docs/methodology.md` — implementation and research methodology notes
- `docs/test_plan.md` — manual test plan
- `CLAUDE_HANDOFF.md` — instructions for preparing the university report
