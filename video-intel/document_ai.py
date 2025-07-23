import os
from google.cloud import documentai_v1 as documentai
from autogen import AssistantAgent, UserProxyAgent

PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION")
PROCESSOR_ID = os.getenv("DOCUMENT_AI_PROCESSOR_ID")

def ocr_extract(gcs_uri: str):
    """Extract full text via Document AI."""
    client = documentai.DocumentProcessorServiceClient()
    name = f"projects/{PROJECT}/locations/{LOCATION}/processors/{PROCESSOR_ID}"
    raw_doc = documentai.RawDocument(gcs_document={"gcs_uri": gcs_uri, "mime_type": "application/pdf"})
    res = client.process_document(request={"name": name, "raw_document": raw_doc})
    return res.document.text

def extract_structured_data(gcs_uri: str):
    """LLM parse raw OCR into structured fields."""
    text = ocr_extract(gcs_uri)
    assistant = AssistantAgent(
        name="DocStructurerAgent",
        llm_config={
            "model": f"projects/{PROJECT}/locations/{LOCATION}/models/gemini-1.5-pro",
            "temperature": 0.2
        }
    )
    user = UserProxyAgent(name="DocUser", code_execution_config=False)
    prompt = f"Extract JSON payload from this text:\n{text[:500]}..."
    response = user.send(prompt)
    return {"raw_text": text, "structured": str(response)}
