# Combining (Merging) Two Or more Dictionaries
# Dictionaries is a commmon task in python.
# Starting with Python 3.5.
# Are modern, clean ways to do this.

# Method 1: Using the update() method
""" Recommended for python 3.9+ 
The operator creates a new dictionari by merging the two.
If Both dctionaries contain the same key the value from the second dictionary over writes the first."""

dict1 = {"Willam" : 21, "James" : 14, "John" : 7}
dict2 = {"Robert" : 45, "Smith" : 67, "Willam" : 20}

merge = dict1 | dict2
print(merge)

dict3 = {"Alice" : 50,}
merge_all = dict1 | dict2 | dict3
print(merge_all)

# method2 unpacking with **
# works in all python versions 3.5 and above.

merged = {**dict1, **dict2, **dict3}
print(merged)