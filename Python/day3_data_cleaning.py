import pandas as pd
from pathlib import Path

# Get project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Load transactions dataset
file_path = BASE_DIR / "Dataset" / "transactions.csv"

df = pd.read_csv(file_path)

# Display dataset
print("Dataset Loaded Successfully!")

print("\nFirst 5 Transactions:")
print(df.head())
# Check missing values
print("\nMissing Values in Each Column:")

print(df.isnull().sum())

# Calculate total missing values
total_missing = df.isnull().sum().sum()

print("\nTotal Missing Values:", total_missing)
# Check duplicate records
duplicate_count = df.duplicated().sum()

print("\nTotal Duplicate Records:", duplicate_count)

# Check duplicate Transaction IDs
duplicate_ids = df["Transaction_ID"].duplicated().sum()

print("Duplicate Transaction IDs:", duplicate_ids)
# Check data types
print("\nDataset Data Types:")
print(df.dtypes)
# Convert Transaction_Date into datetime
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

# Check updated data types
print("\nUpdated Data Types:")
print(df.dtypes)
# Convert Transaction_Date into datetime
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

# Check updated data types
print("\nUpdated Data Types:")
print(df.dtypes)
# Find invalid transaction amounts
invalid_amounts = df[df["Amount"] <= 0]

print("\nInvalid Transaction Amounts:")
print(invalid_amounts)

# Count invalid transactions
print("\nTotal Invalid Amounts:", len(invalid_amounts))
# STEP 7: DATA CLEANING

# 1. Remove duplicate Transaction IDs
df = df.drop_duplicates(
    subset=["Transaction_ID"],
    keep="first"
)

# 2. Remove rows with missing essential values
df = df.dropna(
    subset=[
        "Transaction_ID",
        "Customer_ID",
        "Transaction_Date",
        "Amount"
    ]
)

# 3. Remove zero and negative transaction amounts
df = df[df["Amount"] > 0]

# 4. Standardise Transaction_Type
df["Transaction_Type"] = (
    df["Transaction_Type"].str.strip().str.title()
)

# Standardise Payment_Mode
df["Payment_Mode"] = (
    df["Payment_Mode"]
    .str.strip()
    .str.lower()
    .replace({
        "upi": "UPI",
        "card": "Card",
        "net banking": "Net Banking",
        "cash": "Cash"
    })
)

print("\nData Cleaning Completed!")

print("\nCleaned Dataset:")
print(df.head())

print("\nTotal Records After Cleaning:", len(df))
# STEP 8: EXPORT CLEANED DATASET

# Create Cleaned folder
cleaned_folder = BASE_DIR / "Dataset" / "Cleaned"

cleaned_folder.mkdir(parents=True, exist_ok=True)

# Save cleaned dataset
output_path = cleaned_folder / "transactions_cleaned.csv"

df.to_csv(output_path, index=False)

# Display confirmation
print("\nCleaned Dataset Saved Successfully!")

print("Total Cleaned Records:", len(df))

print("Saved Location:", output_path)