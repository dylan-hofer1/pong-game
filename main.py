from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time



screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)
screen.listen()

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

ball = Ball()

scoreboard = Scoreboard()

screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")

screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")

game_is_on = True
while game_is_on == True:
    time.sleep(0.1)
    screen.update()
    ball.move()
    scoreboard.update_scoreboard()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()

    if ball.distance(r_paddle) < 50 and ball.xcor() > 320:
        ball.reverse()
        ball.increase_speed()
    elif ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.reverse()
        ball.increase_speed()

    if ball.xcor() > 360:
        ball.reset()
        ball.reverse()
        scoreboard.l_point()
    elif ball.xcor() < -360:
        ball.reset()
        ball.reverse()
        scoreboard.r_point()









screen.exitonclick()