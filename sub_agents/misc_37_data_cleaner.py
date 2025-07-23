import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_data_cleaner_agent():
    assistant = AssistantAgent(
        name="DataCleanerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="DataCleanerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Suggest data cleaning steps.")
    return assistant, user

def clean_data(records: list):
    assistant, user = create_data_cleaner_agent()
    prompt = f"Task: clean the following raw records: {records}"
    return user.send(prompt)
