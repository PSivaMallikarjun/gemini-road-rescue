import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_load_balancer_agent():
    assistant = AssistantAgent(
        name="LoadBalancerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="LoadBalancerUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Optimize load balancing across services.")
    return assistant, user

def balance_load(metrics: dict):
    assistant, user = create_load_balancer_agent()
    prompt = f"Task: balance load based on metrics {metrics}"
    return user.send(prompt)
