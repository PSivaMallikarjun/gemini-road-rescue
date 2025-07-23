import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_message_router_agent():
    assistant = AssistantAgent(
        name="MessageRouterAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="MessageRouterUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Route messages to appropriate services.")
    return assistant, user

def route_message(message: dict):
    assistant, user = create_message_router_agent()
    prompt = f"Task: route this message {message}"
    return user.send(prompt)
