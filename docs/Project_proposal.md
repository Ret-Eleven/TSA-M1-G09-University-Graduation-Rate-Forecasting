# Project Proposal

## 1. Problem statement

Graduation rate is one indicator of university outcomes. This project analyzes historical IPEDS graduation-rate data and forecasts the next ten annual values to support long-range planning.

## 2. Intended users and decisions

Intended users include university administrators, student-success offices, educational planners, and education researchers. They may use the forecast as one input when setting long-range graduation-rate targets and planning student-support work.

## 3. Target and horizon

- **Target:** annual graduation rate, in percent.
- **Time index:** cohort year; annual frequency.
- **History:** 2004–2024 (21 observations).
- **Forecast horizon:** 10 years, h = 1…10; forecast years 2025–2034 after fitting through 2024.
- **Forecast targets:** the national aggregate series and individual universities in the eligible balanced panel.

The university panel contains only institutions with observations for all 21 years and a cohort size of at least 30 in every year. These forecasts describe that stable panel, not all US institutions.

## 4. Dataset

| Item | Description |
|---|---|
| Dataset | IPEDS Combined Graduation Rates 2004–2024 |
| Provider | National Center for Education Statistics (NCES), IPEDS |
| Country | United States |
| Format | CSV |
| Reported source dimensions | 42,074 rows × 8 columns |
| Frequency | Annual |

The combined CSV is the project-supplied prepared file. Its original annual-file manifest and download dates were not retained. The official IPEDS Complete Data Files portal and the cohort-definition limitation are documented in [Data/README.md](../Data/README.md).

## 5. Data quality and preparation

The notebooks check schema, missingness, duplicates, annual coverage, rate validity, and university-year keys. They retain valid observations and do not interpolate missing university records. The national series and eligible university panel are prepared separately. Split labels are based on year, and the forecast-origin table ensures every forecast uses only data available through its origin.

## 6. Exploration and candidate methods

Exploration describes the national trend, university variation, reporting coverage, and unusual values. Candidate methods are Naive, Drift, and Holt's linear trend for both target groups. ARIMA(1,1,0) is compared for the single national series; it is not fitted separately to every university because the earliest 10-year origins have very short histories and repeated panel fits are expensive. Annual data have no within-year seasonal cycle. With only 21 observations and a 10-year horizon, the project favors simple methods and discusses long-range uncertainty.

## 7. Evaluation design

Use chronological partitions fixed by target year:

| Partition | Years | Use |
|---|---:|---|
| Train | 2004–2017 | Initial model history |
| Validation | 2018–2020 | Compare methods and freeze one selection per target group |
| Test | 2021–2024 | Evaluate frozen selections after validation |

For each target year and horizon h = 1…10, issue the forecast from `origin_year = target_year - h`. At h = 10, validation targets 2018–2020 have origins 2008–2010, and test targets 2021–2024 have origins 2011–2014. The national series therefore has only three validation and four test target years per horizon. The panel has many university forecasts but only the same few calendar years, and errors are dependent across institutions.

Report MAE and RMSE by horizon and target year. Do not use test scores to choose the model. The long-horizon test origins can precede the end of validation; therefore, describe this as a retrospective comparison of frozen model methods, not as a simulation that the final selected model was already known at every historical origin.

## 8. Expected deliverables

- Audited source and prepared annual series.
- National and eligible-university panel forecasts.
- Validation model comparison and held-out test metrics for horizons 1–10.
- Ten-year forecasts for 2025–2034 after fitting selected methods through 2024.
- Interpretation of model assumptions, data limitations, and forecast uncertainty.

## 9. Limitations

- Twenty-one annual observations are few relative to a ten-year horizon.
- There are only three validation and four test target years at each horizon.
- University panel errors share common calendar effects and are not independent.
- Annual averages can hide differences among institutions, while the balanced panel excludes institutions with incomplete histories or small cohorts.
- Changes in reporting coverage and future conditions may not follow historical patterns.
- Forecasts are planning estimates, not guaranteed outcomes.
