import requests
import json
from datetime import datetime

# url = "https://api.kanye.rest"

# response = requests.get(url)

# response.raise_for_status()

# data = response.json()

# print(data["quote"])

parameters = {
    "lat": 8.916726,
    "lng": -79.590206,
    "formatted": 0
}

url = "https://api.sunrise-sunset.org/json"

response = requests.get(url, params=parameters)

response.raise_for_status()

data = response.json()
pretty_data = json.dumps(data, indent=4)

sunrise = datetime.fromisoformat(data["results"]["sunrise"]).time()
sunset = datetime.fromisoformat(data["results"]["sunset"]).time()

print(pretty_data)
print(sunrise, sunset)