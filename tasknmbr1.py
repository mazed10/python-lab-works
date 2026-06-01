import turtle
import random

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.penup()

colors = ["red", "blue", "green", "purple", "yellow", "orange", "cyan"]

def splash(x, y):
    t.goto(x, y)
    t.color(random.choice(colors))
    
    t.begin_fill()
    for i in range(3):   # triangle
        t.forward(40)
        t.left(120)
    t.end_fill()

screen.onscreenclick(splash)

turtle.done()