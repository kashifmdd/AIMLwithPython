# Q1. Write a program that asks th user for their name and age, then prints a sentence like: Hello Kashif, you are 25 years old.

# name = input("Enter Your name: ")
# age = int(input("Enter Your age: "))

# print(f"Hello {name}, you are {age} years old!")
# print("Hello", name,"," "you are", age, "years old!")


#-----------------------------------------------------------------------------------------

# Q2. Take two numbers as input from the user and print their sum, difference, product, and quotient.

# a = int(input("Enter first Number: "))
# b = int(input("Enter 2nd Number: "))

# print("Sum:", a+b)
# print("Difference:", a-b)
# print("Product:", a*b)

# if b != 0:
#     print("Quotient:", a/b)

#-----------------------------------------------------------------------------------------

# Q3. Ask the user to enter two integers and one float. Convert them all to float and print their average.

# a = int(input("Enter first integer: "))
# b = int(input("Enter second integer: "))
# c = float(input("Enter a float: "))

# average = (float(a)+float(b)+c)/3
# print(average)

#-----------------------------------------------------------------------------------------

# Q4. The user enters a string containing a number (e.g.,"45"). Convert it to:
# an interger
# a float
# a string again
# Print all three values with their types.

# a = "34"

# x = float(a)
# y = int(a)
# z = str(a)

# print(x, y, z)


#-----------------------------------------------------------------------------------------

# Q5. Evaluate and print the result of the following expression:

# x = 10 + 3 * 2 ** 2
# print(x)

#-----------------------------------------------------------------------------------------

# Q6. Write a program to swap values of two numbers entered by the user.

# a = int(input("Enter first Numver: "))
# b = int(input("Enter 2nd number: "))

# a = a + b
# b = a - b
# a = b - a

# print(a, b)

#-----------------------------------------------------------------------------------------

# Q7. Ask the user for a temperature in Celsius (string input). Convert it to flat, then calculate and print temperature in Fahrenheit.
# Conversion formula: FahrenheitTemp = (C * (9/5)) + 32.

# c = input("Enter Celsius: ")
# intCelsius = int(c)

# ft = (intCelsius * (9/5)) + 32
# print("Fahrenheite Temp: ", ft)

#-----------------------------------------------------------------------------------------

# Q8. Take the radius(r) as user input and print the area.
# Use the formula: Area = PI*r2 (PI=3.14)

# PI = 3.14
# r = int(input("Enter Radius: "))
# Area = PI*r*r

# print("Area: ", Area)

#-----------------------------------------------------------------------------------------

# Q9. Ask the user for: Principal(P), Rate(R), Time(T). Convert all to float and compute simple interest: 
# SI = (P*R*T)/100

# P = float(input("Enter Principl: "))
# R = float(input("Enter Rate: "))
# T = float(input("Enter Time"))

# SI = (P*R*T)/100

# print("Simple interest: ", SI)

#-----------------------------------------------------------------------------------------

# Q10. Take a decimal number as input (like 45.78) and output its:
# integer part - 45
# fractional part - .78

d = float(input("Enter a decimal number: "))
integer_part = int(d)
fractional_part = d - integer_part

print("Integer part:", integer_part)
print("Fractional part:", fractional_part)