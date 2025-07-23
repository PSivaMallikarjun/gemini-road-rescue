from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FIRECREW_LOCATOR_PROMPT
from utils.geo_utils import fetch_fire_stations

def create_firecrew_locator_agent():
    assistant = AssistantAgent(
        name="FireCrewLocatorAgent",
        llm_config={"model": "gpt-4", "temperature": 0.3},
    )
    user = UserProxyAgent(name="FireCrewLocatorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Locate nearest fire crew.")
    return assistant, user

def locate_fire_crews(location):
    stations = fetch_fire_stations(location)
    assistant, user = create_firecrew_locator_agent()
    prompt = FIRECREW_LOCATOR_PROMPT.format(location=location, stations=stations)
    return user.send(prompt)
