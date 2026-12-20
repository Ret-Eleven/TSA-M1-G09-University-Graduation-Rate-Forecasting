# Dataset Documentation
## Dataset Name

IPEDS Combined Graduation Rates 2004–2024

## Data Source
Integrated Postsecondary Education Data System (IPEDS)

Official website: https://nces.ed.gov/ipeds/

## Dataset Description
The dataset contains graduation-rate records for multiple universities in the United States over multiple years.

## Dataset Information

| Item | Description |
|---|---|
| Format | CSV |
| Country | United States |
| Period | 2004–2024 |
| Reported observations | 42,074 rows |
| Reported columns | 8 |
| Frequency | Annual |

## Target Variable
Annual average graduation rate (%).

The annual average will be calculated from valid university graduation-rate records for each year.

## Data Preparation
1. Load the original CSV file.
2. Inspect column names and data types.
3. Check missing values and duplicates.
4. Check year coverage and ordering.
5. Validate graduation-rate values.
6. Group observations by year.
7. Calculate annual average graduation rates.

## Data Permission
The original dataset's licence and redistribution permission must be checked from its original source before sharing the raw CSV publicly.

## Data Storage
- `data/raw/`: Original dataset.

## Reproducibility
The analysis will be performed using Python, Pandas, NumPy, and Matplotlib. The original data source and retrieval instructions will be documented after verification.