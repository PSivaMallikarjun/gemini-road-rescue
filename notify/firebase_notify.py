import os
import firebase_admin
from firebase_admin import credentials, messaging

# Initialize app once
cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH")
cred = credentials.Certificate(cred_path)
firebase_admin.initialize_app(cred)

def send_notification(token: str, title: str, body: str):
    msg = messaging.Message(
        notification=messaging.Notification(title=title, body=body),
        token=token
    )
    return messaging.send(msg)
