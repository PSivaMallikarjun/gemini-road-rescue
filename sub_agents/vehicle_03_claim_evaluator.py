from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import CLAIM_EVALUATION_PROMPT
from utils.claim_utils import fetch_claim_details


def create_claim_evaluator_agent():
    assistant = AssistantAgent(
        name="ClaimEvaluatorAgent",
        llm_config={"temperature": 0.4, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="ClaimEvaluationUser",
        code_execution_config=False,
    )

    # Start the evaluation chat
    user.initiate_chat(assistant, message="Initiate claim evaluation task.")

    return assistant, user


def evaluate_claim(claim_id):
    claim_info = fetch_claim_details(claim_id)
    
    assistant, user = create_claim_evaluator_agent()

    prompt = CLAIM_EVALUATION_PROMPT.format(
        claim_id=claim_id,
        customer_name=claim_info["customer_name"],
        incident_description=claim_info["description"],
        damage_assessment=claim_info["damage_assessment"],
        coverage_limit=claim_info["coverage_limit"],
        policy_number=claim_info["policy_number"]
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
