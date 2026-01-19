import time
from turtle import Screen
from snake import Snake
from food import Food
from score import Score

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.tracer(0)
snake = Snake()
food = Food()
score = Score()

flag = True

screen.listen()
screen.onkey(key="Up", fun=snake.up)
screen.onkey(key="Down", fun=snake.down)
screen.onkey(key="Left", fun=snake.left)
screen.onkey(key="Right", fun=snake.right)

while flag:
    screen.update()
    time.sleep(0.1)
    snake.move()
    flag = True
    if snake.body[0].distance(food) < 15:
        food.replenish()
        score.update_score()
        snake.extend()

    if snake.body[0].xcor() > 280  or snake.body[0].xcor() < -280 or  snake.body[0].ycor() > 280 or snake.body[0].ycor() < -280:
        snake.game_over()
        score.reset_score()

    for segment in snake.body[1:]:
        if snake.body[0].distance(segment) < 10:
            snake.game_over()
            score.reset_score()

screen.exitonclick()