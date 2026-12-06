import pandas as pd

# Load customers dataset
df = pd.read_csv("../Dataset/customers.csv")

# Display first five records
print(df.head())

# Display last five records
print(df.tail())

# Display dataset shape
print(df.shape)

# Display column names
print(df.columns)

# Display dataset information
print(df.info())

# Display statistical summary
print(df.describe())