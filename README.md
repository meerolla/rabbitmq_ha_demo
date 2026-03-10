# RabbitMQ High Availability Demo (Non‑HA vs HA)

This repository demonstrates the difference between a **single-node
RabbitMQ deployment** and a **high availability RabbitMQ cluster** using
**quorum queues**.

The project also includes a **performance benchmark** comparing
throughput between:

-   Non‑HA (single node)
-   HA cluster (replicated quorum queue)

This illustrates the **trade‑off between reliability and performance**
in distributed systems.

------------------------------------------------------------------------

# Architecture

## Non‑HA (Single Node)

Producer → RabbitMQ Node → Queue → Consumer

If the node crashes:

-   queue becomes unavailable
-   producer / consumer connections fail
-   message processing stops

------------------------------------------------------------------------

## HA Cluster (3 Nodes)

Producer → RabbitMQ Cluster → Quorum Queue → Consumer

Cluster nodes:

-   rabbit1
-   rabbit2
-   rabbit3

If a node crashes:

-   cluster elects a new leader
-   messages remain available
-   producer / consumer reconnect to another node
-   processing continues

------------------------------------------------------------------------

# Features

This project demonstrates:

-   RabbitMQ clustering
-   quorum queues
-   node failure simulation
-   client reconnection logic
-   performance benchmarking
-   HA vs non‑HA throughput comparison

------------------------------------------------------------------------

# Project Structure

rabbitmq-ha-demo/

docker-compose-single.yml\
docker-compose-cluster.yml

join_nodes.sh\
kill_node.sh

producer.py\
consumer.py

benchmark_producer.py\
benchmark_runner.sh\
plot_results.py

benchmark_results.csv\
benchmark_graph.png

------------------------------------------------------------------------

# Prerequisites

Install:

Docker\
Python 3

Install dependencies:

pip install pika matplotlib

------------------------------------------------------------------------

# Ports

RabbitMQ AMQP → 5673\
RabbitMQ Management UI → 15673

Cluster nodes:

rabbit1 → 5673\
rabbit2 → 5674\
rabbit3 → 5675

Management UI:

http://localhost:15673

guest / guest

------------------------------------------------------------------------

# Demo 1 --- Non‑HA (Single Node)

Start RabbitMQ:

docker compose -f docker-compose-single.yml up -d

Start consumer:

python consumer.py

Start producer:

python producer.py

Simulate node failure:

docker stop rabbit_single

Result:

-   producer fails
-   consumer disconnects
-   message processing stops

------------------------------------------------------------------------

# Demo 2 --- HA Cluster

Start cluster:

docker compose -f docker-compose-cluster.yml up -d

Join nodes:

chmod +x join_nodes.sh\
./join_nodes.sh

Verify cluster:

docker exec rabbit1 rabbitmqctl cluster_status

Expected nodes:

rabbit@rabbit1\
rabbit@rabbit2\
rabbit@rabbit3

------------------------------------------------------------------------

# Run HA Demo

Start consumer:

python consumer.py

Start producer:

python producer.py

Simulate leader failure:

docker stop rabbit1

Expected behavior:

Connection lost\
Trying localhost:5674\
Connected to localhost:5674\
received: message 12001

------------------------------------------------------------------------

# Performance Benchmark

Run automated benchmark:

chmod +x benchmark_runner.sh ./benchmark_runner.sh

Results saved to:

benchmark_results.csv

Example result:

scenario,messages,duration_sec,throughput_msg_sec
single_node,200000,5.08,39403.42 ha_cluster,200000,8.45,23678.75

  Scenario      Throughput
  ------------- ---------------
  Single node   \~39k msg/sec
  HA cluster    \~23k msg/sec

------------------------------------------------------------------------

# Generate Benchmark Graph

python plot_results.py

Output:

benchmark_graph.png

------------------------------------------------------------------------

# Key Concepts

High Availability -- cluster survives node failure\
Leader Election -- automatic leader selection\
Message Replication -- quorum queue replication\
Client Resilience -- reconnect to healthy nodes\
Distributed System Trade‑off -- reliability vs performance

------------------------------------------------------------------------

# Why This Demo Matters

In real production systems:

-   single-node brokers create **single points of failure**
-   distributed clusters provide **fault tolerance**
-   replication introduces **performance overhead**
