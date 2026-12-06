import pandas as pd
df = pd.read_csv("../Dataset/transactions.csv")
print("First 10 Transactions:")
print(df.head(10))
total_transactions = df.shape[0]
print("\nTotal Transactions:", total_transactions)
average_amount = df["Amount"].mean()
print("Average Transaction Amount:", round(average_amount, 2))
print("\nColumn Names:")
print(df.columns.tolist())
# Find highest transaction amount
highest_amount = df["Amount"].max()
print("\nHighest Transaction Amount:", highest_amount)

# Find lowest transaction amount
lowest_amount = df["Amount"].min()
print("Lowest Transaction Amount:", lowest_amount)

# Calculate total transaction amount
total_amount = df["Amount"].sum()
print("Total Transaction Amount:", round(total_amount, 2))