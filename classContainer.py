# Container Class
# - A class that stores or holds objects of other classes.
# - Used to organize and manage multiple objects.
# - Example: Bag contains Books.

class Book:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Book name:", self.name)


class Bag:

    def __init__(self):
        self.b1 = Book("Maths") #similar way of how we create objects outside class, but here are creating and using it inside anohter class.
        self.b2 = Book("Science")

    def show_books(self):
        self.b1.display()
        self.b2.display()


mybag = Bag()

mybag.show_books()