from autogen import AssistantAgent, UserProxyAgent
from utils.prompt_templates import REIMBURSEMENT_CALC_PROMPT
from utils.payment_utils import calculate_reimbursement

def create_reimbursement_calc_agent():
    assistant = AssistantAgent(
        name="ReimbursementCalcAgent",
        llm_config={"model": "gpt-4", "temperature": 0.4},
    )
    user = UserProxyAgent(name="ReimbursementUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Calculate reimbursement amount.")
    return assistant, user

def calculate_reimbursement_amount(claim_id):
    reimbursement = calculate_reimbursement(claim_id)
    assistant, user = create_reimbursement_calc_agent()
    prompt = REIMBURSEMENT_CALC_PROMPT.format(claim_id=claim_id, reimbursement=reimbursement)
    return user.send(prompt)
