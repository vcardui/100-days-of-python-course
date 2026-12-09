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
# | WhatIs.......: Scoreboard - Class
# +----------------------------------------------------------------------------+

# ------------------------- Imports -------------------------
from turtle import Turtle

# ------------------------- Constraints ---------------------
ALIGNMENT = 'center'
FONT = ("Courier", 24, "normal")

# ------------------------- Class ---------------------
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.goto(-230,270)
        self.pencolor("black")
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def new_point(self):
        self.clear()
        self.score += 1
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER", align=ALIGNMENT, font=FONT)