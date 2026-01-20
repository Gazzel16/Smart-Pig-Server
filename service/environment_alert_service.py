from config.fcm_config import send_push

last_notified_temp = None
last_notified_humid = None
last_notified_relay = None
TEMP_THRESHOLD = 2.0
HUMID_THRESHOLD = 2.0
RELAY_TEMP_THRESHOLD = 2.0

def service_temp_humid(temp: float, humid: float, token: str = None):
    global last_notified_humid, last_notified_temp, last_notified_relay
    sent_messages = []
    
    temperature = int(temp)
    humidity = int (humid)
    
    if temp > 33:
        temp_changed = (
            last_notified_temp is None or 
            abs(temp - last_notified_temp) >= TEMP_THRESHOLD
        )
        
        if temp_changed:
            temp_msg = (
                f"Temperature: The current temperature is {temperature}°C. "
                "Extreme heat! Immediate cooling is required—"
                "use misting, fans, and limit pig activity."
            )
            
            send_push(
                title="Temperature Alert",
                body=temp_msg
            )
            
            last_notified_temp = temp
            sent_messages.append(temp_msg)
    
    if humid > 90:
        humid_changed = (
            last_notified_humid is None or 
            abs(humid - last_notified_humid) >= HUMID_THRESHOLD
        )
        
        if humid_changed:
            humid_msg = (
                f"Humidity: The current humidity is {humidity}%. "
                "Extreme humidity. Urgent action needed—"
                "maximize ventilation and reduce moisture sources."
            )
            
            send_push(
                title = "Humidity Alert",
                body=humid_msg
            )
            
            last_notified_humid = humid
            sent_messages.append(humid_msg)
    
    if temp > 33: 
        relay_changed = (
            last_notified_relay is None or
            abs(temp - last_notified_relay) >= RELAY_TEMP_THRESHOLD
        )
        
        if relay_changed:
            relay_msg = "Activate the water sprinkler to reduce heat stress of pigs."
            
            send_push(
                title="Water Sprinkler",
                body=relay_msg
            )
            
            sent_messages.append(relay_msg)
            last_notified_relay = temp

            
    return sent_messages
