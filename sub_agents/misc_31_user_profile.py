import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_user_profile_agent():
    assistant = AssistantAgent(
        name="UserProfileAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="UserProfileUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Retrieve or update user profile information.")
    return assistant, user

def user_profile(user_id: str):
    assistant, user = create_user_profile_agent()
    prompt = f"Task: fetch profile for user ID = {user_id}"
    return user.send(prompt)
