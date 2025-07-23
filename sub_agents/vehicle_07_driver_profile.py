from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import DRIVER_PROFILE_PROMPT
from utils.claim_utils import get_driver_history


def create_driver_profile_agent():
    assistant = AssistantAgent(
        name="DriverProfileAgent",
        llm_config={"temperature": 0.3, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="DriverProfileUser",
        code_execution_config=False,
    )

    user.initiate_chat(assistant, message="Evaluate driver risk profile.")

    return assistant, user


def evaluate_driver_profile(driver_id):
    driver_data = get_driver_history(driver_id)

    assistant, user = create_driver_profile_agent()

    prompt = DRIVER_PROFILE_PROMPT.format(
        driver_id=driver_id,
        age=driver_data["age"],
        license_validity=driver_data["license_validity"],
        past_claims=driver_data["past_claims"],
        traffic_violations=driver_data["traffic_violations"],
        vehicle_type=driver_data["vehicle_type"]
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
