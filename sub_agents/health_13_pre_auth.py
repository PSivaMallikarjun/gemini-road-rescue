from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import PRE_AUTH_PROMPT
from utils.claim_utils import fetch_claim_details

def create_pre_auth_agent():
    assistant = AssistantAgent(
        name="PreAuthAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="PreAuthUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Obtain pre-authorization for treatment.")
    return assistant, user

def request_pre_auth(claim_id):
    claim = fetch_claim_details(claim_id)
    assistant, user = create_pre_auth_agent()
    prompt = PRE_AUTH_PROMPT.format(claim_id=claim_id, treatment=claim["description"])
    return user.send(prompt)
