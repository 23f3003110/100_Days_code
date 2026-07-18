import turtle as t 

tim = t.Turtle()




# calculate the angle for the shapes 
def draw_shape(num_sides):
    angle = (360/num_sides)
    for i in range(num_sides):
        tim.forward(70)
        tim.right(angle)
        
        
for shapes in range(3,20):
    draw_shape(shapes)


    
