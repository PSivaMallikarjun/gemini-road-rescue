import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_cleanup_agent():
    assistant = AssistantAgent(
        name="CleanupAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="CleanupUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Perform cleanup of temporary resources.")
    return assistant, user

def cleanup_resources(resource_ids: list):
    assistant, user = create_cleanup_agent()
    prompt = f"Task: cleanup resources {resource_ids}"
    return user.send(prompt)
