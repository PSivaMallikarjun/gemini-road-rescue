import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_throttling_agent():
    assistant = AssistantAgent(
        name="ThrottlingAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="ThrottlingUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Plan API request throttling policies.")
    return assistant, user

def plan_throttling(api_name: str, current_rate: int):
    assistant, user = create_throttling_agent()
    prompt = f"Task: throttle '{api_name}' if current rate {current_rate} exceeds threshold"
    return user.send(prompt)
