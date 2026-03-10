import csv
import matplotlib.pyplot as plt

scenarios = []
throughputs = []

with open("benchmark_results.csv") as f:

    reader = csv.reader(f)

    header = next(reader)

    for row in reader:

        scenarios.append(row[0])
        throughputs.append(float(row[3]))

plt.figure(figsize=(8,5))

plt.bar(scenarios, throughputs)

plt.title("RabbitMQ Non-HA vs HA Throughput Benchmark")
plt.xlabel("Scenario")
plt.ylabel("Throughput (msg/sec)")

plt.savefig("benchmark_graph.png")

print("Graph saved as benchmark_graph.png")

plt.show()