import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_lifecycle_manager_agent():
    assistant = AssistantAgent(
        name="LifecycleManagerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="LifecycleManagerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage service lifecycle events.")
    return assistant, user

def handle_lifecycle_event(event_type: str, details: dict):
    assistant, user = create_lifecycle_manager_agent()
    prompt = f"Task: handle lifecycle event '{event_type}' with details {details}"
    return user.send(prompt)
