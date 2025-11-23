import requests
import smtplib

my_email = "endeavorburner@gmail.com"
password = "scflyfirugimvqqt"

api_key = "32ad5afa006287101260701069a2750e"
lat = 14.477890
lon = 121.028931

parameters = {
    "lat" :  14.477890,
    "lon" : 121.028931,
    "appid" : api_key,
    "cnt" : 4
}
response = requests.get(url=f"https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
data = response.json()

will_rain = False
weather_list = data["list"]
for weather in weather_list:
    condition_code = weather["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=my_email,
                            msg=f"Subject:Rain\n\nIt's about to rain, bring an umbrella!")
        print("Email sent!")
