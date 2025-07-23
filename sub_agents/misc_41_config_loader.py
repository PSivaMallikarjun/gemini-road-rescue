import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_config_loader_agent():
    assistant = AssistantAgent(
        name="ConfigLoaderAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="ConfigLoaderUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Load configuration values.")
    return assistant, user

def load_config(key: str):
    assistant, user = create_config_loader_agent()
    prompt = f"Task: fetch configuration value for key '{key}'"
    return user.send(prompt)
