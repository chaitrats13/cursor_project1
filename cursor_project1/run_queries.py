import sqlite3
import csv

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

query = """
SELECT
    c.customer_name,
    pr.product_name,
    o.quantity,
    pr.price,
    (o.quantity * pr.price) AS total_amount,
    pay.payment_method,
    s.status AS shipping_status,
    o.order_date,
    s.delivery_date
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products pr ON o.product_id = pr.product_id
JOIN payments pay ON o.order_id = pay.order_id
JOIN shipping s ON o.order_id = s.order_id
ORDER BY total_amount DESC;
"""

rows = cursor.execute(query).fetchall()

# Write output CSV
with open("final_output.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "customer_name", "product_name", "quantity", "price",
        "total_amount", "payment_method", "shipping_status",
        "order_date", "delivery_date"
    ])
    writer.writerows(rows)

conn.close()

print("✅ JOIN query completed! final_output.csv created.")
