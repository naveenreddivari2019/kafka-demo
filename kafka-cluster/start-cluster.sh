#!/bin/bash
# Start 3-node Kafka cluster

export JAVA_HOME=/opt/homebrew/Cellar/openjdk/26.0.1/libexec/openjdk.jdk/Contents/Home

echo "Starting 3-node Kafka cluster..."
echo "================================="

# Create logs directory
mkdir -p kafka-cluster/logs

# Start Node 1
echo "Starting Node 1 (port 19092)..."
kafka-server-start kafka-cluster/config/server-1.properties > kafka-cluster/logs/node-1.log 2>&1 &
NODE1_PID=$!
echo "Node 1 PID: $NODE1_PID"

# Start Node 2
echo "Starting Node 2 (port 29092)..."
kafka-server-start kafka-cluster/config/server-2.properties > kafka-cluster/logs/node-2.log 2>&1 &
NODE2_PID=$!
echo "Node 2 PID: $NODE2_PID"

# Start Node 3
echo "Starting Node 3 (port 39092)..."
kafka-server-start kafka-cluster/config/server-3.properties > kafka-cluster/logs/node-3.log 2>&1 &
NODE3_PID=$!
echo "Node 3 PID: $NODE3_PID"

# Save PIDs to file
echo $NODE1_PID > kafka-cluster/node-1.pid
echo $NODE2_PID > kafka-cluster/node-2.pid
echo $NODE3_PID > kafka-cluster/node-3.pid

echo ""
echo "Cluster is starting up..."
echo "Waiting 15 seconds for nodes to initialize..."
sleep 15

echo ""
echo "✓ Cluster started!"
echo ""
echo "Cluster endpoints:"
echo "  Node 1: localhost:19092"
echo "  Node 2: localhost:29092"
echo "  Node 3: localhost:39092"
echo ""
echo "View logs:"
echo "  tail -f kafka-cluster/logs/node-1.log"
echo "  tail -f kafka-cluster/logs/node-2.log"
echo "  tail -f kafka-cluster/logs/node-3.log"
echo ""
echo "Stop cluster: ./kafka-cluster/stop-cluster.sh"
