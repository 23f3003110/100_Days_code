import turtle as t
import  random

tim = t.Turtle()

colors = ["midnight blue","green yellow","black","red","dark slate blue","dark red","yellow"]
def draw_shape(num_sides):
    angle = (360 / num_sides)
    for _ in range(num_sides):

        tim.forward(50)
        tim.right(angle)


for i in range(3,23):
    tim.color(random.choice(colors))
    draw_shape(i)
