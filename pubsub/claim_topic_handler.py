import os
import json
from google.cloud import pubsub_v1
from backend_fastapi_mcp.claim_router import route_claim

SUBSCRIPTION = os.getenv("CLAIM_SUBSCRIPTION")  # e.g. "projects/.../subscriptions/..."
subscriber = pubsub_v1.SubscriberClient()

def callback(message):
    payload = json.loads(message.data.decode("utf-8"))
    result = route_claim(payload)  # sync call; wrap await if async
    print("Routed claim:", result)
    message.ack()

subscriber.subscribe(SUBSCRIPTION, callback=callback)
print("Listening on", SUBSCRIPTION)
# Keep the process alive
import time
while True:
    time.sleep(60)
