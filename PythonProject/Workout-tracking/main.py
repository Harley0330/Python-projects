import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
APP_ID = os.getenv("APP_ID")
API_KEY = os.getenv("API_KEY")
GENDER = "Male"
WEIGHT_KG = 81
HEIGHT_CM = 176
AGE = 21
USERNAME = os.getenv("MY_USERNAME")
SHEET_USERNAME = os.getenv("SHEET_USERNAME")
SHEET_PASSWORD = os.getenv("SHEET_PASSWORD")
sheety_endpoint = os.getenv("SHEETY_ENDPOINT")
BEARER_TOKEN = "Basic SGFybGV5MDMzMDpOaW5qYXdhcnJpb3IxMyE="
headers = {
    "x-app-id" : APP_ID,
    "x-app-key" : API_KEY,
}


nutrients_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"
exercises = input("Tell me which exercises you did: ")

query = {
    "query": exercises,
    "gender" : GENDER,
    "weight_kg" : WEIGHT_KG,
    "height_cm" : HEIGHT_CM,
    "age" : AGE
  }

print(nutrients_endpoint)
print(query)
print(headers)

response = requests.post(url=nutrients_endpoint,json=query,headers=headers)
response.raise_for_status()
data = response.json()
today = datetime.now()
current_time = today.time()
today = today.strftime("%d/%m/%Y")
formatted_time = current_time.strftime("%H:%M:%S")
print(data)
for exercise in data["exercises"]:
    workout_details = {
            "workout":{
                "date": today,
                "time": formatted_time,
                "exercise": exercise["name"].title(),
                "duration": exercise["duration_min"],
                "calories": exercise["nf_calories"]
        }
    }
    sheet_response = requests.post(url=sheety_endpoint,json=workout_details, auth=(SHEET_USERNAME,SHEET_PASSWORD))
    sheet_response.raise_for_status()
    print(sheet_response.text)