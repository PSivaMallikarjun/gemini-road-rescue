import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_cache_manager_agent():
    assistant = AssistantAgent(
        name="CacheManagerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="CacheManagerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage cache entries.")
    return assistant, user

def invalidate_cache(key: str):
    assistant, user = create_cache_manager_agent()
    prompt = f"Task: invalidate cache for key '{key}'"
    return user.send(prompt)
