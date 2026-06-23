import json

from confluent_kafka import Producer


producer = Producer({
    "bootstrap.servers": "localhost:29092"
})



def delivery_report(err, msg):

    if err:

        print(f"Delivery failed: {err}")

    else:

        print(
            f"Delivered to {msg.topic()} "
            f"partition {msg.partition()} "
            f"offset {msg.offset()}"
        )

class KafkaProducer:

    @staticmethod
    async def publish(
        topic: str,
        event: dict
    ):

        producer.produce(
            topic,
            json.dumps(event).encode("utf-8"),
            callback=delivery_report
        )

        producer.flush()
        print("Event published")
