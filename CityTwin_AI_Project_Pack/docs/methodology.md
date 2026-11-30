# Methodology

## Current prototype
1. Generate reproducible synthetic features: hour, traffic input, rainfall, temperature, elevation, drainage, and event intensity.
2. Generate synthetic target values for traffic, AQI, flood-risk index, and energy-demand index using explicit mathematical relationships plus random noise.
3. Split synthetic data into training and hold-out sets with a fixed random seed.
4. Train one RandomForestRegressor per target.
5. Calculate MAE and R² on the synthetic hold-out split.
6. Create baseline and scenario feature rows from the selected zone and sidebar parameters.
7. Predict all four indicators for both rows, then compare and visualize outputs.

## Interpretation
The models learn relationships built into the synthetic data generator. Their metrics demonstrate that the pipeline executes; they do not establish real-world performance. The current scenario engine changes model inputs and compares predictions. It does not yet simulate a real road network, physically propagate floods, or calculate atmospheric dispersion.

## Research-grade next steps
Acquire documented local datasets; record source, licence, coverage, frequency, and missingness; align time and spatial units; compare simple baselines with Random Forest/XGBoost; use chronological data splits; report regression metrics and residual analysis; validate scenario assumptions with evidence or domain experts.
