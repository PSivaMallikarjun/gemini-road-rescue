import os
import requests

def fetch_policy(policy_number: str):
    api_key = os.getenv("POLICY_API_KEY")
    url = f"https://policy-service.{os.getenv('GOOGLE_CLOUD_LOCATION')}.example.com/v1/policies/{policy_number}"
    resp = requests.get(url, headers={"Authorization": f"Bearer {api_key}"})
    return resp.json()
