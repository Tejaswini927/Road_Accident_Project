import pandas as pd
import matplotlib.pyplot as plt
import os

# Project paths
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

dataset_path = os.path.join(
    project_folder,
    "Dataset",
    "cleaned",
    "cleaned_State_wise_road_accidents.csv"
)

charts_folder = os.path.join(project_folder, "Charts")
os.makedirs(charts_folder, exist_ok=True)

# Load dataset
df = pd.read_csv(dataset_path)

# Clean column names
df.columns = df.columns.str.strip()

# Year columns
year_columns = [
    "2020 Accidents",
    "2021 Accidents",
    "2022 Accidents",
    "2023 Accidents",
    "2024 Accidents"
]

# Convert accident values into numbers
for col in year_columns:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", ""),
        errors="coerce"
    )

# Remove missing state names
df = df.dropna(subset=["State"])

# Remove rows without 2024 accident data
df = df.dropna(subset=["2024 Accidents"])

# Top 10 states in 2024
top_states = df.sort_values(
    by="2024 Accidents",
    ascending=False
).head(10)

print("\nTOP 10 STATES BY ROAD ACCIDENTS - 2024")
print(
    top_states[["State", "2024 Accidents"]]
    .to_string(index=False)
)

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_states["State"],
    top_states["2024 Accidents"]
)

plt.title("Top 10 States by Road Accidents - 2024")
plt.xlabel("States")
plt.ylabel("Number of Road Accidents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    charts_folder,
    "top_10_states_accidents_2024.png"
)

plt.savefig(chart_path)
plt.show()

print("\nState-wise accident analysis completed!")
print("Chart saved:", chart_path)

# Year-wise total accidents
yearly_totals = df[year_columns].sum()

print("\nYEAR-WISE TOTAL ROAD ACCIDENTS")
print(yearly_totals)
