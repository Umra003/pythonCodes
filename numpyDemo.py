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
