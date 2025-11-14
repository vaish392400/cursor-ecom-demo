# generate_data.py
# Generates 5 CSV files: products, customers, orders, order_items, reviews

import csv
import random
import uuid
from datetime import datetime, timedelta

random.seed(42)

NUM_PRODUCTS = 20
NUM_CUSTOMERS = 30
NUM_ORDERS = 80
MAX_ITEMS_PER_ORDER = 5
NUM_REVIEWS = 40

# generate products
products = []
for i in range(1, NUM_PRODUCTS+1):
    pid = i
    products.append({
        "product_id": pid,
        "name": f"Product {pid}",
        "category": random.choice(["clothing","electronics","home","beauty","books"]),
        "price": round(random.uniform(5, 300),2)
    })

# generate customers
customers = []
for i in range(1, NUM_CUSTOMERS+1):
    cid = i
    customers.append({
        "customer_id": cid,
        "first_name": f"First{cid}",
        "last_name": f"Last{cid}",
        "email": f"user{cid}@example.com",
        "join_date": (datetime.now() - timedelta(days=random.randint(0, 1000))).date().isoformat()
    })

# generate orders
orders = []
order_items = []
for oid in range(1, NUM_ORDERS+1):
    customer_id = random.randint(1, NUM_CUSTOMERS)
    order_date = (datetime.now() - timedelta(days=random.randint(0, 400))).date().isoformat()
    orders.append({
        "order_id": oid,
        "customer_id": customer_id,
        "order_date": order_date,
        "status": random.choice(["processing","shipped","delivered","canceled"])
    })

    # order items
    num_items = random.randint(1, MAX_ITEMS_PER_ORDER)
    picked_products = random.sample(products, num_items)
    for idx, p in enumerate(picked_products, start=1):
        quantity = random.randint(1,4)
        order_items.append({
            "order_item_id": f"{oid}-{idx}",
            "order_id": oid,
            "product_id": p["product_id"],
            "quantity": quantity,
            "unit_price": p["price"]
        })

# generate reviews
reviews = []
for rid in range(1, NUM_REVIEWS+1):
    reviews.append({
        "review_id": rid,
        "product_id": random.randint(1, NUM_PRODUCTS),
        "customer_id": random.randint(1, NUM_CUSTOMERS),
        "rating": random.randint(1,5),
        "comment": random.choice([
            "Good", "Not bad", "Excellent", "Would buy again", "Poor quality", "Value for money"
        ])
    })

# helper to write csv
def write_csv(filename, rows, fieldnames):
    with open(filename, "w", newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

write_csv("products.csv", products, ["product_id","name","category","price"])
write_csv("customers.csv", customers, ["customer_id","first_name","last_name","email","join_date"])
write_csv("orders.csv", orders, ["order_id","customer_id","order_date","status"])
write_csv("order_items.csv", order_items, ["order_item_id","order_id","product_id","quantity","unit_price"])
write_csv("reviews.csv", reviews, ["review_id","product_id","customer_id","rating","comment"])

print("Written: products.csv, customers.csv, orders.csv, order_items.csv, reviews.csv")
