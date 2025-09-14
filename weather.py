import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": 36.3729, "longitude": -94.2080, "current_weather": True}
    res = requests.get(url, params=params).json()
    desc = res["current_weather"]["weathercode"]
    temp = res["current_weather"]["temperature"]
    return f"{desc}, {temp}°C"
