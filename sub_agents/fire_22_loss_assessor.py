from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import FIRE_LOSS_ASSESS_PROMPT
from utils.ocr_utils import extract_fire_report

def create_loss_assessor_agent():
    assistant = AssistantAgent(
        name="FireLossAssessorAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="LossAssessorUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Assess fire damage and estimate loss.")
    return assistant, user

def assess_fire_loss(report_image):
    data = extract_fire_report(report_image)
    assistant, user = create_loss_assessor_agent()
    prompt = FIRE_LOSS_ASSESS_PROMPT.format(report_data=data)
    return user.send(prompt)
