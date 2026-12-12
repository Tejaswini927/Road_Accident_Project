
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

# Project folders
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_folder = os.path.join(project_folder, "Dataset", "cleaned")
charts_folder = os.path.join(project_folder, "Charts")

os.makedirs(charts_folder, exist_ok=True)

# Find violation dataset
files = glob.glob(os.path.join(dataset_folder, "*violation*.csv"))

if not files:
    print("Error: Violation dataset not found!")
    raise SystemExit

# Read dataset
df = pd.read_csv(files[0])
df.columns = df.columns.str.strip()

# Required columns
required_columns = [
    "Category",
    "2023-Accidents",
    "2024-Accidents",
    "2023-Killed",
    "2024-Killed",
    "2023-injured",
    "2024-injured"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    print("Missing columns:", missing)
    print("Available columns:", df.columns.tolist())
    raise SystemExit

# Remove summary rows
df = df[
    ~df["Category"].astype(str).str.contains(
        "share|total", case=False, na=False
    )
].copy()

# Convert numeric columns
for col in required_columns[1:]:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# Create separate charts
charts = [
    (
        "2023-Accidents", "2024-Accidents",
        "Number of Accidents",
        "Violation Accidents: 2023 vs 2024",
        "violation_accidents.png"
    ),
    (
        "2023-Killed", "2024-Killed",
        "Number of Fatalities",
        "Violation Fatalities: 2023 vs 2024",
        "violation_fatalities.png"
    ),
    (
        "2023-injured", "2024-injured",
        "Number of Injuries",
        "Violation Injuries: 2023 vs 2024",
        "violation_injuries.png"
    )
]

for col1, col2, ylabel, title, filename in charts:

    plot_df = df[["Category", col1, col2]].dropna()
    plot_df = plot_df.set_index("Category")

    ax = plot_df.plot(kind="bar", figsize=(12, 6))

    ax.set_title(title)
    ax.set_xlabel("Violation Category")
    ax.set_ylabel(ylabel)

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    save_path = os.path.join(charts_folder, filename)
    plt.savefig(save_path, dpi=300)
    plt.close()

    print("Chart saved:", save_path)

print("\nViolation analysis completed!")
