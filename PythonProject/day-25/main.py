import pandas

# # data = pandas.read_csv("weather_data.csv")
# #
# # data_dict = data.to_dict()
# #
# # print(data_dict)
# #
# # temp_list = data["temp"].to_list()
# # print(temp_list)
# #
# # print(data.temp.max())
# # print(data[data.temp == data.temp.max()])
#
#
# #Create a dataframe from scratch
# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "scores" : [76,56,65]
# }
#
# data = pandas.DataFrame(data_dict)
# data.to_csv("new_data.csv")

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
fur_color = data.groupby("Primary Fur Color")["Unique Squirrel ID"].nunique().sort_values()
fur_color.to_csv("squirrel_count.csv")

grey_squirrels_count = len(data[data["Primary Fur Color"] == "Gray"])
red_squirrels_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
black_squirrels_count = len(data[data["Primary Fur Color"] == "Black"])

squirrels_dict = {
    "Fur Color": ["Gray","Cinnamon","Black"],
    "Count" : [grey_squirrels_count,red_squirrels_count,black_squirrels_count]
}

df = pandas.DataFrame(squirrels_dict)
df.to_csv("squirrel_count_2.csv")
