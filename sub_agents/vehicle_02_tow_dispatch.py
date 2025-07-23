from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import TOW_DISPATCH_PROMPT
from utils.location_utils import get_user_location

def create_tow_dispatch_agent():
    assistant = AssistantAgent(
        name="TowDispatchAgent",
        llm_config={"temperature": 0.3, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="TowDispatchUser",
        code_execution_config=False,
    )

    # Connect agents
    user.initiate_chat(assistant, message=TOW_DISPATCH_PROMPT)

    return assistant, user


def dispatch_tow_service(claim_id, emergency_level):
    location = get_user_location(claim_id)
    assistant, user = create_tow_dispatch_agent()

    prompt = TOW_DISPATCH_PROMPT.format(
        claim_id=claim_id,
        location=location,
        severity=emergency_level
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
