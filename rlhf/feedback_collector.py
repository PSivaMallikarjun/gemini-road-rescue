import os
from firebase_admin import credentials, firestore, initialize_app

cred = credentials.Certificate(os.getenv("FIREBASE_CREDENTIALS_PATH"))
initialize_app(cred)
db = firestore.client()

def fetch_feedback():
    docs = db.collection("claim_feedback").stream()
    return [doc.to_dict() for doc in docs]
