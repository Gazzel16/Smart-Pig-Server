import requests
import os
from dotenv import load_dotenv

load_dotenv()

FIREBASE_URL = os.getenv("FIREBASE_URL")

def get_sensor_readings():
    """
    Fetch temperature and humidity from Firebase RTDB
    """
    try:
        response = requests.get(FIREBASE_URL)
        response.raise_for_status()
        data = response.json()
        temp = data.get("temp")
        humid = data.get("humid")
        return temp, humid
    except requests.RequestException as e:
        print(f"Error fetching sensor data: {e}")
        return None, None
