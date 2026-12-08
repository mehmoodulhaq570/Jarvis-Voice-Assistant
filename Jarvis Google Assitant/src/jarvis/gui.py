"""GUI version: a start window, a password check, then the voice loop."""
import time
import tkinter as tk
import turtle
from tkinter import ttk

from .auth import check_password
from .main import run as run_voice_loop
from .speech import say, take_command


def show_digital_clock():
    clock = tk.Tk()
    clock.title("Clock")
    label = tk.Label(
        clock, font=("calibri", 40, "bold"), background="purple", foreground="white"
    )
    label.pack(anchor="center")

    def tick():
        label.config(text=time.strftime("%H:%M:%S %p"))
        label.after(1000, tick)

    tick()
    clock.mainloop()


def _draw_clock(hr, mn, sec, pen):
    pen.up()
    pen.goto(0, 210)
    pen.setheading(180)
    pen.color("green")
    pen.pendown()
    pen.circle(210)

    pen.up()
    pen.goto(0, 0)
    pen.setheading(90)
    for _ in range(12):
        pen.fd(190)
        pen.pendown()
        pen.fd(20)
        pen.penup()
        pen.goto(0, 0)
        pen.rt(30)

    # (colour, length, divisor for the angle)
    hands = [("white", 80, 12), ("blue", 150, 60), ("red", 110, 60)]
    for (colour, length, divisor), value in zip(hands, (hr, mn, sec)):
        pen.penup()
        pen.goto(0, 0)
        pen.color(colour)
        pen.setheading(90)
        pen.rt(value / divisor * 360)
        pen.pendown()
        pen.fd(length)


def show_analogue_clock():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.setup(width=600, height=600)
    screen.title("Analogue Clock")
    screen.tracer(0)

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.pensize(3)

    try:
        while True:
            _draw_clock(
                int(time.strftime("%I")),
                int(time.strftime("%M")),
                int(time.strftime("%S")),
                pen,
            )
            screen.update()
            time.sleep(1)
            pen.clear()
    except turtle.Terminator:
        pass  # window closed


def show_timer():
    root = tk.Tk()
    root.title("Timer")
    seconds = 0
    label = tk.Label(root, text="0 s", font="Arial 30", width=10)
    label.pack()

    def refresh():
        nonlocal seconds
        seconds += 1
        label.configure(text=f"{seconds} s")
        label.after(1000, refresh)

    label.after(1000, refresh)
    root.mainloop()


EXTRAS = {
    "display the time": show_digital_clock,
    "open analogue clock": show_analogue_clock,
    "open timer": show_timer,
}


def unlock_and_run(window):
    window.destroy()
    say("This particular file is password protected.")
    say("Kindly provide the password to Access.")
    while True:
        if check_password(input("Enter The Password  : ")):
            break
        if check_password(take_command()):
            break
    run_voice_loop(EXTRAS)


def run():
    window = tk.Tk()
    window.title("JARVIS ASSISTANT")
    window.geometry("730x510")
    window.config(bg="grey")
    ttk.Label(
        window, text="***----Welcome To Jarvis----***", font=("bold", "16")
    ).place(relx=0.3034, rely=0.123)
    ttk.Button(window, text="Start", command=lambda: unlock_and_run(window)).place(
        relx=0.425, rely=0.295
    )
    ttk.Button(window, text="Exit", command=window.destroy).place(
        relx=0.425, rely=0.555
    )
    window.mainloop()


if __name__ == "__main__":
    run()
