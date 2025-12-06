import time
import json
import random
import os
from kafka import KafkaProducer

# Configuration
KAFKA_BROKER = os.getenv('KAFKA_BROKER', 'localhost:9092')
TOPIC = 'transactions'

# Categories
CATEGORIES = ['Electronics', 'Groceries', 'Clothing', 'Jewelry', 'Dining']

def get_producer():
    while True:
        try:
            producer = KafkaProducer(
                bootstrap_servers=KAFKA_BROKER,
                value_serializer=lambda v: json.dumps(v).encode('utf-8')
            )
            print("Connected to Kafka!")
            return producer
        except Exception as e:
            print(f"Waiting for Kafka... {e}")
            time.sleep(5)

def generate_transaction():
    # Simulate a mix of normal and "fraud" (high value) transactions
    is_suspicious = random.random() < 0.1 # 10% chance of fraud
    
    if is_suspicious:
        amount = random.randint(800, 5000)
        category = random.choice(['Electronics', 'Jewelry'])
    else:
        amount = random.randint(5, 150)
        category = random.choice(CATEGORIES)

    return {
        'id': random.randint(1000, 9999),
        'amount': amount,
        'category': category,
        'timestamp': time.time()
    }

if __name__ == "__main__":
    producer = get_producer()
    print("Starting transaction stream...")
    
    while True:
        transaction = generate_transaction()
        producer.send(TOPIC, transaction)
        print(f"Sent: {transaction}")
        time.sleep(2) # Send one every 2 seconds