# SafeSwipe: Real-Time Fraud Detection System

A Big Data pipeline that processes streaming credit card transactions to identify high-risk activity in real-time.

## Tech Stack
- **Source**: Python script simulating credit card swipes.
- **Ingestion**: Apache Kafka.
- **Processing**: Apache Spark (PySpark) Structured Streaming.
- **Visualization**: Streamlit Dashboard.

## Architecture
1. **Generator**: Creates dummy transactions (User, Amount, Category) and sends to Kafka.
2. **Detector**: Reads from Kafka. If `Amount > $800`, flags as **FRAUD**.
3. **Dashboard**: Reads processed logs and displays a live "Fraud Meter".

## How to Run
1. Install Docker Desktop.
2. Open terminal in this folder.
3. Run: `docker-compose up --build`
4. Access Dashboard at: `http://localhost:8501`