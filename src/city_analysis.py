
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

# Project folders
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_folder = os.path.join(project_folder, "Dataset", "cleaned")
charts_folder = os.path.join(project_folder, "Charts")

os.makedirs(charts_folder, exist_ok=True)

# Find city dataset
files = glob.glob(
    os.path.join(dataset_folder, "*Large_cities*.csv")
)

if not files:
    print("Error: Large cities dataset not found!")
    raise SystemExit

# Read dataset
df = pd.read_csv(files[0])
df.columns = df.columns.str.strip()

# Required columns
required_columns = ["City", "2024 Accidents", "2024 Killed"]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    print("Missing columns:", missing)
    print("Available columns:", df.columns.tolist())
    raise SystemExit

# Convert values into numbers
for col in ["2024 Accidents", "2024 Killed"]:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# Remove missing values
df = df.dropna(subset=["City", "2024 Accidents", "2024 Killed"])

# Chart 1: Top 10 cities by accidents
top_accidents = df.sort_values(
    by="2024 Accidents",
    ascending=False
).head(10)

print("\nTop 10 Cities by Road Accidents in 2024")
print(top_accidents[["City", "2024 Accidents"]].to_string(index=False))

plt.figure(figsize=(12, 6))
plt.bar(top_accidents["City"], top_accidents["2024 Accidents"])
plt.title("Top 10 Cities by Road Accidents - 2024")
plt.xlabel("City")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

path = os.path.join(charts_folder, "top_10_city_accidents_2024.png")
plt.savefig(path, dpi=300)
plt.close()
print("Chart saved:", path)

# Chart 2: Top 10 cities by fatalities
top_fatalities = df.sort_values(
    by="2024 Killed",
    ascending=False
).head(10)

print("\nTop 10 Cities by Fatalities in 2024")
print(top_fatalities[["City", "2024 Killed"]].to_string(index=False))

plt.figure(figsize=(12, 6))
plt.bar(top_fatalities["City"], top_fatalities["2024 Killed"])
plt.title("Top 10 Cities by Road Fatalities - 2024")
plt.xlabel("City")
plt.ylabel("Number of Fatalities")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

path = os.path.join(charts_folder, "top_10_city_fatalities_2024.png")
plt.savefig(path, dpi=300)
plt.close()
print("Chart saved:", path)

print("\nLarge Cities Analysis Completed!")
