import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_notification_agent():
    assistant = AssistantAgent(
        name="NotificationAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="NotificationUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Compose a notification message.")
    return assistant, user

def compose_notification(event_type: str, details: dict):
    assistant, user = create_notification_agent()
    prompt = f"Task: create a push notification for event '{event_type}' with details {details}"
    return user.send(prompt)
