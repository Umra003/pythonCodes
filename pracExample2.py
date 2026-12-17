# Case Study 2: Problem Statement Using the car_crashes dataset:
# 1. Create a NumPy array of total crashes from the dataset. (2 M) 
# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M)
# 4. Select all rows where speeding rate is greater than median. (5 M) 
# 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = sns.load_dataset("car_crashes")

print(df.head())


# Q1. Create NumPy array of total crashes
total_crashes = df["total"].to_numpy()

print("\nTotal Crashes Array:")
print(total_crashes)


# Q2. Create Series for alcohol-related crashes
alcohol_series = pd.Series(df["alcohol"])

print("\nAlcohol Series:")
print(alcohol_series)


# Q3. Check and fill missing values using mean
print("\nMissing Values:")
print(df["not_distracted"].isnull().sum())

mean_value = df["not_distracted"].mean()

df["not_distracted"] = df["not_distracted"].fillna(mean_value)

print("\nMissing Values After Filling:")
print(df["not_distracted"].isnull().sum())


# Q4. Select rows where speeding is greater than median
median_speeding = df["speeding"].median()

filtered_data = df[df["speeding"] > median_speeding]

print("\nRows with Speeding Greater Than Median:")
print(filtered_data)


# Q5. Scatter plot of alcohol vs speeding
plt.scatter(
    df["alcohol"],
    df["speeding"],
    color="red",
    marker="o",
    alpha=0.6,
    s=60
)

plt.title("Alcohol vs Speeding")
plt.xlabel("Alcohol Related Crashes")
plt.ylabel("Speeding Related Crashes")

plt.grid()
plt.show()
