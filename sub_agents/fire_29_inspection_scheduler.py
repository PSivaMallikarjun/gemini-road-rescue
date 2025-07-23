from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FIRE_INSPECTION_PROMPT
from utils.schedule_utils import fetch_inspection_slots

def create_fire_inspection_agent():
    assistant = AssistantAgent(
        name="FireInspectionScheduler",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="FireInspectionUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Schedule fire damage inspection.")
    return assistant, user

def schedule_fire_inspection(incident_id, preferred_date, location):
    slots = fetch_inspection_slots(location, preferred_date)
    assistant, user = create_fire_inspection_agent()
    prompt = FIRE_INSPECTION_PROMPT.format(
        incident_id=incident_id,
        preferred_date=preferred_date,
        available_slots=slots
    )
    return user.send(prompt)
