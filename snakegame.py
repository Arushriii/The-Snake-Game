#create snake body, move snake, control snake
#detect collsion wtih food
#create scorebaord, detect collsion with wall
#detect collision with tail

from turtle import Screen, Turtle
import time
from sankegame_snakemovement import Snake
from snakegame_snakefood import Food
from snakegame_scoreboard import Scoreboard

screen=Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("MY SNAKE GAME!")
screen.tracer(0)

snake= Snake()
food= Food()
scoreboard= Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


"""segment1=Turtle("square")
segment1.color("white")

segment2=Turtle("square")
segment2.color("white")
segment2.goto(-20, 0)

segment3=Turtle("square")
segment3.color("white")
segment3.goto(-40,0)"""




game_is_on=True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    
    snake.move()

    #collision
    if snake.head.distance(food) < 15:
        print("nom nom nom")
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    #detect wall collision
    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        game_is_on= False
        scoreboard.game_over()

    #detect tail collision- if head with tail collision then game over
    for segment in snake.segments[1:]: #slicing..passes the array from element 1 onwards. skipping the head
        if snake.head.distance(segment) < 10:
            game_is_on=False
            scoreboard.game_over()

    
screen.exitonclick()
