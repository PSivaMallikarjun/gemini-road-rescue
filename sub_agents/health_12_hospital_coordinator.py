from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import HOSPITAL_COORDINATOR_PROMPT
from utils.hospital_utils import find_cashless_hospitals

def create_hospital_coordinator_agent():
    assistant = AssistantAgent(
        name="HospitalCoordinatorAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="HospitalUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Coordinate hospital admission.")
    return assistant, user

def coordinate_hospital_admission(patient_id, ailment):
    hospitals = find_cashless_hospitals(ailment)
    assistant, user = create_hospital_coordinator_agent()
    prompt = HOSPITAL_COORDINATOR_PROMPT.format(patient_id=patient_id, hospitals=hospitals)
    return user.send(prompt)
