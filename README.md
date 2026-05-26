# Kafka Demo

Python-based Kafka producer and consumer applications demonstrating both single-node and 3-node cluster configurations.

## Prerequisites

- Python 3.x
- Apache Kafka (installed via Homebrew)

## Setup

**Install dependencies**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Option 1: Single Node Setup (Simple)

### Start Kafka
```bash
brew services start kafka
```

### Run Applications

**Terminal 1: Consumer**
```bash
source venv/bin/activate
python src/single_node/consumer.py
```

**Terminal 2: Producer**
```bash
source venv/bin/activate
python src/single_node/producer.py
```

- Producer sends to `demo-topic` on `localhost:9092`
- Single partition, no replication

### Stop Kafka
```bash
brew services stop kafka
```

## Option 2: 3-Node Cluster (Production-like)

### Start Cluster
```bash
./kafka-cluster/start-cluster.sh
```

This starts 3 Kafka nodes on ports 19092, 29092, and 39092.

### Run Applications

**Terminal 1: Consumer**
```bash
source venv/bin/activate
python src/cluster/consumer.py
```

**Terminal 2: Producer**
```bash
source venv/bin/activate
python src/cluster/producer.py
```

- Producer sends to `cluster-demo-topic`
- 3 partitions with replication factor 3
- Messages distributed across all nodes
- High availability and fault tolerance

### Stop Cluster
```bash
./kafka-cluster/stop-cluster.sh
```

## Data Storage Locations

**Single Node**: `/opt/homebrew/var/lib/kraft-combined-logs/demo-topic-0/`

**Cluster**:
- Node 1: `kafka-cluster/data/node-1/`
- Node 2: `kafka-cluster/data/node-2/`
- Node 3: `kafka-cluster/data/node-3/`

## Project Structure

```
.
├── src/                    # Source code root
│   ├── single_node/        # Single-node applications
│   │   ├── producer.py     # Single-node producer
│   │   └── consumer.py     # Single-node consumer
│   └── cluster/            # Cluster applications
│       ├── producer.py     # Cluster producer
│       └── consumer.py     # Cluster consumer
├── kafka-cluster/          # 3-node cluster setup
│   ├── config/             # Node configurations
│   ├── data/               # Partition data
│   ├── logs/               # Node logs
│   ├── start-cluster.sh    # Start cluster
│   ├── stop-cluster.sh     # Stop cluster
│   └── README.md           # Cluster documentation
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Cluster Benefits

- **High Availability**: Survives single node failures
- **Load Distribution**: Messages spread across 3 partitions
- **Data Replication**: Each message replicated 3 times
- **Parallel Processing**: Multiple consumers per partition

See `kafka-cluster/README.md` for detailed cluster documentation.

## Troubleshooting

**Single Node**:
1. Check status: `brew services list | grep kafka`
2. View logs: `tail -f /opt/homebrew/var/log/kafka/kafka-output.log`

**Cluster**:
1. Check processes: `ps aux | grep "kafka-cluster/config" | grep -v grep`
2. View logs: `tail -f kafka-cluster/logs/node-{1,2,3}.log`
