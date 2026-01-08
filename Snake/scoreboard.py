from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Arial", 16, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.goto(0,270)
        self.score = 0
        with open("highscore.txt", mode='r') as file:
            highscore = file.read()
            self.highscore = int(highscore)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.highscore}",align=ALIGNMENT, font=FONT)

    def increment_score(self):
        self.score += 1
        self.update_score()

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
        self.score = 0
        with open("highscore.txt", mode='w') as file:
            file.write(str(self.highscore))
        self.update_score()

    def update_highscore(self):
        self.highscore = self.score








