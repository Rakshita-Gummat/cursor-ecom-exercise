import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from faker import Faker

random.seed(42)
np.random.seed(42)

fake = Faker()
fake.seed_instance(42)

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# Customers
num_customers = 150
customer_records = []
for cid in range(1, num_customers + 1):
    signup_date = fake.date_between(start_date="-3y", end_date="today")
    customer_records.append(
        {
            "customer_id": cid,
            "name": fake.name(),
            "email": fake.unique.email(),
            "phone": fake.msisdn()[:10],
            "city": fake.city(),
            "signup_date": signup_date.isoformat(),
        }
    )
customers_df = pd.DataFrame(customer_records)

# Products
num_products = 120
categories = [
    "Electronics",
    "Home",
    "Fashion",
    "Sports",
    "Books",
    "Beauty",
    "Grocery",
    "Toys",
]
product_records = []
for pid in range(1, num_products + 1):
    product_records.append(
        {
            "product_id": pid,
            "product_name": fake.unique.catch_phrase(),
            "category": random.choice(categories),
            "price": round(random.uniform(5, 500), 2),
            "stock_qty": random.randint(10, 500),
        }
    )
products_df = pd.DataFrame(product_records)

# Orders
num_orders = 200
order_statuses = ["placed", "shipped", "delivered", "cancelled"]
customer_signup_map = {
    cid: datetime.fromisoformat(signup).date()
    for cid, signup in zip(customers_df["customer_id"], customers_df["signup_date"])
}
order_records = []
for oid in range(1, num_orders + 1):
    customer_id = random.randint(1, num_customers)
    signup_date = customer_signup_map[customer_id]
    order_date = fake.date_between(start_date=signup_date, end_date="today")
    order_records.append(
        {
            "order_id": oid,
            "customer_id": customer_id,
            "order_date": order_date.isoformat(),
            "order_status": random.choice(order_statuses),
        }
    )
orders_df = pd.DataFrame(order_records)

# Order Items
order_item_id = 1
order_item_records = []
order_item_counts = random.choices([1, 2, 3], weights=[4, 4, 2], k=num_orders)
product_price_map = dict(zip(products_df["product_id"], products_df["price"]))

for order_id, item_count in zip(orders_df["order_id"], order_item_counts):
    for _ in range(item_count):
        product_id = random.randint(1, num_products)
        quantity = random.randint(1, 5)
        unit_price = product_price_map[product_id]
        order_item_records.append(
            {
                "order_item_id": order_item_id,
                "order_id": order_id,
                "product_id": product_id,
                "quantity": quantity,
                "unit_price": round(unit_price, 2),
            }
        )
        order_item_id += 1

order_items_df = pd.DataFrame(order_item_records)

# Payments
payment_methods = ["card", "upi", "netbanking", "cod"]
payment_statuses = ["completed", "pending", "failed", "refunded"]

order_totals = (
    order_items_df.assign(line_total=lambda df: df["quantity"] * df["unit_price"])
    .groupby("order_id")["line_total"]
    .sum()
    .round(2)
)

order_date_map = dict(zip(orders_df["order_id"], orders_df["order_date"]))
payment_records = []
for pid, order_id in enumerate(orders_df["order_id"], start=1):
    order_date = pd.to_datetime(order_date_map[order_id])
    payment_date = order_date + timedelta(days=random.randint(0, 5))
    payment_records.append(
        {
            "payment_id": pid,
            "order_id": order_id,
            "payment_method": random.choice(payment_methods),
            "amount": float(order_totals.get(order_id, 0.0)),
            "payment_date": payment_date.date().isoformat(),
            "payment_status": random.choice(payment_statuses),
        }
    )
payments_df = pd.DataFrame(payment_records)

# Save CSVs
customers_df.to_csv(os.path.join(DATA_DIR, "customers.csv"), index=False)
products_df.to_csv(os.path.join(DATA_DIR, "products.csv"), index=False)
orders_df.to_csv(os.path.join(DATA_DIR, "orders.csv"), index=False)
order_items_df.to_csv(os.path.join(DATA_DIR, "order_items.csv"), index=False)
payments_df.to_csv(os.path.join(DATA_DIR, "payments.csv"), index=False)