# level and game over sign

from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(-270,270)
        self.level = 1
        self.write(f'Level: {self.level}', align='left', font=('Arial', 16))
    def update(self):
        self.clear()
        self.level += 1
        self.write(f'Level: {self.level}', align='left', font=('Arial', 16))
    def game_over(self):
        self.goto(0, 0)
        self.write(f'Game Over!💀', align='left', font=('Arial', 16))
