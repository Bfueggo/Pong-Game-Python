from turtle import Turtle

FONT = ("Fixedsys", 36, "bold")


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.player_score = 0
        self.computer_score = 0
        self.player_score_label = Turtle()
        self.computer_score_label = Turtle()
        for label in [self.player_score_label, self.computer_score_label]:
            label.speed("fastest")
            label.penup()
            label.hideturtle()
            label.color("white")

        self.player_score_label.goto(-80, 165)
        self.computer_score_label.goto(+50, 165)
        self.player_score_label.write(self.player_score, font=FONT)
        self.computer_score_label.write(self.computer_score, font=FONT)

    def update_score_table(self, x):
        if x == "player":
            self.player_score_label.clear()
            self.player_score += 1
            self.player_score_label.write(self.player_score, font=FONT)
        elif x == "computer":
            self.computer_score_label.clear()
            self.computer_score += 1
            self.computer_score_label.write(self.computer_score, font=FONT)
        else:
            pass

    def display_winner(self, text):
        winner = Turtle()
        winner.hideturtle()
        winner.color("white")
        winner.penup()
        winner.goto(0, 0)
        winner.write(text, align="center", font=("Fixedsys", 48, "bold"))
