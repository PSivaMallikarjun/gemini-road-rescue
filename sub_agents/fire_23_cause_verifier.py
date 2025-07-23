from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import CAUSE_VERIFIER_PROMPT

def create_cause_verifier_agent():
    assistant = AssistantAgent(
        name="FireCauseVerifierAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="CauseVerifierUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Verify cause of fire incident.")
    return assistant, user

def verify_fire_cause(evidence_text):
    assistant, user = create_cause_verifier_agent()
    prompt = CAUSE_VERIFIER_PROMPT.format(evidence=evidence_text)
    return user.send(prompt)
