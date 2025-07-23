from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FIRE_DISPATCH_PROMPT

def create_fire_dispatch_agent():
    assistant = AssistantAgent(
        name="FireDispatcherAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="FireDispatchUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Dispatch fire response units.")
    return assistant, user

def dispatch_fire_service(incident_id, location):
    assistant, user = create_fire_dispatch_agent()
    prompt = FIRE_DISPATCH_PROMPT.format(incident_id=incident_id, location=location)
    return user.send(prompt)
