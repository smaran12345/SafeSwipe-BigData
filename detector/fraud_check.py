import os
import time
import json
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, when
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, DoubleType

# Config
KAFKA_BROKER = os.getenv('KAFKA_BROKER', 'kafka:9092')
TOPIC = 'transactions'
OUTPUT_PATH = "/app/data/fraud_log.json"

# Initialize Spark
spark = SparkSession.builder \
    .appName("FraudDetector") \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Schema for incoming data
schema = StructType([
    StructField("id", IntegerType()),
    StructField("amount", IntegerType()),
    StructField("category", StringType()),
    StructField("timestamp", DoubleType())
])

# Read Stream from Kafka
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", KAFKA_BROKER) \
    .option("subscribe", TOPIC) \
    .load()

# Parse JSON
parsed_df = df.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")

# Fraud Logic: If amount > 800, Label = FRAUD, else NORMAL
processed_df = parsed_df.withColumn("status", 
    when(col("amount") > 800, "FRAUD").otherwise("NORMAL")
)

# Function to write micro-batches to a simple JSON file for the dashboard
def write_to_json(batch_df, batch_id):
    # We append to a simple text file that simulates a JSON log
    data = batch_df.toJSON().collect()
    if data:
        with open(OUTPUT_PATH, "a") as f:
            for row in data:
                f.write(row + "\n")

# Start Query
query = processed_df.writeStream \
    .foreachBatch(write_to_json) \
    .start()

query.awaitTermination()