# Constructor is a special method in Python classes that is automatically called when an object of the class is created. It is used to initialize the attributes of the class. The constructor method is defined using the `__init__` keyword.

class Student:
    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa
        
    def get_cgpa(self):
        return self.cgpa
    
stud1 = Student("Alice", 3.8)
stud2 = Student("Bob", 3.5)
# print(stud1.name, stud1.cgpa)
# print(stud2.name, stud2.cgpa)

print(f"{stud1.name} has cgpa = {stud1.get_cgpa()}")