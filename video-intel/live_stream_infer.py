import os, uuid, cv2
from datetime import datetime
from google.cloud import storage
from .vision_process import extract_insights

BUCKET = os.getenv("GOOGLE_CLOUD_STORAGE_BUCKET")
FPS_INTERVAL = int(os.getenv("STREAM_FPS_INTERVAL", "5"))

def upload_frame(frame):
    client = storage.Client()
    bucket = client.bucket(BUCKET)
    name = f"stream/{datetime.utcnow().isoformat()}_{uuid.uuid4().hex}.jpg"
    blob = bucket.blob(name)
    blob.upload_from_string(frame, content_type="image/jpeg")
    return f"gs://{BUCKET}/{name}"

def run_live_inference(stream_url=0):
    cap = cv2.VideoCapture(stream_url)
    count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        count += 1
        if count % FPS_INTERVAL == 0:
            _, buf = cv2.imencode('.jpg', frame)
            uri = upload_frame(buf.tobytes())
            insights = extract_insights(uri)
            print("Insight:", insights)
    cap.release()
