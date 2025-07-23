from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import REPAIR_STATUS_PROMPT
from utils.claim_utils import fetch_repair_status


def create_repair_status_agent():
    assistant = AssistantAgent(
        name="RepairStatusAgent",
        llm_config={"temperature": 0.2, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="RepairStatusUser",
        code_execution_config=False,
    )

    user.initiate_chat(assistant, message="Check repair progress.")

    return assistant, user


def check_repair_status(claim_id, vehicle_number):
    status_data = fetch_repair_status(vehicle_number)

    assistant, user = create_repair_status_agent()

    prompt = REPAIR_STATUS_PROMPT.format(
        claim_id=claim_id,
        vehicle_number=vehicle_number,
        status_data=status_data
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
