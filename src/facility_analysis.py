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

# Find the cleaned facilities CSV
files = glob.glob(
    os.path.join(cleaned_folder, "*facilit*.csv")
)

if not files:
    raise FileNotFoundError(
        "Cleaned facilities CSV not found. Check Dataset/cleaned."
    )

df = pd.read_csv(files[0])

# Prepare data
df["2024 Killed"] = pd.to_numeric(
    df["2024 Killed"], errors="coerce"
)

df = df.dropna(subset=["State", "2024 Killed"])

# Select top 10 states
top_states = df.sort_values(
    by="2024 Killed",
    ascending=False
).head(10)

print("\nTOP 10 STATES BY ROAD FACILITIES IN 2024")
print(
    top_states[["State", "2024 Killed"]]
    .to_string(index=False)
)

# Create chart
plt.figure(figsize=(12, 6))

plt.bar(
    top_states["State"],
    top_states["2024 Killed"]
)

plt.title("Top 10 States by Road Accident Facilities - 2024")
plt.xlabel("State")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart
chart_path = os.path.join(
    charts_folder,
    "top_10_states_facilities_2024.png"
)

plt.savefig(chart_path)
plt.show()

print("\nFacility chart saved successfully!")

