# 1) Import the turtle library
import turtle

# 2) Set up the drawing screen
screen = turtle.Screen()
screen.bgcolor("orange")          # Set background color
screen.setup(width=600, height=600)  # Set screen size

# 3) Create a Turtle object
polygon = turtle.Turtle()

# 4) Store polygon details
num_sides = 6
side_length = 100
angle = 360.0 / num_sides

# 5) Draw the polygon
for _ in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)

# 6) Keep the window open
turtle.done()
print("by jason")