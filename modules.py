# A module in Python is a file containing Python code such as functions, variables, and classes that can be reused in another Python program.
# A Python module usually has the .py extension.
# Different ways to import modules:
# 1.import module_name
# 2.from module_nm import function_nm
# 3.import with alias (as)
# 4.from module import * :imports all names that are available for wildcard importing from a module.
# (Although this is possible, it is generally not recommended because it can create naming conflicts and makes it harder to identify where a function came from.)


import mymodule #1st way
from mymodule import add  #2nd way
import mymodule as mm #3rd way (alias)
print(mymodule.sub(10,5))
print(add(5,8))#when you specifically define what you want to use by using from keyword so when calling it or resuing it u just need to wirte the function name without the dot and module name
print(mm.greet())
print(mymodule.name)

# Types of Modules in Python:built-in , user-defined, third-party.
# 1.Built-in / Standard library modules.Available with Python.These are provided by Python.
# (math random os datetime)
# User-defined modules.Created by programmers.These are Python files that you create yourself.(mymodule)
# Third-party modules.Installed separately.These are developed by external developers or communities.
# Examples: numpy pandas requests matplotlib
import math as m
print(m.sqrt(20)) #square root
print(m.factorial(5)) #factorial
print(m.ceil(20.22)) #Returns the smallest integer greater than or equal to a number.#21
print(m.floor(20.99))#Returns the largest integer less than or equal to a number.
print(m.pow(2, 3))#Calculates a number raised to another number.
print(m.pi)#pi is a constant not a function.
print(m.fabs(-15)) #Returns the absolute value as a floating-point number.

# The random module is used to generate random values and make random selections.
import random as r
# randint(a, b): Generates a random integer between a and b, including both endpoints.
print(r.randint(1, 10))
# random():Generates a random floating-point number between 0 and 1.
print(r.random())
# choice():Selects one random element from a sequence.
l1=["umra", "bushra", "tapsira"]
print(r.choice(l1))
# shuffle():Randomly rearranges the elements of a list.
l2=["umra", "bushra", "tapsira"]
r.shuffle(l2)
print(l2)

# The datetime module is used to work with dates and times.
# import datetime
# date.today():Returns the current date.
# Returns the current date and time.
import datetime as dt
print(dt.date.today())
print(dt.datetime.today())
print(dt.datetime.now())
# strftime():Converts a date or time into a formatted string.
current=dt.date.today()
print(current.strftime(" %d-%m-%Y"))






