from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import HAZARD_ANALYSIS_PROMPT

def create_hazard_analysis_agent():
    assistant = AssistantAgent(
        name="FireHazardAnalysisAgent",
        llm_config={"model": "gpt-4", "temperature": 0.5},
    )
    user = UserProxyAgent(name="HazardAnalysisUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Analyze environmental hazards.")
    return assistant, user

def analyze_hazards(scene_description):
    assistant, user = create_hazard_analysis_agent()
    prompt = HAZARD_ANALYSIS_PROMPT.format(description=scene_description)
    return user.send(prompt)
