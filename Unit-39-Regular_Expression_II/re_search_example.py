# we need to import the library to be able to use regex in python
import re

#number regex pattern
num_regex_pattern = r'\d'

# the sentence we want to search
sentence = "Hello I am 5 years old"

#find the pattern and store the it in "result" variable
result = re.search(num_regex_pattern, sentence)

# OPTION 1
# if result == None:
#     print("No match found!")
# else:
#     print("We found a match:" + result.group())

# OPTION 2
if result is not None:
    print(result)
    print("We found a match:" + result.group())
else:
    print("No match found")

# building our own equivalence of the python built in isdigit()

def is_digit(text):
    pattern = r'^\d+$'
    result = re.search(pattern, text)

    if result is not None:
        return True

    return False

#Testing our is_digit
print(is_digit("5"))
print(is_digit("a"))
print(is_digit("5a"))
print(is_digit("55"))
