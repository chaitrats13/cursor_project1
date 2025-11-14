import sqlite3
import csv

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# CREATE TABLES
cursor.execute("CREATE TABLE IF NOT EXISTS customers (customer_id INT, customer_name TEXT, email TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS products (product_id INT, product_name TEXT, price INT)")
cursor.execute("CREATE TABLE IF NOT EXISTS orders (order_id INT, customer_id INT, product_id INT, quantity INT, order_date TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS payments (payment_id INT, order_id INT, payment_method TEXT, status TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS shipping (shipping_id INT, order_id INT, status TEXT, delivery_date TEXT)")

# Insert CSV into tables
def insert_csv(file, table):
    with open(file, "r") as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        cursor.executemany(f"INSERT INTO {table} VALUES ({','.join(['?']*len(next(reader, [])) )})", [])
        f.seek(0)
        next(reader)
        for row in reader:
            cursor.execute(f"INSERT INTO {table} VALUES ({','.join(['?']*len(row))})", row)

insert_csv("data/customers.csv", "customers")
insert_csv("data/products.csv", "products")
insert_csv("data/orders.csv", "orders")
insert_csv("data/payments.csv", "payments")
insert_csv("data/shipping.csv", "shipping")

conn.commit()
conn.close()

print("✅ Data inserted into ecommerce.db without pandas!")
