from turtle import Turtle

MOVE_DISTANCE = 20
class Paddle(Turtle):

    def __init__(self, position):
        super().__init__()
        self.paddle_settings(position)

    def paddle_settings(self, position):
        self.shape("square")
        self.penup()
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.color("white")
        self.goto(position)

    def up(self):
        new_y = self.ycor() + MOVE_DISTANCE
        self.goto(self.xcor(), new_y)

    def down(self):
        new_y = self.ycor() - MOVE_DISTANCE
        self.goto(self.xcor(),new_y)



