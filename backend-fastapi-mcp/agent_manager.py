import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_agent_manager():
    assistant = AssistantAgent(
        name="AgentManager",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="ManagerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Orchestrate sub-agents based on routing output.")
    return assistant, user

async def dispatch_to_subagent(routing_decision: str, context: dict):
    """
    Given a routing_decision (e.g., 'vehicle', 'health', 'fire'), call the respective sub-agent.
    """
    assistant, user = create_agent_manager()
    prompt = f"Task: route to {routing_decision} agent with context {context}"
    response = user.send(prompt, recipient=assistant)
    return {"subagent_response": str(response)}
