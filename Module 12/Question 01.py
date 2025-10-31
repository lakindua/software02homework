import requests

base_url = "https://api.chucknorris.io/jokes/random"
response = requests.get(base_url)
joke = response.json()

print(f"\nJoke: {joke['value']}")