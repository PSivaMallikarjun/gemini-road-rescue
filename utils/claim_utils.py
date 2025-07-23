def fetch_claim_details(claim_id):
    # Mocked claim records
    claim_db = {
        "CLAIM123": {
            "customer_name": "Anita Sharma",
            "policy_number": "POL456789",
            "description": "Rear-end collision with a truck.",
            "damage_assessment": "Rear bumper and tail light damaged.",
            "coverage_limit": 25000
        },
        "CLAIM456": {
            "customer_name": "Rajiv Nair",
            "policy_number": "POL123456",
            "description": "Flood damage to engine and seats.",
            "damage_assessment": "Engine stalled, electrical failure.",
            "coverage_limit": 40000
        }
    }
    return claim_db.get(claim_id, {
        "customer_name": "Unknown",
        "policy_number": "N/A",
        "description": "N/A",
        "damage_assessment": "N/A",
        "coverage_limit": 0
    })

#def fetch_claim_details(claim_id):
    # Already defined earlier for vehicle; reuse or extend:
    return {
        "customer_name": "Anita Sharma",
        "description": "Knee injury from vehicle accident",
        "treatment": "Knee surgery",
        "coverage_limit": 50000
    }

def fetch_policy_details(policy_number):
    return {
        "policy_number": policy_number,
        "active": True,
        "expiry_date": "2026-05-30",
        "covered_treatments": ["surgery", "hospital stay"]
    }
