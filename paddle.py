from turtle import Turtle

MOVE_DISTANCE = 13
UP = 90
DOWN = 270


class Paddle:
    def __init__(self):
        self.player_paddle = []
        self.computer_paddle = []
        for paddle in [self.computer_paddle, self.player_paddle]:
            for i in range(3):
                new_turtle = Turtle()
                new_turtle.shape("square")
                new_turtle.penup()
                new_turtle.color("white")
                new_turtle.speed("fastest")
                paddle.append(new_turtle)

        p_ycor_start = 30
        c_ycor_start = 30

        for segment in self.player_paddle:
            segment.goto(-382, p_ycor_start)
            p_ycor_start -= 20
        for item in self.computer_paddle:
            item.goto(375, c_ycor_start)
            c_ycor_start -= 20

    def move_up(self, x):
        if x == "player":
            for n in self.player_paddle:
                n.setheading(UP)
                n.forward(MOVE_DISTANCE)
        elif x == "computer":
            for n in self.computer_paddle:
                n.setheading(UP)
                n.forward(MOVE_DISTANCE)
        else:
            pass

    def move_down(self, x):
        if x == "player":
            for n in self.player_paddle:
                n.setheading(DOWN)
                n.forward(MOVE_DISTANCE)
        elif x == "computer":
            for n in self.computer_paddle:
                n.setheading(DOWN)
                n.forward(MOVE_DISTANCE)
        else:
            pass
