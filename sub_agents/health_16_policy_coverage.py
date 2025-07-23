from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import POLICY_COVERAGE_PROMPT
from utils.claim_utils import fetch_policy_details

def create_policy_coverage_agent():
    assistant = AssistantAgent(
        name="PolicyCoverageAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="CoverageUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Verify policy coverage for treatment.")
    return assistant, user

def check_policy_coverage(policy_number, treatment_code):
    policy = fetch_policy_details(policy_number)
    assistant, user = create_policy_coverage_agent()
    prompt = POLICY_COVERAGE_PROMPT.format(policy=policy, treatment_code=treatment_code)
    return user.send(prompt)
