# NumPy stands for Numerical Python.
# It is a Python library used to perform mathematical and numerical operations efficiently.
# In NumPy, we create arrays using np.array()
# array is a collection of elements stored together.
# One-Dimensional Array (1D)
# An array containing elements in a single row.


import numpy as np
a = np.array([10, 20, 30, 40])

print("one dimensional array:", a)

# Two-Dimensional Array (2D)
# An array containing rows and columns.

b = np.array([[1, 2, 3],
              [4, 5, 6]])
print("two dimensional array:", b)


# Three-Dimensional Array (3D)
# A 3D array contains multiple 2D arrays.
a = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("three dimensional array:", a)


# Important NumPy Array Attributes
# Attributes give us information about an array.
import numpy as np

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("two dimensional array:", a)
print("number of dimensions:", a.ndim)
print("shape of the array:", a.shape)
print("total number of elements:", a.size)
print("data type of the elements:", a.dtype)


# NumPy provides different methods to create arrays.
# np.array():Creates an array from a list.
a = np.array([1, 2, 3, 4])
print("one dimensional array:", a)

# np.zeros(): Creates an array filled with zeros.
a = np.zeros(5)
print("array filled with zeros(one dimension):", a)
b = np.zeros((3, 4))
print("array filled with zeros:", b)

# np.ones(): Creates an array filled with ones.
c = np.ones((2, 3))
print("array filled with ones:", c)

# np.arange(): Creates numbers within a given range.
d = np.arange(0, 10, 2)  #start, stop, step
print("array with numbers in a range:", d)


# np.linspace():Creates equally spaced numbers between two values.
e = np.linspace(0, 10, 3)  #start, stop, num
print("array with equally spaced numbers:", e)


# Array Indexing:Indexing means accessing a particular element from an array.
a = np.array([10, 20, 30, 40, 50])
print("Element at index 0:", a[0])
print("Element at index 2:", a[2])
print("Element at index 4:", a[4])
print("Last element:", a[-1])



# Array Slicing: Slicing means extracting a portion of an array.
a = np.array([10, 20, 30, 40, 50])

print("Elements from index 1 to 3:", a[1:4])
print("First three elements:", a[:3])
print("Elements from index 2 to end:", a[2:5])
print("Every second element:", a[::2])
print("Reverse array:", a[::-1])