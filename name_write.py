from turtle import Turtle

class Name(Turtle):
    def __init__(self,x,y, state_name):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(x,y)
        self.write(state_name)