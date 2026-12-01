# OOP stands for Object-Oriented Programming.
# It is a way of writing Python programs by organizing code around objects.
# Each of these has two things:
# 1. Properties (Attributes): What something has.(variables)
# 2. Behaviours (Methods): What something can do.(functions)
# A class is a blueprint or template used to create objects.
# It defines:
# - What properties an object will have.
# - What actions an object can perform.
# An object is an instance of a class.
# - Object = Actual thing created using that blueprint.
# A constructor is a special method that gets called automatically when an object is created.
# In Python, the constructor commonly used is:# __init__().
# self means the current object.eg:
# self.name:	Attribute stored in the object.
# name:	Value received as an argument
# A getter is used to get or read the value of an attribute.(A getter is a method that returns the value of a private variable.)
# A setter is used to change or update the value of an attribute.(A setter is a method that changes the value of a private variable.)
#getter and setter used in Encapsulation.

# Create a class named Employee.
# Create a constructor that accepts name and salary.
# Store both as private variables (__name and __salary).
# Create a getter for name.
# Create a getter for salary.
# Create a setter for salary that only accepts salary greater than 0.
# Create an object with name "Rahul" and salary 30000.
# Change the salary to 40000 using the setter.
# Print the updated salary using the getter.

class Employee:
    def __init__(self,name,salary):
        self.__name=name  #double underscore for private variables.
        self.__salary=salary
    def get_name(self):
        print("Name:",self.__name)
    def get_salary(self):
        print("Salary:",self.__salary)
    def set_salary(self,new_salary):
        if new_salary >0:
            self.__salary=new_salary
            print("Salary Updated!!")

emp=Employee("Rahul",30000)
emp.get_name()
emp.get_salary()
emp.set_salary(40000)
emp.get_salary()




