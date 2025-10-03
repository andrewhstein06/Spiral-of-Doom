#Andrew Stein
#5/20/2022
#The purpose of this program is to get input from the user and make a spiral of their liking

import turtle
try:
    floatlengthofline = float(input("Enter the length of the first line: "))
    floatturningangle = float(input("Enter the turning angle: "))
    intnumberofline = int(input("Enter the number of lines you need: "))
    intspeed = int(input("Enter the animation speed: "))


    turtle.speed(intspeed)
    for i in range(intnumberofline):
        if i % 3 == 0:
            turtle.pencolor("red")

        elif i % 3 == 1:
            turtle.pencolor("green")
                
        elif i % 3 == 2:
            turtle.pencolor("blue")

        turtle.forward(floatlengthofline)
        turtle.left(floatturningangle)
        floatlengthofline = floatlengthofline + 10

except:
    print("Something went wrong")

#Test Cases -------------------------------

#Enter the length of the first line: 10
#Enter the turning angle: 75
#Enter the number of lines you need: 40
#Enter the animation speed: 10

#Enter the length of the first line: 10
#Enter the turning angle: 145
#Enter the number of lines you need: 50
#Enter the animation speed: 0