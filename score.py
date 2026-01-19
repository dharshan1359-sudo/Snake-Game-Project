from turtle import Turtle, Screen
screen = Screen()

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.scoring = 0
        self.high_score = 0
        self.scored()
        with open("data.txt", "r") as file:
            highscore = file.read()
        self.high_score = int(highscore)
        self.write(f"Your score is : {self.scoring} High Score : {self.high_score} ", align="left", font=("Arial", 20, "bold"))

    def scored(self):
        self.hideturtle()
        self.up()
        self.goto(-200, 265)
        self.color("white")

    def update_score(self):
        self.scoring += 1
        self.clear()
        self.write(f"Your score is : {self.scoring} High Score : {self.high_score} ", align="left", font=("Arial", 20, "bold"))

    def reset_score(self):
        if self.scoring > self.high_score:
            self.high_score = self.scoring
            with open("data.txt", "w") as file:
                file.write(f"{self.high_score}")
        self.scoring = 0
        self.clear()
        self.write(f"Your score is : {self.scoring} High Score : {self.high_score} ", align="left", font=("Arial", 20, "bold"))