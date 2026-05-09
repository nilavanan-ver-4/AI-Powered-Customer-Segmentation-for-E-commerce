import pandas as pd
import numpy as np

# 1. Load Data
df = pd.read_csv("online_retail_II.csv")

# 2. Data Cleaning
# Drop rows with missing CustomerID
df = df.dropna(subset=["Customer ID"])

# Remove negative or zero quantities/prices (returns/cancellations)
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]

# 3. Preprocessing
# Standardize column names
df.columns = df.columns.str.strip().str.replace(" ", "_")

# 4. Feature Engineering - Monetary Value per transaction
df["Total_Spend"] = df["Quantity"] * df["Price"]

# 5. RFM Analysis
import datetime as dt

# Set reference date
ref_date = df["InvoiceDate"].max() + dt.timedelta(days=1)

rfm = df.groupby("Customer_ID").agg({
    "InvoiceDate": lambda x: (ref_date - x.max()).days,  # Recency
    "Invoice": "nunique",                               # Frequency
    "Total_Spend": "sum"                                # Monetary
}).reset_index()

rfm.rename(columns={"InvoiceDate": "Recency",
                    "Invoice": "Frequency",
                    "Total_Spend": "Monetary"}, inplace=True)

# 6. Behavioral Features
# Time on site, browsing categories -> not in this dataset,
# but we can approximate by number of unique products purchased
behavior = df.groupby("Customer_ID").agg({
    "StockCode": "nunique"
}).rename(columns={"StockCode": "UniqueProducts"}).reset_index()

# Merge into RFM
rfm = rfm.merge(behavior, on="Customer_ID", how="left")

# 7. Customer Lifetime Value (Simple)
# Approximate CLV = Average spend per transaction * purchase frequency
rfm["CLV"] = (rfm["Monetary"] / rfm["Frequency"]) * rfm["Frequency"]

print(rfm.head())
