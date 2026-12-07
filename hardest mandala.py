
import turtle
import math
import time
import colorsys

# ==========================================
# COSMIC MANDALA - COMPLEX SLOW TURTLE ART
# ==========================================

screen = turtle.Screen()
screen.setup(width=1000, height=1000)
screen.bgcolor("#050510")
screen.title("Ultimate Cosmic Mandala")
screen.colormode(1.0)

# Enable smooth manual animation
turtle.tracer(0, 0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.pensize(1)

# Drawing speed: increase for slower drawing
DELAY = 0.008


# ==========================================
# COLOR GENERATOR
# ==========================================

def rainbow(i, total, offset=0):
    hue = (i / total + offset) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 1.0)
    return r, g, b


# ==========================================
# SLOW DRAW HELPER
# ==========================================

def pause():
    screen.update()
    time.sleep(DELAY)


def draw_circle(radius, color):
    pen.color(color)
    pen.penup()
    pen.goto(0, -radius)
    pen.pendown()
    pen.circle(radius)
    pause()


# ==========================================
# SACRED GEOMETRY RINGS
# ==========================================

def sacred_rings():
    for radius in range(50, 401, 25):
        draw_circle(radius, "#D4AF37")

    for radius in range(60, 380, 60):
        draw_circle(radius, "#FFFFFF")


# ==========================================
# LOTUS PETAL LAYERS
# ==========================================

def lotus_layer(petals, radius, size, rotation=0):
    for i in range(petals):
        angle = 360 * i / petals + rotation

        pen.color(rainbow(i, petals, 0.15))
        pen.penup()
        pen.goto(0, 0)
        pen.setheading(angle)
        pen.forward(radius)
        pen.pendown()

        pen.setheading(angle + 45)
        pen.circle(size, 90)
        pen.left(90)
        pen.circle(size, 90)

        pen.setheading(angle + 225)
        pen.circle(size, 90)
        pen.left(90)
        pen.circle(size, 90)

        pause()


# ==========================================
# CIRCULAR ORNAMENTS
# ==========================================

def ornamental_circles(radius, count, size):
    for i in range(count):
        angle = 360 * i / count

        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))

        pen.color(rainbow(i, count, 0.4))
        pen.penup()
        pen.goto(x, y)
        pen.pendown()
        pen.circle(size)

        pause()


# ==========================================
# GEOMETRIC STAR WEB
# ==========================================

def geometric_web(radius, points, step):
    coordinates = []

    for i in range(points):
        angle = math.radians(360 * i / points)

        x = radius * math.cos(angle)
        y = radius * math.sin(angle)

        coordinates.append((x, y))

    for i in range(points):
        for j in range(i + 1, points):
            if (j - i) % step == 0:
                pen.color(rainbow(i + j, points * 2, 0.6))

                pen.penup()
                pen.goto(coordinates[i])
                pen.pendown()
                pen.goto(coordinates[j])

                pause()


# ==========================================
# SPIRAL MANDALA
# ==========================================

def spiral_mandala(turns, scale, rotation=0):
    total = turns * 360

    for i in range(total):
        angle = math.radians(i + rotation)
        radius = scale * math.sqrt(i)

        x = radius * math.cos(angle)
        y = radius * math.sin(angle)

        pen.color(rainbow(i, total, 0.7))
        pen.penup()
        pen.goto(x, y)
        pen.pendown()

        pause()


# ==========================================
# GOLDEN LOTUS CENTER
# ==========================================

def golden_lotus():
    pen.pensize(2)

    # Outer golden petals
    for i in range(24):
        angle = i * 15

        pen.color("#FFD700")
        pen.penup()
        pen.goto(0, 0)
        pen.setheading(angle)
        pen.forward(18)
        pen.pendown()

        pen.circle(22, 60)
        pen.left(120)
        pen.circle(22, 60)

        pause()

    # Inner pink petals
    for i in range(16):
        angle = i * 22.5

        pen.color("#FF69B4")
        pen.penup()
        pen.goto(0, 0)
        pen.setheading(angle)
        pen.forward(10)
        pen.pendown()

        pen.circle(14, 90)
        pen.left(90)
        pen.circle(14, 90)

        pause()

    # Central diamond
    pen.color("#00FFFF")
    pen.penup()
    pen.goto(0, 20)
    pen.pendown()

    for _ in range(4):
        pen.forward(20)
        pen.right(90)
        pause()

    # Golden center
    pen.color("#FFD700")
    pen.penup()
    pen.goto(0, -8)
    pen.pendown()
    pen.dot(16)

    pause()


# ==========================================
# MAIN DRAWING SEQUENCE
# ==========================================

# 1. Outer sacred circles
sacred_rings()

# 2. Large lotus layers
lotus_layer(24, 70, 90)
lotus_layer(36, 110, 65, 5)
lotus_layer(48, 160, 45, 3)

# 3. Circular ornaments
ornamental_circles(220, 48, 18)
ornamental_circles(280, 60, 12)
ornamental_circles(340, 72, 8)

# 4. Intricate geometric webs
geometric_web(350, 90, 3)
geometric_web(290, 84, 4)
geometric_web(220, 72, 5)

# 5. Spiral decorations
spiral_mandala(2, 0.8)
spiral_mandala(3, 0.45, 90)

# 6. Detailed golden lotus center
golden_lotus()

# ==========================================
# FINAL TITLE
# ==========================================

pen.penup()
pen.goto(0, -460)
pen.color("#FFD700")
pen.write(
    "COSMIC MANDALA",
    align="center",
    font=("Arial", 18, "bold")
)

screen.update()
turtle.done()
