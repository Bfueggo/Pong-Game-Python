from turtle import Turtle
START_Y = -215
END_Y = 215

class Board(Turtle):

    def __init__(self):
        super().__init__()

    def draw_center_line(self):
        self.hideturtle()
        self.penup()
        self.speed("fastest")
        self.goto(0, START_Y)
        self.pensize(3)
        self.color("white")
        self.left(90)
        while self.ycor() < END_Y:
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)
