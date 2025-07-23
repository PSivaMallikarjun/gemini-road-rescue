# agents-autogen/routing_agent.py

def route_claim(claim_data):
    claim_type = claim_data.get("type", "").lower()
    if "fire" in claim_type:
        return "fire_agent"
    elif "health" in claim_type:
        return "health_agent"
    elif "vehicle" in claim_type:
        return "vehicle_agent"
    else:
        return "unknown"
