from confluent_kafka import Producer
from src.auth.credentials import CONNECTION_STRING

conf = {
    'bootstrap.servers': 'sc-event-hubbba3a4cc.servicebus.windows.net:9093',
    'security.protocol': 'SASL_SSL',
    'sasl.mechanism': 'PLAIN',
    'sasl.username': '$ConnectionString',
    'sasl.password': CONNECTION_STRING,
    'client.id': 'python-example-producer'
}

producer = Producer(conf)

def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")

# Note: The 'topic' in Kafka is the name of your 'Event Hub' instance
producer.produce('sc-population-hub', "hello", callback=delivery_report)
producer.flush()

