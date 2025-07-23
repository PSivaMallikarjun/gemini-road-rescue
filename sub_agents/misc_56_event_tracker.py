import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_event_tracker_agent():
    assistant = AssistantAgent(
        name="EventTrackerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="EventTrackerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Track and categorize system events.")
    return assistant, user

def track_event(event: dict):
    assistant, user = create_event_tracker_agent()
    prompt = f"Task: track event {event}"
    return user.send(prompt)
