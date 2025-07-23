import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_response_formatter_agent():
    assistant = AssistantAgent(
        name="ResponseFormatterAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="ResponseFormatterUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Format response for client consumption.")
    return assistant, user

def format_response(data: dict):
    assistant, user = create_response_formatter_agent()
    prompt = f"Task: format the following data for response: {data}"
    return user.send(prompt)
