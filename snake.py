from turtle import Turtle
STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
class Snake:
    def __init__(self):
        self.body = []
        self.createSnake()
        self.last_segment = 0

    def createSnake(self):
        for i in range(3):
            new_segment = Turtle()
            new_segment.up()
            new_segment.shape("square")
            new_segment.goto(STARTING_POSITION[i])
            new_segment.color("white")
            self.body.append(new_segment)
            self.body[0].shape("circle")
            self.body[len(self.body) - 1].shape("circle")
            self.body[0].shapesize(stretch_wid=1, stretch_len=3)

    def extend(self):
        new_segment = Turtle()
        new_segment.up()
        new_segment.shape("square")
        new_segment.goto(self.body[-1].pos())
        new_segment.color("white")
        self.body.append(new_segment)
        self.body[len(self.body) - 1].shape("circle")
        self.body[len(self.body) - 1].shapesize(stretch_wid=1, stretch_len=1)

    def up(self):
        if self.body[0].heading() != 270:
            self.body[0].setheading(90)

    def down(self):
        if self.body[0].heading() != 90:
            self.body[0].setheading(270)

    def left(self):
        if self.body[0].heading() != 0:
            self.body[0].setheading(180)

    def right(self):
        if self.body[0].heading() != 180:
            self.body[0].setheading(0)

    def move(self):
        for i in range(len(self.body) - 1, 0, -1 ):
            new_x = self.body[i - 1].xcor()
            new_y = self.body[i - 1].ycor()
            self.body[i].goto(new_x, new_y)
        self.body[0].forward(20)

    def game_over(self):
        for bodies in self.body:
            bodies.goto(1000, 1)
        self.body.clear()
        self.createSnake()
