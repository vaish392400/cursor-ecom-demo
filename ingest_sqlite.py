# ingest_sqlite.py
# Reads the CSVs and ingests into SQLite database ecom.db

import sqlite3
import csv
import os

DB_FILE = "ecom.db"

def create_tables(conn):
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        name TEXT,
        category TEXT,
        price REAL
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        join_date TEXT
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        status TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS order_items (
        order_item_id TEXT PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price REAL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    )""")
    cur.execute("""
    CREATE TABLE IF NOT EXISTS reviews (
        review_id INTEGER PRIMARY KEY,
        product_id INTEGER,
        customer_id INTEGER,
        rating INTEGER,
        comment TEXT,
        FOREIGN KEY (product_id) REFERENCES products(product_id),
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    )""")
    conn.commit()

def bulk_insert_from_csv(conn, csv_file, table, columns):
    cur = conn.cursor()
    with open(csv_file, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            rows.append(tuple(r[col] for col in columns))
    placeholders = ",".join(["?"] * len(columns))
    cur.executemany(f"INSERT OR REPLACE INTO {table} ({','.join(columns)}) VALUES ({placeholders})", rows)
    conn.commit()

if __name__ == "__main__":
    if not (os.path.exists("products.csv") and os.path.exists("customers.csv")):
        raise SystemExit("CSV files not found. Run generate_data.py first.")
    conn = sqlite3.connect(DB_FILE)
    create_tables(conn)
    bulk_insert_from_csv(conn, "products.csv", "products", ["product_id","name","category","price"])
    bulk_insert_from_csv(conn, "customers.csv", "customers", ["customer_id","first_name","last_name","email","join_date"])
    bulk_insert_from_csv(conn, "orders.csv", "orders", ["order_id","customer_id","order_date","status"])
    bulk_insert_from_csv(conn, "order_items.csv", "order_items", ["order_item_id","order_id","product_id","quantity","unit_price"])
    bulk_insert_from_csv(conn, "reviews.csv", "reviews", ["review_id","product_id","customer_id","rating","comment"])
    conn.close()
    print("ecom.db created and data imported.")
