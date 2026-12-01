
# =============================================================================
# PYTHON STRINGS - PART 1: STRING BASICS
# =============================================================================
#
# Topics Covered:
#   1. Introduction to Strings
#   2. String Length using len()
#   3. String Indexing
#   4. Accessing Individual Characters
#   5. Positive and Negative Indexing
#   6. IndexError
#   7. String Immutability
#   8. Type Conversion using str()
#
# =============================================================================


# -----------------------------------------------------------------------------
# 1. INTRODUCTION TO STRINGS
# -----------------------------------------------------------------------------

# A string is a sequence of characters enclosed within quotation marks.
#
# Strings are used to represent textual information such as:
#   - Names
#   - Sentences
#   - Addresses
#   - Messages
#   - Any other textual data
#
# In Python, strings belong to the built-in 'str' data type.

a = "Hello"

print("The string is:", a)
print("The data type is:", type(a))


# -----------------------------------------------------------------------------
# 2. FINDING THE LENGTH OF A STRING - len()
# -----------------------------------------------------------------------------

# len() is a BUILT-IN FUNCTION in Python.
#
# It returns the number of elements present in a sequence.
# When used with a string, it returns the number of characters.
#
# Syntax:
#
#       len(string)
#
# Important:
# len() is NOT a string method.
#
# Correct:   len(a)
# Incorrect: a.len()

a = "Hello"

print("The length of the string is:", len(a))

# Explanation:
#
# H  e  l  l  o
# 1  2  3  4  5
#
# There are 5 characters in the string.
# Therefore, len(a) returns 5.


# Additional examples:

name = "Arjun"
empty_string = ""

print("Length of name:", len(name))
print("Length of empty string:", len(empty_string))

# An empty string contains zero characters.
# Therefore, len("") returns 0.


# -----------------------------------------------------------------------------
# 3. STRING INDEXING
# -----------------------------------------------------------------------------

# Indexing is the process of accessing an individual element
# from a sequence using its position.
#
# Python strings support indexing.
#
# IMPORTANT:
# Python indexing starts from 0, NOT 1.
#
# Consider the following string:

name = "Arjun"

# Character positions:
#
# Character:   A   r   j   u   n
# Index:       0   1   2   3   4
#
# Since the string contains 5 characters:
#   First index = 0
#   Last index  = length - 1 = 5 - 1 = 4
#
# General rule:
#
#       Last valid positive index = len(string) - 1
#
# Syntax:
#
#       string[index]

print("The first character is:", name[0])
print("The second character is:", name[1])
print("The third character is:", name[2])
print("The fourth character is:", name[3])
print("The fifth character is:", name[4])


# -----------------------------------------------------------------------------
# 4. ACCESSING INDIVIDUAL CHARACTERS
# -----------------------------------------------------------------------------

# We can store an individual character obtained from a string
# inside another variable.
#
# Remember:
# A single character obtained through indexing is also a string
# in Python. Python does not have a separate char data type.

a = "Hello"

first_element = a[0]
last_element = a[4]

print("First element:", first_element)
print("Last element:", last_element)

print("Data type of first element:", type(first_element))


# We can also use indexing directly inside print():

print("Character at index 2:", a[2])


# -----------------------------------------------------------------------------
# 5. NEGATIVE INDEXING
# -----------------------------------------------------------------------------

# Python also supports negative indexing.
#
# Positive indexing starts from the beginning of the string.
# Negative indexing starts from the end of the string.
#
# Consider:
#
# Character:          H      e      l      l      o
# Positive index:     0      1      2      3      4
# Negative index:    -5     -4     -3     -2     -1
#
# The last character can be accessed using index -1.
#
# This is useful when we want to access characters from the end
# without calculating the total length.

word = "Python"

print("First character:", word[0])
print("Last character:", word[-1])
print("Second-last character:", word[-2])


# -----------------------------------------------------------------------------
# 6. INVALID INDEXING - IndexError
# -----------------------------------------------------------------------------

# Every string has a fixed range of valid indexes.
#
# For a string of length n:
#
# Positive indexes: 0 to n-1
# Negative indexes: -n to -1
#
# Accessing an index outside this range raises an IndexError.
#
# Example:
#
# name = "Arjun"
# len(name) = 5
# Valid positive indexes = 0, 1, 2, 3, 4
#
# name[5] is invalid because index 5 does not exist.
#
# Uncomment the following line to observe the error:
#
# print(name[5])
#
# Error:
# IndexError: string index out of range


# A safer way to inspect the valid index range:

name = "Arjun"

print("String length:", len(name))
print("Last valid positive index:", len(name) - 1)
print("Last character:", name[len(name) - 1])


# -----------------------------------------------------------------------------
# 7. STRINGS ARE IMMUTABLE
# -----------------------------------------------------------------------------

# Immutability means that an existing object cannot be modified
# directly after it has been created.
#
# Python strings are IMMUTABLE.
#
# This means we cannot replace an individual character inside
# an existing string using indexing.

name = "Arjun"

# The following operation is INVALID:
#
# name[0] = "K"
#
# It raises:
# TypeError: 'str' object does not support item assignment
#
# Why?
#
# Because strings do not allow direct modification of their
# individual characters.


# How can we create a modified string then?
#
# We can construct a NEW string using the original string.

name = "Arjun"

new_name = "K" + name[1:]

print("Original string:", name)
print("New string:", new_name)

# Notice:
#   Original string = Arjun
#   New string      = Krjun
#
# We did not modify the original string.
# We created a new string and stored it in another variable.


# -----------------------------------------------------------------------------
# 8. TYPE CONVERSION - int TO str
# -----------------------------------------------------------------------------

# Sometimes we need to convert a value from one data type
# into another.
#
# The built-in str() function converts a value into its
# string representation.
#
# Syntax:
#
#       str(value)

k = 235

print("Original value:", k)
print("Original data type:", type(k))

# Converting integer into string:

n = str(k)

print("Converted value:", n)
print("Converted data type:", type(n))

# Explanation:
#
# Before conversion:
#   Value = 235
#   Type  = int
#
# After conversion:
#   Value = "235"
#   Type  = str
#
# Important:
# The value looks similar when printed, but its data type
# has changed.


# -----------------------------------------------------------------------------
# 9. DIFFERENCE BETWEEN INTEGER AND STRING VALUES
# -----------------------------------------------------------------------------

# An integer and a string may contain similar-looking characters,
# but Python treats them differently.

number = 25
text = "25"

print("Integer value:", number)
print("String value:", text)

print("Integer type:", type(number))
print("String type:", type(text))

# The integer 25 is a numeric value.
# The string "25" is textual data.
#
# This distinction matters when performing operations.

print("Integer addition:", number + 5)
print("String concatenation:", text + "5")

# Output:
# Integer addition: 30
# String concatenation: 255


# =============================================================================
# END OF STRING BASICS
# =============================================================================
