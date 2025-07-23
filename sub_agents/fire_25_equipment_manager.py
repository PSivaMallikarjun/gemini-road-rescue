from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import EQUIPMENT_MANAGER_PROMPT

def create_equipment_manager_agent():
    assistant = AssistantAgent(
        name="EquipmentManagerAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="EquipmentManagerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Manage fire-fighting equipment allocation.")
    return assistant, user

def manage_equipment(incident_id, required_equipment):
    assistant, user = create_equipment_manager_agent()
    prompt = EQUIPMENT_MANAGER_PROMPT.format(
        incident_id=incident_id,
        required_equipment=required_equipment
    )
    return user.send(prompt)
