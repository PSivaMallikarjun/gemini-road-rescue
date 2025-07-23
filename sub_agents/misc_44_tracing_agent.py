import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_tracing_agent():
    assistant = AssistantAgent(
        name="TracingAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="TracingUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Trace request flows.")
    return assistant, user

def trace_request(trace_id: str):
    assistant, user = create_tracing_agent()
    prompt = f"Task: trace request with ID '{trace_id}' through the system"
    return user.send(prompt)
