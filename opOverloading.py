# Python provides special methods called magic methods or dunder methods (double underscore methods).

# For example:
# Operator	Special method
# +	__add__()
# -	__sub__()
# *	__mul__()
# /	__truediv__()
# //	__floordiv__()
# %	__mod__()
# ==	__eq__()
# <	__lt__()
# >	__gt__()
# !=__ne__()

class Book:
    def __init__(self, pages):
        self.pages = pages

    def __add__(self, other):
        return self.pages + other.pages


b1 = Book(100)
b2 = Book(200)

print(b1 + b2)



class Book:
    def __init__(self, pages):
        self.pages = pages

    def __sub__(self, other):
        return self.pages - other.pages


b1 = Book(500)
b2 = Book(200)

print(b1 - b2)

