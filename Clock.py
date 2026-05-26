from tkinter import *
from datetime import datetime
import math

# ==========================
# Window Setup
# ==========================
root = Tk()
root.title("Premium Analog & Digital Clock")
root.geometry("800x750")
root.configure(bg="black")
root.resizable(False, False)

# ==========================
# Heading
# ==========================
title = Label(
    root,
    text="ANALOG & DIGITAL CLOCK",
    font=("Helvetica", 24, "bold"),
    bg="black",
    fg="white"
)
title.pack(pady=10)

# ==========================
# Canvas
# ==========================
canvas = Canvas(
    root,
    width=500,
    height=500,
    bg="black",
    highlightthickness=0
)
canvas.pack()

center_x = 250
center_y = 250
radius = 220

# Clock Border
canvas.create_oval(
    center_x-radius,
    center_y-radius,
    center_x+radius,
    center_y+radius,
    outline="white",
    width=6
)

# Hour Markers
for i in range(60):

    angle = math.radians(i * 6 - 90)

    if i % 5 == 0:
        inner = 180
        width = 4
    else:
        inner = 195
        width = 2

    x1 = center_x + inner * math.cos(angle)
    y1 = center_y + inner * math.sin(angle)

    x2 = center_x + 210 * math.cos(angle)
    y2 = center_y + 210 * math.sin(angle)

    canvas.create_line(
        x1, y1, x2, y2,
        fill="white",
        width=width
    )

# Numbers
for num in range(1, 13):

    angle = math.radians(num * 30 - 90)

    x = center_x + 155 * math.cos(angle)
    y = center_y + 155 * math.sin(angle)

    canvas.create_text(
        x,
        y,
        text=str(num),
        fill="white",
        font=("Helvetica", 20, "bold")
    )

# ==========================
# Digital Time Label
# ==========================
digital_label = Label(
    root,
    font=("Consolas", 32, "bold"),
    bg="black",
    fg="white"
)
digital_label.pack(pady=15)

# ==========================
# Date Label
# ==========================
date_label = Label(
    root,
    font=("Helvetica", 18),
    bg="black",
    fg="white"
)
date_label.pack()

# ==========================
# Clock Update Function
# ==========================
def update_clock():

    canvas.delete("hands")

    now = datetime.now()

    hour = now.hour % 12
    minute = now.minute
    second = now.second

    # Digital Time
    digital_label.config(
        text=now.strftime("%H:%M:%S")
    )

    # Date
    date_label.config(
        text=now.strftime("%A, %d %B %Y")
    )

    # Angles
    hour_angle = math.radians(
        (hour * 30) + (minute * 0.5) - 90
    )

    minute_angle = math.radians(
        minute * 6 - 90
    )

    second_angle = math.radians(
        second * 6 - 90
    )

    # Hour Hand
    hx = center_x + 100 * math.cos(hour_angle)
    hy = center_y + 100 * math.sin(hour_angle)

    canvas.create_line(
        center_x, center_y,
        hx, hy,
        fill="white",
        width=8,
        tags="hands"
    )

    # Minute Hand
    mx = center_x + 150 * math.cos(minute_angle)
    my = center_y + 150 * math.sin(minute_angle)

    canvas.create_line(
        center_x, center_y,
        mx, my,
        fill="white",
        width=5,
        tags="hands"
    )

    # Second Hand
    sx = center_x + 170 * math.cos(second_angle)
    sy = center_y + 170 * math.sin(second_angle)

    canvas.create_line(
        center_x, center_y,
        sx, sy,
        fill="red",
        width=2,
        tags="hands"
    )

    # Center Circle
    canvas.create_oval(
        240, 240,
        260, 260,
        fill="white",
        outline="white",
        tags="hands"
    )

    root.after(1000, update_clock)

# Start Clock
update_clock()

root.mainloop()