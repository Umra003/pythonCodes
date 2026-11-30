# Inheritance is an OOP concept in which one class acquires the properties (attributes) and methods of another class. 
# It promotes code reusability and allows us to create relationships between classes.
# Parent class (Base class): The class whose properties and methods are inherited.
# Child class (Derived class): The class that inherits properties and methods from the parent class.
# basic syntax:
class Parent:
    print("parent class")


class Child(Parent):
    print("child class")
c=Child()
print(c)

class Animal:

    def eat(self):
        print("Animal is eating")

    def sleep(self):
        print("Animal is sleeping")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


d1 = Dog()

d1.eat()
d1.sleep()
d1.bark()