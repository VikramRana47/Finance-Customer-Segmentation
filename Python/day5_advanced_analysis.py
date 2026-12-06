import pandas as pd
from pathlib import Path

# PROJECT DIRECTORY
BASE_DIR = Path(__file__).resolve().parent.parent

# LOAD CLEANED DATASET
file_path = BASE_DIR / "Dataset" / "Cleaned" / "transactions_cleaned.csv"

df = pd.read_csv(file_path)

# CONVERT DATE COLUMN
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

print("Customer Analysis Dataset Loaded Successfully!")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)
# TASK 2: TOTAL SPENDING PER CUSTOMER

print("\nTotal Spending Per Customer:")

customer_spending = df.groupby("Customer_ID")["Amount"].sum()

customer_spending = customer_spending.sort_values(ascending=False)

print("\nTop 10 Customers by Total Spending:")
print(customer_spending.head(10).round(2))
# TASK 3: AVERAGE SPENDING PER CUSTOMER

print("\nAverage Spending Per Customer:")

customer_average = df.groupby("Customer_ID")["Amount"].mean()

customer_average = customer_average.sort_values(ascending=False)

print("\nTop 10 Customers by Average Transaction Amount:")
print(customer_average.head(10).round(2))
# TASK 4: MOST FREQUENT CUSTOMERS

print("\nMost Frequent Customers:")

customer_frequency = df.groupby("Customer_ID")["Transaction_ID"].count()

customer_frequency = customer_frequency.sort_values(ascending=False)

print("\nTop 10 Most Frequent Customers:")
print(customer_frequency.head(10))
# TASK 5: MONTHLY SPENDING ANALYSIS

print("\nMonthly Spending Analysis:")

df["Month"] = df["Transaction_Date"].dt.month

monthly_spending = df.groupby("Month")["Amount"].sum()

monthly_spending.index = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

print("\nTotal Spending Per Month:")
print(monthly_spending.round(2))
# TASK 6: PAYMENT MODE ANALYSIS

print("\nPayment Mode Analysis:")

payment_analysis = df.groupby("Payment_Mode").agg(
    Total_Transactions=("Transaction_ID", "count"),
    Total_Amount=("Amount", "sum"),
    Average_Amount=("Amount", "mean")
)

print("\nPayment Mode Performance:")
print(payment_analysis.round(2))
# TASK 7: DEBIT VS CREDIT ANALYSIS

print("\nDebit vs Credit Analysis:")

transaction_analysis = df.groupby("Transaction_Type").agg(
    Total_Transactions=("Transaction_ID", "count"),
    Total_Amount=("Amount", "sum"),
    Average_Amount=("Amount", "mean")
)

print("\nTransaction Type Performance:")
print(transaction_analysis.round(2))
# TASK 8: RFM CUSTOMER ANALYSIS

print("\nRFM Customer Analysis:")

# Reference date (one day after the last transaction)
reference_date = df["Transaction_Date"].max() + pd.Timedelta(days=1)

# Calculate RFM metrics
rfm = df.groupby("Customer_ID").agg(
    Recency=("Transaction_Date", lambda x: (reference_date - x.max()).days),
    Frequency=("Transaction_ID", "count"),
    Monetary=("Amount", "sum")
)

print("\nRFM Analysis - First 10 Customers:")
print(rfm.head(10))

print("\nRFM Dataset Shape:")
print(rfm.shape)
# TASK 9: RFM SCORING

print("\nRFM Scoring:")

# Recency: Lower days = Higher score
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

# Frequency: Higher transactions = Higher score
rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Monetary: Higher spending = Higher score
rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Combine all three scores
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

print("\nRFM Scores - First 10 Customers:")
print(rfm.head(10))

print("\nRFM Dataset Shape:")
print(rfm.shape)
# TASK 10: CUSTOMER SEGMENTATION

print("\nCustomer Segmentation:")

def customer_segment(row):

    r = row["R_Score"]
    f = row["F_Score"]
    m = row["M_Score"]

    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"

    elif f >= 4:
        return "Loyal Customers"

    elif r >= 4 and f >= 2:
        return "Potential Loyalists"

    elif r <= 2 and f >= 3:
        return "At Risk"

    elif r <= 2 and f <= 2:
        return "Hibernating"

    else:
        return "Regular Customers"


rfm["Customer_Segment"] = rfm.apply(
    customer_segment,
    axis=1
)

print("\nCustomer Segment Details:")
print(rfm[["R_Score", "F_Score", "M_Score", "Customer_Segment"]].head(10))

print("\nCustomer Segment Distribution:")
print(rfm["Customer_Segment"].value_counts())

print("\nTotal Customers:", rfm.shape[0])
# TASK 11: EXPORT CUSTOMER SEGMENTATION

output_folder = BASE_DIR / "Reports"
output_folder.mkdir(parents=True, exist_ok=True)

output_path = output_folder / "customer_segmentation.csv"

rfm.to_csv(output_path)

print("\nCustomer Segmentation Exported Successfully!")
print("File Location:", output_path)
# TASK 12: DATA VISUALIZATION

import matplotlib.pyplot as plt

# Create Reports folder
output_folder = BASE_DIR / "Reports"
output_folder.mkdir(parents=True, exist_ok=True)


# CHART 1: Customer Segment Distribution

segment_counts = rfm["Customer_Segment"].value_counts()

plt.figure(figsize=(10, 6))

segment_counts.plot(kind="bar")

plt.title("Customer Segment Distribution")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(output_folder / "customer_segment_distribution.png")
plt.show()


# CHART 2: Monthly Transaction Spending

plt.figure(figsize=(12, 6))

monthly_spending.plot(kind="bar")

plt.title("Monthly Transaction Spending")
plt.xlabel("Month")
plt.ylabel("Total Spending (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(output_folder / "monthly_transaction_spending.png")
plt.show()


print("\nCharts Created and Saved Successfully!")