# Dataset Documentation

## Dataset

**IPEDS Combined Graduation Rates 2004–2024** contains annual graduation-rate records for US institutions. The source CSV used by the notebooks is `Data/IPEDS_combined_graduation_rates_2004_2024.csv` at the repository root.

## Provider and provenance

Provider: National Center for Education Statistics, [Integrated Postsecondary Education Data System (IPEDS)](https://nces.ed.gov/ipeds/).

The project CSV is a combined, prepared file. Its original download manifest (the individual annual files, download dates, and any transformations made before the file entered this repository) was not preserved, so those details cannot be reconstructed from the CSV alone. The official [IPEDS Complete Data Files portal](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?fromIpeds=true&gotoReportId=7) lists Graduation Rates files covering 2004 through 2024. The portal was checked on 2027-01-02. NCES states that IPEDS data are publicly available and may be used without cost; cite the collection and year when using them ([NCES data release procedures](https://nces.ed.gov/ipeds/resource/download/IPEDS_DataReleaseProcedures.pdf)).

In this project file, `graduate_rate` is the supplied rate in percentage points; notebook 02 checks it against `graduates / cohort_size * 100`. The CSV does not retain the annual IPEDS variable names or definitions needed to establish the precise cohort construction for every year. Keep this limitation with any description of the target. For a fully reproducible source trail, the team should preserve the annual source files and a manifest when rebuilding the combined CSV.

## Forecast target

The project forecasts annual graduation rates for 2025–2034 (h = 1…10), using source observations from 2004–2024. It models the national aggregate series and, separately, a balanced panel of universities with complete annual records and cohort size of at least 30 in every year.

## Preparation and outputs

Notebook 02 validates the source columns and annual coverage, checks missing values and duplicate keys, and writes reusable files under `Data/processed/`:

- `national_series_prepared.csv`
- `university_panel_prepared.csv`
- `evaluation_origins.csv`
- `split_config.json`

No university values are interpolated. The panel restriction excludes institutions with incomplete histories or small cohorts; see notebook 02 for exclusion counts and limitations.

## Reproducibility

Place the authorized source CSV at `Data/IPEDS_combined_graduation_rates_2004_2024.csv`, install `requirements.txt`, and run notebooks 01–06 in order from the repository or a notebook subfolder. Record Python and package versions when preparing the final submission.
