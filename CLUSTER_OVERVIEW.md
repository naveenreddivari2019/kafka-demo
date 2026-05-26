# Kafka 3-Node Cluster Overview

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    3-Node Kafka Cluster                     │
└─────────────────────────────────────────────────────────────┘

┌──────────────┐        ┌──────────────┐        ┌──────────────┐
│   Node 1     │        │   Node 2     │        │   Node 3     │
│              │        │              │        │              │
│ Broker:19092 │◄──────►│ Broker:29092 │◄──────►│ Broker:39092 │
│ Ctrl:  19093 │        │ Ctrl:  29093 │        │ Ctrl:  39093 │
│              │        │              │        │              │
│  node.id=1   │        │  node.id=2   │        │  node.id=3   │
└──────────────┘        └──────────────┘        └──────────────┘
       │                       │                       │
       └───────────────────────┴───────────────────────┘
                               │
                    ┌──────────▼──────────┐
                    │  cluster-demo-topic │
                    │   3 Partitions      │
                    │  Replication: 3     │
                    └─────────────────────┘
```

## Partition Distribution

```
Partition 0 (Leader: Node 2)
├── Node 2: kafka-cluster/data/node-2/cluster-demo-topic-0/ (LEADER)
├── Node 1: Replica
└── Node 3: Replica

Partition 1 (Leader: Node 3)
├── Node 3: kafka-cluster/data/node-3/cluster-demo-topic-1/ (LEADER)
├── Node 1: Replica
└── Node 2: Replica

Partition 2 (Leader: Node 1)
├── Node 1: kafka-cluster/data/node-1/cluster-demo-topic-2/ (LEADER)
├── Node 2: Replica
└── Node 3: Replica
```

## Message Flow

```
Producer (src/cluster/producer.py)
    │
    ├─ Connects to: localhost:19092, localhost:29092, localhost:39092
    │
    ├─ Sends Message (key-0)
    │   └─► Hashed to Partition 1 → Node 3 (leader)
    │       └─► Replicated to Node 1, Node 2
    │
    ├─ Sends Message (key-1)
    │   └─► Hashed to Partition 0 → Node 2 (leader)
    │       └─► Replicated to Node 1, Node 3
    │
    └─ Sends Message (key-2)
        └─► Hashed to Partition 2 → Node 1 (leader)
            └─► Replicated to Node 2, Node 3

Consumer (src/cluster/consumer.py)
    │
    ├─ Connects to: localhost:19092, localhost:29092, localhost:39092
    │
    ├─ Subscribes to: cluster-demo-topic
    │
    └─ Reads from all partitions (0, 1, 2) in parallel
```

## Configuration Highlights

| Setting | Value | Purpose |
|---------|-------|---------|
| `num.partitions` | 3 | Parallel processing across 3 partitions |
| `offsets.topic.replication.factor` | 3 | Consumer offset replication |
| `transaction.state.log.replication.factor` | 3 | Transaction log replication |
| `transaction.state.log.min.isr` | 2 | Minimum in-sync replicas |
| `log.retention.hours` | 168 | Keep messages for 7 days |
| `controller.quorum.voters` | 1@localhost:19093,<br>2@localhost:29093,<br>3@localhost:39093 | KRaft quorum |

## Fault Tolerance Scenarios

### Scenario 1: Node 1 Fails
- ✅ Partitions 0 and 1 continue (leaders on Node 2, Node 3)
- ✅ Partition 2 leader re-elected to Node 2 or Node 3
- ✅ Cluster remains operational with 2 nodes

### Scenario 2: Node 2 Fails
- ✅ Partitions 1 and 2 continue (leaders on Node 3, Node 1)
- ✅ Partition 0 leader re-elected to Node 1 or Node 3
- ✅ Cluster remains operational with 2 nodes

### Scenario 3: Two Nodes Fail
- ⚠️ Cluster loses quorum (need 2/3 for KRaft)
- ❌ Writes will fail (min.isr=2 cannot be satisfied)
- 🔄 Restoring any failed node brings cluster back online

## Performance Characteristics

**Throughput**: 
- 3x parallelism with 3 partitions
- Producers can write to all 3 nodes simultaneously

**Latency**:
- `acks=all` waits for all 3 replicas (safer but slower)
- `acks=1` waits for leader only (faster but less safe)

**Storage**:
- Each message stored 3 times (3x storage usage)
- Trade-off between availability and disk space

## Monitoring Commands

```bash
# Check cluster status
ps aux | grep "kafka-cluster/config" | grep -v grep

# View real-time logs
tail -f kafka-cluster/logs/node-1.log
tail -f kafka-cluster/logs/node-2.log
tail -f kafka-cluster/logs/node-3.log

# Check partition distribution
ls -la kafka-cluster/data/node-*/cluster-demo-topic-*/

# View message data (hex dump)
hexdump -C kafka-cluster/data/node-1/cluster-demo-topic-2/00000000000000000000.log | head -50
```

## Quick Start

```bash
# Start cluster
./kafka-cluster/start-cluster.sh

# Terminal 1: Start consumer
source venv/bin/activate && python src/cluster/consumer.py

# Terminal 2: Send messages
source venv/bin/activate && python src/cluster/producer.py

# Stop cluster
./kafka-cluster/stop-cluster.sh
```

## Key Differences: Single Node vs Cluster

| Feature | Single Node | 3-Node Cluster |
|---------|-------------|----------------|
| Port | 9092 | 19092, 29092, 39092 |
| Partitions | 1 | 3 |
| Replication | 1 | 3 |
| Fault Tolerance | None | Survives 1 node failure |
| Throughput | Limited | 3x higher |
| Storage | 1x | 3x |
| Use Case | Development | Production-like testing |
