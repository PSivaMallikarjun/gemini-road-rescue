import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_scheduler_agent():
    assistant = AssistantAgent(
        name="SchedulerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="SchedulerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage scheduled tasks.")
    return assistant, user

def schedule_task(task_name: str, schedule_time: str):
    assistant, user = create_scheduler_agent()
    prompt = f"Task: schedule '{task_name}' at {schedule_time}"
    return user.send(prompt)
