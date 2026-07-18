import turtle as t
import random
tim = t.Turtle()


directions = [0,90,180,270]
t.colormode(255) # changing the colormode of the turtle module not object 
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

tim.pensize(16)
tim.speed("fastest")

    
for _ in range(200):

    tim.color((random_color()))
    tim.forward(30)
    tim.setheading(random.choice(directions))
        
