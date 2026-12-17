# A Regular Expression (RegEx) is a sequence of special characters used to search, match, extract, or replace specific patterns in text.
# Python provides a built-in module called re for working with regular expressions.(its pre-installed with python)


# Function	Purpose
# re.search():	Finds the first match anywhere in the string.
# re.match():	Checks for a match only at the beginning.
# re.findall():	Returns all matches as a list.
# re.sub():	Replaces matched text with something else.
# re.finditer():	Returns all matches as match objects.
import re
text = "I am learning Python"
result = re.search("Python", text) #re.search() searches for a pattern inside a string.
print(result)  #if Python cannot find the pattern, re.search() returns None.




text = "Python is easy"
result1 = re.match("Python", text)
result2= re.match("easy", text)
print(result1)
print(result2) #returns none, because the pattern "easy" is not at the beginning of the string.

# re.sub() sub means substitute or replace.
text = "I love Java"
result = re.sub("Java", "Python", text)
print(result)

# re.findall() This function finds all occurrences of a pattern and returns them in a list.
text = "I love Python. Python is powerful. Python is easy."
result = re.findall("Python", text)
print(result)

text = "I have 10 apples, 20 mangoes and 30 bananas"
result = re.findall("[0-9]+", text)
print(result)