from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import EMERGENCY_ALERT_PROMPT
from notify.firebase_notify import send_notification

def create_emergency_alert_agent():
    assistant = AssistantAgent(
        name="EmergencyAlertAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="AlertUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Generate emergency alert to user and services.")
    return assistant, user

def send_emergency_alert(patient_id, details):
    assistant, user = create_emergency_alert_agent()
    prompt = EMERGENCY_ALERT_PROMPT.format(patient_id=patient_id, details=details)
    alert_msg = user.send(prompt)
    # Also push via FCM
    send_notification(token=patient_id, title="Emergency Alert", body=str(alert_msg))
    return alert_msg
