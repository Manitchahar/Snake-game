from turtle import Screen

import scoreboard
from scoreboard import Scoreboard
from food import Food
from snake import Snake
import logic
import time
import tkinter

def restart():
    restart = tkinter.messagebox.askyesno("Restart", "Do you want to restart?")
    if restart == True:
        screen.clear()
        scoreboard.SCORE = 0
        game()

def game():
    global screen
    screen = Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("black")
    screen.title("Snake Game")
    screen.tracer(0)

    snake = Snake()
    food = Food()
    scoreboard = Scoreboard()

    screen.listen()
    screen.onkey(snake.up,"Up")
    screen.onkey(snake.down, "Down")
    screen.onkey(snake.left, "Left")
    screen.onkey(snake.right, "Right")

    game_on = True
    while game_on:
        screen.update()
        time.sleep(0.1)
        snake.move()

        if snake.head.distance(food) < 15:
            food.refresh()
            snake.extend()
            scoreboard.clean()
            logic.increase_score()

        if snake.head.xcor() > 280 or snake.head.xcor() < -299:
            # game_on = False
            # scoreboard.game_over()
            snake.head.goto(-snake.head.xcor(), snake.head.ycor())

        elif snake.head.ycor() < -280 or snake.head.ycor() > 280:
            snake.head.goto(snake.head.xcor(), -snake.head.ycor())

        for segment in snake.segments[1:]:
            if snake.head.distance(segment) < 15:
                game_on = False
                scoreboard.game_over()

        if game_on == False:
            restart()

        scoreboard.score()
game()

screen.exitonclick()