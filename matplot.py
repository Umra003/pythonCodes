# Matplotlib is a Python library used to create graphs, charts and other visualizations from data.
# Matplotlib converts numerical data into visual representations.
# It contains different modules, and one of its most commonly used modules is pyplot.
# python -m pip install matplotlib
import matplotlib
import matplotlib.pyplot as plt

# print(matplotlib.__version__)
#  Figure
# The Figure is the complete area or canvas on which your graph is drawn.
# Think of it as a blank sheet of paper.
# 2. Axes
# Axes represent the actual plotting area inside the figure.
# This is where your data is displayed.
# Remember: Figure and Axes are different.
# - Figure = Complete canvas.
# - Axes = Actual graph area.
# 3. X-axis
# The horizontal axis.
# For example, if we're displaying daily sales, the X-axis might contain the days of the week.
# 4. Y-axis
# The vertical axis.
# It might contain the corresponding sales amounts.
# 5. Title
# The heading of the graph.
# Example: Weekly Sales Analysis.
# 6. X-axis label
# Describes what the horizontal axis represents.
# Example: Days.
# 7. Y-axis label
# Describes what the vertical axis represents.
# Example: Sales (₹).
# 8. Legend
# A legend explains what different lines or colors represent when a graph contains multiple datasets.
# 9. Grid
# Grid lines make it easier to read values from a graph.

# subjects = ["Python", "Java", "DBMS", "DSA", "Maths"]

# marks = [85, 75, 90, 80, 95]

# plt.plot(subjects, marks)  #plot() creates a line graph.

# plt.show()




subjects = ["Python", "Java", "DBMS", "DSA", "Maths"]

marks = [85, 75, 90, 80, 95]

plt.plot(
    subjects,
    marks,
    color="blue",
    marker="o",
    linestyle="--",
    linewidth=2,
    label="Student 1"
)

plt.title("Student Performance Analysis")

plt.xlabel("Subjects")

plt.ylabel("Marks")

plt.grid(True)

plt.legend()

plt.show()



import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DBMS", "DSA", "Maths"]

student_a = [85, 75, 90, 80, 95]

student_b = [70, 80, 85, 75, 90]

plt.plot(subjects, student_a, marker="o", label="Student A")

plt.plot(subjects, student_b, marker="s", label="Student B")

plt.title("Student Performance Comparison")

plt.xlabel("Subjects")

plt.ylabel("Marks")

plt.legend()

plt.grid(True)

plt.show()


# A bar chart is a graph that uses rectangular bars to compare different categories of data.
import matplotlib.pyplot as plt

students = ["Asha", "Ravi", "Meera", "Rahul", "Priya"]
marks = [85, 72, 91, 65, 95]

plt.bar(students, marks,
        color="skyblue",
        edgecolor="black",
        linewidth=1.5,
        width=0.6)

plt.title("Student Performance")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.grid(axis="y", alpha=0.4)

plt.show()


# plt.barh() The h stands for horizontal.
import matplotlib.pyplot as plt

students = ["Asha", "Ravi", "Meera", "Rahul", "Priya"]
marks = [85, 72, 91, 65, 95]

plt.barh(students, marks, color="lightgreen")

plt.title("Student Performance")
plt.xlabel("Marks")
plt.ylabel("Students")

plt.show()

# A pie chart is a circular graph divided into different slices. 
# Each slice represents a category's proportion or percentage of the total.
# Matplotlib provides the plt.pie() function.
# labelsUsed to display the names of each slice.
# autopct This is one of the most important parameters.It displays the percentage of each slice automatically.
# eg:%1.1f%%
# explode This parameter separates one or more slices from the pie chart.
import matplotlib.pyplot as plt

categories = ["Food", "Rent", "Travel", "Shopping", "Others"]

expenses = [6000, 8000, 2000, 3000, 1000]

colors = ["red", "blue", "green", "orange", "purple"]

explode = [0, 0.1, 0, 0, 0]

plt.pie(
    expenses,
    labels=categories,
    colors=colors,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Monthly Expense Distribution")

plt.show()