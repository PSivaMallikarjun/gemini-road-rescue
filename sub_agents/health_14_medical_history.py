from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import MEDICAL_HISTORY_PROMPT
from utils.patient_utils import get_medical_history

def create_medical_history_agent():
    assistant = AssistantAgent(
        name="MedicalHistoryAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="HistoryUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Retrieve patient medical history.")
    return assistant, user

def retrieve_medical_history(patient_id):
    history = get_medical_history(patient_id)
    assistant, user = create_medical_history_agent()
    prompt = MEDICAL_HISTORY_PROMPT.format(patient_id=patient_id, history=history)
    return user.send(prompt)
