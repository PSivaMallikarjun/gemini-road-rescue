import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_metrics_collector_agent():
    assistant = AssistantAgent(
        name="MetricsCollectorAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="MetricsCollectorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Collect system metrics.")
    return assistant, user

def collect_metrics(metric_names: list):
    assistant, user = create_metrics_collector_agent()
    prompt = f"Task: gather metrics for {metric_names}"
    return user.send(prompt)
