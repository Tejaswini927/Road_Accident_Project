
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
df.columns = df.columns.str.strip()

# Year columns
year_columns = [
    "2020 Accidents",
    "2021 Accidents",
    "2022 Accidents",
    "2023 Accidents",
    "2024 Accidents"
]

# Convert values into numbers
for col in year_columns:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", ""),
        errors="coerce"
    )

# Calculate total accidents per year
yearly_totals = df[year_columns].sum()

print("\nYEAR-WISE ROAD ACCIDENTS (2020–2024)")
print(yearly_totals)

# Create line chart
plt.figure(figsize=(10, 5))

plt.plot(
    [2020, 2021, 2022, 2023, 2024],
    yearly_totals.values,
    marker="o"
)

plt.title("India: Year-wise Road Accidents (2020–2024)")
plt.xlabel("Year")
plt.ylabel("Total Road Accidents")
plt.xticks([2020, 2021, 2022, 2023, 2024])
plt.grid(True)
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    charts_folder,
    "yearly_accident_trend.png"
)

plt.savefig(chart_path)
plt.show()

print("\nYear-wise accident trend chart saved successfully!")
