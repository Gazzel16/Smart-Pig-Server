from config.fcm_config import send_push

def send_notification_controller(payload):
    """
    Orchestrates push notification request
    """
    
    return{
        "message_id": send_push(
            token=payload.token,
            title=payload.title,
            body=payload.body
        )
    }