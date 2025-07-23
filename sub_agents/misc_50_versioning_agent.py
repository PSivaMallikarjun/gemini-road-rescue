import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_versioning_agent():
    assistant = AssistantAgent(
        name="VersioningAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="VersioningUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage version control metadata.")
    return assistant, user

def get_version_info(component_name: str):
    assistant, user = create_versioning_agent()
    prompt = f"Task: retrieve version info for component '{component_name}'"
    return user.send(prompt)
