# 3-Node Kafka Cluster Setup

This directory contains configuration and scripts for running a 3-node Kafka cluster locally on different ports.

## Cluster Architecture

- **Node 1**: localhost:19092 (broker+controller)
- **Node 2**: localhost:29092 (broker+controller)
- **Node 3**: localhost:39092 (broker+controller)

All nodes run in KRaft mode (no ZooKeeper required).

## Configuration

Each node has its own:
- Configuration file: `config/server-{1,2,3}.properties`
- Data directory: `data/node-{1,2,3}/`
- Log file: `logs/node-{1,2,3}.log`

### Key Settings

- **Replication Factor**: 3 (all partitions replicated across all nodes)
- **Default Partitions**: 3 per topic
- **Min In-Sync Replicas**: 2 (requires 2 nodes to acknowledge writes)
- **Retention**: 7 days

## Usage

### Start the Cluster
```bash
./kafka-cluster/start-cluster.sh
```

This starts all 3 nodes and waits 15 seconds for initialization.

### Stop the Cluster
```bash
./kafka-cluster/stop-cluster.sh
```

This gracefully stops all nodes.

### View Logs
```bash
# Real-time logs for each node
tail -f kafka-cluster/logs/node-1.log
tail -f kafka-cluster/logs/node-2.log
tail -f kafka-cluster/logs/node-3.log
```

## Testing with Producer/Consumer

### Run Consumer (in one terminal)
```bash
source venv/bin/activate
python src/cluster/consumer.py
```

### Run Producer (in another terminal)
```bash
source venv/bin/activate
python src/cluster/producer.py
```

## Data Storage

Partition data is distributed across nodes:
- Node 1: `kafka-cluster/data/node-1/`
- Node 2: `kafka-cluster/data/node-2/`
- Node 3: `kafka-cluster/data/node-3/`

Example distribution for `cluster-demo-topic`:
- Partition 0: Node 2 (leader) + replicas on Node 1, Node 3
- Partition 1: Node 3 (leader) + replicas on Node 1, Node 2
- Partition 2: Node 1 (leader) + replicas on Node 2, Node 3

## Cluster Benefits

1. **High Availability**: If one node fails, the other two continue serving
2. **Load Distribution**: Messages distributed across 3 partitions
3. **Data Replication**: Each message stored on all 3 nodes
4. **Parallel Processing**: Consumers can read from multiple partitions simultaneously

## Troubleshooting

### Check if cluster is running
```bash
ps aux | grep "kafka-cluster/config" | grep -v grep
```

### Check logs for errors
```bash
grep ERROR kafka-cluster/logs/*.log
```

### Clean restart (deletes all data)
```bash
./kafka-cluster/stop-cluster.sh
rm -rf kafka-cluster/data/node-*
export JAVA_HOME=/opt/homebrew/Cellar/openjdk/26.0.1/libexec/openjdk.jdk/Contents/Home
kafka-storage format -t $(kafka-storage random-uuid) -c kafka-cluster/config/server-1.properties
kafka-storage format -t $(kafka-storage random-uuid) -c kafka-cluster/config/server-2.properties
kafka-storage format -t $(kafka-storage random-uuid) -c kafka-cluster/config/server-3.properties
./kafka-cluster/start-cluster.sh
```

## Port Reference

| Component | Node 1 | Node 2 | Node 3 |
|-----------|--------|--------|--------|
| Broker    | 19092  | 29092  | 39092  |
| Controller| 19093  | 29093  | 39093  |
