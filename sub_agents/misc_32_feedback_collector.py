import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_feedback_collector_agent():
    assistant = AssistantAgent(
        name="FeedbackCollectorAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="FeedbackCollectorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Collect and summarize user feedback.")
    return assistant, user

def collect_feedback(feedback_entries: list):
    assistant, user = create_feedback_collector_agent()
    prompt = f"Task: summarize the following feedback entries: {feedback_entries}"
    return user.send(prompt)
