import turtle
tanush = turtle.Turtle()
def square(angle, distance):
    tanush.left(angle)
    tanush.forward(distance)
    tanush.left(90)
    tanush.forward(distance)
    tanush.left(90)
    tanush.forward(distance)
    tanush.left(90)
    tanush.forward(distance)
square(20,100)
square(90+20,100)
square(90+20,100)
turtle.done()

