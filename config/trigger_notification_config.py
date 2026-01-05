from apscheduler.schedulers.background import BackgroundScheduler
from controller.environment_alert_controller import controller_temp_humid

notification = BackgroundScheduler()

def temp_humid_notification():
    controller_temp_humid()
    
def run_notification():
    notification.add_job(
        temp_humid_notification,
        "interval",
        seconds=5,
        id="temp_humid_notification",
        replace_existing=True
    )
    # CAN ADD MORE LIKE THIS
    
    # notification.add_job(
    #     temp_humid_notification,
    #     "interval",
    #     seconds=5,
    #     id="temp_humid_notification",
    #     replace_existing=True
    # )
    
    notification.start()