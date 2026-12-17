# A Regular Expression (RegEx) is a sequence of special characters used to search, match, extract, or replace specific patterns in text.
# Python provides a built-in module called re for working with regular expressions.(its pre-installed with python)
import re

text = "I am learning Python"

result = re.search("Python", text) #re.search() searches for a pattern inside a string.

print(result)


