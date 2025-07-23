from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import DOCTOR_FINDER_PROMPT
from utils.doctor_utils import find_specialist_doctors

def create_doctor_finder_agent():
    assistant = AssistantAgent(
        name="DoctorFinderAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="DoctorFinderUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Find a specialist doctor.")
    return assistant, user

def find_doctors(specialty, location):
    doctors = find_specialist_doctors(specialty, location)
    assistant, user = create_doctor_finder_agent()
    prompt = DOCTOR_FINDER_PROMPT.format(specialty=specialty, doctors=doctors)
    return user.send(prompt)
