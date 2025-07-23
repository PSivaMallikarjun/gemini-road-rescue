import os
import json
from typing import Optional
from google.cloud import pubsub_v1

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "")
TOPIC = os.getenv("CLAIM_PUBSUB_TOPIC", "claim-events")

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC)

async def publish_claim_event(gcs_uri: str, metadata: Optional[str] = None):
    """
    Publishes a JSON event to Pub/Sub when a new claim is submitted.
    """
    payload = {"gcs_uri": gcs_uri}
    if metadata:
        payload["metadata"] = metadata
    
    data = json.dumps(payload).encode("utf-8")
    future = publisher.publish(topic_path, data)
    return future.result()
