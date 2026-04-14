from turtle import Screen
from scoreboard import Scoreboard
from food import Food
from snake import Snake
import logic
import time
import tkinter

X_BOUNDARY = 280
Y_BOUNDARY = 280

def restart():
    restart = tkinter.messagebox.askyesno("Restart", "Do you want to restart?")
    if restart == True:
        screen.clear()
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

        if snake.head.xcor() > X_BOUNDARY:
            snake.head.goto(-X_BOUNDARY, snake.head.ycor())
        elif snake.head.xcor() < -X_BOUNDARY:
            snake.head.goto(X_BOUNDARY, snake.head.ycor())
        elif snake.head.ycor() > Y_BOUNDARY:
            snake.head.goto(snake.head.xcor(), -Y_BOUNDARY)
        elif snake.head.ycor() < -Y_BOUNDARY:
            snake.head.goto(snake.head.xcor(), Y_BOUNDARY)

        for segment in snake.segments[1:]:
            if snake.head.distance(segment) < 15:
                game_on = False
                scoreboard.game_over()

        if game_on == False:
            restart()

        scoreboard.score()
game()

screen.exitonclick()
