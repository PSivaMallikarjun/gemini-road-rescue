import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_security_monitor_agent():
    assistant = AssistantAgent(
        name="SecurityMonitorAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="SecurityMonitorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Analyze system logs for security anomalies.")
    return assistant, user

def monitor_security(logs: list):
    assistant, user = create_security_monitor_agent()
    prompt = f"Task: detect anomalies in security logs: {logs}"
    return user.send(prompt)
