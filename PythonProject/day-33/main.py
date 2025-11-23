import requests
from datetime import datetime, timezone
import smtplib
MY_LAT = 14.609054
MY_LONG = 121.022255
parameters = {
    "lat" : MY_LAT,
    "lng" : MY_LONG,
    "formatted" : 0
}

response = requests.get(url="https://api.sunrise-sunset.org/json", params=parameters,)
response.raise_for_status()

data = response.json()

sunrise = datetime.fromisoformat(data["results"]["sunrise"])
sunset = datetime.fromisoformat(data["results"]["sunset"])
time_now = datetime.now(timezone.utc)


print(sunrise)
print(sunset)
print(time_now)
