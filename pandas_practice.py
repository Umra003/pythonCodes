# Pandas is a Python library used for data manipulation and data analysis.
# Pandas helps us store, organize, clean, modify, and analyze large amounts of data easily.
#python -m pip install pandas
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Meera"],
    "Marks": [85, 72, 91],
    "Age": [20, 21, 19]
}

df = pd.DataFrame(data)

print(df)