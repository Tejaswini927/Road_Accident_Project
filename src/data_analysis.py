
import pandas as pd
import os

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

dataset_folder = os.path.join(project_folder, "Dataset")

csv_files = [
    f for f in os.listdir(dataset_folder)
    if f.lower().endswith(".csv")
]

for file in csv_files:

    path = os.path.join(dataset_folder, file)
    df = pd.read_csv(path)

    print("\n" + "=" * 50)
    print("DATASET:", file)
    print("=" * 50)

    print("Shape:", df.shape)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)

    print("\nSample Data:")
    print(df.head(3).to_string(index=False))

