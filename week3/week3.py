# width = float(input("Enter the width of the rectangle: "))
# height = float(input("Enter the height of the rectangle: "))
#
# area = width * height
#
# print("The area of the rectangle is ", area)
import turtle


# miles = float(input("Enter miles: "))
# gallons = float(input("Enter gallons: "))
#
# mpg = miles / gallons
#
# print("MPG is", mpg)

# fahrenheit = float(input("Enter a temperature in Fahrenheit: "))
#
# celsius = (fahrenheit - 32) * (5 / 9)
#
# print(fahrenheit, "degrees Fahrenheit is ", celsius, "degrees Celsius")


# start_day = int(input("Enter the starting day: "))
# vacation_length = int(input("Enter the length of the vacation: "))
#
# total = start_day + vacation_length
#
# end_day = total % 7
#
# print("Your vacation ends on the day", end_day)



# import math
# radius = float(input("Enter radius: "))
# print(math.pi)
# circumference = 2 * 3.14 * radius
# circumference_with_real_pi = 2 * math.pi * radius
# print("Circumference: ", circumference)
# print("Circumference with real pi: ", circumference_with_real_pi)

# current_year = 2026
#
# birth_year = int(input("Enter birth year: "))
#
# your_age = current_year - birth_year
#
# print("You are " + str(your_age) + " years old.")
# print("You are" ,your_age ,"years old.")

# def sumTo(n):
#     return n*(n+1) // 2
#
# print(sumTo(10))
#
# n = int(input("Please enter a number: "))
# print("Sum is", sumTo(n))

import turtle


def drawTip(t, size):
    """Küçük, içi dolu bir üçgen çizer."""
    t.begin_fill()
    t.left(90)
    t.forward(size / 2)
    t.right(120)
    t.forward(size)
    t.right(120)
    t.forward(size)
    t.right(120)
    t.forward(size / 2)
    t.right(90)
    t.end_fill()


def drawSpriteWithTips(someturtle, legs, length):
    angle = 360 / legs
    for i in range(legs):
        someturtle.forward(length)
        drawTip(someturtle, 10)
        someturtle.backward(length)
        someturtle.left(angle)


def fancySquare(t, size):
    """Köşeleri süslü bir kare çizer."""
    for corner in range(4):
        drawSpriteWithTips(t, 8, 20)
        t.forward(size)
        t.left(90)


wn = turtle.Screen()
wn.bgcolor("lightgreen")

t = turtle.Turtle()
t.color("hotpink")
t.pensize(2)

fancySquare(t, 100)

wn.exitonclick()