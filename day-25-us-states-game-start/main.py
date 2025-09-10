import pandas
from turtle import Turtle,Screen
screen = Screen()
screen.title('US States game')
image = "blank_states_img.gif"
screen.addshape(image)
turtle = Turtle()
turtle.shape(image)
guessed_state = []
while len(guessed_state) < 50:

    answer_state = screen.textinput(title=f"{len(guessed_state)}/50 correct", prompt="Guess another state's name").title()
    data = pandas.read_csv("50_states.csv")
    all_states = data['state'].to_list()
    if answer_state == 'Exit':
        missing_state = [states for states in all_states if states not in guessed_state]
        new_data = pandas.DataFrame(missing_state)
        new_data.to_csv("States_to_learn.csv")
        break
    if answer_state in all_states:
        guessed_state.append(answer_state)
        t = Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(x=int(state_data.x), y=int(state_data.y))
        t.write(answer_state)