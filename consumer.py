import json
import sqlite3
from kafka import KafkaConsumer

# Connect to SQLite
conn = sqlite3.connect("/Users/neudengurung/Desktop/Projects/Orders/realtime_sales_pipeline/orders.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER,
    customer_id INTEGER,
    customer_name TEXT,
    product_category TEXT,
    city TEXT,
    price REAL,
    quantity INTEGER,
    payment_method TEXT,
    order_time TEXT
)
""")

# Kafka consumer
consumer = KafkaConsumer(
    "online_orders_json",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

print("Listening and saving to database...\n")

try:
    for message in consumer:
        order = message.value

        cursor.execute("""
        INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            order["order_id"],
            order["customer_id"],
            order["customer_name"],
            order["product_category"],
            order["city"],
            order["price"],
            order["quantity"],
            order["payment_method"],
            order["order_time"]
        ))

        conn.commit()

        print("Saved:", order)

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    conn.close()
    consumer.close()