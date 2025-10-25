from turtle import *
from time import *
from random import *

t  = Turtle()

scr = t.getscreen()
scr.listen()

t.speed(0)
t.pensize(2)
t.color("red")
t.pen = 2



def text():
    scr.onkey(None, 't')
    txt = input("введите текст:")
    size = input("введите размер:")
    t.write(txt,size,font=('Arial',size,'normal'))
    scr.onkey(text, 't')

def circ():
    scr.onkey(None, 'c')
    size = input("введите размер:")
    t.circle(size)
    scr.onkey(circ, 'c')

def pen_plus():
    t.pen += 1
    t.pensize(t.pen)

def pen_minus():
    if t.pen > 1:
        t.pen -= 1
        t.pensize(t.pen)


def draw(x, y):
    t.goto(x,y)


def move(x, y):
    t.penup()
    t.goto(x,y)
    t.pendown()

def step_right():
    t.goto(t.xcor() + 5, t.ycor())
def step_left():
    t.goto(t.xcor() - 5, t.ycor())
def step_up():
    t.goto(t.xcor(), t.ycor() + 5)
def step_down():
    t.goto(t.xcor(), t.ycor() - 5)

scr.onkey(step_right, 'right')
scr.onkey(step_left, 'left')
scr.onkey(step_up, 'up')
scr.onkey(step_down, 'down')
scr.onkey(lambda:t.color('green'), "1")
scr.onkey(lambda:t.color('red'), "2")
scr.onkey(lambda:t.color('orange'), "3")
scr.onkey(lambda:t.color('salmon'), "4")
scr.onkey(lambda:t.color('blue'), "5")
scr.onkey(pen_plus, 'e')
scr.onkey(pen_minus, 'q')
scr.onkey(lambda:t.begin_fill(), 'f')
scr.onkey(lambda:t.end_fill(), 'v')
scr.onkey(text, 't')
scr.onkey(circ, 'c')

t.ondrag(draw)
scr.onscreenclick(move)