
import streamlit as st
import os
import glob
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Road Accident Analysis Dashboard",
    page_icon="🚦",
    layout="wide"
)

# Project folders
project_folder = os.path.dirname(os.path.abspath(__file__))
charts_folder = os.path.join(project_folder, "Charts")
dataset_folder = os.path.join(project_folder, "Dataset", "cleaned")

# Dashboard title
st.title("🚦 Road Accident Analysis Dashboard")

st.write(
    "Analysis of road accidents, fatalities, collisions, "
    "traffic violations and city-wise accidents in India."
)

# --------------------------------
# KPI Summary Section
# --------------------------------

st.subheader("📊 Road Accident Overview - 2024")

accident_files = glob.glob(
    os.path.join(dataset_folder, "*State_wise_road_accidents*.csv")
)

fatality_files = glob.glob(
    os.path.join(dataset_folder, "*State_wise_facilities*.csv")
)

if accident_files and fatality_files:

    accidents_df = pd.read_csv(accident_files[0])
    fatalities_df = pd.read_csv(fatality_files[0])

    accident_total = pd.to_numeric(
        accidents_df["2024 Accidents"].astype(str)
        .str.replace(",", "", regex=False),
        errors="coerce"
    ).sum()

    fatality_total = pd.to_numeric(
        fatalities_df["2024 Killed"].astype(str)
        .str.replace(",", "", regex=False),
        errors="coerce"
    ).sum()

    col1, col2 = st.columns(2)

    col1.metric("Total Accidents (2024)", f"{accident_total:,.0f}")
    col2.metric("Total Fatalities (2024)", f"{fatality_total:,.0f}")

else:
    st.warning("State accident or fatality dataset not found.")

st.divider()

# --------------------------------
# Interactive State and Year Filters
# --------------------------------

st.subheader("🔍 Explore State-wise Accident Data")

accident_file = os.path.join(
    dataset_folder,
    "cleaned_State_wise_road_accidents.csv"
)

fatality_file = os.path.join(
    dataset_folder,
    "cleaned_State_wise_facilities.csv"
)

if os.path.exists(accident_file) and os.path.exists(fatality_file):

    state_df = pd.read_csv(accident_file)
    fatality_df = pd.read_csv(fatality_file)

    state_df.columns = state_df.columns.str.strip()
    fatality_df.columns = fatality_df.columns.str.strip()

    state_df = state_df.dropna(subset=["State"])
    fatality_df = fatality_df.dropna(subset=["State"])

    year = st.selectbox(
        "Select Year",
        ["2020", "2021", "2022", "2023", "2024"]
    )

    selected_state = st.selectbox(
        "Select State",
        sorted(state_df["State"].unique())
    )

    accident_column = year + " Accidents"
    fatality_column = year + " Killed"

    accident_data = state_df[
        state_df["State"] == selected_state
    ]

    fatality_data = fatality_df[
        fatality_df["State"] == selected_state
    ]

    if not accident_data.empty and not fatality_data.empty:

        accidents = pd.to_numeric(
            accident_data[accident_column].astype(str)
            .str.replace(",", "", regex=False),
            errors="coerce"
        ).iloc[0]

        fatalities = pd.to_numeric(
            fatality_data[fatality_column].astype(str)
            .str.replace(",", "", regex=False),
            errors="coerce"
        ).iloc[0]

        col1, col2 = st.columns(2)

        col1.metric(
            f"{selected_state} Accidents ({year})",
            f"{accidents:,.0f}" if pd.notna(accidents) else "Unavailable"
        )

        col2.metric(
            f"{selected_state} Fatalities ({year})",
            f"{fatalities:,.0f}" if pd.notna(fatalities) else "Unavailable"
        )

    else:
        st.warning("Data not available for this state.")

    # --------------------------------
    # State-wise Hotspot Analysis
    # --------------------------------

    st.divider()
    st.subheader("🔥 State-wise Accident Hotspot Analysis")

    hotspot_df = state_df.copy()

    hotspot_df[accident_column] = pd.to_numeric(
        hotspot_df[accident_column].astype(str)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    hotspot_df = hotspot_df.dropna(
        subset=["State", accident_column]
    )

    top_states = hotspot_df.nlargest(10, accident_column)

    st.write(f"Top 10 states by accidents in {year}")

    st.bar_chart(
        top_states.set_index("State")[accident_column]
    )

    if not top_states.empty:
        highest_state = top_states.iloc[0]

        st.warning(
            f"Highest accident count: {highest_state['State']} "
            f"({highest_state[accident_column]:,.0f} accidents)"
        )

    # --------------------------------
    # Accidents vs Fatalities Comparison
    # --------------------------------

    st.divider()
    st.subheader("📊 Accidents vs Fatalities Comparison")

    accident_compare = state_df.copy()
    fatality_compare = fatality_df.copy()

    accident_compare[accident_column] = pd.to_numeric(
        accident_compare[accident_column].astype(str)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    fatality_compare[fatality_column] = pd.to_numeric(
        fatality_compare[fatality_column].astype(str)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    comparison_df = pd.merge(
        accident_compare[["State", accident_column]],
        fatality_compare[["State", fatality_column]],
        on="State",
        how="inner"
    )

    comparison_df = comparison_df.dropna()

    top_comparison = comparison_df.nlargest(
        10, accident_column
    )

    chart_data = top_comparison.set_index("State")[
        [accident_column, fatality_column]
    ]

    st.write(f"Top 10 states comparison for {year}")

    st.bar_chart(chart_data)

    # --------------------------------
    # Fatality Rate Analysis
    # --------------------------------

    st.subheader("⚠️ Top 10 States by Fatality Rate")

    valid_data = comparison_df[
        comparison_df[accident_column] > 0
    ].copy()

    valid_data["Fatality Rate (%)"] = (
        valid_data[fatality_column] /
        valid_data[accident_column]
    ) * 100

    valid_data["Fatality Rate (%)"] = (
        valid_data["Fatality Rate (%)"].round(2)
    )

    severity_df = valid_data.nlargest(
        10, "Fatality Rate (%)"
    )

    st.bar_chart(
        severity_df.set_index("State")["Fatality Rate (%)"]
    )

    st.dataframe(
        severity_df[
            ["State", accident_column, fatality_column, "Fatality Rate (%)"]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.error("Required state datasets not found!")

# --------------------------------
# Chart Display Section
# --------------------------------

st.divider()

chart_files = glob.glob(
    os.path.join(charts_folder, "*.png")
)

if not chart_files:

    st.warning("No charts found. Please check the Charts folder.")

else:

    st.sidebar.title("Dashboard Navigation")

    categories = {
        "All Charts": "",
        "State Analysis": "state",
        "Accident Trends": "yearly",
        "Collision Analysis": "collision",
        "Violation Analysis": "violation",
        "Large Cities Analysis": "city"
    }

    selected_category = st.sidebar.selectbox(
        "Select Analysis",
        list(categories.keys())
    )

    keyword = categories[selected_category].lower()

    if keyword:

        if keyword == "state":
            filtered_charts = [
                f for f in chart_files
                if "state" in os.path.basename(f).lower()
            ]

        elif keyword == "city":
            filtered_charts = [
                f for f in chart_files
                if "city" in os.path.basename(f).lower()
                or "cities" in os.path.basename(f).lower()
            ]

        else:
            filtered_charts = [
                f for f in chart_files
                if keyword in os.path.basename(f).lower()
            ]

    else:
        filtered_charts = chart_files

    st.subheader(selected_category)

    if not filtered_charts:

        st.info("No charts available in this category.")

    else:

        for i in range(0, len(filtered_charts), 2):

            col1, col2 = st.columns(2)

            with col1:
                chart = filtered_charts[i]

                st.image(
                    chart,
                    caption=os.path.basename(chart),
                    use_container_width=True
                )

            if i + 1 < len(filtered_charts):

                with col2:
                    chart = filtered_charts[i + 1]

                    st.image(
                        chart,
                        caption=os.path.basename(chart),
                        use_container_width=True
                    )

st.divider()

st.caption(
    "Road Accident Data Analysis and Hotspot Identification"
)

