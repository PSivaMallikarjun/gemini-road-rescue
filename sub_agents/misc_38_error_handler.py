import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_error_handler_agent():
    assistant = AssistantAgent(
        name="ErrorHandlerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="ErrorHandlerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Analyze and suggest recovery from error.")
    return assistant, user

def handle_error(error_log: str):
    assistant, user = create_error_handler_agent()
    prompt = f"Task: recover from error: {error_log}"
    return user.send(prompt)
