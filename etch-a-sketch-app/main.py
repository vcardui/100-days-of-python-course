# +----------------------------------------------------------------------------+
# | CARDUI TECH v1.0.0
# +----------------------------------------------------------------------------+
# | Copyright (c) 2026 - 2026, CARDUITECH.COM (www.carduitech.com)
# | Vanessa Reteguín <vanessa@reteguin.com>
# | Released under the MIT license
# | www.carduitech.com/license/
# +----------------------------------------------------------------------------+
# | Author.......: Vanessa Reteguín <vanessa@reteguin.com>
# | First release: June 7th, 2022
# | Last update..: June 7th, 2022
# | WhatIs.......: Etch A Sketch App - Main
# +----------------------------------------------------------------------------+
"""
W = Forwards
S = Backwards
A = Counter-Clockwise
D = Clockwise
C = Clear drawing
"""

# ------------------------- Libraries -----------------------
from turtle import Turtle, Screen

# ------------------------- Objects -------------------------
tim = Turtle()
screen = Screen()

# ------------------------- Functions -----------------------
def move_forwards():
    tim.forward(10)

def move_backward():
    tim.backward(10)

def move_counter_clockwise():
    tim.left(10)

def move_clockwise():
    tim.right(10)

def clear_drawing():
    tim.reset()
    tim.clear()

# ------------------------- Code ---------------------------
screen.listen()
screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="a", fun=move_counter_clockwise)
screen.onkey(key="d", fun=move_clockwise)
screen.onkey(key="c", fun=clear_drawing)

screen.exitonclick()
