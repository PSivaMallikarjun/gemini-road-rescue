import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_session_manager_agent():
    assistant = AssistantAgent(
        name="SessionManagerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="SessionManagerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage user sessions and timeouts.")
    return assistant, user

def manage_session(user_id: str, action: str):
    assistant, user = create_session_manager_agent()
    prompt = f"Task: {action} session for user '{user_id}'"
    return user.send(prompt)
