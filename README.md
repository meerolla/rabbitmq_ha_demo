
# RabbitMQ High Availability Demo (Non-HA vs HA)

This project demonstrates the difference between **single-node RabbitMQ** and a **RabbitMQ cluster with high availability**.

The demo shows how **message processing behaves when a node fails**, and how **HA clusters allow applications to continue processing messages after failure**.

---

# Architecture

## Non-HA (Single Node)

Producer → RabbitMQ Node → Queue → Consumer

If the node crashes:

- queue becomes unavailable
- producer / consumer connections break
- message processing stops

---

## HA Cluster (3 Nodes)

Producer → RabbitMQ Cluster (rabbit1, rabbit2, rabbit3) → Quorum Queue → Consumer

If one node crashes:

- cluster elects a new leader
- messages remain available
- producer / consumer reconnect to another node
- processing continues

---

# Features

This demo illustrates:

- RabbitMQ clustering
- quorum queues
- node failure simulation
- client reconnection logic
- high availability message processing

---

# Project Structure

rabbitmq-ha-demo

- docker-compose-single.yml   → single node RabbitMQ
- docker-compose-cluster.yml  → 3 node RabbitMQ cluster
- join_nodes.sh               → join nodes into cluster
- kill_node.sh                → simulate node failure
- producer.py                 → message producer
- consumer.py                 → message consumer with reconnect
- README.md

---

# Prerequisites

Install:

Docker  
Python 3  
pika

Install Python dependency:

pip install pika

---

# Ports

This project intentionally uses different ports to avoid conflicts with other RabbitMQ demos.

RabbitMQ AMQP → 5673  
RabbitMQ Management UI → 15673

Additional cluster nodes:

rabbit2 → 5674  
rabbit3 → 5675

---

# Demo 1 — Non-HA (Single Node)

Start RabbitMQ:

docker compose -f docker-compose-single.yml up -d

Open management UI:

http://localhost:15673

Default credentials:

guest / guest

Start consumer:

python consumer.py

Start producer:

python producer.py

Now simulate node failure:

docker stop rabbit_single

Result:

- producer fails
- consumer connection closes
- message processing stops

---

# Demo 2 — HA Cluster

Start cluster:

docker compose -f docker-compose-cluster.yml up -d

Join nodes into cluster:

chmod +x join_nodes.sh  
./join_nodes.sh

Verify cluster:

docker exec rabbit1 rabbitmqctl cluster_status

Expected nodes:

rabbit@rabbit1  
rabbit@rabbit2  
rabbit@rabbit3

---

# Run HA Demo

Start consumer:

python consumer.py

Start producer:

python producer.py

Now simulate node failure:

docker stop rabbit1

Expected behavior:

- client detects connection loss
- reconnects to another node
- message processing continues

Example output:

Connection lost  
Trying localhost:5674  
Connected to localhost:5674  
received: message 12001  

---

# Key Concepts Demonstrated

High Availability — RabbitMQ cluster continues operating after node failure

Leader Election — Cluster automatically selects a new leader

Message Replication — Quorum queues replicate messages across nodes

Client Resilience — Applications reconnect to healthy nodes

---

# Why This Demo Matters

In production distributed systems:

- single-node message brokers create single points of failure
- RabbitMQ clusters provide fault tolerance
- clients must implement reconnection strategies

This demo provides a practical example of how high availability messaging systems behave during node failures.
