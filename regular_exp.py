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
result = re.findall("[0-9]+", text) #Match any digit from 0 to 9.
print(result)

# re.finditer() This is similar to findall(), but it returns match objects one by one through an iterator.
text = "I love Python. Python is powerful. Python is easy."
result = re.finditer("Python", text)
for match in result:
    print(match)

text = "I have 10 apples and 20 mangoes"
result = re.finditer("[0-9]+", text) #Match any digit from 0 to 9.
for match in result:
    print(match.group())

# Negation: [^ ] The ^ symbol inside square brackets means NOT.
text = "Hello123"
result = re.findall("[^0-9]", text) #[^0-9] means anything except digits.
print(result)

# Important shorthand characters:
# Pattern	Meaning	Equivalent
# \d	Any digit	[0-9]
# \D	Any non-digit	[^0-9]
# \w	Word character	Letters, digits, underscore
# \W	Non-word character	Anything except \w
# \s	Whitespace	Space, tab, newline
# \S	Non-whitespace	Anything except whitespace

# The r tells Python to treat backslashes as literal characters rather than interpreting them as Python escape sequences.
text = "My age is 21"
result = re.findall(r"\d", text)
print(result)

text = "Python123"
result = re.findall(r"\D", text)
print(result)

text = "Hello_123!"
result = re.findall(r"\w", text)
print(result)

text = "Hello Python World"
result = re.findall(r"\s", text)
print(result)

text = "Hello Python"
result = re.findall(r"\S", text)
print(result)

# Anchors – Start and end of a stringAnchors are used when you want to check the position of a pattern.
# ^	Beginning of a string
# $	End of a string
# Special symbols: Dot, pipe and escape character
# A. Dot . – Any character
# A dot matches almost any single character except a newline by default.
text = "cat cot cut"
result = re.findall("c.t", text)#- First character must be c.Second character can be anything except a newline.Third character must be t.
print(result)


# Pipe | – OR operator:It allows us to search for one pattern OR another.
text = "I love Python and Java"
result = re.findall("Python|Java", text)
print(result)

# Backslash \ – Escape character
# Pattern	Meaning
# \.	Actual full stop
# \*	Actual asterisk
# \+	Actual plus sign
# \?	Actual question mark
# \\	Actual backslash

# Quantifiers – How many times should a pattern repeat?
# Symbol	Meaning
# *	Zero or more repetitions
# +	One or more repetitions
# ?	Zero or one repetition
# {n}	Exactly n repetitions
# {n,}	At least n repetitions
# {n,m}	Between n and m repetitions

import re

text = "Name: Asha123, Age: 21, Email: asha@gmail.com, Marks: 85.5"

# 1. Extract the name (letters only)
name = re.search(r"[A-Za-z]+", text)

# 2. Extract the age
age = re.search(r"Age:\s*(\d+)", text)

# 3. Extract the email
email = re.search(r"[\w.-]+@[\w.-]+\.[A-Za-z]{2,}", text)

# 4. Extract the marks
marks = re.search(r"Marks:\s*(\d+\.\d+)", text)

# 5. Find all digits
digits = re.findall(r"\d", text)

# 6. Replace special characters with spaces
cleaned = re.sub(r"[^A-Za-z0-9@. ]", " ", text)

# 7. Remove extra spaces
cleaned = re.sub(r"\s+", " ", cleaned).strip()

print("Name:", name.group())
print("Age:", age.group(1))
print("Email:", email.group())
print("Marks:", marks.group(1))
print("All Digits:", digits)
print("Cleaned Text:", cleaned)
