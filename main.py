from turtle import Turtle, Screen
from name_write import Name

import pandas as pd
turtle = Turtle()
screen = Screen()
image = "India-outline-map.gif"
screen.addshape(image)
turtle.shape(image)
data = pd.read_csv("Indian_States_Formatted.csv")
state_count = []
while len(state_count) < 28:

    answer_state = screen.textinput(title=f"{len(state_count)}/28 States Guessed", prompt = "What's the state name?").title()
    state_list = data.state.to_list()
    if answer_state == "Exit":
        missed_state = []
        for state in state_list:
            if state not in state_count:
                missed_state.append(state)
        new_data = pd.DataFrame(missed_state)
        new_data.to_csv("states_that_you_missed.csv")
        break
    if answer_state in state_list and answer_state not in state_count:
        state_data = data[data.state == answer_state]
        x_cor = state_data.x.item()
        y_cor = state_data.y.item()
        Name(x = x_cor, y = y_cor, state_name= answer_state)
        state_count.append(answer_state)
        
            
















