import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_health_check_agent():
    assistant = AssistantAgent(
        name="HealthCheckAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="HealthCheckUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Perform system health check.")
    return assistant, user

def perform_health_check():
    assistant, user = create_health_check_agent()
    prompt = "Task: run full system health diagnostics"
    return user.send(prompt)
