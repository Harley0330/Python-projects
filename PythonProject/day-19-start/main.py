from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width = 500, height = 400)

user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ").lower()
if user_bet:
    is_race_on = True

colors = ["red","orange","yellow","green","blue","purple"]
y_position = [-70,-40,-10,20,50,80]
racers = []
for index in range(0,6):
    new_turtle = Turtle(shape ="turtle")
    new_turtle.color(colors[index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_position[index])
    racers.append(new_turtle)

while is_race_on:

    for racer in racers:
        if racer.xcor() > 230:
            is_race_on = False
            winning_color = racer.pencolor()
            if user_bet  == winning_color:
                print(f"You won. The {winning_color} turtle is the winner")
            else:
                print(f"You lost. The {winning_color} turtle is the winner")

        random_distance = random.randint(0, 10)
        racer.forward(random_distance)






screen.exitonclick()