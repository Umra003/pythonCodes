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

#another example:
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


#using __init__ constructor:
class Person:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)

class Student(Person):
    print("this is student class derived from person class")
s1 = Student("Mubbo")
s1.display()


# What happens when both parent and child have constructors?
# class Person:

#     def __init__(self, name):
#         self.name = name


# class Student(Person):

#     def __init__(self, name, rollno):
#         self.rollno = rollno


# s1 = Student("Rahul", 101)

# print(s1.name)
# print(s1.rollno)
# it raises an AttributeError
# Why?
# Because Student has its own constructor.
# When we create a Student object, Python calls the Student constructor instead of automatically calling the Person constructor.
# The Student constructor initializes only rollno, not name.
# Therefore, s1.name doesn't exist.
# We need to understand super() to solve this.
# super() is used to access methods of the parent class from the child class.

class parent:
    def __init__(self,name): #parent class constructor
        self.name=name
    def display(self):
        print("name:",self.name)
class child(parent):
    def __init__(self,name,age):  #child class constructor
        super().__init__(name) #super()
        self.age=age
    def show(self):
        print("age:",self.age)

c=child("Umra",22)
c.display()
c.show()


# Method overriding occurs when a child class provides its own implementation of a method that is already defined in its parent class.
class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self): #same method name as parent class method name but different data within it.
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")  #same methoad name as parent class method name but different data within it.


a = Animal()
d = Dog()
c = Cat()

# a.sound()
d.sound()
c.sound()


#types of inheritance:
# 1.Single inheritance:One child class inherits from one parent class.
# 2.Multiple inheritance:One child inherits from two or more parent classes.
class Father:

    def skills(self):
        print("Father: Driving")


class Mother:

    def talent(self):
        print("Mother: Singing")


class Child(Father, Mother):
    def tolent(self):
        print("Child:sleeping")
c = Child()

c.skills()
c.talent()
c.tolent()


# Multilevel inheritance:Inheritance takes place across multiple levels.
class Grandparent: #parent class

    def house(self):
        print("Grandparent has a house")


class Parent(Grandparent): #child class

    def car(self):
        print("Parent has a car")


class Child(Parent): #another child class derived from child class

    def bike(self):
        print("Child has a bike")


c = Child()

c.house()
c.car()
c.bike()


# Hierarchical inheritance:Multiple child classes inherit from the same parent class.
class Animal:

    def eat(self):
        print("Eating")


class Dog(Animal):

    def bark(self):
        print("Barking")


class Cat(Animal):

    def meow(self):
        print("Meowing")


d = Dog()
c = Cat()

d.eat()
d.bark()

c.eat()
c.meow()


# Hybrid inheritance:A combination of multiple inheritance structures.
class A:
    def show(self):
        print("Class A")
class B(A):
    pass
class C(A):
    pass
class D(B, C):
    pass
obj = D()
obj.show()




# Method Resolution Order (MRO)
# This is especially important in multiple and hybrid inheritance.
# Suppose two parent classes have a method with the same name.
# Which method should the child execute?
# Python uses Method Resolution Order (MRO) to decide the order in which classes are searched.
class A:

    def show(self):
        print("Class A")


class B:

    def show(self):
        print("Class B")


class C(A, B):
    passx
obj = C()
obj.show()  #output: Class A  ->class C(A, B):Python checks C first, then A, then B, following its MRO.

class Vehicle:
    def start(self):
        print("Vehicle starts")


class Car(Vehicle):
    def start(self):
        print("Car starts")


class ElectricCar(Car,Vehicle):
    pass


obj = ElectricCar()

obj.start()

# print(ElectricCar.mro())
