from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import AMBULANCE_DISPATCH_PROMPT
from utils.location_utils import get_user_location

def create_ambulance_dispatch_agent():
    assistant = AssistantAgent(
        name="AmbulanceDispatchAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="AmbulanceUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Dispatch an ambulance to the patient.")
    return assistant, user

def dispatch_ambulance(patient_id):
    location = get_user_location(patient_id)
    assistant, user = create_ambulance_dispatch_agent()
    prompt = AMBULANCE_DISPATCH_PROMPT.format(patient_id=patient_id, location=location)
    return user.send(prompt)
