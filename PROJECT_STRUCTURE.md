# Project Structure

## Directory Layout

```
kafka-demo/
├── src/                              # Source code root
│   ├── __init__.py                   # Package marker
│   ├── single_node/                  # Single-node Kafka applications
│   │   ├── __init__.py
│   │   ├── producer.py               # Single-node producer (port 9092)
│   │   └── consumer.py               # Single-node consumer (port 9092)
│   └── cluster/                      # 3-node cluster applications
│       ├── __init__.py
│       ├── producer.py               # Cluster producer (ports 19092, 29092, 39092)
│       └── consumer.py               # Cluster consumer (ports 19092, 29092, 39092)
│
├── kafka-cluster/                    # 3-node cluster configuration
│   ├── config/
│   │   ├── server-1.properties       # Node 1 config (port 19092)
│   │   ├── server-2.properties       # Node 2 config (port 29092)
│   │   └── server-3.properties       # Node 3 config (port 39092)
│   ├── data/                         # Partition data storage
│   │   ├── node-1/                   # Node 1 data
│   │   │   └── cluster-demo-topic-2/ # Partition 2
│   │   ├── node-2/                   # Node 2 data
│   │   │   └── cluster-demo-topic-0/ # Partition 0
│   │   └── node-3/                   # Node 3 data
│   │       └── cluster-demo-topic-1/ # Partition 1
│   ├── logs/                         # Node logs
│   │   ├── node-1.log
│   │   ├── node-2.log
│   │   └── node-3.log
│   ├── start-cluster.sh              # Start 3-node cluster
│   ├── stop-cluster.sh               # Stop cluster
│   └── README.md                     # Cluster documentation
│
├── venv/                             # Python virtual environment
├── requirements.txt                  # Python dependencies
├── run_demo.sh                       # Single-node demo helper script
│
├── README.md                         # Main documentation
├── CLAUDE.md                         # Claude Code guidance
├── CLUSTER_OVERVIEW.md               # Cluster architecture details
└── PROJECT_STRUCTURE.md              # This file

```

## Running Applications

### Single-Node Setup

```bash
# Start Kafka
brew services start kafka

# Terminal 1: Consumer
source venv/bin/activate
python src/single_node/consumer.py

# Terminal 2: Producer
source venv/bin/activate
python src/single_node/producer.py
```

### 3-Node Cluster Setup

```bash
# Start cluster
./kafka-cluster/start-cluster.sh

# Terminal 1: Consumer
source venv/bin/activate
python src/cluster/consumer.py

# Terminal 2: Producer
source venv/bin/activate
python src/cluster/producer.py

# Stop cluster
./kafka-cluster/stop-cluster.sh
```

## Code Organization

### Single-Node Applications (`src/single_node/`)
- **Purpose**: Simple Kafka messaging demo
- **Broker**: localhost:9092 (via brew services)
- **Topic**: demo-topic
- **Partitions**: 1
- **Replication**: 1
- **Use Case**: Development, learning Kafka basics

### Cluster Applications (`src/cluster/`)
- **Purpose**: Production-like distributed setup
- **Brokers**: localhost:19092, localhost:29092, localhost:39092
- **Topic**: cluster-demo-topic
- **Partitions**: 3
- **Replication**: 3
- **Use Case**: Testing high availability, load distribution

## Physical Data Locations

### Single-Node
```
/opt/homebrew/var/lib/kraft-combined-logs/
└── demo-topic-0/
    └── 00000000000000000000.log
```

### Cluster
```
<project-root>/kafka-cluster/data/
├── node-1/cluster-demo-topic-2/00000000000000000000.log
├── node-2/cluster-demo-topic-0/00000000000000000000.log
└── node-3/cluster-demo-topic-1/00000000000000000000.log
```

## Configuration Files

| File | Purpose |
|------|---------|
| `requirements.txt` | Python dependencies (kafka-python) |
| `kafka-cluster/config/server-*.properties` | Kafka node configurations |
| `.gitignore` | Excludes venv/, logs/, data/ |

## Key Features

1. **Proper Package Structure**: All Python code under `src/`
2. **Clear Separation**: Single-node vs cluster implementations
3. **Portable**: Relative paths, works anywhere
4. **Professional**: Follows Python best practices
5. **Documented**: README files at each level

## Import Paths

When running scripts from project root:
```bash
python src/single_node/producer.py
python src/cluster/consumer.py
```

If you want to import between modules (future expansion):
```python
from src.single_node import producer
from src.cluster import consumer
```
