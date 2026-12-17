# Pandas is a Python library used for data manipulation and data analysis.
# Pandas helps us store, organize, clean, modify, and analyze large amounts of data easily.
#python -m pip install pandas
# A Series is a one-dimensional labeled data structure that can store different types of data.
# pd.Series(data, index, dtype, name)
# data:	Values we want to store
# index:	Labels for the data
# dtype:	Data type
# name:	Name of the Series
# Only data is required. The other parameters are optional.
import pandas as pd
marks = pd.Series([85, 72, 91, 65, 78])
print(marks) #Pandas automatically assigns indexes starting from 0.

data = {
    "Name": ["Asha", "Ravi", "Meera"],
    "Marks": [85, 72, 91],
    "Age": [20, 21, 19]
}

df = pd.DataFrame(data)

print(df)

# There are two important ways:
# A. Accessing using labels – loc
# loc stands for location.
# It is used to access elements using their index labels.
import pandas as pd

marks = pd.Series(
    [85, 72, 91, 65],
    index=["Asha", "Ravi", "Meera", "Arjun"]
)

print(marks.loc["Meera"])
print(marks.loc[["Asha", "Meera"]])


# B. Accessing using positions – iloc
# iloc stands for integer location.
# It accesses elements using their numerical positions.
print(marks.iloc[0])# prints the value at index position 0.
# loc uses labels, whereas iloc uses positions.

# Slicing a Series
# Slicing means extracting a portion of the data.
marks = pd.Series([85, 72, 91, 65, 78])
print(marks[1:4]) # prints values from index 1 to 3.
print(marks.iloc[1:4]) # prints values from index position 1 to 3.
print(marks.loc[0:3]) # prints values from index label 0 to 3.

# Performing mathematical operations on Series
marks = pd.Series([85, 72, 91, 65, 78])
print("Sum:", marks.sum()) # prints the sum of all values.
print("Mean:", marks.mean()) # prints the mean of all values.
print("Standard Deviation:", marks.std()) # prints the standard deviation of all values.
print("Values + 5:", marks + 5) # adds 5 to each value in the Series.
print("Values * 2:", marks * 2) # multiplies each value in the Series by 2.
print("Maximum Value:", marks.max()) # prints the maximum value in the Series.
print("Minimum Value:", marks.min()) # prints the minimum value in the Series.
print("Values greater than 80:", marks[marks > 80]) # prints values greater than 80.
print("Unique Values:", marks.unique()) # prints the unique values in the Series.
print("Number of Unique Values:", marks.nunique()) # prints the number of unique values in the Series.
#this is called vectorization, which allows us to perform operations on entire arrays or Series without the need for explicit loops.

# Adding custom names to a Series
marks = pd.Series(
    [85, 72, 91, 65],
    index=["Asha", "Ravi", "Meera", "Arjun"],
    name="Marks"
)
print(marks)
# name="Marks" gives a name to the entire Series.
# This is useful when Series objects are converted into DataFrames or used in larger datasets.


# Changing the data type using astype()
marks = pd.Series(["85", "72", "91"])
print("Original Data Type:", marks.dtype) # prints the original data type.
marks = marks.astype(int) # converts the data type to integer.
print("Converted Data Type:", marks.dtype) # prints the converted data type.


import pandas as pd

marks = pd.Series(
    [85, 72, 91, 65, 78],
    index=["Asha", "Ravi", "Meera", "Arjun", "Priya"],
    name="Marks"
)

print("Student Marks:")
print(marks)

print("\nAverage Marks:")
print(marks.mean())

print("\nHighest Marks:")
print(marks.max())

print("\nStudents scoring above 80:")
print(marks[marks > 80])

print("\nMarks in ascending order:")
print(marks.sort_values())


# : A DataFrame is a two-dimensional, size-mutable, labeled data structure with rows and columns.
#  It can contain different data types in different columns.
# A Series represents a single column, whereas a DataFrame represents an entire table.
# Created using pd.DataFrame()
# Creating a DataFrame using a Dictionary
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Meera", "Arjun"],
    "Age": [20, 21, 19, 20],
    "Marks": [85, 72, 91, 65],
    "City": ["Pune", "Mumbai", "Delhi", "Pune"]
}

df = pd.DataFrame(data)

print(df)
# Each key represents a column name.
# Each list represents the values that will be stored in that column.

# Creating a DataFrame using a List of Lists
import pandas as pd

data = [
    ["Asha", 20, 85],
    ["Ravi", 21, 72],
    ["Meera", 19, 91],
    ["Arjun", 20, 65]
]

df = pd.DataFrame(data)

print(df)


# Creating a DataFrame using a List of Dictionaries
import pandas as pd

data = [
    {"Name": "Asha", "Age": 20, "Marks": 85},
    {"Name": "Ravi", "Age": 21, "Marks": 72},
    {"Name": "Meera", "Age": 19, "Marks": 91}
]

df = pd.DataFrame(data)

print(df)