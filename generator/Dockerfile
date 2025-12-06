FROM python:3.9-slim

WORKDIR /app
RUN pip install kafka-python faker

COPY transaction_gen.py .

CMD ["python", "transaction_gen.py"]