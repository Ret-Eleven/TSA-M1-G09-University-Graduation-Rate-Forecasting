# Project Proposal

### 1. Problem Statement
Graduation rate is an important indicator of university performance. Understanding historical graduation-rate trends can help university administrators and educational planners evaluate academic performance and support future planning.

However, estimating future graduation-rate trends can be difficult without analyzing historical data.

This project aims to analyze historical university graduation-rate data from the IPEDS dataset and forecast the annual average graduation rate for the next five years using Time Series Analysis.

### 2. Intended Users and Decisions
**Intended users:**
- University administrators
- Educational planners
- Education researchers

**Intended decisions:**

The forecasting results may help users understand possible future graduation-rate trends and support long-term academic planning.

### 3. Target Variable
- Target: Annual average graduation rate
- Unit: Percentage (%)
- Time index: Year
- Frequency: Annual
- Historical coverage: 2004–2024
- Forecast horizon: Five years (h = 1 to 5)

The annual average graduation rate will be calculated by grouping valid university graduation-rate observations by year and calculating their mean.

### 4. Dataset Description
| Item | Description |
|---|---|
| Dataset name | IPEDS Combined Graduation Rates 2004–2024 |
| Provider | Integrated Postsecondary Education Data System |
| Country | United States |
| Format | CSV |
| Reported rows | 42,074 |
| Reported columns | 8 |
| Frequency | Annual |

Official provider website: https://nces.ed.gov/ipeds/

The original dataset's exact download URL, access date, licence, and column definitions will be verified and documented.

### 5. Data Quality and Suitability
The following checks will be performed:
- Missing values
- Duplicate records
- Duplicate university-year combinations
- Data types
- Missing years
- Chronological ordering
- Invalid graduation-rate values
- Unusual observations

The dataset will be aggregated into one annual average graduation-rate observation per year before time-series forecasting.

The historical period provides up to 21 annual observations. This is a relatively short series, so model complexity must be limited and forecast uncertainty must be discussed.

### 6. Preliminary Exploration
The project will use Python and Pandas to inspect the dataset and calculate descriptive statistics.

A line chart will show the annual average graduation rate from 2004 to 2024.

The analysis will investigate:
- Increasing or decreasing trends
- Stable periods
- Abrupt changes
- Unusual observations
Lag plots and autocorrelation analysis may also be used where appropriate.

### 7. Tentative Forecasting Methods
**Naive Forecasting:** Uses the latest observed value as the forecast.

**Simple Exponential Smoothing:** Uses weighted historical observations, giving more importance to recent values. It is suitable as a candidate if the series does not show a clear trend.

**Holt's Exponential Smoothing:** May be considered if the data shows a trend.

### 8. Model Evaluation
The models will be evaluated using chronological training and testing data. The current 14/3/4-year train/validation/test split was designed for shorter horizons and cannot be used unchanged for h = 5. A five-year evaluation needs forecasts issued ten years before each target; the available 2018-2024 validation/test targets provide only seven such origins, so accuracy estimates will be limited. The final forecast will use all available history.
Evaluation metrics:
- MAE
- MSE
- RMSE

### 9. Expected Results
- Cleaned dataset
- Annual average graduation-rate time series
- Historical trend visualization
- Data quality analysis
- Forecasting model comparison
- five-year graduation-rate forecast
- Final project report

### 10. Limitations
- Missing observations may affect the analysis.
- The number of reporting universities may change over time.
- Annual averages may hide differences between universities.
- The historical time series is relatively short.
- A five-year horizon is long relative to the 21 available annual observations, so forecast uncertainty will be substantial.
- Future graduation-rate trends may differ from historical patterns.

### 11. Conclusion
This project will use historical IPEDS graduation-rate data to analyze annual graduation-rate trends and forecast future values using simple Time Series Forecasting methods.
The results may support university planning and provide useful information for understanding possible future graduation-rate changes.