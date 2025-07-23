import os
# Update the import path if necessary, or install the correct package.
# Example if these classes are in autogen.agents:
# from autogen.agents import AssistantAgent, UserProxyAgent

from autogen import AssistantAgent, UserProxyAgent
from firebase_admin import credentials, firestore, initialize_app

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_policy_engine_agent():
    assistant = AssistantAgent(
        name="PolicyEngineAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="PolicyEngineUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Adjust decision thresholds based on reward model feedback.")
    return assistant, user

def update_agent_policies(feedback_summary):
    assistant, user = create_policy_engine_agent()
    prompt = f"Task: update policy thresholds based on feedback: {feedback_summary}"
    return user.send(prompt, recipient=assistant)
