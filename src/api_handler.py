import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

def fetch_weather_data(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        else:
            print(f"Error fetching weather data: Status {response.status_code}")
            print(f"Response: {response.text}")
            return None

    except Exception as e:
        print("API Error:", e)
        return None