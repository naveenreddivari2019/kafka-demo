# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python-based Kafka producer and consumer demo application demonstrating basic Kafka messaging patterns.

## Technology Stack

- **Language**: Python 3.x
- **Kafka Library**: kafka-python 2.3.1
- **Message Broker**: Apache Kafka (installed via Homebrew)
- **Message Format**: JSON

## Project Structure

- `producer.py` - Kafka producer that sends JSON messages to demo-topic
- `consumer.py` - Kafka consumer that reads messages from demo-topic
- `requirements.txt` - Python dependencies
- `run_demo.sh` - Helper script to run the demo
- `venv/` - Python virtual environment (gitignored)

## Common Commands

### Start/Stop Kafka
```bash
brew services start kafka
brew services stop kafka
brew services list | grep kafka  # Check status
```

### Python Environment
```bash
python3 -m venv venv             # Create virtual environment
source venv/bin/activate         # Activate environment
pip install -r requirements.txt  # Install dependencies
```

### Run Applications
```bash
# Terminal 1 - Run consumer (waits for messages)
source venv/bin/activate
python consumer.py

# Terminal 2 - Run producer (sends messages)
source venv/bin/activate
python producer.py
```

## Application Details

### Producer
- Connects to localhost:9092
- Sends 10 JSON messages with ID, timestamp, content, status
- 1-second delay between messages
- Messages are keyed for partitioning

### Consumer
- Subscribes to demo-topic with group ID 'demo-group'
- Reads from earliest offset (gets all messages from beginning)
- Auto-commits offsets
- Displays full message metadata (topic, partition, offset, key, value, timestamp)
- Graceful shutdown with Ctrl+C

## Kafka Configuration

- **Bootstrap Server**: localhost:9092
- **Topic**: demo-topic (auto-created on first use)
- **Consumer Group**: demo-group
- **Serialization**: JSON (UTF-8 encoded)
