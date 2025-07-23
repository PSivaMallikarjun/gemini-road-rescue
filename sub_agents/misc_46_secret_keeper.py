import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_secret_keeper_agent():
    assistant = AssistantAgent(
        name="SecretKeeperAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="SecretKeeperUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Securely manage secrets.")
    return assistant, user

def retrieve_secret(secret_name: str):
    assistant, user = create_secret_keeper_agent()
    prompt = f"Task: retrieve secret value for '{secret_name}'"
    return user.send(prompt)
