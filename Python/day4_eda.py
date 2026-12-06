import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# Get project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = BASE_DIR / "Dataset" / "Cleaned" / "transactions_cleaned.csv"

df = pd.read_csv(file_path)

# Convert Transaction_Date into datetime
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

# Display dataset information
print("EDA - Dataset Loaded Successfully!")

print("\nFirst 5 Transactions:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())
# TASK 2: TRANSACTION TYPE ANALYSIS

print("\nTransaction Type Analysis:")

transaction_counts = df["Transaction_Type"].value_counts()

print(transaction_counts)
# TASK 3: PAYMENT MODE ANALYSIS

print("\nPayment Mode Analysis:")

payment_counts = df["Payment_Mode"].value_counts()

print(payment_counts)
# TASK 4: TRANSACTION AMOUNT ANALYSIS

print("\nTransaction Amount Analysis:")

total_amount = df["Amount"].sum()
average_amount = df["Amount"].mean()
highest_amount = df["Amount"].max()
lowest_amount = df["Amount"].min()

print("Total Transaction Amount:", round(total_amount, 2))
print("Average Transaction Amount:", round(average_amount, 2))
print("Highest Transaction Amount:", round(highest_amount, 2))
print("Lowest Transaction Amount:", round(lowest_amount, 2))
# TASK 5: MONTHLY TRANSACTION ANALYSIS

print("\nMonthly Transaction Analysis:")

df["Month"] = df["Transaction_Date"].dt.month_name()

monthly_transactions = df["Month"].value_counts()

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_transactions = monthly_transactions.reindex(month_order)

print(monthly_transactions)
# TASK 6: MONTHLY TRANSACTION AMOUNT ANALYSIS

print("\nMonthly Transaction Amount Analysis:")

monthly_amount = df.groupby("Month")["Amount"].sum()

monthly_amount = monthly_amount.reindex(month_order)

print(monthly_amount.round(2))
# TASK 7: MONTHLY TRANSACTION VISUALISATION

plt.figure(figsize=(10, 5))

monthly_transactions.plot(kind="bar")

plt.title("Monthly Transaction Count - 2025")
plt.xlabel("Month")
plt.ylabel("Number of Transactions")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()
# TASK 8: MONTHLY TRANSACTION AMOUNT VISUALISATION

plt.figure(figsize=(10, 5))

monthly_amount.plot(kind="bar")

plt.title("Monthly Transaction Amount - 2025")
plt.xlabel("Month")
plt.ylabel("Total Transaction Amount")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()
# TASK 9: TRANSACTION AMOUNT BY PAYMENT MODE

print("\nTransaction Amount by Payment Mode:")

payment_amount = df.groupby("Payment_Mode")["Amount"].sum()

payment_amount = payment_amount.sort_values(ascending=False)

print(payment_amount.round(2))
# TASK 10: PAYMENT MODE VISUALISATION

plt.figure(figsize=(9, 5))

payment_amount.plot(kind="bar")

plt.title("Total Transaction Amount by Payment Mode")
plt.xlabel("Payment Mode")
plt.ylabel("Total Transaction Amount")

plt.xticks(rotation=0)

plt.tight_layout()

plt.show()
# TASK 11: CUSTOMER TRANSACTION ANALYSIS

print("\nCustomer Transaction Analysis:")

customer_transactions = df.groupby("Customer_ID")["Transaction_ID"].count()

customer_transactions = customer_transactions.sort_values(ascending=False)

print("\nTop 10 Customers by Transaction Count:")
print(customer_transactions.head(10))

print("\nTotal Unique Customers:", df["Customer_ID"].nunique())
# TASK 12: TOP CUSTOMERS BY TRANSACTION AMOUNT

print("\nTop Customers by Transaction Amount:")

customer_amount = df.groupby("Customer_ID")["Amount"].sum()

customer_amount = customer_amount.sort_values(ascending=False)

print("\nTop 10 Customers by Transaction Amount:")
print(customer_amount.head(10).round(2))
# TASK 13: TRANSACTION AMOUNT BY TRANSACTION TYPE

print("\nTransaction Amount by Transaction Type:")

type_amount = df.groupby("Transaction_Type")["Amount"].sum()

type_amount = type_amount.sort_values(ascending=False)

print(type_amount.round(2))
# TASK 14: DEBIT VS CREDIT PIE CHART

print("\nDebit vs Credit Transaction Chart:")

type_amount.plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(7, 7),
    startangle=90
)

plt.title("Debit vs Credit Transaction Amount")
plt.ylabel("")
plt.show()
# TASK 15: AVERAGE TRANSACTION AMOUNT BY PAYMENT MODE

print("\nAverage Transaction Amount by Payment Mode:")

average_payment = df.groupby("Payment_Mode")["Amount"].mean()

average_payment = average_payment.sort_values(ascending=False)

print(average_payment.round(2))
# TASK 16: AVERAGE TRANSACTION AMOUNT CHART

average_payment.plot(
    kind="bar",
    figsize=(8, 5),
    title="Average Transaction Amount by Payment Mode"
)

plt.xlabel("Payment Mode")
plt.ylabel("Average Transaction Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show() 
# TASK 17: HIGHEST AND LOWEST TRANSACTION MONTH

print("\nHighest and Lowest Transaction Months:")

highest_month = monthly_amount.idxmax()
lowest_month = monthly_amount.idxmin()

print("Highest Transaction Month:", highest_month)
print("Highest Transaction Amount:", monthly_amount.max())

print("Lowest Transaction Month:", lowest_month)
print("Lowest Transaction Amount:", monthly_amount.min())
# TASK 18: EXPORT MONTHLY ANALYSIS

print("\nExporting Monthly Analysis...")

monthly_report = pd.DataFrame({
    "Month": monthly_amount.index,
    "Total_Transaction_Amount": monthly_amount.values
})

output_folder = BASE_DIR / "Reports"
output_folder.mkdir(parents=True, exist_ok=True)

output_path = output_folder / "monthly_transaction_analysis.csv"

monthly_report.to_csv(output_path, index=False)

print("Monthly analysis exported successfully!")
print("File Location:", output_path)