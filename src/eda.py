
import pandas as pd
import matplotlib.pyplot as plt
import os

# Project folder paths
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

# Load cleaned dataset
df = pd.read_csv(dataset_path)

# Remove rows without a state name
df = df.dropna(subset=["State"]).copy()

# Convert accident columns to numeric
years = [
    "2020 Accidents",
    "2021 Accidents",
    "2022 Accidents",
    "2023 Accidents",
    "2024 Accidents"
]

for column in years:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Sort states by 2024 accidents
top_states = df.sort_values(
    by="2024 Accidents",
    ascending=False
).head(10)

print("\nTOP 10 STATES BY ROAD ACCIDENTS IN 2024")
print(top_states[["State", "2024 Accidents"]].to_string(index=False))

# Create bar chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_states["State"],
    top_states["2024 Accidents"]
)

plt.title("Top 10 States by Road Accidents in 2024")
plt.xlabel("States")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    charts_folder,
    "top_10_states_2024.png"
)

plt.savefig(chart_path)
plt.show()

print("\nChart saved successfully!")
