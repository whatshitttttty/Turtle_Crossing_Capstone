from turtle import Screen
import time
from player import Player
from scoreboard import Scoreboard
import random
from car_manager import CarManager

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor('white')
screen.listen()
screen.tracer(0)

Game_Is_On = True
tim = Player()
score = Scoreboard()
car_manager = CarManager()




screen.onkey(tim.move,"Up")
while Game_Is_On:
    time.sleep(0.3)
    screen.update()


    car_manager.built()
    car_manager.move()
    if tim.ycor() > 280:
        score.update()
        car_manager.level_up()
        tim.goto(0, -280)


    # detect collision
    for car in car_manager.cars:
        if car.distance(tim) < 20:
            score.game_over()
            Game_Is_On = False


screen.exitonclick()


