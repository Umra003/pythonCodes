# Composition is an OOP concept in which one class contains objects of other classes as its components. 
# It represents a "has-a" relationship.
class Book: #component class that is used as a part of another class.

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Book name:", self.name)


class Bag: #main class that contains objects of other classes as its components.

    def __init__(self):
        self.b1 = Book("Maths")
        self.b2 = Book("Science")

    def show_books(self):
        self.b1.display()
        self.b2.display()


mybag = Bag()

mybag.show_books()