from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import INSPECTION_SCHEDULER_PROMPT
from utils.claim_utils import get_inspection_slots


def create_inspection_scheduler_agent():
    assistant = AssistantAgent(
        name="InspectionSchedulerAgent",
        llm_config={"temperature": 0.3, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="InspectionUser",
        code_execution_config=False,
    )

    user.initiate_chat(assistant, message="Schedule inspection for claim.")

    return assistant, user


def schedule_inspection(claim_id, location, preferred_date):
    available_slots = get_inspection_slots(location, preferred_date)

    assistant, user = create_inspection_scheduler_agent()

    prompt = INSPECTION_SCHEDULER_PROMPT.format(
        claim_id=claim_id,
        location=location,
        preferred_date=preferred_date,
        available_slots=available_slots
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
