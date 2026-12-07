import colorsys
import turtle

# 1. Setup the animation window
screen = turtle.Screen()
screen.bgcolor("black")  # Set background to black for vibrant colors
screen.title("Mesmerizing Rainbow Vortex")
screen.setup(width=800, height=800)

# 2. Setup the turtle pointer
t = turtle.Turtle()
t.speed(0)  # Set turtle to its fastest base speed
t.hideturtle()  # Hide the turtle cursor to focus purely on the art

# 3. Optimize animation frames
# screen.tracer(0) turns off automatic screen updates. 
# This makes the turtle draw instantly in the background, creating smooth animations.
screen.tracer(0)

# 4. Initialize animation variables
hue = 0.0
rotation_offset = 0

# 5. Main animation loop
while True:
    t.clear()  # Clear the previous frame to animate movement
    current_hue = hue

    # Draw a complex geometric spiral pattern
    for i in range(160):
        # Convert HSV (Hue, Saturation, Value) color space to RGB
        # This yields a smooth, continuous spectrum of rainbow colors
        rgb = colorsys.hsv_to_rgb(current_hue, 1.0, 1.0)
        t.pencolor(rgb)

        # Incrementally increase line thickness as the spiral grows
        t.width(i // 30 + 1)

        # Draw the geometric structure
        t.forward(i * 2)
        t.right(144 + rotation_offset)  # 144 degrees creates a star-like pattern
        t.circle(i // 2, 60)  # Adds a localized curvature to each line

        # Cycle the color hue slightly for the next line
        current_hue += 0.006

    # Update the window to display the fully rendered frame
    screen.update()

    # Shift variables to move the animation in the next frame
    hue += 0.002  # Slowly shifts the colors over time
    rotation_offset = (rotation_offset + 0.1) % 360  # Slowly rotates the entire shape
