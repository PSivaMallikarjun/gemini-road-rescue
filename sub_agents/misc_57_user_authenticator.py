import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_user_authenticator_agent():
    assistant = AssistantAgent(
        name="UserAuthenticatorAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="UserAuthenticatorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Authenticate user credentials.")
    return assistant, user

def authenticate_user(username: str, password: str):
    assistant, user = create_user_authenticator_agent()
    prompt = f"Task: authenticate user '{username}' with given credentials"
    return user.send(prompt)
