from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FIRE_POLICY_MATCHER_PROMPT
from utils.claim_utils import fetch_fire_policy

def create_fire_policy_matcher_agent():
    assistant = AssistantAgent(
        name="FirePolicyMatcherAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="PolicyMatcherUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Match fire incident with policy coverage.")
    return assistant, user

def match_fire_policy(incident_id, policy_number):
    policy = fetch_fire_policy(policy_number)
    assistant, user = create_fire_policy_matcher_agent()
    prompt = FIRE_POLICY_MATCHER_PROMPT.format(
        incident_id=incident_id,
        policy_number=policy_number,
        policy_details=policy
    )
    return user.send(prompt)
