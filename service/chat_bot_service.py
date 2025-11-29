from google import genai
import requests
import os

client = genai.Client()
FIREBASE_URL = os.getenv("FIREBASE_URL")

def get_temp_humidity():
    """Fetch latest temp & humidity from Firebase"""
    try:
        response = requests.get(FIREBASE_URL)  # make sure it ends with /sensor.json
        response.raise_for_status()
        data = response.json()
        temp = data.get("temp")
        humidity = data.get("humid")  # note: your key is 'humid', not 'humidity'
        return temp, humidity
    except Exception as e:
        print(f"Error fetching Firebase data: {e}")
        return None, None

def get_chatbot_response(user_request: str) -> str:
    temp, humidity = get_temp_humidity()

    system_prompt = (
    "You are a veterinarian specializing in pigs. "
    "Answer questions clearly and concisely based on the pig's environment "
    "including temperature and humidity. "
    "Use plain text without special characters like asterisks or slashes."
    "Use plain text without special characters or unnecessary line breaks."
)


    combined_prompt = (
    f"{system_prompt}\n"
    f"The current measured temperature is {temp}°C and humidity is {humidity}%.\n"
    f"Use these values to answer the user's question accurately.\n"
    f"User: {user_request}"
)


    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=combined_prompt
    )
    return response.text
