import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_usage_analytics_agent():
    assistant = AssistantAgent(
        name="UsageAnalyticsAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="AnalyticsUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Generate usage analytics summary.")
    return assistant, user

def analyze_usage(metrics: dict):
    assistant, user = create_usage_analytics_agent()
    prompt = f"Task: summarize usage metrics: {metrics}"
    return user.send(prompt)
