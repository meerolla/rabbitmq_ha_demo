import subprocess
import time
import csv
import os

print("Preparing results file")

with open("benchmark_results.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["scenario","messages","duration_sec","throughput_msg_sec"])

print("\n--- SINGLE NODE TEST ---")

subprocess.run([
    "python",
    "benchmark_producer.py",
    "localhost",
    "5673",
    "single_node"
])

time.sleep(3)

print("\n--- HA CLUSTER TEST ---")

subprocess.run([
    "python",
    "benchmark_producer.py",
    "localhost",
    "5673",
    "ha_cluster"
])

print("\nBenchmark finished")
print("Results saved to benchmark_results.csv")