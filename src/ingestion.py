import requests
import json
import time
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration (Replace with your OpenWeatherMap API Key)
API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY or API_KEY == "YOUR_API_KEY_HERE":
    print("Error: API Key not found. Please set OPENWEATHER_API_KEY in .env file.")
    exit(1)

DATA_DIR = "data/raw"


def fetch_weather_data(city=None):
    if city is None:
        city = "London"
        
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(DATA_DIR, f"weather_{timestamp}.json")
            
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
            
            print(f"Data fetched and saved to {filename}")
            return filename
        else:
            print(f"Failed to fetch data: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

if __name__ == "__main__":
    # Simulating continuous ingestion every 10 seconds for demo purposes
    print("Starting data ingestion service...")
    try:
        while True:
            fetch_weather_data()
            time.sleep(10) # fetch every 10 seconds
    except KeyboardInterrupt:
        print("Stopping ingestion...")
