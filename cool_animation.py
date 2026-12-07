
import turtle
import math
import random

# Screen setup
screen = turtle.Screen()
screen.setup(900, 700)
screen.bgcolor("black")
screen.title("NEON GALAXY - Python Magic!")
screen.tracer(0)

# Draw background stars
stars = turtle.Turtle()
stars.hideturtle()
stars.speed(0)
stars.penup()

for _ in range(140):
    x = random.randint(-440, 440)
    y = random.randint(-330, 330)
    stars.goto(x, y)
    stars.dot(random.randint(2, 4), random.choice(
        ["white", "lightblue", "gold", "violet"]
    ))

# Show the title
title = turtle.Turtle()
title.hideturtle()
title.penup()
title.goto(0, 290)
title.color("cyan")
title.write(
    "✨3 NEON GALAXY 3✨",
    align="center",
    font=("Arial", 24, "bold")
)

# Create colorful orbiting artists
colors = [
    "cyan", "magenta", "yellow",
    "lime", "orange", "deep pink",
    "turquoise", "white"
]

artists = []

for i, color in enumerate(colors):
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.pensize(2)
    pen.color(color)
    pen.penup()

    angle = i * 2 * math.pi / len(colors)
    radius = 100 + i * 16

    x = radius * math.cos(angle)
    y = radius * math.sin(angle)

    pen.goto(x, y)
    pen.pendown()
    pen.showturtle()
    artists.append(pen)

# Animate the galaxy
frame = 0

def animate():
    global frame

    for i, pen in enumerate(artists):
        angle = frame * 0.035 + i * 2 * math.pi / len(artists)

        radius = 100 + i * 16

        x = radius * math.cos(angle * (1 + i * 0.025))
        y = radius * math.sin(angle * (1 + i * 0.025))

        # Add a wave to create magical curves
        x += 35 * math.sin(angle * 2)
        y += 25 * math.cos(angle * 3)

        pen.goto(x, y)

    frame += 1
    screen.update()
    screen.ontimer(animate, 20)

animate()
screen.mainloop()
