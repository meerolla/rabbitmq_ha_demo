import pika
import time

QUEUE = "ha_demo_queue"

hosts = [
    ("localhost", 5673),
    ("localhost", 5674),
    ("localhost", 5675),
]


def connect():

    for host, port in hosts:

        try:
            print(f"Trying {host}:{port}")

            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host, port)
            )

            print(f"Connected to {host}:{port}")

            return connection

        except Exception:
            continue

    raise Exception("No RabbitMQ nodes available")


connection = connect()
channel = connection.channel()

channel.queue_declare(queue=QUEUE, durable=True)

for i in range(50000):

    try:

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE,
            body=f"message {i}",
            properties=pika.BasicProperties(
                delivery_mode=2
            )
        )

        if i % 1000 == 0:
            print("sent", i)

    except pika.exceptions.AMQPConnectionError:

        print("Connection lost, reconnecting...")

        connection = connect()
        channel = connection.channel()

print("Producer finished")

connection.close()