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
