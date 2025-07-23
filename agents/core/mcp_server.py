# agents-autogen/mcp_server.py

from fastapi import FastAPI, Request
from .routing_agent import route_claim
from .rag_agent import retrieve_and_generate_response
from backend_fastapi_mcp.agent_manager import call_agent
from sub_agents.misc_58_request_validator import validate_request

app = FastAPI(title="MCP Agent Server")

@app.post("/route-claim/")
async def handle_claim(claim: Request):
    data = await claim.json()
    validation_result = await validate_request(data)
    if "error" in validation_result:
        return {"error": validation_result["error"]}, 400
    agent_name = route_claim(data)
    response = await call_agent(agent_name, data)
    return {"agent": agent_name, "response": response}

@app.get("/rag/")
async def ask_rag_agent(query: str):
    return retrieve_and_generate_response(query)
