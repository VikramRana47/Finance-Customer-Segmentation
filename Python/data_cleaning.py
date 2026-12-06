import pandas as pd
from pathlib import Path

# Locate the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load transactions dataset
file_path = BASE_DIR / "Dataset" / "transactions.csv"

df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")
print(df.head())
# Check duplicate records
duplicate_count = df.duplicated().sum()

print("\nDuplicate Records:", duplicate_count)

# Check duplicate Transaction IDs
duplicate_ids = df["Transaction_ID"].duplicated().sum()

print("Duplicate Transaction IDs:", duplicate_ids)
# Convert Transaction_Date into datetime
df["Transaction_Date"] = pd.to_datetime(
    df["Transaction_Date"],
    errors="coerce"
)

print("\nUpdated Data Types:")
print(df.dtypes)
# Find invalid transaction amounts
invalid_amounts = df[df["Amount"] <= 0]

print("\nInvalid Transaction Amounts:")
print(invalid_amounts)

print("\nTotal Invalid Amounts:", len(invalid_amounts))
# Remove duplicate transaction IDs
df = df.drop_duplicates(
    subset=["Transaction_ID"],
    keep="first"
)

# Remove records with missing essential information
df = df.dropna(
    subset=["Transaction_ID", "Customer_ID", "Transaction_Date", "Amount"]
)

# Remove zero and negative transaction amounts
df = df[df["Amount"] > 0]

# Standardize text columns
df["Transaction_Type"] = df["Transaction_Type"].str.strip().str.title()
df["Payment_Mode"] = df["Payment_Mode"].str.strip().str.title()

print("\nData Cleaning Completed!")
# Create cleaned dataset folder
cleaned_folder = BASE_DIR / "Dataset" / "Cleaned"

cleaned_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
output_path = cleaned_folder / "transactions_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned Dataset Saved Successfully!")
print("Original Records:", 10000)
print("Cleaned Records:", len(df))
print("Saved Location:", output_path)