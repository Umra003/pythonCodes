# case study1:
# 1.extract total_bill and tip as numpy arrays(2marks)
# 2.detect missing values in tip and total_bill(5marks)
# 3.fill missing tip with median(5marks)
# 4.rank customers by tip percentage(5marks)
# 5.scatter plot :total_bill vs tip (5marks)
# python -m pip install seaborn

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = sns.load_dataset("tips")  #Seaborn provides a function called load_dataset() that allows us to load certain example datasets.while df is dataframe a variable that stores the dataset in a tabular format, allowing us to perform various data analysis and manipulation tasks using pandas functions and methods.
print(df.head())  #To see the first five rows
# Q1. Extract columns as NumPy arrays
total_bill = df["total_bill"].to_numpy()
tip = df["tip"].to_numpy()

print("Total Bill Array:")
print(total_bill)

print("Tip Array:")
print(tip)


# Q2. Detect missing values
print("\nMissing Values:")
print(df[["total_bill", "tip"]].isnull().sum())


# Q3. Fill missing tip with median
median_tip = df["tip"].median()

df["tip"] = df["tip"].fillna(median_tip)

print("\nMissing tips after filling:")
print(df["tip"].isnull().sum())


# Q4. Rank customers by tip percentage
df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100

df["rank"] = df["tip_percentage"].rank(ascending=False)

df = df.sort_values("rank")

print("\nCustomer Ranking:")
print(df[["total_bill", "tip", "tip_percentage", "rank"]])


# Q5. Scatter plot
plt.scatter(
    df["total_bill"],
    df["tip"],
    color="purple",
    marker="o",
    alpha=0.6
)

plt.title("Total Bill vs Tip")
plt.xlabel("Total Bill")
plt.ylabel("Tip")

plt.grid()
plt.show()
