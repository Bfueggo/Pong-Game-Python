import random
from turtle import Turtle

BALL_SPEED = 10
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("orange")
        self.penup()
        self.speed("fastest")
        self.dx = BALL_SPEED
        self.dy = BALL_SPEED

    def move(self):
        new_x=self.xcor()+self.dx
        new_y=self.ycor()+self.dy
        self.goto(new_x,new_y)

    def bounce_x(self):
        self.dx*=-1
    def bounce_y(self):
        self.dy*=-1

    def reset_ball(self):
        self.goto(0, 0)
        self.dx *= -1
        self.dy = random.choice([-10, 10])
