from kafka import KafkaProducer

try:
    producer = KafkaProducer(bootstrap_servers='localhost:9092')
    print(" Kafka producer connected successfully!")
    producer.close()
except Exception as e:
    print(" Connection failed:", e)
