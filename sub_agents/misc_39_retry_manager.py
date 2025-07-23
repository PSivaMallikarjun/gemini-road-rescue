import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_retry_manager_agent():
    assistant = AssistantAgent(
        name="RetryManagerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="RetryManagerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Plan retry strategy for failed tasks.")
    return assistant, user

def plan_retries(task_name: str, failure_reason: str):
    assistant, user = create_retry_manager_agent()
    prompt = f"Task: plan retries for '{task_name}' failure due to {failure_reason}"
    return user.send(prompt)
