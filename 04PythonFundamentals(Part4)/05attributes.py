# There are two types of attributes in Python: instance attributes and class attributes.

class Student:
    # Class attribute
    school_name = "ABC School"

    def __init__(self, name, cgpa):
        # Instance attributes
        self.name = name
        self.cgpa = cgpa

student1 = Student("Alice", 3.8)
print(student1.name)  # Output: Alice
print(student1.school_name)  # Output: ABC School