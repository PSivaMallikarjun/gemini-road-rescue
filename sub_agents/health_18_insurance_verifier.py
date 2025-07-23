from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import INSURANCE_VERIFIER_PROMPT
from utils.claim_utils import fetch_policy_details

def create_insurance_verifier_agent():
    assistant = AssistantAgent(
        name="InsuranceVerifierAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="VerifierUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Verify insurance validity.")
    return assistant, user

def verify_insurance(policy_number):
    policy = fetch_policy_details(policy_number)
    assistant, user = create_insurance_verifier_agent()
    prompt = INSURANCE_VERIFIER_PROMPT.format(policy=policy)
    return user.send(prompt)
