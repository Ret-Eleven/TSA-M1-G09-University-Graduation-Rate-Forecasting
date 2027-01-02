# TSA301 — University Graduation Rate Forecasting

DSE Year 3 — M1 | Group G09

## Project scope

This project uses IPEDS graduation-rate data from 2004–2024 to forecast the next ten annual values, 2025–2034. It studies two targets: the national aggregate series and a balanced panel of universities. University-level forecasts apply only to the 1,327 institutions meeting the project's full-history and cohort-size criteria; they should not be interpreted as a forecast for every US institution.

The target is `graduation_rate`, expressed as a percentage. Forecasts support long-range planning and are estimates, not guarantees. Ten years is a long horizon relative to the 21 annual observations available, so uncertainty and the limits of the backtest must be discussed.

## Data

The source CSV is `Data/IPEDS_combined_graduation_rates_2004_2024.csv`. See [Data/README.md](Data/README.md) for the data description, expected location, source portal, and documented limits of the preserved source trail.

## Workflow

Run the notebooks in order:

1. `01_data_exploration.ipynb` audits the series and fixes the forecasting problem and date split.
2. `02_data_preparetion.ipynb` prepares the national series, balanced university panel, split config, and rolling forecast origins.
3. `03_baseline_forecasting.ipynb` evaluates naive and drift baselines on validation targets.
4. `04_model_implementation.ipynb` compares Naive, Drift, and Holt for both target groups, and ARIMA(1,1,0) for the national series; it freezes selections using validation only.
5. `05_model_evaluation.ipynb` evaluates the frozen selections on test targets.
6. `06_final_forecasting.ipynb` refits the selected methods through 2024 and forecasts 2025–2034.

The split is train 2004–2017, validation 2018–2020, and test 2021–2024. Every horizon from 1 to 10 is scored where a target and its earlier origin are available. At horizon 10 there are three validation target years and four test target years. The university panel supplies many rows, but errors share universities and calendar years, so they are not independent observations. Report accuracy by horizon and target year, and interpret the small number of calendar years carefully.

Run notebooks 02-06 in order after changing the scope, split, or candidate-model list so prepared origins, validation comparisons, selections, test scores, and final forecasts stay consistent. The checked-in result CSVs were regenerated from the current notebook workflow: Drift is selected for the national series and Naive for the eligible university panel.

## Setup

From the repository root:

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

Open notebooks under `Notebook/project/` and run them in order. Keep the source CSV at the path shown above.

## Streamlit web app

A lightweight interactive viewer (`app.py`) reads the precomputed outputs in `Data/processed/` and `results/tables/` so reviewers can explore the national forecast, search individual universities (with latest 2024 IPEDS names), inspect validation/test metrics, and download filtered forecast CSVs.

Run locally from the repository root:

```bash
streamlit run app.py
```

Live app link (Streamlit Community Cloud): _Add deployed URL after pushing and deploying `app.py` on [share.streamlit.io](https://share.streamlit.io)._

## Team and references

See [team contributions](docs/team_contricutions.md) and the [project proposal](docs/Project_proposal.md).

- National Center for Education Statistics, [IPEDS](https://nces.ed.gov/ipeds/).
- Hyndman, R. J., & Athanasopoulos, G., [Forecasting: Principles and Practice](https://otexts.com/fpp3/), 3rd ed.

## AI use

The team should document AI assistance accurately and review all generated analysis and documentation before submission. AI assistance helped revise the project documentation and notebook workflow. Verify the data provenance and all model results by running the notebooks; do not report notebook results that have not been regenerated and reviewed by the team.
