# TSA301 — University Graduation Rate Forecasting

DSE Year 3 — M1 | Group G09

Project Scaffold v9 — assessed project work.

## Project overview

This project analyzes historical graduation rates for United States universities to support university administrators, student-success offices and educational planners with long-range academic planning. The objective is to examine annual graduation-rate patterns and forecast the annual average graduation rate for ten years beyond the available data.

## Team

| Name | GitHub username | Primary responsibility |
|---|---|---|
| Tang Kechrith | Not listed | Coordinate the project; define the forecasting problem and proposal |
| Pich Chesda | Not listed | Find and document the IPEDS dataset |
| Keo Sela | Not listed | Clean and prepare data |
| Pheng Sopanha | Not listed | Exploratory analysis and visualizations |
| Kim Soknaret | Not listed | Repository management and documentation |

GitHub usernames are not recorded in the project documentation; add them when confirmed.

## Data and forecasting task

- **Source:** Integrated Postsecondary Education Data System (IPEDS), [official website](https://nces.ed.gov/ipeds/). The exact download URL, licence and access date have not yet been verified; document them before final submission.
- **Time index, units and frequency:** Cohort year; graduation rate in percent; annual.
- **Target variable:** `graduate_rate` / annual average graduation rate.
- **Forecast horizon:** 10 years (h = 1 to 10); with data through 2024, the intended forecast period is 2025–2034.
- **Expected use:** Inform long-range academic planning and help users consider future graduation-rate trends. Forecasts are not guarantees.
- **Data quality and limitations:** The supplied CSV covers 2004–2024 and contains national and university series. Reporting coverage varies; annual averages may hide institutional differences. Only 21 annual observations are available, making ten-year forecasts highly uncertain.

## Methodology

The project workflow is data inspection and quality checks, preparation, exploratory analysis, baseline forecasting, candidate model implementation, chronological evaluation and final forecasting. Candidate methods include naive forecasting, drift, simple exponential smoothing and Holt's exponential smoothing.

The exploration notebook reserves 2004–2017 for training, 2018–2020 for validation and 2021–2024 for testing. These ranges were designed for shorter-horizon diagnostics, not a full ten-year holdout. Evaluation at h = 10 has few usable forecast origins, so report its limitations clearly. Keep test targets out of model selection and compare methods using the same forecast timestamps, horizon and information available at each forecast origin.

## Results

| Model | Validation MAE | Validation RMSE | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|
| Naive baseline | Not run | Not run | Not run | Not run |
| Selected model | Not run | Not run | Not run | Not run |

Forecasting and evaluation have not yet been implemented in the project notebooks, so no performance results are reported.

## Final forecast and decision support

The intended forecast covers 2025–2034, in annual graduation-rate percentages. A final forecast has not yet been generated. When available, interpret it as a long-range planning estimate, explain model assumptions and uncertainty, and do not treat it as a guaranteed outcome. The 21-year history is short relative to the ten-year horizon.

## Repository setup and reproduction

1. Clone or download this repository and open a terminal at its root.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Start Jupyter with `jupyter notebook`.
4. Open and complete the notebooks in `Notebook/project/` in order. The exploration notebook is `01_data_exploration.ipynb`; the remaining project notebooks are currently empty scaffolds.
5. Keep the dataset at `Data/IPEDS_combined_graduation_rates_2004_2024.csv`. Record exact Python/package versions, verified data retrieval details and any additional reproduction steps with the completed analysis.

Do not add restricted data or personal information to the repository. Run the final workflow from a fresh copy before submission.

## Contributions

See [team contributions](docs/team_contricutions.md).

## References

- National Center for Education Statistics. [Integrated Postsecondary Education Data System (IPEDS)](https://nces.ed.gov/ipeds/).
- Hyndman, R. J., & Athanasopoulos, G. [Forecasting: Principles and Practice](https://otexts.com/fpp3/), 3rd ed.

## AI use statement

We used GitHub Copilot, an AI assistant, to help with parts of the project. The table describes its contribution and work attributed to the team in the project documentation.

| Part of the project | Who did it |
|---|---|
| Choosing the project topic, dataset and intended forecasting decision | Our team |
| Project plan and team responsibilities | Our team |
| Collecting and preparing the IPEDS dataset and performing the analysis | Our team, as documented |
| Updating the README structure to follow the provided project scaffold | AI (GitHub Copilot), based on our project information |
| Updating the written 10-year horizon and its limitations in the README, proposal and exploration notebook | AI (GitHub Copilot), based on our requested change |
| Implementing forecasting models, running the notebooks and producing evaluation results or final forecasts | Not done by AI; these steps are not yet completed in the project notebooks |

The team should review and verify AI-assisted documentation before submission. No model results or forecasts in this repository were generated by AI.

## Topic registration

Registration status is not recorded in this repository. Update it to Pending, Approved or Revise after checking the class registration list.
