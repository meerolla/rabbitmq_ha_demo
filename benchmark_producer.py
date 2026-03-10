import pika
import time
import csv
import sys
import os

if not os.path.exists("benchmark_results.csv"):

    with open("benchmark_results.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["scenario","messages","duration_sec","throughput_msg_sec"])

QUEUE = "ha_demo_queue"
TOTAL_MESSAGES = 200000

host = sys.argv[1]
port = int(sys.argv[2])
scenario = sys.argv[3]

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host, port)
)

channel = connection.channel()
channel.queue_delete(queue=QUEUE)

if scenario == "ha_cluster":

    channel.queue_declare(
        queue=QUEUE,
        durable=True,
        arguments={
            "x-queue-type": "quorum"
        }
    )

else:

    channel.queue_declare(
        queue=QUEUE,
        durable=True
    )

start = time.time()

for i in range(TOTAL_MESSAGES):

    channel.basic_publish(
        exchange="",
        routing_key=QUEUE,
        body=str(time.time()),
        properties=pika.BasicProperties(
            delivery_mode=2
        )
    )

end = time.time()

duration = end - start
throughput = TOTAL_MESSAGES / duration

print("\nProducer Benchmark")
print("Scenario:", scenario)
print("Messages:", TOTAL_MESSAGES)
print("Time:", round(duration,2))
print("Throughput:", round(throughput,2),"msg/sec")

connection.close()

with open("benchmark_results.csv","a",newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        scenario,
        TOTAL_MESSAGES,
        round(duration,2),
        round(throughput,2)
    ])