# Type of Constructors in Python
# In Python, One class can have only one constructor method.


# 1. Default Constructor
class Student:
    def __init__(self):
        self.name = "Unknown"
        self.cgpa = 0.0

# 2. Parameterized Constructor
class Student:
    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa

# 3. No-Argument Constructor
class Student:
    def __init__(self):
        self.name = "Unknown"
        self.cgpa = 0.0