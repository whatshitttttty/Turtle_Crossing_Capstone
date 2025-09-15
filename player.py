# controlling turtle go cross the road
from turtle import Turtle

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color('black')
        self.goto(0,-280)
        self.shape('turtle')
        self.setheading(90)

    def move(self):
        new_ycor = (self.ycor() + 20)
        self.goto(self.xcor(), new_ycor)
