from sub_agents import AssistantAgent, UserProxyAgent
from utils.prompt_templates import POLICY_FINDER_PROMPT
from utils.claim_utils import fetch_customer_profile


def create_policy_finder_agent():
    assistant = AssistantAgent(
        name="PolicyFinderAgent",
        llm_config={"temperature": 0.3, "model": "gpt-4"},
    )

    user = UserProxyAgent(
        name="PolicyQueryUser",
        code_execution_config=False,
    )

    user.initiate_chat(assistant, message="Find suitable policy for the user scenario.")

    return assistant, user


def find_matching_policies(customer_id):
    customer_profile = fetch_customer_profile(customer_id)

    assistant, user = create_policy_finder_agent()

    prompt = POLICY_FINDER_PROMPT.format(
        customer_name=customer_profile["name"],
        vehicle_type=customer_profile["vehicle_type"],
        driving_history=customer_profile["driving_history"],
        preferences=customer_profile["preferences"],
        location=customer_profile["location"]
    )

    response = user.send(prompt)
    return response.summary if hasattr(response, "summary") else str(response)
