import os
import uvicorn
from fastapi import FastAPI, UploadFile, File, HTTPException
from backend_fastapi_mcp.gcs_uploader import upload_to_gcs
from backend_fastapi_mcp.claim_router import route_claim
from backend_fastapi_mcp.pubsub_handler import publish_claim_event

app = FastAPI(title="Gemini Road Rescue Backend")

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}

# Submit a new claim (video/image or JSON)
@app.post("/submit_claim/")
async def submit_claim(file: UploadFile = File(...), metadata: str = None):
    try:
        # 1. Upload media or JSON to GCS
        gcs_uri = await upload_to_gcs(file)
        
        # 2. Optionally publish an event for background processing
        await publish_claim_event(gcs_uri, metadata)

        return {"message": "Claim submitted", "gcs_uri": gcs_uri}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Synchronous route (if needed) to get immediate LLM recommendation
@app.post("/route_claim/")
async def route_claim_endpoint(payload: dict):
    result = await route_claim(payload)
    return result

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
