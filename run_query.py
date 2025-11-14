import sqlite3

conn = sqlite3.connect("ecom.db")
cur = conn.cursor()

query = """
SELECT
    o.order_id,
    c.first_name || ' ' || c.last_name AS customer,
    p.name AS product,
    oi.quantity,
    oi.unit_price
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
LIMIT 20;
"""

for row in cur.execute(query):
    print(row)

conn.close()
