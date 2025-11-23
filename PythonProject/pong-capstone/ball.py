from turtle import Turtle

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.goto(0,0)
        self.ball_settings()
        self.penup()
        self.x_move = 15
        self.y_move = 15
        self.move_speed = 0.1

    def ball_settings(self):
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.shape("circle")
        self.color("white")

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.9

    def ball_reset(self):
        self.goto(0,0)
        self.bounce_x()
        self.move_speed = 0.1




