# Conditional Statements in Python
# if, elif, and else are used to perform different actions based on different conditions.

# Example 1
# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote yet.")

# Example 2

# color = input("Enter Color: ")

# if color == "red":
#     print("STOP")
# elif color == "green":
#     print("GO")
# elif color == "yellow":
#     print("LOOK")
# else:
#     print("Choose wrong color for traffic lights")

# Example 3

# age = int(input("Enter Age: "))
# if age < 13:
#     print("Child")
# elif (age >= 13 and age < 18):
#     print("Teenager")
# elif (age >= 18 and age < 45):
#     print("Adult")
# else:
#     print("Old")

# Example 4

# username = input("Enter Username: ")
# password = input("Enter Password: ")

# if(username == "admin" and password == "pass"):
#     print("Login Successful!")
# elif (username != "admin"):
#     print("! Wrong Username")
# else:
#     print("! Wrong Password")

# Example 5

num = int(input("Enter Number: "))
if(num%5==0):
    print("Number: ", num, "is Multiple of 5")
else:
    print("Not a Multiple of 5")