from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import PHARMACY_LOOKUP_PROMPT
from utils.pharmacy_utils import find_nearby_pharmacies

def create_pharmacy_lookup_agent():
    assistant = AssistantAgent(
        name="PharmacyLookupAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="PharmacyUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Locate nearest pharmacy.")
    return assistant, user

def lookup_pharmacies(medication, location):
    pharmacies = find_nearby_pharmacies(medication, location)
    assistant, user = create_pharmacy_lookup_agent()
    prompt = PHARMACY_LOOKUP_PROMPT.format(medication=medication, pharmacies=pharmacies)
    return user.send(prompt)
