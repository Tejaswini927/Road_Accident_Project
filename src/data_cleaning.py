
import pandas as pd
import os

# Locate project folders
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

dataset_folder = os.path.join(project_folder, "Dataset")
cleaned_folder = os.path.join(dataset_folder, "cleaned")

# Create cleaned folder
os.makedirs(cleaned_folder, exist_ok=True)

# Read all original CSV files
csv_files = [
    file for file in os.listdir(dataset_folder)
    if file.lower().endswith(".csv")
]

for file in csv_files:

    file_path = os.path.join(dataset_folder, file)

    df = pd.read_csv(file_path)

    print("\nCleaning:", file)

    # Convert numeric-looking text columns into numbers
    for column in df.select_dtypes(include="object").columns:

        values = df[column].dropna().astype(str).str.strip()
        numeric_values = pd.to_numeric(
            values.str.replace(",", "", regex=False),
            errors="coerce"
        )

        if len(values) > 0 and numeric_values.notna().mean() >= 0.8:
            df[column] = pd.to_numeric(
                df[column].astype(str)
                .str.replace(",", "", regex=False)
                .str.strip(),
                errors="coerce"
            )

    # Save cleaned copy without deleting rows
    output_name = "cleaned_" + file.replace(" ", "_")
    output_path = os.path.join(cleaned_folder, output_name)

    df.to_csv(output_path, index=False)

    print("Saved:", output_name)
    print("Shape:", df.shape)
    print("Missing values:", df.isnull().sum().sum())

print("\nAll datasets processed successfully!")
