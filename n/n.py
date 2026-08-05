import turtle
import math
tanush = turtle.Turtle()
tanush.right(30)
for i in range(10):
    tanush.forward(math.sqrt(i)*-1)
    tanush.left(i%9)

tanush.left(180)
for i in range(10):
    tanush.forward(math.sqrt(i)*1)
    tanush.left(i%9)

turtle.done()

