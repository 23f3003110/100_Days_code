from turtle import Turtle, Screen
tim = Turtle()
screen = Screen()
tim.penup()

def move_forwards():
    tim.forward(10)
    tim.setheading(90)
    tim.forward(200)
    tim.setheading(180)
    tim.forward(100)
    tim.setheading(270)
    tim.forward(200)
    tim.setheading(0)
    tim.forward(100)
screen.listen()
screen.onkey(key='space', fun=move_forwards)
screen.exitonclick()