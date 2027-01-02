
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "cs-training-data.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "loan_default_cleaned.csv"

# Load original dataset
df = pd.read_csv(INPUT_FILE)

print("Original dataset shape:", df.shape)

# Remove unnecessary row index column
df.drop(columns=["Unnamed: 0"], inplace=True)

# Treat unusual late-payment codes as missing
late_payment_columns = [
    "NumberOfTime30-59DaysPastDueNotWorse",
    "NumberOfTime60-89DaysPastDueNotWorse",
    "NumberOfTimes90DaysLate"
]

for column in late_payment_columns:
    df[column] = df[column].replace([96, 98], float("nan"))

# Treat age 0 as missing
df["age"] = df["age"].replace(0, float("nan"))

# Keep other missing values for pipeline imputation
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

print("\nCleaned dataset shape:", df.shape)
print("Cleaned dataset saved to:", OUTPUT_FILE)
