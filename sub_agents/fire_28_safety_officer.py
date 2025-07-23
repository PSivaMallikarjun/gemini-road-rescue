from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import SAFETY_OFFICER_PROMPT

def create_safety_officer_agent():
    assistant = AssistantAgent(
        name="SafetyOfficerAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="SafetyOfficerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Assess site safety and protocols.")
    return assistant, user

def assess_safety_protocols(site_report):
    assistant, user = create_safety_officer_agent()
    prompt = SAFETY_OFFICER_PROMPT.format(report=site_report)
    return user.send(prompt)
