# building a hirst painting using turtle module and colorgram module
import colorgram
import turtle as turtle_module 
import random
colors = colorgram.extract('img.jpg', 30)
rgb_color = []

for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_color = (r, g, b)
    rgb_color.append(new_color)     
    
rgb_colors_list = [color for color in rgb_color if not (
    color[0] > 230 and color[1] > 230 and color[2] > 230
)]
tim = turtle_module.Turtle()
tim.speed("fastest")

tim.penup()
tim.hideturtle()
turtle_module.colormode(255)


tim.setheading(225)
tim.forward(350)
tim.setheading(0)
number_of_dots = 100
for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(rgb_colors_list))
    tim.forward(50)
    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)




screen = turtle_module.Screen()
screen.exitonclick()






























