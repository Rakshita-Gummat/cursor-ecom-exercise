import sqlite3
conn = sqlite3.connect("ecom.db")
cur = conn.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    review_id INTEGER PRIMARY KEY,
    product_id INTEGER,
    customer_id INTEGER,
    rating INTEGER,
    review_text TEXT,
    review_date TEXT
);
""")
conn.commit()
conn.close()
print("reviews table created (if not existing).")
