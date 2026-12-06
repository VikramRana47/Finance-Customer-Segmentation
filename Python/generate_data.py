import pandas as pd
import numpy as np
from pathlib import Path

# Set random seed
np.random.seed(42)

# Create dataset folder
output_folder = Path("../Dataset")
output_folder.mkdir(exist_ok=True)

# --------------------------------
# 1. CUSTOMERS DATASET
# --------------------------------

customer_ids = [
    f"C{i:04d}" for i in range(1, 501)
]

customers = pd.DataFrame({
    "Customer_ID": customer_ids,
    "Age": np.random.randint(21, 65, 500),
    "Gender": np.random.choice(
        ["Male", "Female"], 500
    ),
    "City": np.random.choice(
        ["Pune", "Mumbai", "Delhi",
         "Bangalore", "Hyderabad"], 500
    ),
    "Annual_Income": np.random.randint(
        200000, 2000000, 500
    ),
    "Employment_Status": np.random.choice(
        ["Salaried", "Self-Employed",
         "Business", "Unemployed"], 500
    )
})

# --------------------------------
# 2. TRANSACTIONS DATASET
# --------------------------------

transactions = []

for i in range(1, 10001):

    customer = np.random.choice(customer_ids)

    transaction = {
        "Transaction_ID": f"T{i:05d}",
        "Customer_ID": customer,
        "Transaction_Date": (
            pd.Timestamp("2025-01-01")
            + pd.Timedelta(
                days=np.random.randint(0, 365)
            )
        ),
        "Transaction_Type": np.random.choice(
            ["Credit", "Debit"],
            p=[0.3, 0.7]
        ),
        "Amount": round(
            np.random.uniform(100, 50000), 2
        ),
        "Payment_Mode": np.random.choice(
            ["UPI", "Card", "Net Banking",
             "Cash"]
        )
    }

    transactions.append(transaction)

transactions = pd.DataFrame(transactions)

# --------------------------------
# 3. LOANS DATASET
# --------------------------------

loan_customers = np.random.choice(
    customer_ids, 300, replace=False
)

loans = pd.DataFrame({
    "Loan_ID": [
        f"L{i:04d}" for i in range(1, 301)
    ],
    "Customer_ID": loan_customers,
    "Loan_Amount": np.random.randint(
        50000, 1000000, 300
    ),
    "Interest_Rate": np.round(
        np.random.uniform(7, 18, 300), 2
    ),
    "Loan_Term": np.random.choice(
        [12, 24, 36, 48, 60], 300
    ),
    "Outstanding_Balance": np.random.randint(
        10000, 800000, 300
    ),
    "Late_Payment_Count": np.random.randint(
        0, 8, 300
    ),
    "Loan_Status": np.random.choice(
        ["Active", "Closed", "Defaulted"],
        300,
        p=[0.65, 0.25, 0.10]
    )
})

# --------------------------------
# 4. ACCOUNTS DATASET
# --------------------------------

accounts = pd.DataFrame({
    "Account_ID": [
        f"A{i:04d}" for i in range(1, 501)
    ],
    "Customer_ID": customer_ids,
    "Account_Type": np.random.choice(
        ["Savings", "Current", "Salary"], 500
    ),
    "Account_Balance": np.round(
        np.random.uniform(1000, 500000, 500), 2
    ),
    "Account_Open_Date": pd.to_datetime(
        np.random.choice(
            pd.date_range(
                "2020-01-01", "2025-01-01"
            ),
            500
        )
    )
})

# --------------------------------
# 5. SAVE ALL DATASETS
# --------------------------------

customers.to_csv(
    output_folder / "customers.csv",
    index=False
)

transactions.to_csv(
    output_folder / "transactions.csv",
    index=False
)

loans.to_csv(
    output_folder / "loans.csv",
    index=False
)

accounts.to_csv(
    output_folder / "accounts.csv",
    index=False
)

print("All datasets generated successfully!")

print("Customers:", len(customers))
print("Transactions:", len(transactions))
print("Loans:", len(loans))
print("Accounts:", len(accounts))