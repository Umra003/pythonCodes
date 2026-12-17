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

subjects = ["Python", "Java", "DBMS", "DSA", "Maths"]

marks = [85, 75, 90, 80, 95]

plt.plot(subjects, marks)  #plot() creates a line graph.

plt.show()

