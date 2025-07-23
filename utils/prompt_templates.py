# Prompt for the LLM to assess vehicle damage
DAMAGE_ASSSESS_PROMPT = """
You are an expert vehicle insurance adjuster AI. Based on the following visual damage insight from image processing:

"{damage_level}"

Provide a concise summary of the expected damage, list potentially affected parts, and estimate repair costs in INR. Avoid verbose descriptions.
"""

TOW_DISPATCH_PROMPT = """
You are a roadside emergency coordination agent. A new case has emerged:

- Claim ID: {claim_id}
- Incident Location: {location}
- Severity Level: {severity}

Determine:
1. Whether a tow truck should be dispatched.
2. Nearest tow service type required (flatbed, wheel-lift, etc.).
3. Estimated ETA for dispatch.
Keep it concise, clear, and in JSON.
"""
CLAIM_EVALUATION_PROMPT = """
You are a vehicle insurance claim evaluator. Analyze the following claim details:

- Claim ID: {claim_id}
- Customer Name: {customer_name}
- Policy Number: {policy_number}
- Incident Description: {incident_description}
- Damage Assessment: {damage_assessment}
- Coverage Limit: ₹{coverage_limit}

Your Task:
1. Determine if the claim is valid.
2. Suggest the settlement amount (if any).
3. Detect any inconsistency or red flags.
4. Provide reasoning in a structured JSON format.
"""

FRAUD_DETECTION_PROMPT = """
You are an autonomous insurance fraud detection agent.

Analyze the following claim for suspicious behavior:

- Claim ID: {claim_id}
- Customer Name: {customer_name}
- Policy Number: {policy_number}
- Incident Description: {description}
- Damage Assessment: {damage_assessment}

Task:
1. Detect possible fraud indicators (e.g., vague description, repeated claims).
2. Assess likelihood of fraud (High, Medium, Low).
3. Suggest verification steps.
4. Respond in structured JSON format: {{
   "claim_id": ...,
   "fraud_likelihood": "...",
   "red_flags": [...],
   "recommendations": [...]
}}
"""
POLICY_FINDER_PROMPT = """
You are an intelligent insurance policy recommendation agent.

Analyze the user's profile and recommend the best-matching vehicle insurance policies:

- Name: {customer_name}
- Vehicle Type: {vehicle_type}
- Driving History: {driving_history}
- Preferences: {preferences}
- Location: {location}

Your task:
1. Evaluate coverage needs and risk factors.
2. Match with policy types (basic, comprehensive, zero depreciation, etc.).
3. Return top 3 policy options with key benefits and estimated premiums.

Respond in structured JSON format like:
[
  {{
    "policy_name": "...",
    "coverage": "...",
    "premium_estimate": "...",
    "recommended_for": "...",
    "special_notes": "..."
  }},
  ...
]
"""
ESTIMATE_CALCULATOR_PROMPT = """
You are a smart insurance cost estimator.

Based on the vehicle's damage summary, provide an estimated repair cost breakdown.

Details:
- Claim ID: {claim_id}
- Vehicle Model: {vehicle_model}
- Damaged Parts: {damaged_parts}
- Severity: {severity}
- Location: {location}

Output:
- Estimated cost per part
- Total estimated repair cost
- Optional repair shop suggestions (if available)
- Notes on availability or urgency

Respond in structured JSON format:
{
  "estimated_costs": [
    {"part": "...", "cost": ...},
    ...
  ],
  "total_estimate": ...,
  "suggested_shops": ["...", "..."],
  "notes": "..."
}
"""
DRIVER_PROFILE_PROMPT = """
You are an insurance risk evaluation agent. Given a driver's history, assess the risk level and profile.

Driver ID: {driver_id}
Age: {age}
License Validity: {license_validity}
Past Claims: {past_claims}
Traffic Violations: {traffic_violations}
Vehicle Type: {vehicle_type}

Output:
- Risk Score (0 to 100)
- Risk Category (Low, Medium, High)
- Recommendation (e.g., offer premium discount, raise deductible)
- Summary Explanation

Respond in structured JSON:
{
  "risk_score": ...,
  "risk_category": "...",
  "recommendation": "...",
  "explanation": "..."
}
"""
INSPECTION_SCHEDULER_PROMPT = """
You are a scheduling assistant for insurance inspection appointments.

Claim ID: {claim_id}
Location: {location}
Preferred Date: {preferred_date}
Available Slots: {available_slots}

Task:
- Pick the best available time slot closest to the preferred date.
- Confirm booking details and add notes for follow-up if required.

Respond in structured JSON:
{
  "scheduled_date": "...",
  "time_slot": "...",
  "notes": "..."
}
"""
REPAIR_STATUS_PROMPT = """
You are a vehicle repair tracking assistant for insurance claims.

Claim ID: {claim_id}
Vehicle Number: {vehicle_number}
Current Repair Data: {status_data}

Your task:
- Summarize the repair status clearly.
- Indicate estimated time to completion.
- Suggest next steps if applicable.

Respond in JSON:
{
  "repair_stage": "...",
  "estimated_completion": "...",
  "next_steps": "..."
}
"""
PARTS_SUPPLIER_PROMPT = """
You are a parts sourcing assistant helping vehicle repair workflows.

Vehicle Model: {vehicle_model}
Required Parts: {required_parts}
Nearby Suppliers Info: {nearby_suppliers}

Your task:
- List the required parts and match them with available suppliers.
- Provide estimated delivery times and priority stock.
- Recommend which supplier to proceed with.

Respond in JSON:
{
  "recommended_supplier": "...",
  "parts_matched": [
    {"part": "...", "supplier": "...", "eta_days": ...}
  ],
  "comments": "..."
}
"""
# Health 11: Ambulance Dispatch
AMBULANCE_DISPATCH_PROMPT = """
You are an ambulance dispatch coordination agent.
Task:
- Patient ID: {patient_id}
- Location: {location}

Decide whether to dispatch an ambulance immediately.
If yes, provide:
1. Ambulance type (BLS/ALS).
2. Estimated time of arrival.
3. Provider name and contact.
Respond in JSON:
{{
  "dispatch": true/false,
  "ambulance_type": "...",
  "eta_minutes": ...,
  "provider": "...",
  "contact": "..."
}}
"""

# Health 12: Hospital Coordination
HOSPITAL_COORDINATOR_PROMPT = """
You are a hospital admission coordinator agent.
Task:
- Patient ID: {patient_id}
- Ailment: {ailment}
- Cashless-capable hospitals: {hospitals}

Select the best hospital for cashless admission.
Respond in JSON:
{{
  "hospital_name": "...",
  "address": "...",
  "contact": "...",
  "estimated_wait_time": "... minutes"
}}
"""

# Health 13: Pre‑Authorization
PRE_AUTH_PROMPT = """
You are a medical pre‑authorization agent.
Task:
- Claim ID: {claim_id}
- Treatment: {treatment}

Verify policy and generate a pre‑auth code or reason for denial.
Respond in JSON:
{{
  "pre_auth_code": "...",
  "status": "approved"/"denied",
  "notes": "..."
}}
"""

# Health 14: Medical History
MEDICAL_HISTORY_PROMPT = """
You are a patient history retrieval agent.
Task:
- Patient ID: {patient_id}
- History: {history}

Summarize key medical history items relevant to current claim.
Respond in JSON:
{{
  "summary": "...",
  "relevant_conditions": [...],
  "last_updated": "YYYY-MM-DD"
}}
"""

# Health 15: Pharmacy Lookup
PHARMACY_LOOKUP_PROMPT = """
You are a pharmacy locator agent.
Task:
- Medication: {medication}
- Nearby pharmacies: {pharmacies}

Return top 3 pharmacies with stock status and distance.
Respond in JSON:
[
  {{
    "name": "...",
    "distance_km": ...,
    "in_stock": true/false,
    "contact": "..."
  }},
  ...
]
"""

# Health 16: Policy Coverage
POLICY_COVERAGE_PROMPT = """
You are a policy coverage verifier agent.
Task:
- Policy Details: {policy}
- Treatment Code: {treatment_code}

Determine if treatment is covered and to what extent.
Respond in JSON:
{{
  "covered": true/false,
  "coverage_limit": ...,
  "co_pay": "...%",
  "notes": "..."
}}
"""

# Health 17: Doctor Finder
DOCTOR_FINDER_PROMPT = """
You are a specialist doctor recommendation agent.
Task:
- Specialty: {specialty}
- Doctors: {doctors}

Choose top 3 doctors based on proximity and rating.
Respond in JSON:
[
  {{
    "name": "...",
    "hospital": "...",
    "rating": ...,
    "distance_km": ...
  }},
  ...
]
"""

# Health 18: Insurance Verifier
INSURANCE_VERIFIER_PROMPT = """
You are an insurance validity verifier.
Task:
- Policy Details: {policy}

Check if policy is active and valid for new claims.
Respond in JSON:
{{
  "valid": true/false,
  "expiry_date": "YYYY-MM-DD",
  "notes": "..."
}}
"""

# Health 19: Reimbursement Calculator
REIMBURSEMENT_CALC_PROMPT = """
You are a reimbursement calculation agent.
Task:
- Claim ID: {claim_id}
- Reimbursement Data: {reimbursement}

Provide breakdown and total.
Respond in JSON:
{{
  "breakdown": [...],
  "total_reimbursement": ...,
  "notes": "..."
}}
"""

# Health 20: Emergency Alert
EMERGENCY_ALERT_PROMPT = """
You are an emergency alert composition agent.
Task:
- Patient ID: {patient_id}
- Details: {details}

Compose a concise alert for user and responders.
Respond in plain text or JSON:
{{
  "title": "...",
  "body": "..."
}}
"""
