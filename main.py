from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

WIN_SCORE = 10

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("PONG")
screen.tracer(0)

#load in paddles
scoreboard = Scoreboard()
ball = Ball()
l_paddle = Paddle(-350, 0)
r_paddle = Paddle(350, 0)

screen.listen()
screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")
screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")

def pong():
    game_on = True
    while game_on:
        time.sleep(ball.move_speed)
        screen.update()
        ball.move()
        if ball.ycor() > 280 or ball.ycor() < -280:
            ball.bounce()

        if (ball.distance(r_paddle) < 50 and ball.xcor() > 330) or (ball.distance(l_paddle) < 50 and ball.xcor() < -330):
            ball.collision()

        if ball.xcor() > 380:
            ball.reset_position()
            scoreboard.l_point()
            scoreboard.update_score()

        if ball.xcor() < -380:
            ball.reset_position()
            scoreboard.r_point()
            scoreboard.update_score()

        if scoreboard.l_score == WIN_SCORE:
            scoreboard.win_message("Player 1 WINS")
            game_on = False

        elif scoreboard.r_score == WIN_SCORE:
            scoreboard.win_message("Player 2 WINS")
            game_on = False

pong()






screen.exitonclick()
