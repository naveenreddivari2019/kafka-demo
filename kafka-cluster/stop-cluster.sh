#!/bin/bash
# Stop 3-node Kafka cluster

echo "Stopping 3-node Kafka cluster..."
echo "================================="

# Stop nodes if PID files exist
if [ -f kafka-cluster/node-1.pid ]; then
    NODE1_PID=$(cat kafka-cluster/node-1.pid)
    echo "Stopping Node 1 (PID: $NODE1_PID)..."
    kill $NODE1_PID 2>/dev/null || echo "Node 1 already stopped"
    rm kafka-cluster/node-1.pid
fi

if [ -f kafka-cluster/node-2.pid ]; then
    NODE2_PID=$(cat kafka-cluster/node-2.pid)
    echo "Stopping Node 2 (PID: $NODE2_PID)..."
    kill $NODE2_PID 2>/dev/null || echo "Node 2 already stopped"
    rm kafka-cluster/node-2.pid
fi

if [ -f kafka-cluster/node-3.pid ]; then
    NODE3_PID=$(cat kafka-cluster/node-3.pid)
    echo "Stopping Node 3 (PID: $NODE3_PID)..."
    kill $NODE3_PID 2>/dev/null || echo "Node 3 already stopped"
    rm kafka-cluster/node-3.pid
fi

echo ""
echo "Waiting for processes to terminate..."
sleep 3

# Force kill if still running
pkill -f "kafka-cluster/config/server-" 2>/dev/null

echo "✓ Cluster stopped!"
