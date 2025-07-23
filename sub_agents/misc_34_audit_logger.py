import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_audit_logger_agent():
    assistant = AssistantAgent(
        name="AuditLoggerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="AuditLoggerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Generate audit log entry.")
    return assistant, user

def log_audit(action: str, metadata: dict):
    assistant, user = create_audit_logger_agent()
    prompt = f"Task: log audit action '{action}' with metadata {metadata}"
    return user.send(prompt)
