import turtle as t 
import random 

t.colormode(255)

tim = t.Turtle() # turtle object 
tim.speed("fastest") # speed of the turtle object
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

def draw_spirograph(step_size):
    for angle in range(0, 360, step_size):
        tim.setheading(angle)
        tim.color(random_color())   
        tim.circle(100)
        
draw_spirograph(2)
