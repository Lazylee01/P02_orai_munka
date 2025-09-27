# órai munka beadandó - alakzat rajzolása - E9SVZ0

import turtle

# def
def rajzolas():
    turtle.clear()
    turtle.penup()
    turtle.goto(-75, -75)
    turtle.pendown()
    turtle.pensize(5)
    turtle.pencolor('yellow')

    for i in range(5):
        turtle.forward(150)
        turtle.left(72)

#app
ablak = turtle.Screen()
turtle.bgcolor('silver')
turtle.hideturtle()

    #info
turtle.penup()
turtle.goto(0, 0)
turtle.write('Rajzolás indítása "h" betűvel\nAblak bezárása "q" beűvel', align='center', font=('Arial', 20, 'bold'))

turtle.listen()
turtle.onkey(rajzolas, 'h')
turtle.onkey(turtle.bye, 'q')
turtle.mainloop()