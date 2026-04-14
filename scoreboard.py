from turtle import Turtle

SCORE = 0
t = Turtle()

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()

    def score(self):
        # t = Turtle()
        t.color("green")
        t.penup()
        t.hideturtle()
        t.goto(0, 265)
        t.write(arg=f"Score : {SCORE}", align="center", font=("Courier", 22, "normal"))

    def clean(self):
        t.clear()

    def game_over(self):
        t.color("red")
        t.goto(0, 0)
        t.write("Game Over", align="center", font=("Courier", 40, "normal"))