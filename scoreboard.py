from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Arial", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        with open('data.txt') as file:
            highest = file.read()
        self.score = 0
        self.high_score = int(highest)
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 275)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score:
            with open('data.txt', mode='w') as file:
                file.write(str(self.score))
            self.high_score = self.score
        self.score = 0
        self.update_score()

    def change_score(self):
        self.score += 1
        self.update_score()
