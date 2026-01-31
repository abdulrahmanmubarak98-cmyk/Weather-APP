import requests
import os
# Hide my API key using environment variable for security
API_KEY = os.getenv("WEATHER_API_KEY")

city = input("Enter city name: ")
# Construct the API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q=lagos&appid={API_KEY}&units=metric"

# Make the API request
response = requests.get(url)
# Check if the request was successful
if response.status_code == 200:
    data = response.json()
# Parse the necessary data
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("Weather Report")
    print("-----------")
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Condition: {description}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")

else:
    print("Error fetching weather data. check city name or API key.")