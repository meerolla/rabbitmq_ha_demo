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


def start_consumer():

    connection = connect()
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE, durable=True)

    def callback(ch, method, properties, body):

        print("received:", body.decode())

        ch.basic_ack(delivery_tag=method.delivery_tag)

    channel.basic_consume(
        queue=QUEUE,
        on_message_callback=callback
    )

    print("Consumer started")

    channel.start_consuming()


while True:

    try:
        start_consumer()

    except pika.exceptions.AMQPConnectionError:

        print("Connection lost, retrying in 3 seconds...")

        time.sleep(3)