#!/usr/bin/env python3
"""
Kafka Producer for 3-node cluster - Sends messages to a Kafka topic
"""
from kafka import KafkaProducer
import json
import time
from datetime import datetime

def create_producer():
    """Create and return a Kafka producer instance connected to the cluster"""
    return KafkaProducer(
        bootstrap_servers=['localhost:19092', 'localhost:29092', 'localhost:39092'],
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        key_serializer=lambda k: k.encode('utf-8') if k else None,
        acks='all',  # Wait for all replicas to acknowledge
        retries=3
    )

def send_messages(producer, topic='cluster-demo-topic', num_messages=10):
    """Send messages to the specified Kafka topic"""
    print(f"Starting to send {num_messages} messages to topic '{topic}'...")
    print(f"Connected to 3-node cluster")

    for i in range(num_messages):
        message = {
            'message_id': i,
            'timestamp': datetime.now().isoformat(),
            'content': f'This is message number {i} from the cluster',
            'status': 'sent',
            'cluster': '3-node'
        }

        try:
            # Send message to topic
            future = producer.send(topic, key=f'key-{i}', value=message)
            # Wait for acknowledgment
            record_metadata = future.get(timeout=10)

            print(f"✓ Sent message {i}: {message['content']}")
            print(f"  → Topic: {record_metadata.topic}")
            print(f"  → Partition: {record_metadata.partition}")
            print(f"  → Offset: {record_metadata.offset}")

            time.sleep(1)  # Wait 1 second between messages

        except Exception as e:
            print(f"✗ Error sending message {i}: {e}")

    print(f"\nFinished sending {num_messages} messages!")

def main():
    """Main function to run the producer"""
    try:
        producer = create_producer()
        print("Kafka Cluster Producer started successfully!")
        print("Connected to: localhost:19092, localhost:29092, localhost:39092")
        print("=" * 60)

        send_messages(producer, topic='cluster-demo-topic', num_messages=10)

        # Ensure all messages are sent
        producer.flush()
        print("\nAll messages flushed to Kafka cluster.")

    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure the Kafka cluster is running")
        print("Start cluster with: ./kafka-cluster/start-cluster.sh")

    finally:
        if 'producer' in locals():
            producer.close()
            print("Producer closed.")

if __name__ == "__main__":
    main()
