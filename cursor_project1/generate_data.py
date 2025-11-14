import csv
import random
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

# 1. customers.csv
with open("data/customers.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["customer_id", "customer_name", "email"])
    for i in range(1, 21):
        writer.writerow([i, f"Customer_{i}", f"user{i}@gmail.com"])

# 2. products.csv
products = [
    ("Laptop", 70000), ("Phone", 50000), ("Tablet", 30000), ("Camera", 25000),
    ("Watch", 12000), ("Earbuds", 3000), ("Speaker", 5000), 
    ("Keyboard", 1500), ("Mouse", 800), ("Monitor", 15000)
]

with open("data/products.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name", "price"])
    for i, (name, price) in enumerate(products, start=1):
        writer.writerow([i, name, price])

# 3. orders.csv
with open("data/orders.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "customer_id", "product_id", "quantity", "order_date"])
    for i in range(1, 51):
        date = (datetime.now() - timedelta(days=random.randint(1, 30))).strftime("%Y-%m-%d")
        writer.writerow([i, random.randint(1, 20), random.randint(1, 10),
                         random.randint(1, 5), date])

# 4. payments.csv
methods = ["UPI", "Credit Card", "Debit Card", "Net Banking"]
status_options = ["Success", "Failed"]

with open("data/payments.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["payment_id", "order_id", "payment_method", "status"])
    for i in range(1, 51):
        writer.writerow([i, i, random.choice(methods), random.choice(status_options)])

# 5. shipping.csv
shipping_status = ["Delivered", "Processing", "Shipped"]

with open("data/shipping.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["shipping_id", "order_id", "status", "delivery_date"])
    for i in range(1, 51):
        date = (datetime.now() + timedelta(days=random.randint(1, 7))).strftime("%Y-%m-%d")
        writer.writerow([i, i, random.choice(shipping_status), date])


