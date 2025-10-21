from turtle import Turtle, Screen
import time

from ball import Ball
from board import Board
from paddle import Paddle
from score_board import ScoreBoard


def start_up():
    global moving_up
    moving_up = True


def stop_up():
    global moving_up
    moving_up = False


def start_down():
    global moving_down
    moving_down = True


def stop_down():
    global moving_down
    moving_down = False


screen = Screen()
screen.setup(width=800, height=450)
screen.title("Pong Game")
screen.bgcolor("midnight blue")
screen.tracer(0)

score_board = ScoreBoard()
board = Board()
board.draw_center_line()
paddle = Paddle()
screen.update()
ball = Ball()
ball.reset_ball()

screen.listen()
screen.onkeypress(start_up, "w")
screen.onkeyrelease(stop_up, "w")
screen.onkeypress(start_down, "s")
screen.onkeyrelease(stop_down, "s")

moving_up = False
moving_down = False
direction = "up"
game_over = False
while not game_over:
    screen.update()
    time.sleep(0.025)
    y_cor_head = paddle.computer_paddle[0].ycor()
    y_cor_tail = paddle.computer_paddle[-1].ycor()
    if y_cor_head > 225:
        direction = "down"
    elif y_cor_tail < -225:
        direction = "up"

    if direction == "up":
        paddle.move_up("computer")
    elif direction == "down":
        paddle.move_down("computer")

    if moving_up:
        paddle.move_up("player")
    if moving_down:
        paddle.move_down("player")

    ball.move()
    for segment in paddle.player_paddle:
        if segment.distance(ball) < 17:
            ball.bounce_x()
    for segment in paddle.computer_paddle:
        if segment.distance(ball) < 17:
            ball.bounce_x()

    if ball.ycor() > 225 or ball.ycor() < -225:
        ball.bounce_y()

    if ball.xcor() < -400:
        score_board.update_score_table("computer")
        ball.reset_ball()
        time.sleep(0.5)
    elif ball.xcor() > 400:
        score_board.update_score_table("player")
        ball.reset_ball()
        time.sleep(0.5)
    if score_board.player_score == 10:
        game_over = True
        score_board.display_winner("You Win !!")
    elif score_board.computer_score == 10:
        game_over = True
        score_board.display_winner("You Lose :(")

screen.exitonclick()
