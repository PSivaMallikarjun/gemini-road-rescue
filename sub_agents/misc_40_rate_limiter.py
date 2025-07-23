import os
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")

def create_rate_limiter_agent():
    assistant = AssistantAgent(
        name="RateLimiterAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.1
        }
    )
    user = UserProxyAgent(name="RateLimiterUser", code_execution_config=False)
    user.initiate_chat(assistant, message="Enforce API rate limits.")
    return assistant, user

def enforce_rate_limit(api_name: str, current_usage: int):
    assistant, user = create_rate_limiter_agent()
    prompt = f"Task: for API '{api_name}', current usage = {current_usage}, suggest rate limiting policy"
    return user.send(prompt)
