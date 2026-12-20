
import pandas as pd
import numpy as np

# 1. Load the dataset
df = pd.read_csv("Nassau Candy Distributor.csv")

# 2. Inspect the dataset
print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

print("\nData types:")
print(df.dtypes)

# 3. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 4. Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# 5. Convert dates
df["Order Date"] = pd.to_datetime(
    df["Order Date"], dayfirst=True, errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], dayfirst=True, errors="coerce"
)

# 6. Calculate shipping lead time
df["Lead Time"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# 7. Inspect lead-time values
print("\nLead time statistics:")
print(df["Lead Time"].describe())

print("\nEarliest order:", df["Order Date"].min())
print("Latest order:", df["Order Date"].max())
print("Earliest shipment:", df["Ship Date"].min())
print("Latest shipment:", df["Ship Date"].max())

print("\nLead times over 60 days:")
print((df["Lead Time"] > 60).sum())

# 8. Save the audit output
df.to_csv("nassau_data_audit.csv", index=False)

print("\nInitial data audit completed.")