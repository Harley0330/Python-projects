import turtle

import colorgram
from turtle import Turtle, Screen
import random

# rgb_colors = []
# colors = colorgram.extract('image.jpg',10)
# for color in colors:
#     r = color.rgb[0]
#     g = color.rgb[1]
#     b = color.rgb[2]
#     new_color = (r,g,b)
#     rgb_colors.append(new_color)
#
# print(rgb_colors)
color_list = [(219, 173, 124), (159, 180, 190), (134, 73, 53), (49, 102, 153), (118, 82, 93), (179, 140, 150), (41, 46, 65)]
t = Turtle()
turtle.colormode(255)
t.shape("circle")
t.penup()
t.setheading(225)
t.forward(250)
t.setheading(0)
t.hideturtle()
t.speed("fastest")
number_of_dots = 100
for num in range(1,number_of_dots+1):

    t.color(random.choice(color_list))
    t.dot(30)
    t.penup()
    t.forward(50)
    if num % 10 == 0:
        t.setheading(90)
        t.forward(50)
        t.setheading(180)
        t.forward(500)
        t.setheading(0)






screen = Screen()
screen.exitonclick()


