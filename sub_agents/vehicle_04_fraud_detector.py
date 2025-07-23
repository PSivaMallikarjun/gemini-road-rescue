from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FRAUD_DETECTION_PROMPT
from utils.claim_utils import fetch_claim_details


def create_fraud_detector_agent():
    assistant = AssistantAgent(
        name="FraudDetectorAgent",
        llm_config={"temperature": 0.3, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="FraudDetectionUser",
        code_execution_config=False,
    )

    # Start the conversation
    user.initiate_chat(assistant, message="Initiate fraud detection protocol.")

    return assistant, user


def detect_claim_fraud(claim_id):
    claim_info = fetch_claim_details(claim_id)
    
    assistant, user = create_fraud_detector_agent()

    prompt = FRAUD_DETECTION_PROMPT.format(
        claim_id=claim_id,
        customer_name=claim_info["customer_name"],
        description=claim_info["description"],
        damage_assessment=claim_info["damage_assessment"],
        policy_number=claim_info["policy_number"]
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
