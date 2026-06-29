import turtle
hexagon=turtle.Turtle()
hexagon.speed(1)
num_sides=6
side_length=70
angle=360.0/num_sides
for i in range(num_sides):
    hexagon.forward(side_length)
    hexagon.right(angle)
turtle.done()