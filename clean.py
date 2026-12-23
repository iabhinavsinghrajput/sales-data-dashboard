from getpass import getpass

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Simple column names: "Order Date" -> "order_date"
df.columns = df.columns.str.lower().str.replace(" ", "_").str.replace("-", "_")

df.info()
print("Missing values:\n", df.isna().sum())

# Clean
df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")
before = len(df)
df = df.drop_duplicates(subset=[c for c in df.columns if c != "row_id"])
df = df.dropna(subset=["order_id", "order_date", "sales", "profit"])
print("Rows removed:", before - len(df))

# New columns
df["order_month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days

# Analysis
print(df.groupby("category")[["sales", "profit"]].sum().round(2))
print(df.groupby("region")[["sales", "profit"]].sum().round(2))
print(df.groupby("discount")["profit"].mean().round(2))

df.to_csv("superstore_clean.csv", index=False)

# Load into MySQL
url = URL.create("mysql+pymysql", username="root",
                 password=getpass("MySQL password: "),
                 host="localhost", database="superstore")
df.to_sql("orders", create_engine(url), if_exists="replace", index=False)
print("Done: CSV saved and 'orders' table created.")