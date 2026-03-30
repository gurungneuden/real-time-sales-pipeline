import json
import random
import time
from datetime import datetime
from faker import Faker
from kafka import KafkaProducer

fake = Faker()

categories = ["Electronics", "Clothing", "Groceries", "Books", "Beauty"]
cities = ["Dallas", "Houston", "Austin", "Chicago", "New York"]
payment_methods = ["Card", "Cash", "PayPal", "Apple Pay"]

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def generate_order(order_id):
    order = {
        "order_id": order_id,
        "customer_id": random.randint(1000, 9999),
        "customer_name": fake.name(),
        "product_category": random.choice(categories),
        "city": random.choice(cities),
        "price": round(random.uniform(10, 500), 2),
        "quantity": random.randint(1, 5),
        "payment_method": random.choice(payment_methods),
        "order_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return order

order_id = 1

try:
    while True:
        order = generate_order(order_id)
        producer.send("online_orders_json", value=order)
        producer.flush()

        print(f"Sent: {order}")

        order_id += 1
        time.sleep(2)

except KeyboardInterrupt:
    print("\nProducer stopped.")
finally:
    producer.close()