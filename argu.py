def add(*args): #tuples are immutable, so we use *args to pass a variable number of arguments to a function. It allows us to pass any number of positional arguments to the function.
    total = 0

    for i in args:
        total = total + i

    print("Total:", total)


add(10, 20)
add(10, 20, 30)
add(10, 20, 30, 40, 50)


def student(name,age,city): #keyword arguments-dictionary.
    print(name)
    print(age)
    print(city)

student(name="Umra", age=21, city="Pune")



def student(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)


student(name="Rahul", age=21, city="Pune", clg="IMCC")