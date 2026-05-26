#!/usr/bin/env python3
"""
Kafka Producer - Sends messages to a Kafka topic
"""
from kafka import KafkaProducer
import json
import time
from datetime import datetime

def create_producer():
    """Create and return a Kafka producer instance"""
    return KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        key_serializer=lambda k: k.encode('utf-8') if k else None
    )

def send_messages(producer, topic='demo-topic', num_messages=10):
    """Send messages to the specified Kafka topic"""
    print(f"Starting to send {num_messages} messages to topic '{topic}'...")

    for i in range(num_messages):
        message = {
            'message_id': i,
            'timestamp': datetime.now().isoformat(),
            'content': f'This is message number {i}',
            'status': 'sent'
        }

        try:
            # Send message to topic
            future = producer.send(topic, key=f'key-{i}', value=message)
            # Wait for acknowledgment
            record_metadata = future.get(timeout=10)

            print(f"✓ Sent message {i}: {message['content']}")
            print(f"  → Topic: {record_metadata.topic}, Partition: {record_metadata.partition}, Offset: {record_metadata.offset}")

            time.sleep(1)  # Wait 1 second between messages

        except Exception as e:
            print(f"✗ Error sending message {i}: {e}")

    print(f"\nFinished sending {num_messages} messages!")

def main():
    """Main function to run the producer"""
    try:
        producer = create_producer()
        print("Kafka Producer started successfully!")
        print("=" * 60)

        send_messages(producer, topic='demo-topic', num_messages=10)

        # Ensure all messages are sent
        producer.flush()
        print("\nAll messages flushed to Kafka.")

    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure Kafka is running on localhost:9092")
        print("Start Kafka with: brew services start kafka")

    finally:
        if 'producer' in locals():
            producer.close()
            print("Producer closed.")

if __name__ == "__main__":
    main()
