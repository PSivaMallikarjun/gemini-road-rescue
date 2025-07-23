from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import ESTIMATE_CALCULATOR_PROMPT
from utils.claim_utils import get_vehicle_damage_summary


def create_estimate_calculator_agent():
    assistant = AssistantAgent(
        name="EstimateCalculatorAgent",
        llm_config={"temperature": 0.4, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="EstimateUserAgent",
        code_execution_config=False,
    )

    user.initiate_chat(assistant, message="Estimate repair cost based on damage.")

    return assistant, user


def calculate_estimate(claim_id):
    damage_summary = get_vehicle_damage_summary(claim_id)

    assistant, user = create_estimate_calculator_agent()

    prompt = ESTIMATE_CALCULATOR_PROMPT.format(
        claim_id=claim_id,
        vehicle_model=damage_summary["vehicle_model"],
        damaged_parts=", ".join(damage_summary["damaged_parts"]),
        severity=damage_summary["severity"],
        location=damage_summary["location"]
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
