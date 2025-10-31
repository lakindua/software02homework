import requests
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="geoapi")

municipality = input("Enter municipality name: ")

location = geolocator.geocode(municipality)

if location:
    lat = location.latitude
    lon = location.longitude

    api_key = "7bc1c8b9e0be559d985fb4c484cf9713"
    base_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}"
    response = requests.get(base_url)

    if response.status_code == 200:
        location = response.json()
        description = location["weather"][0]["description"]
        print(f"\nWeather description: {description}")
        temp = location['main']['temp']-273.15
        print(f"Temperature: {temp:.2f} celsius")
    else:
        print(response.status_code)
else:
    print("Invalid input")