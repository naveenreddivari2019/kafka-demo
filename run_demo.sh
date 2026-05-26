#!/bin/bash
# Script to run Kafka demo

echo "Starting Kafka Demo"
echo "==================="

# Check if Kafka is running
if ! brew services list | grep -q "kafka.*started"; then
    echo "Starting Kafka service..."
    brew services start kafka
    echo "Waiting for Kafka to initialize (15 seconds)..."
    sleep 15
else
    echo "Kafka is already running"
fi

# Activate virtual environment
source venv/bin/activate

echo ""
echo "Instructions:"
echo "1. Open another terminal and run: ./venv/bin/python src/single_node/consumer.py"
echo "2. Then come back here and press Enter to run the producer"
echo ""
read -p "Press Enter when consumer is running in another terminal..."

echo ""
echo "Running producer..."
python src/single_node/producer.py

echo ""
echo "Demo completed! Check the consumer terminal for received messages."
echo ""
echo "To stop Kafka: brew services stop kafka"
