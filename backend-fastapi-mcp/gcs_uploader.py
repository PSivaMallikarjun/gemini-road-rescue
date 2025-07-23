import os
import uuid
from google.cloud import storage

BUCKET = os.getenv("GOOGLE_CLOUD_STORAGE_BUCKET")
if not BUCKET:
    raise RuntimeError("Set GOOGLE_CLOUD_STORAGE_BUCKET env var")

async def upload_to_gcs(file):
    """
    Uploads an UploadFile to GCS and returns the gs:// URI.
    """
    client = storage.Client()
    bucket = client.bucket(BUCKET)
    blob_name = f"uploads/{uuid.uuid4()}_{file.filename}"
    blob = bucket.blob(blob_name)

    contents = await file.read()
    blob.upload_from_string(contents, content_type=file.content_type)
    return f"gs://{BUCKET}/{blob_name}"
