import pika
import time

QUEUE = "ha_demo_queue"

connection = pika.BlockingConnection(
    pika.ConnectionParameters("localhost", 5673)
)

channel = connection.channel()

channel.queue_declare(queue=QUEUE, durable=True)

count = 0
latencies = []

start = time.time()

def callback(ch, method, properties, body):

    global count

    sent_time = float(body.decode())
    latency = time.time() - sent_time

    latencies.append(latency)

    count += 1

    if count % 1000 == 0:
        print("received", count)

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue=QUEUE,
    on_message_callback=callback
)

print("Consumer running")

try:
    channel.start_consuming()
except KeyboardInterrupt:
    pass

end = time.time()

duration = end - start

if latencies:

    avg_latency = sum(latencies) / len(latencies)

    print("Consumer Benchmark")
    print("Messages:", count)
    print("Duration:", round(duration, 2))
    print("Avg latency:", round(avg_latency * 1000, 2), "ms")