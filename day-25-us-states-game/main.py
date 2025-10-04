import turtle
import pandas

states = []

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

data = pandas.read_csv("50_states.csv")



for i in data.state:
    states.append(i)

print(states)

while True:
    state = screen.textinput("State Memorize", "Write your State:")
    if state is None:
        break
    elif state in states:

        x = data.loc[data["state"] == state, "x"].iloc[0]
        y = data.loc[data["state"] == state, "y"].iloc[0]

        print(x, y)
        guessed_state = state
        our_state_turtle= turtle.Turtle()
        our_state_turtle.penup()
        our_state_turtle.hideturtle()
        our_state_turtle.goto(x,y)
        our_state_turtle.write(state,True, align="center", font=("Arial", 5, "bold"))

# def get_mouse_click_coor(x, y):
#     print(x, y)
#
#
# turtle.onscreenclick(get_mouse_click_coor)

#data["state"] == "Arkansas" → satır maskesi (Arkansas olan satırlar True)

#.loc[mask, "x"] → o satırların x sütununu seçer

#.iloc[0] → ilk eşleşen satırın değerini alır



screen.exitonclick()
