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

a = int(input("Enter first Numver: "))
b = int(input("Enter 2nd number: "))

a = a + b
b = a - b
a = b - a

print(a, b)