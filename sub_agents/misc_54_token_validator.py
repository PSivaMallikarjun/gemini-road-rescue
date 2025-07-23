import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_token_validator_agent():
    assistant = AssistantAgent(
        name="TokenValidatorAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="TokenValidatorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Validate authentication tokens.")
    return assistant, user

def validate_token(token: str):
    assistant, user = create_token_validator_agent()
    prompt = f"Task: validate token '{token}'"
    return user.send(prompt)
