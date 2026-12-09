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
# | WhatIs.......: Player - Class
# +----------------------------------------------------------------------------+

# ------------------------- Imports -------------------------
from turtle import Turtle

# ------------------------- Constraints ---------------------
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

# ------------------------- Class ---------------------
class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.start = STARTING_POSITION
        self.shape("turtle")
        self.penup()
        self.color("green")
        self.setheading(90)
        self.goto(self.start)
        self.speed("fastest")

    def up(self):
        self.forward(MOVE_DISTANCE)