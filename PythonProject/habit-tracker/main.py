import requests
from datetime import date, datetime
pixela_endpoint = "https://pixe.la/v1/users"
TOKEN = "ayokomagthesis"
USERNAME = "sarapburnek"
ID = "food123"
user_params = {
    "token": TOKEN,
    "username" : USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor" : "yes",
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id" : ID,
    "name" : "Food Graph",
    "unit" : "calories",
    "type" : "float",
    "color" : "momiji"
}

headers = {
    "X-USER-TOKEN" : TOKEN
}
# response = requests.post(url=graph_endpoint,json=graph_config, headers=headers)
# print(response.text)

today = datetime.now()
format_today = today.strftime("%Y%m%d")
pixel_config = {
    "date" : format_today,
    "quantity" : "1153.25",
}

post_pixel_endpoint = f"{graph_endpoint}/{ID}"
# response = requests.post(url=post_pixel_endpoint, json=pixel_config, headers=headers)
# print(response.text)

print(format_today)
update_pixel_endpoint = f"{post_pixel_endpoint}/{format_today}"

update_pixel_config = {
    "quantity" : input("How many calories did you burn today? ")
}

response = requests.put(url=update_pixel_endpoint, json=update_pixel_config, headers=headers)
print(response.text)

# Delete
# response = requests.delete(url=update_pixel_endpoint, headers=headers)
# print(response)