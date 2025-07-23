# agents-autogen/rag_agent.py

import os
import json
from backend_fastapi_mcp.agent_manager import call_agent

def retrieve_and_generate_response(query, context_source="data/mock_agents.json"):
    if not os.path.exists(context_source):
        return {"error": "Context source not found."}

    with open(context_source, "r") as f:
        context = json.load(f)

    context_snippet = "\n".join([
        f"{item['title']}: {item['info']}" for item in context if query.lower() in item['title'].lower()
    ])

    prompt = f"Based on the following context, answer this query:\n\n{context_snippet}\n\nQuery: {query}"
    return call_agent("rag-agent", prompt)
