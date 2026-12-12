
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

# Find project folders
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_folder = os.path.join(project_folder, "Dataset", "cleaned")
charts_folder = os.path.join(project_folder, "Charts")

# Create Charts folder if it does not exist
os.makedirs(charts_folder, exist_ok=True)

# Find collision dataset
files = glob.glob(os.path.join(dataset_folder, "*collisions*.csv"))

if not files:
    print("Error: Collision dataset not found!")
    print("Check your Dataset/cleaned folder.")
    raise SystemExit

# Read dataset
file_path = files[0]
df = pd.read_csv(file_path)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check required columns
required_columns = [
    "Type of collision",
    "2023-Accidents",
    "2024-Accidents",
    "2023-Killed",
    "2024-Killed",
    "2023-injured",
    "2024-injured"
]

missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    print("Missing columns:", missing_columns)
    print("Available columns:", df.columns.tolist())
    raise SystemExit

# Remove summary rows
df = df[
    ~df["Type of collision"].astype(str).str.contains(
        "share|total", case=False, na=False
    )
].copy()

# Convert values into numbers
numeric_columns = required_columns[1:]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# Remove rows without collision type
df = df.dropna(subset=["Type of collision"])

# Create separate charts
charts = [
    (
        "2023-Accidents",
        "2024-Accidents",
        "Number of Accidents",
        "Collision Accidents: 2023 vs 2024",
        "collision_accidents.png"
    ),
    (
        "2023-Killed",
        "2024-Killed",
        "Number of Fatalities",
        "Collision Fatalities: 2023 vs 2024",
        "collision_fatalities.png"
    ),
    (
        "2023-injured",
        "2024-injured",
        "Number of Injuries",
        "Collision Injuries: 2023 vs 2024",
        "collision_injuries.png"
    )
]

for col_2023, col_2024, ylabel, title, filename in charts:

    plot_df = df[
        ["Type of collision", col_2023, col_2024]
    ].dropna()

    plot_df = plot_df.set_index("Type of collision")

    ax = plot_df.plot(kind="bar", figsize=(12, 6))

    ax.set_title(title)
    ax.set_xlabel("Collision Type")
    ax.set_ylabel(ylabel)

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    save_path = os.path.join(charts_folder, filename)
    plt.savefig(save_path, dpi=300)
    plt.close()

    print("Chart saved:", save_path)

print("\nCollision analysis completed!")
