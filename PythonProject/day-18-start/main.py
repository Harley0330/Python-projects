import turtle
from turtle import Turtle, Screen
import random
def draw_shape(turtle,sides):
    angle = 360 / sides
    for _ in range(sides):
        turtle.forward(80)
        turtle.right(angle)

def draw_spirograph(size):
    for _ in range(int(360 / size)):
        tim.circle(100)
        tim.color(random_color())
        current = tim.heading()
        new_heading = current + size
        tim.setheading(new_heading)


turtle.colormode(255)
def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    color = (r,g,b)
    return color

directions = [0,90,180,270]
tim = Turtle()
tim.fillcolor("Black")
tim.speed("fastest")

draw_spirograph(5)





screen = Screen()
screen.exitonclick()