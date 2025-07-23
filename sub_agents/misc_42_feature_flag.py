import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_feature_flag_agent():
    assistant = AssistantAgent(
        name="FeatureFlagAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="FeatureFlagUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage feature flags.")
    return assistant, user

def check_feature_flag(flag_name: str):
    assistant, user = create_feature_flag_agent()
    prompt = f"Task: is feature flag '{flag_name}' enabled?"
    return user.send(prompt)
