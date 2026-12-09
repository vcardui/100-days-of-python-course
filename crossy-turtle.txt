# +----------------------------------------------------------------------------+
# | CARDUI TECH v1.0.0
# +----------------------------------------------------------------------------+
# | Copyright (c) 2026 - 2026, CARDUITECH.COM (www.carduitech.com)
# | Vanessa Reteguín <vanessa@reteguin.com>
# | Released under the MIT license
# | www.carduitech.com/license/
# +----------------------------------------------------------------------------+
# | Author.......: Vanessa Reteguín <vanessa@reteguin.com>
# | First release: July 3rd, 2022
# | Last update..: July 24th, 2022
# | WhatIs.......: Crossy Turtle - Main
# +----------------------------------------------------------------------------+

# ------------------------- Imports -------------------------
from turtle import Screen
from player_class import Player
from car_manager_class import CarManager
from scoreboard_class import Scoreboard

# ------------------------- Libraries -----------------------
import time

# ------------------------- Constraints ---------------------
FINISH_LINE_Y = 265

# ------------------------- Variables -----------------------
Level = 0

# ------------------------- Objects -------------------------
screen = Screen()

screen.setup(width=600, height=600) # DO NOT MOVE
screen.tracer(0) # DO NOT MOVE

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

# ------------------------- Functions -----------------------
def new_level():
    player.hideturtle()
    player.goto(player.start)
    player.showturtle()
    game_is_on = True
    while game_is_on:
        global Level

        time.sleep(0.1)
        screen.update()

        car_manager.create_car()
        car_manager.move_cars(Level)

        for car in range(0, len(car_manager.all_cars)):
            if car_manager.all_cars[car].distance(player) < 25:
                game_is_on = False
                scoreboard.game_over()
                return False

        if FINISH_LINE_Y <= player.ycor():
            game_is_on = False
            scoreboard.new_point()
            Level += 1

# ------------------------- Code ---------------------------
# Screen settings


screen.listen()
screen.onkey(player.up, "Up")


player_is_alive = True
while player_is_alive:
    if new_level() == False:
        player_is_alive = False

screen.exitonclick()
"""
    counter = 0
    for car in car_manager.all_cars:
        print(car_manager.all_cars[counter].distance(player))
        counter += 1
"""
