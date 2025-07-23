import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_request_validator_agent():
    assistant = AssistantAgent(
        name="RequestValidatorAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="RequestValidatorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Validate incoming API requests.")
    return assistant, user

def validate_request(request_data: dict):
    assistant, user = create_request_validator_agent()
    prompt = f"Task: validate request {request_data}"
    return user.send(prompt)
