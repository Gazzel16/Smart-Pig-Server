import os
import firebase_admin
from firebase_admin import credentials, messaging

import os
from dotenv import load_dotenv
from firebase_admin import db

load_dotenv()

FIREBASE_URL = os.getenv("FIREBASE_URL")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRED_PATH = os.path.join(
    BASE_DIR,
    "smart_pig_firebase_service_account.json"
)

#Initialize
if not firebase_admin._apps:
    cred = credentials.Certificate(CRED_PATH)
    firebase_admin.initialize_app(cred , {
        'databaseURL' : FIREBASE_URL
    })
    
def get_fcm_token():
    ref = db.reference("fcm_tokens")
    data = ref.get()
    if not data:
        return []
    return [item['token'] for item in data.values()]
    
    
def send_push(
    title: str,
    body: str,
    data: dict | None = None
):
    """
    Send a push notification to a all registered device
    """
    tokens = get_fcm_token()
    if not tokens:
        print("[FCM] No tokens found in database")
        return[]
    
    responses = []
    for token in tokens:
        message = messaging.Message(
            token=token,
            notification=messaging.Notification(
                title=title,
                body=body
            ),
            data=data or {}
        )
        try:
            resp = messaging.send(message)
            responses.append({"token": token, "response": resp})
        except Exception as error:
            responses.append({"token": token, "error": str(error)})
    

    return responses