import os
from autogen import AssistantAgent, UserProxyAgent
from google.cloud import vision

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_routing_agent():
    assistant = AssistantAgent(
        name="RoutingAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="RoutingUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Route this claim to the correct domain agent.")
    return assistant, user

async def route_claim(payload: dict):
    """
    1. (Optional) Run Vision AI label detection for media URIs
    2. Invoke the RoutingAgent to select the correct sub-agent
    3. Return the chosen agent and any initial instruction
    """
    # If media, run label detection
    labels = []
    uri = payload.get("gcs_uri")
    if uri and uri.lower().endswith((".jpg", ".png", ".mp4")):
        client = vision.ImageAnnotatorClient()
        response = client.label_detection(image={"source": {"image_uri": uri}}) # type: ignore
        labels = [lbl.description for lbl in response.label_annotations]

    assistant, user = create_routing_agent()
    prompt = {
        "labels": labels,
        "metadata": payload.get("metadata", {})
    }
    response = user.send(str(prompt), recipient=assistant)
    return {"routing_decision": str(response)}
