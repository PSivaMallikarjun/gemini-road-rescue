import os
from google.cloud import vision
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def detect_labels(image_uri: str):
    """Use Vision API to detect labels in an image."""
    client = vision.ImageAnnotatorClient()
    response = client.label_detection({"source": {"image_uri": image_uri}})
    return [lbl.description for lbl in response.label_annotations]

def extract_insights(image_uri: str):
    """LLM refine raw labels into incident insights."""
    labels = detect_labels(image_uri)
    assistant = AssistantAgent(
        name="VisionInsightsAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="VisionUser", code_execution_config=False)
    prompt = f"Raw labels: {labels}\nSummarize potential incident type and severity."
    response = user.send(prompt)
    return {"labels": labels, "insights": str(response)}
