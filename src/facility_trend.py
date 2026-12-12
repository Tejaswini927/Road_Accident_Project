
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

# Project paths
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

cleaned_folder = os.path.join(
    project_folder, "Dataset", "cleaned"
)

charts_folder = os.path.join(project_folder, "Charts")
os.makedirs(charts_folder, exist_ok=True)

# Find fatalities dataset
files = glob.glob(
    os.path.join(cleaned_folder, "*facilit*.csv")
)

if not files:
    raise FileNotFoundError("Fatalities CSV not found!")

df = pd.read_csv(files[0])
df.columns = df.columns.str.strip()

# Select year columns
year_columns = [
    "2020 Killed",
    "2021 Killed",
    "2022 Killed",
    "2023 Killed",
    "2024 Killed"
]

# Convert values to numeric
for col in year_columns:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", ""),
        errors="coerce"
    )

# Calculate total fatalities per year
yearly_totals = df[year_columns].sum()

print("\nYEAR-WISE ROAD ACCIDENT FATALITIES")
print(yearly_totals)

# Create line chart
plt.figure(figsize=(10, 5))

plt.plot(
    [2020, 2021, 2022, 2023, 2024],
    yearly_totals.values,
    marker="o"
)

plt.title("India: Year-wise Road Accident Fatalities (2020–2024)")
plt.xlabel("Year")
plt.ylabel("Total Fatalities")
plt.xticks([2020, 2021, 2022, 2023, 2024])
plt.grid(True)
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    charts_folder,
    "yearly_fatality_trend.png"
)

plt.savefig(chart_path)
plt.show()

print("\nYear-wise fatalities chart saved successfully!")
