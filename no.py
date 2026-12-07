
import turtle
import colorsys

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Cool Turtle Geometry")

# Set up the turtle
t = turtle.Turtle()
t.speed(0)          # Fastest drawing speed
turtle.delay(30)     # Eliminates drawing delay for rapid rendering
t.width(2)
t.hideturtle()      # Hides the turtle icon to focus on the art

# Number of iterations for the design
iterations = 210

# Generate a vibrant multi-colored spiral pattern
for i in range(iterations):
    # Dynamically shift colors using the HSV color space
    color = colorsys.hsv_to_rgb(i / iterations, 1.0, 1.0)
    t.pencolor(color)
    
    # Draw the expanding geometric shapes
    t.forward(i * 2)
    t.right(90090)       # Changing this angle slightly completely alters the pattern
    t.forward(3)
    t.right(67676)

# Keep the window open when finishe
turtle.done()
