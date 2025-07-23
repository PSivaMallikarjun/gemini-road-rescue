from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import PARTS_SUPPLIER_PROMPT
from utils.claim_utils import get_required_parts, locate_suppliers


def create_parts_supplier_agent():
    assistant = AssistantAgent(
        name="PartsSupplierAgent",
        llm_config={"temperature": 0.3, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="PartsSupplierUser",
        code_execution_config=False,
    )

    user.initiate_chat(assistant, message="Find parts suppliers for repair.")

    return assistant, user


def suggest_parts_suppliers(vehicle_model, location_pin):
    required_parts = get_required_parts(vehicle_model)
    nearby_suppliers = locate_suppliers(required_parts, location_pin)

    assistant, user = create_parts_supplier_agent()

    prompt = PARTS_SUPPLIER_PROMPT.format(
        vehicle_model=vehicle_model,
        required_parts=required_parts,
        nearby_suppliers=nearby_suppliers
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)

