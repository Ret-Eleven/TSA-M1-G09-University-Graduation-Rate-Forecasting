from __future__ import annotations

import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
PROCESSED_DIR = ROOT / "Data" / "processed"
TABLES_DIR = ROOT / "results" / "tables"

st.set_page_config(
    page_title="US University Graduation Rate Forecasting (2025–2034)",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_data(show_spinner=False)
def load_data() -> dict[str, pd.DataFrame | dict]:
    """Load precomputed notebook outputs from Data/processed and results/tables."""
    with (PROCESSED_DIR / "split_config.json").open(encoding="utf-8") as f:
        config = json.load(f)

    national = pd.read_csv(PROCESSED_DIR / "national_series_prepared.csv").sort_values("year")
    panel = pd.read_csv(
        PROCESSED_DIR / "university_panel_prepared.csv",
        dtype={"series_id": str},
    ).sort_values(["series_id", "year"])

    selected_models = pd.read_csv(TABLES_DIR / "selected_models.csv")
    val_comparison = pd.read_csv(TABLES_DIR / "model_validation_comparison.csv")
    test_metrics = pd.read_csv(TABLES_DIR / "selected_model_test_metrics.csv")
    test_by_year = pd.read_csv(TABLES_DIR / "selected_model_test_by_target_year.csv")
    forecast_summary = pd.read_csv(TABLES_DIR / "final_forecast_summary_by_year.csv")
    forecasts = pd.read_csv(
        TABLES_DIR / "final_forecast_2025_2034.csv",
        dtype={"series_id": str},
        keep_default_na=False,
    )
    forecasts["forecast"] = pd.to_numeric(forecasts["forecast"], errors="coerce")
    forecasts["target_year"] = pd.to_numeric(forecasts["target_year"], errors="raise").astype(int)
    forecasts["horizon"] = pd.to_numeric(forecasts["horizon"], errors="raise").astype(int)

    # Notebook 06 mapped the first (2004) name; display the latest (2024) IPEDS name instead.
    latest_names = (
        panel.sort_values(["series_id", "year"])
        .drop_duplicates("series_id", keep="last")
        .set_index("series_id")["series_name"]
        .to_dict()
    )
    panel["display_name"] = panel["series_id"].map(latest_names)
    forecasts["display_name"] = forecasts.apply(
        lambda row: (
            "National aggregate"
            if row["series"] == "National"
            else latest_names.get(row["series_id"], row["series_name"])
        ),
        axis=1,
    )

    return {
        "config": config,
        "national": national,
        "panel": panel,
        "latest_names": latest_names,
        "selected_models": selected_models,
        "val_comparison": val_comparison,
        "test_metrics": test_metrics,
        "test_by_year": test_by_year,
        "forecast_summary": forecast_summary,
        "forecasts": forecasts,
    }


def make_split_bands(config: dict) -> pd.DataFrame:
    """Create year-interval bands for train, validation, test, and forecast periods."""
    train_start, train_end = config["train"]
    val_start, val_end = config["validation"]
    test_start, test_end = config["test"]
    horizon = int(config["horizon_years"])
    return pd.DataFrame(
        [
            {"period": "Train (2004–2017)", "start": train_start, "end": train_end + 0.5},
            {"period": "Validation (2018–2020)", "start": val_start - 0.5, "end": val_end + 0.5},
            {"period": "Test (2021–2024)", "start": test_start - 0.5, "end": test_end + 0.5},
            {"period": "Forecast (2025–2034)", "start": test_end + 0.5, "end": test_end + horizon},
        ]
    )


def render_overview(data: dict) -> None:
    config = data["config"]
    national = data["national"]
    panel = data["panel"]
    selected_models = data["selected_models"].set_index("series")["model"].to_dict()
    forecasts = data["forecasts"]

    nat_2024 = float(national.loc[national["year"] == 2024, "graduation_rate"].iloc[0])
    nat_2034 = float(
        forecasts.loc[
            (forecasts["series"] == "National") & (forecasts["target_year"] == 2034),
            "forecast",
        ].iloc[0]
    )
    nat_cohort_2024 = float(national.loc[national["year"] == 2024, "cohort_size"].iloc[0])
    panel_cohort_2024 = float(panel.loc[panel["year"] == 2024, "cohort_size"].sum())
    cohort_share = panel_cohort_2024 / nat_cohort_2024 * 100

    st.title("🎓 US University Graduation Rate Forecasting (2025–2034)")
    st.caption(
        "TSA301 · DSE Year 3 — M1 · Group G09 | "
        "Interactive view of the IPEDS 2004–2024 analysis and 10-year forecasts produced by notebooks 01–06."
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("National Rate (2024)", f"{nat_2024:.2f}%")
    c2.metric(
        "National Forecast (2034)",
        f"{nat_2034:.2f}%",
        f"{nat_2034 - nat_2024:+.2f} pp vs 2024",
    )
    c3.metric(
        "Eligible Universities",
        f"{int(config['n_eligible_universities']):,}",
        f"{cohort_share:.1f}% of 2024 cohort",
        delta_color="off",
    )
    c4.metric(
        "Selected Models",
        f"{selected_models['National']} / {selected_models['University panel']}",
        "National / University panel",
        delta_color="off",
    )

    st.divider()


def render_national_tab(data: dict) -> None:
    config = data["config"]
    national = data["national"]
    forecasts = data["forecasts"]
    summary = data["forecast_summary"]
    selected_models = data["selected_models"].set_index("series")["model"].to_dict()

    nat_model = selected_models["National"]
    panel_model = selected_models["University panel"]
    nat_2024 = float(national.loc[national["year"] == 2024, "graduation_rate"].iloc[0])

    horizon = st.slider(
        "Select forecast horizon to highlight (years ahead from 2024)",
        min_value=1,
        max_value=int(config["horizon_years"]),
        value=int(config["horizon_years"]),
    )
    selected_year = 2024 + horizon

    nat_future = forecasts.loc[
        (forecasts["series"] == "National") & (forecasts["target_year"] <= selected_year),
        ["target_year", "horizon", "forecast", "model"],
    ].rename(columns={"target_year": "year", "forecast": "graduation_rate"})
    nat_future["kind"] = f"Forecast ({nat_model})"

    nat_hist = national[["year", "graduation_rate"]].copy()
    nat_hist["kind"] = "Actual"
    nat_hist["horizon"] = pd.NA
    nat_hist["model"] = "Observed"

    # Connect the last actual point (2024) to the dashed forecast line smoothly.
    connector = nat_hist.loc[nat_hist["year"] == 2024].copy()
    connector["kind"] = f"Forecast ({nat_model})"
    nat_plot = pd.concat([nat_hist, connector, nat_future], ignore_index=True)

    selected_rate = float(nat_future.loc[nat_future["year"] == selected_year, "graduation_rate"].iloc[0])
    st.info(
        f"**{selected_year} (h = {horizon})** — National **{nat_model}** forecast: "
        f"**{selected_rate:.2f}%** ({selected_rate - nat_2024:+.2f} pp vs. 2024 actual of {nat_2024:.2f}%)."
    )

    bands = make_split_bands(config)
    band_chart = (
        alt.Chart(bands)
        .mark_rect(opacity=0.14)
        .encode(
            x=alt.X("start:Q", scale=alt.Scale(domain=[2004, 2034]), title="Year"),
            x2="end:Q",
            color=alt.Color(
                "period:N",
                scale=alt.Scale(
                    domain=[
                        "Train (2004–2017)",
                        "Validation (2018–2020)",
                        "Test (2021–2024)",
                        "Forecast (2025–2034)",
                    ],
                    range=["#94A3B8", "#F59E0B", "#10B981", "#3B82F6"],
                ),
                legend=alt.Legend(title="Period", orient="bottom"),
            ),
            tooltip=["period:N"],
        )
    )

    line_chart = (
        alt.Chart(nat_plot)
        .mark_line(point=True, strokeWidth=2.5)
        .encode(
            x=alt.X("year:Q", axis=alt.Axis(format="d", title="Year")),
            y=alt.Y("graduation_rate:Q", scale=alt.Scale(domain=[54, 71]), title="Graduation rate (%)"),
            color=alt.Color(
                "kind:N",
                scale=alt.Scale(
                    domain=["Actual", f"Forecast ({nat_model})"],
                    range=["#1F4E79", "#0EA5E9"],
                ),
                legend=alt.Legend(title="Series", orient="bottom"),
            ),
            strokeDash=alt.StrokeDash(
                "kind:N",
                scale=alt.Scale(domain=["Actual", f"Forecast ({nat_model})"], range=[[1, 0], [6, 4]]),
                legend=None,
            ),
            tooltip=[
                alt.Tooltip("year:Q", format="d", title="Year"),
                alt.Tooltip("kind:N", title="Type"),
                alt.Tooltip("graduation_rate:Q", format=".2f", title="Rate (%)"),
            ],
        )
    )

    divider = (
        alt.Chart(pd.DataFrame({"year": [2024.5]}))
        .mark_rule(color="#475569", strokeDash=[4, 4], strokeWidth=1.5)
        .encode(x="year:Q")
    )

    highlight_pt = (
        alt.Chart(pd.DataFrame([{"year": selected_year, "graduation_rate": selected_rate}]))
        .mark_point(size=160, filled=True, color="#DC2626")
        .encode(
            x="year:Q",
            y="graduation_rate:Q",
            tooltip=[
                alt.Tooltip("year:Q", format="d", title="Selected year"),
                alt.Tooltip("graduation_rate:Q", format=".2f", title="Forecast (%)"),
            ],
        )
    )

    st.subheader("National Aggregate Series: Actuals & Forecast")
    st.altair_chart((band_chart + divider + line_chart + highlight_pt).properties(height=360), use_container_width=True)

    st.subheader("National vs. Eligible University Panel Summary (2025–2034)")
    st.caption(
        f"The panel band shows the 10th–90th percentile **spread across the {int(config['n_eligible_universities']):,} "
        f"eligible universities** (not a statistical prediction interval). Note that the unweighted panel mean sits below "
        "the national aggregate because smaller institutions have lower average rates."
    )

    panel_sum = summary.loc[summary["series"] == "University panel"].copy()
    nat_sum = summary.loc[summary["series"] == "National"].copy()

    col_left, col_right = st.columns([3, 2])
    with col_left:
        spread_band = (
            alt.Chart(panel_sum)
            .mark_area(opacity=0.18, color="#D97706")
            .encode(
                x=alt.X("target_year:Q", axis=alt.Axis(format="d", title="Year"), scale=alt.Scale(domain=[2025, 2034])),
                y=alt.Y("p10_forecast:Q", scale=alt.Scale(domain=[30, 90]), title="Graduation rate (%)"),
                y2="p90_forecast:Q",
                tooltip=[
                    alt.Tooltip("target_year:Q", format="d", title="Year"),
                    alt.Tooltip("p10_forecast:Q", format=".2f", title="Panel p10 (%)"),
                    alt.Tooltip("p90_forecast:Q", format=".2f", title="Panel p90 (%)"),
                ],
            )
        )
        compare_df = pd.concat(
            [
                nat_sum[["target_year", "mean_forecast"]].assign(label=f"National ({nat_model})"),
                panel_sum[["target_year", "mean_forecast"]].assign(label=f"Panel mean ({panel_model})"),
                panel_sum[["target_year", "median_forecast"]]
                .rename(columns={"median_forecast": "mean_forecast"})
                .assign(label=f"Panel median ({panel_model})"),
            ],
            ignore_index=True,
        )
        compare_lines = (
            alt.Chart(compare_df)
            .mark_line(point=True, strokeWidth=2)
            .encode(
                x=alt.X("target_year:Q", axis=alt.Axis(format="d", title="Forecast year")),
                y=alt.Y("mean_forecast:Q", title="Graduation rate (%)"),
                color=alt.Color("label:N", legend=alt.Legend(title="Series", orient="bottom")),
                tooltip=[
                    alt.Tooltip("target_year:Q", format="d", title="Year"),
                    alt.Tooltip("label:N", title="Series"),
                    alt.Tooltip("mean_forecast:Q", format=".2f", title="Rate (%)"),
                ],
            )
        )
        st.altair_chart((spread_band + compare_lines).properties(height=300), use_container_width=True)

    with col_right:
        display_summary = pd.DataFrame(
            {
                "Year": nat_sum["target_year"].values,
                "h": nat_sum["horizon"].values,
                "National (%)": nat_sum["mean_forecast"].round(2).values,
                "Panel Mean (%)": panel_sum["mean_forecast"].round(2).values,
                "Panel p10–p90": [
                    f"{lo:.1f}–{hi:.1f}"
                    for lo, hi in zip(panel_sum["p10_forecast"], panel_sum["p90_forecast"])
                ],
            }
        )
        st.dataframe(display_summary, use_container_width=True, hide_index=True, height=300)


def render_university_tab(data: dict) -> None:
    panel = data["panel"]
    national = data["national"]
    forecasts = data["forecasts"]
    selected_models = data["selected_models"].set_index("series")["model"].to_dict()
    panel_model = selected_models["University panel"]

    st.subheader("Explore Individual Universities")
    st.caption(
        "All 1,327 eligible universities (complete 2004–2024 records and cohort size ≥ 30 every year). "
        "Names shown reflect the **latest (2024) IPEDS name** for each institution ID."
    )

    uni_options = (
        panel[["series_id", "display_name"]]
        .drop_duplicates("series_id")
        .sort_values("display_name")
    )
    labels = [f"{row.display_name} ({row.series_id})" for row in uni_options.itertuples(index=False)]
    label_to_id = dict(zip(labels, uni_options["series_id"]))

    chosen_label = st.selectbox(
        "Search and select a university",
        options=labels,
        index=0,
    )
    chosen_id = label_to_id[chosen_label]
    chosen_name = data["latest_names"][chosen_id]

    u_hist = panel.loc[panel["series_id"] == chosen_id].sort_values("year").copy()
    u_fc = forecasts.loc[
        (forecasts["series"] == "University panel") & (forecasts["series_id"] == chosen_id)
    ].sort_values("target_year").copy()
    nat_fc = forecasts.loc[forecasts["series"] == "National"].sort_values("target_year").copy()

    rate_2024 = float(u_hist.loc[u_hist["year"] == 2024, "graduation_rate"].iloc[0])
    cohort_2024 = int(u_hist.loc[u_hist["year"] == 2024, "cohort_size"].iloc[0])
    rate_2004 = float(u_hist.loc[u_hist["year"] == 2004, "graduation_rate"].iloc[0])
    fc_val = float(u_fc["forecast"].iloc[0])

    c1, c2, c3 = st.columns(3)
    c1.metric("2024 Graduation Rate", f"{rate_2024:.2f}%", f"{rate_2024 - rate_2004:+.2f} pp since 2004")
    c2.metric("2024 Cohort Size", f"{cohort_2024:,}", "Entering students", delta_color="off")
    c3.metric(f"2025–2034 Forecast ({panel_model})", f"{fc_val:.2f}%", "Flat baseline forecast", delta_color="off")

    plot_rows = [
        u_hist[["year", "graduation_rate"]].assign(series=f"{chosen_name} (Actual)", dashed=False),
        pd.concat(
            [
                u_hist.loc[u_hist["year"] == 2024, ["year", "graduation_rate"]],
                u_fc[["target_year", "forecast"]].rename(columns={"target_year": "year", "forecast": "graduation_rate"}),
            ],
            ignore_index=True,
        ).assign(series=f"{chosen_name} (Forecast)", dashed=True),
        national[["year", "graduation_rate"]].assign(series="National (Actual)", dashed=False),
        pd.concat(
            [
                national.loc[national["year"] == 2024, ["year", "graduation_rate"]],
                nat_fc[["target_year", "forecast"]].rename(columns={"target_year": "year", "forecast": "graduation_rate"}),
            ],
            ignore_index=True,
        ).assign(series="National (Forecast)", dashed=True),
    ]
    plot_df = pd.concat(plot_rows, ignore_index=True)

    rate_chart = (
        alt.Chart(plot_df)
        .mark_line(point=alt.OverlayMarkDef(filled=True, size=35), strokeWidth=2.2)
        .encode(
            x=alt.X("year:Q", axis=alt.Axis(format="d", title="Year"), scale=alt.Scale(domain=[2004, 2034])),
            y=alt.Y("graduation_rate:Q", scale=alt.Scale(domain=[0, 100]), title="Graduation rate (%)"),
            color=alt.Color("series:N", legend=alt.Legend(title="Series", orient="bottom")),
            strokeDash=alt.StrokeDash(
                "dashed:N",
                scale=alt.Scale(domain=[False, True], range=[[1, 0], [5, 4]]),
                legend=None,
            ),
            tooltip=[
                alt.Tooltip("year:Q", format="d", title="Year"),
                alt.Tooltip("series:N", title="Series"),
                alt.Tooltip("graduation_rate:Q", format=".2f", title="Rate (%)"),
            ],
        )
    )
    divider = (
        alt.Chart(pd.DataFrame({"year": [2024.5]}))
        .mark_rule(color="#475569", strokeDash=[4, 4], strokeWidth=1.2)
        .encode(x="year:Q")
    )
    st.altair_chart((divider + rate_chart).properties(height=340), use_container_width=True)

    col_chart, col_dl = st.columns([3, 1])
    with col_chart:
        st.caption("Entering cohort size (2004–2024)")
        cohort_chart = (
            alt.Chart(u_hist)
            .mark_bar(color="#64748B", cornerRadiusTopLeft=2, cornerRadiusTopRight=2)
            .encode(
                x=alt.X("year:O", title="Year"),
                y=alt.Y("cohort_size:Q", title="Cohort size"),
                tooltip=[
                    alt.Tooltip("year:O", title="Year"),
                    alt.Tooltip("cohort_size:Q", format=",", title="Cohort size"),
                    alt.Tooltip("graduates:Q", format=",", title="Graduates"),
                    alt.Tooltip("graduation_rate:Q", format=".2f", title="Rate (%)"),
                ],
            )
            .properties(height=200)
        )
        st.altair_chart(cohort_chart, use_container_width=True)

    with col_dl:
        combined_export = pd.concat(
            [
                u_hist[["year", "display_name", "series_id", "graduation_rate", "cohort_size", "graduates", "split"]]
                .rename(columns={"display_name": "university_name"})
                .assign(record_type="actual", model="Observed"),
                u_fc[["target_year", "display_name", "series_id", "forecast", "model"]]
                .rename(columns={"target_year": "year", "display_name": "university_name", "forecast": "graduation_rate"})
                .assign(cohort_size=pd.NA, graduates=pd.NA, split="forecast", record_type="forecast"),
            ],
            ignore_index=True,
        )
        st.markdown("**Export this university**")
        st.download_button(
            label="Download CSV",
            data=combined_export.to_csv(index=False).encode("utf-8"),
            file_name=f"ipeds_{chosen_id}_history_and_forecast.csv",
            mime="text/csv",
            use_container_width=True,
        )
        st.caption("Includes 2004–2024 actuals and 2025–2034 forecasts.")


def render_evaluation_tab(data: dict) -> None:
    selected_models = data["selected_models"]
    val_comp = data["val_comparison"]
    test_metrics = data["test_metrics"]
    test_by_year = data["test_by_year"]

    st.subheader("1. Frozen Validation Model Selection (2018–2020)")
    st.caption(
        "Models were compared on validation targets (2018–2020) across horizons 1–10 using pooled MAE "
        "(equal weight per horizon). Test targets (2021–2024) were held out until selection was frozen."
    )
    sel_show = selected_models.copy()
    sel_show["MAE"] = sel_show["MAE"].round(3)
    sel_show["RMSE"] = sel_show["RMSE"].round(3)
    sel_show["MSE"] = sel_show["MSE"].round(3)
    st.dataframe(sel_show, use_container_width=True, hide_index=True)

    metric_choice = st.radio("Metric to plot", options=["MAE", "RMSE"], horizontal=True)
    col_n, col_p = st.columns(2)
    for col, group_name in [(col_n, "National"), (col_p, "University panel")]:
        part = val_comp.loc[val_comp["series"] == group_name]
        chart = (
            alt.Chart(part)
            .mark_line(point=True, strokeWidth=2.2)
            .encode(
                x=alt.X("horizon:Q", scale=alt.Scale(domain=[1, 10]), axis=alt.Axis(tickMinStep=1, title="Horizon (years)")),
                y=alt.Y(f"{metric_choice}:Q", title=f"Validation {metric_choice} (pp)"),
                color=alt.Color("model:N", legend=alt.Legend(title="Model", orient="bottom")),
                tooltip=[
                    alt.Tooltip("model:N", title="Model"),
                    alt.Tooltip("horizon:Q", format="d", title="Horizon"),
                    alt.Tooltip("MAE:Q", format=".3f", title="MAE (pp)"),
                    alt.Tooltip("RMSE:Q", format=".3f", title="RMSE (pp)"),
                    alt.Tooltip("n_forecasts:Q", format=",", title="Forecasts"),
                ],
            )
            .properties(title=f"Validation {metric_choice}: {group_name}", height=300)
        )
        col.altair_chart(chart, use_container_width=True)

    st.divider()
    st.subheader("2. Held-Out Test Performance (2021–2024)")
    test_long = test_metrics.melt(
        id_vars=["series", "model", "horizon", "n_forecasts"],
        value_vars=["MAE", "RMSE"],
        var_name="metric",
        value_name="value",
    )
    tc1, tc2 = st.columns(2)
    for col, group_name in [(tc1, "National"), (tc2, "University panel")]:
        part = test_long.loc[test_long["series"] == group_name]
        model_label = part["model"].iloc[0]
        chart = (
            alt.Chart(part)
            .mark_line(point=True, strokeWidth=2.2)
            .encode(
                x=alt.X("horizon:Q", scale=alt.Scale(domain=[1, 10]), axis=alt.Axis(tickMinStep=1, title="Horizon (years)")),
                y=alt.Y("value:Q", title="Error (percentage points)"),
                color=alt.Color("metric:N", legend=alt.Legend(title="Metric", orient="bottom")),
                tooltip=[
                    alt.Tooltip("metric:N", title="Metric"),
                    alt.Tooltip("horizon:Q", format="d", title="Horizon"),
                    alt.Tooltip("value:Q", format=".3f", title="Error (pp)"),
                    alt.Tooltip("n_forecasts:Q", format=",", title="Forecasts"),
                ],
            )
            .properties(title=f"Test Error: {group_name} ({model_label})", height=280)
        )
        col.altair_chart(chart, use_container_width=True)

    with st.expander("View test errors by target year (2021–2024)"):
        st.dataframe(
            test_by_year.assign(
                MAE=test_by_year["MAE"].round(3),
                MSE=test_by_year["MSE"].round(3),
                RMSE=test_by_year["RMSE"].round(3),
            ),
            use_container_width=True,
            hide_index=True,
        )


def render_table_and_notes_tab(data: dict) -> None:
    forecasts = data["forecasts"].copy()

    st.subheader("Filter & Download 2025–2034 Forecasts")
    f1, f2, f3 = st.columns([1.2, 1.2, 1.6])
    series_filter = f1.selectbox("Series", options=["All", "National", "University panel"])
    year_range = f2.slider("Target year range", min_value=2025, max_value=2034, value=(2025, 2034))
    search_text = f3.text_input("Search university name or ID", placeholder="e.g., Harvard or 166027")

    filtered = forecasts.loc[forecasts["target_year"].between(year_range[0], year_range[1])]
    if series_filter != "All":
        filtered = filtered.loc[filtered["series"] == series_filter]
    if search_text.strip():
        q = search_text.strip().lower()
        filtered = filtered.loc[
            filtered["display_name"].str.lower().str.contains(q, na=False, regex=False)
            | filtered["series_id"].str.lower().str.contains(q, na=False, regex=False)
        ]

    export_df = filtered[
        ["series", "series_id", "display_name", "target_year", "horizon", "model", "forecast"]
    ].rename(columns={"display_name": "series_name"})

    top_l, top_r = st.columns([3, 1])
    top_l.caption(f"Showing **{len(export_df):,}** of **{len(forecasts):,}** forecast rows (latest 2024 names).")
    top_r.download_button(
        label="Download filtered CSV",
        data=export_df.to_csv(index=False).encode("utf-8"),
        file_name="graduation_rate_forecasts_filtered.csv",
        mime="text/csv",
        use_container_width=True,
    )

    st.dataframe(
        export_df.head(500).assign(forecast=lambda d: d["forecast"].round(2)),
        use_container_width=True,
        hide_index=True,
    )
    if len(export_df) > 500:
        st.caption("Table preview displays the first 500 rows; download the CSV to get all matching rows.")

    st.divider()
    st.subheader("Methodology, Data Source & Limitations")
    st.markdown(
        """
- **Source:** [NCES IPEDS](https://nces.ed.gov/ipeds/) combined graduation-rate dataset (2004–2024 annual cohort records; see `Data/README.md` for provenance limits).
- **Split & Evaluation:** Train `2004–2017`, Validation `2018–2020`, Test `2021–2024`, rolling origins for horizons `h = 1…10`.
- **Candidate Models:** `Naive`, `Drift`, and `Holt` for both targets, plus `ARIMA(1,1,0)` for the single national series.
- **Key Limitations:**
  - **21 annual observations** is short relative to a 10-year forecast horizon; treat forecasts as planning estimates, not guarantees.
  - **No prediction intervals** are generated in the current workflow; panel `p10–p90` shows cross-university spread only.
  - **Balanced panel scope:** only the `1,327` institutions with complete 2004–2024 histories and `cohort_size ≥ 30` every year are included (`94.0%` of the 2024 national entering cohort).
  - **Small number of calendar years:** there are only 3 validation years and 4 test years per horizon, and university errors share common calendar shocks.
"""
    )


def main() -> None:
    data = load_data()
    render_overview(data)

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📈 National Forecast",
            "🏫 University Explorer",
            "🧪 Model Evaluation",
            "📋 Forecast Data & Notes",
        ]
    )
    with tab1:
        render_national_tab(data)
    with tab2:
        render_university_tab(data)
    with tab3:
        render_evaluation_tab(data)
    with tab4:
        render_table_and_notes_tab(data)


if __name__ == "__main__":
    main()
