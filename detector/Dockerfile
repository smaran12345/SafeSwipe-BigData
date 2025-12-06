# Using slim-bookworm to ensure Java compatibility
FROM python:3.9-slim-bookworm

# Install Java (Required for Spark)
RUN apt-get update && \
    apt-get install -y openjdk-17-jre-headless && \
    apt-get clean;

WORKDIR /app
RUN pip install pyspark kafka-python

COPY fraud_check.py .
RUN mkdir -p /app/data

CMD ["python", "fraud_check.py"]