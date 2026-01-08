import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. States Game")

image = "blank_states_img.gif"
screen.addshape(image)
screen.bgpic(image)


df = pd.read_csv("50_states.csv")
counter = 0
while counter <= 50:

    answer_state = screen.textinput(title=f"{counter}/50 States correct",prompt= "What's another state name\n")

    coordinates = df[df["state"] == answer_state]
    cor_x = int(coordinates["x"].iloc[0])
    cor_y = int(coordinates["y"].iloc[0])

    turtle.hideturtle()
    turtle.penup()
    turtle.goto(cor_x, cor_y)
    turtle.write(answer_state, align="center", font=("Arial", 8, "normal"))
    counter += 1


screen.exitonclick()