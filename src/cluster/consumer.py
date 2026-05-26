#!/usr/bin/env python3
"""
Kafka Consumer for 3-node cluster - Consumes messages from a Kafka topic
"""
from kafka import KafkaConsumer
import json
import signal
import sys

# Flag to handle graceful shutdown
running = True

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    global running
    print("\n\nShutting down consumer...")
    running = False

def create_consumer(topic='cluster-demo-topic', group_id='cluster-demo-group'):
    """Create and return a Kafka consumer instance connected to the cluster"""
    return KafkaConsumer(
        topic,
        bootstrap_servers=['localhost:19092', 'localhost:29092', 'localhost:39092'],
        auto_offset_reset='earliest',  # Start from beginning if no offset exists
        enable_auto_commit=True,
        group_id=group_id,
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        key_deserializer=lambda k: k.decode('utf-8') if k else None
    )

def consume_messages(consumer):
    """Consume and process messages from the topic"""
    print("Waiting for messages... (Press Ctrl+C to stop)\n")
    print("=" * 60)

    message_count = 0

    try:
        for message in consumer:
            if not running:
                break

            message_count += 1

            print(f"\n✓ Received message #{message_count}")
            print(f"  → Topic: {message.topic}")
            print(f"  → Partition: {message.partition}")
            print(f"  → Offset: {message.offset}")
            print(f"  → Key: {message.key}")
            print(f"  → Value: {message.value}")
            print(f"  → Timestamp: {message.timestamp}")
            print("-" * 60)

    except KeyboardInterrupt:
        print("\n\nInterrupted by user")

    finally:
        print(f"\n\nTotal messages consumed: {message_count}")

def main():
    """Main function to run the consumer"""
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)

    try:
        consumer = create_consumer(topic='cluster-demo-topic', group_id='cluster-demo-group')
        print("Kafka Cluster Consumer started successfully!")
        print("Connected to: localhost:19092, localhost:29092, localhost:39092")
        print(f"Subscribed to topic: cluster-demo-topic")
        print(f"Consumer group: cluster-demo-group")
        print("=" * 60)

        consume_messages(consumer)

    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure the Kafka cluster is running")
        print("Start cluster with: ./kafka-cluster/start-cluster.sh")
        sys.exit(1)

    finally:
        if 'consumer' in locals():
            consumer.close()
            print("Consumer closed.")

if __name__ == "__main__":
    main()
