from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.setpos(0,0)
        self.setheading(45)
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce(self):
        self.y_move *= -1

    def reverse(self):
        self.x_move *= -1

    def reset(self):
        self.hideturtle()
        self.penup()
        self.goto(0, 0)
        self.showturtle()

    def increase_speed(self):
        self.move_speed += 0.3