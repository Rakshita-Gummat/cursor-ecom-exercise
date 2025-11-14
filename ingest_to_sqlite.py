import pandas as pd
import sqlite3
import os
from generate_data import DATA_DIR

# filenames
files = {
    "customers": os.path.join(DATA_DIR, "customers.csv"),
    "products": os.path.join(DATA_DIR, "products.csv"),
    "orders": os.path.join(DATA_DIR, "orders.csv"),
    "order_items": os.path.join(DATA_DIR, "order_items.csv")
}


conn = sqlite3.connect("ecom.db")

for table_name, fname in files.items():
    df = pd.read_csv(fname)
    # Optional: normalize datetime columns
    if 'signup_date' in df.columns:
        df['signup_date'] = pd.to_datetime(df['signup_date']).dt.date
    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date']).dt.date
    if 'review_date' in df.columns:
        df['review_date'] = pd.to_datetime(df['review_date']).dt.date

    # write to sqlite (replace if exists)
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"Wrote {len(df)} rows to table {table_name}")

# Add simple foreign-key constraints (SQLite doesn't enforce by default without PRAGMA)
conn.execute("PRAGMA foreign_keys = ON;")
conn.commit()
conn.close()
