from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FIRE_CLAIM_INITIATOR_PROMPT

def create_claim_initiator_agent():
    assistant = AssistantAgent(
        name="FireClaimInitiatorAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="ClaimInitiatorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Initiate a fire insurance claim.")
    return assistant, user

def initiate_fire_claim(user_id, incident_details):
    assistant, user = create_claim_initiator_agent()
    prompt = FIRE_CLAIM_INITIATOR_PROMPT.format(
        user_id=user_id, details=incident_details
    )
    return user.send(prompt)
