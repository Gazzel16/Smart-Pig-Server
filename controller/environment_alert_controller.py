from service.environment_alert_service import service_temp_humid
from config.sensor_config import get_sensor_readings

def controller_temp_humid():
    """
    Manually trigger the temperature/humidity check and message generation.
    """
    temp, humid = get_sensor_readings()
    
    if temp is not None and humid is not None:
        message = service_temp_humid(temp, humid)
        print(f"[Controller] Manual trigger message: {message}")
        return message
    else:
        print("[Controller] Failed to fetch sensor readings")
