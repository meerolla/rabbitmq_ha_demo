#!/bin/bash

echo "Cleaning old containers"
docker stop rabbit1 rabbit2 rabbit3 rabbit_single 2>/dev/null
docker rm rabbit1 rabbit2 rabbit3 rabbit_single 2>/dev/null

echo "Clearing previous results"
rm -f benchmark_results.csv

############################################
echo ""
echo "=============================="
echo " SINGLE NODE BENCHMARK "
echo "=============================="

docker compose -f docker-compose-single.yml up -d

echo "Waiting for RabbitMQ to start..."
sleep 15

python benchmark_producer.py localhost 5673 single_node

docker compose -f docker-compose-single.yml down

############################################
echo ""
echo "=============================="
echo " CLUSTER BENCHMARK "
echo "=============================="

docker compose -f docker-compose-cluster.yml up -d

echo "Waiting for cluster nodes..."
sleep 15

./join_nodes.sh

sleep 8


python benchmark_producer.py localhost 5673 ha_cluster

docker compose -f docker-compose-cluster.yml down

echo ""
echo "Benchmark complete"