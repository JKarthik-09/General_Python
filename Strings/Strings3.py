
# =============================================================================
# PYTHON STRINGS - PART 3: STRING OPERATIONS AND FUNCTIONS
# =============================================================================
#
# Topics Covered:
#   1. Membership Operators (in and not in)
#   2. Searching for Characters in Strings
#   3. String Formatting using f-strings
#   4. Expressions inside f-strings
#   5. Printing Curly Braces in f-strings
#   6. String Repetition using *
#   7. Generating Patterns using String Repetition
#   8. String Length using len()
#   9. Unicode Characters and Emojis
#  10. Unicode Code Points
#  11. Lexicographical String Comparison
#  12. ASCII Values and Unicode Values
#  13. ord() Function
#  14. chr() Function
#
# =============================================================================


# -----------------------------------------------------------------------------
# 1. MEMBERSHIP OPERATORS - in AND not in
# -----------------------------------------------------------------------------

# Membership operators are used to check whether a particular
# character or substring exists inside another sequence.
#
# Python provides two membership operators:
#
#       in      -> Checks whether an element exists.
#       not in  -> Checks whether an element does not exist.
#
# Both operators return a Boolean value:
#
#       True
#       False
#
# Syntax:
#
#       element in sequence
#       element not in sequence


# Example 1: Checking whether a character exists in a string.

ch = "Earth-616"

print('-' in ch)
print('x' in ch)

# Output:
# True
# False
#
# Explanation:
# The character '-' exists inside "Earth-616".
# Therefore, '-' in ch returns True.
#
# The character 'x' does not exist.
# Therefore, 'x' in ch returns False.


# Example 2: Checking whether a substring exists.

name = "Victor Von Doom"

print("Doom" in name)
print("Iron Man" in name)

# Output:
# True
# False
#
# IMPORTANT:
# The in operator can check for a complete substring,
# not just an individual character.


# Example 3: Using not in.

message = "Welcome to Python"

print("Java" not in message)
print("Python" not in message)

# Output:
# True
# False


# -----------------------------------------------------------------------------
# 2. SEARCHING FOR A CHARACTER USING A FOR LOOP
# -----------------------------------------------------------------------------

# We can manually search for a particular character by traversing
# a string using a for loop.
#
# Consider the string:
#
#       Earth-616
#
# Our objective is to find the position of the '-' character.
#
# Approach:
#   1. Traverse the string from index 0.
#   2. Compare each character with '-'.
#   3. If a match is found, print its index.
#   4. Use break to stop the loop after finding the character.


ch = "Earth-616"

counter = 0

for i in range(0, len(ch)):

    if ch[i] == '-':
        print("The index at which it is present is:", i)
        break

    else:
        counter += 1


# Output:
# The index at which it is present is: 5
#
# Explanation:
#
# E  a  r  t  h  -  6  1  6
# 0  1  2  3  4  5  6  7  8
#
# The '-' character is located at index 5.
#
# IMPORTANT:
# The counter variable in this example counts the number of
# characters encountered before the target is found.
#
# Since i already represents the current index, counter is
# unnecessary for this particular implementation.


# A simpler version of the same logic:

ch = "Earth-616"

for i in range(len(ch)):

    if ch[i] == '-':
        print("Character found at index:", i)
        break


# -----------------------------------------------------------------------------
# 3. STRING FORMATTING USING f-STRINGS
# -----------------------------------------------------------------------------

# String formatting is the process of inserting variable values
# or expressions into a string.
#
# Python provides a convenient mechanism called an f-string.
#
# An f-string is created by placing the letter 'f' before
# the opening quotation mark.
#
# Syntax:
#
#       f"Text {variable}"
#
# The expression inside curly braces {} is evaluated,
# and its result is inserted into the string.
#
# This makes it easier to construct dynamic messages.


villian_name = "Doom"
power = 89

message = f"The name of the villain is {villian_name} and power percentage is {power}%"

print(message)

# Output:
# The name of the villain is Doom and power percentage is 89%
#
# Explanation:
#
# {villian_name} is replaced with the value "Doom".
# {power} is replaced with the value 89.
#
# We do not need to manually concatenate the variables
# using the + operator.


# -----------------------------------------------------------------------------
# 4. EXPRESSIONS INSIDE f-STRINGS
# -----------------------------------------------------------------------------

# f-strings can evaluate expressions, not just variables.
#
# This means we can perform arithmetic operations,
# call functions, or evaluate other valid Python expressions
# inside curly braces.


a = 12
b = 8

print(
    f"The first number is {a} and the second number is {b}. "
    f"The sum of the two numbers is: {a + b}"
)

# Output:
# The first number is 12 and the second number is 8.
# The sum of the two numbers is: 20
#
# Explanation:
#
# {a + b} is evaluated as a Python expression.
# Since a = 12 and b = 8, the result inserted is 20.


# Another example:

x = 10
y = 5

print(f"Multiplication result: {x * y}")
print(f"Division result: {x / y}")
print(f"Maximum value: {max(x, y)}")


# -----------------------------------------------------------------------------
# 5. PRINTING CURLY BRACES INSIDE f-STRINGS
# -----------------------------------------------------------------------------

# Curly braces {} have a special purpose in f-strings.
#
# They indicate where Python should evaluate an expression.
#
# But what if we actually want to display curly braces
# as normal characters?
#
# We use double curly braces:
#
#       {{  -> Prints {
#       }}  -> Prints }
#
# This tells Python that we want literal curly braces
# rather than an expression placeholder.


print(f"This is a curly brace: {{")
print(f"This is a closing curly brace: }}")

# Output:
# This is a curly brace: {
# This is a closing curly brace: }


# Printing both braces:

print(f"This is a complete pair: {{Hello}}")


# -----------------------------------------------------------------------------
# 6. STRING REPETITION USING THE * OPERATOR
# -----------------------------------------------------------------------------

# The multiplication operator (*) can also be used with strings.
#
# When a string is multiplied by an integer, Python repeats
# the string the specified number of times.
#
# Syntax:
#
#       string * integer
#
# The result is a new string.
# The original string remains unchanged.


m = 2
value = "Avengers"

result = value * m

print("Original string:", value)
print("Repeated string:", result)

# Output:
# Original string: Avengers
# Repeated string: AvengersAvengers
#
# Explanation:
#
# "Avengers" * 2
#
# is equivalent to:
#
# "Avengers" + "Avengers"


# -----------------------------------------------------------------------------
# 7. STRING REPETITION WITH ZERO AND ONE
# -----------------------------------------------------------------------------

# What happens when we multiply a string by 0?
#
# The result is an empty string because the original string
# is repeated zero times.


value = "Avengers"

result = value * 0

print("Empty string is received:", result)
print("Length of the result:", len(result))

# Output:
# Empty string is received:
# Length of the result: 0


# What happens when we multiply a string by 1?
#
# The result contains one occurrence of the original string.

print("Python" * 1)

# Output:
# Python


# IMPORTANT:
# Multiplying a string by a negative integer also produces
# an empty string.

print("Python" * -2)


# -----------------------------------------------------------------------------
# 8. GENERATING PATTERNS USING STRING REPETITION
# -----------------------------------------------------------------------------

# String repetition is useful for generating simple patterns
# without manually writing the same character multiple times.
#
# Consider the required output:
#
#       ABBCCCDDDD
#
# We can construct it using string repetition.


vm = "A" * 1 + "B" * 2 + "C" * 3 + "D" * 4

print(vm)

# Output:
# ABBCCCDDDD
#
# Explanation:
#
# "A" * 1 -> A
# "B" * 2 -> BB
# "C" * 3 -> CCC
# "D" * 4 -> DDDD
#
# All the resulting strings are combined using +.


# Another example: Creating a simple separator.

print("-" * 30)
print("PYTHON STRINGS")
print("-" * 30)


# -----------------------------------------------------------------------------
# 9. STRING LENGTH USING len()
# -----------------------------------------------------------------------------

# len() is a built-in Python function.
#
# It returns the number of elements in a sequence.
#
# For strings, it returns the number of Unicode code points.
#
# Syntax:
#
#       len(string)


msg = "Hello World"

print("The length of the string is:", len(msg))

wrd = "qwe123"

print("The length of the second string is:", len(wrd))

# Explanation:
#
# "Hello World" contains:
#   5 letters + 1 space + 5 letters = 11 characters.
#
# "qwe123" contains 6 characters.


# IMPORTANT:
# Spaces are also counted as elements in a string.


# -----------------------------------------------------------------------------
# 10. UNICODE CHARACTERS AND EMOJIS
# -----------------------------------------------------------------------------

# Python strings support Unicode.
#
# Unicode is a universal character encoding standard.
# It provides a way to represent characters from many writing
# systems, symbols, and emojis.
#
# Examples:
#   English characters
#   Indian language characters
#   Chinese characters
#   Mathematical symbols
#   Emojis
#
# Consider the following heart emoji:


emoj = "❤️"

print("Emoji:", emoj)
print("Length of the emoji string:", len(emoj))

# Output:
# Emoji: ❤️
# Length of the emoji string: 2
#
# Why does len("❤️") return 2 instead of 1?
#
# Because this visible symbol is represented by two Unicode
# code points:
#
#   U+2764 -> Heavy Black Heart (❤)
#   U+FE0F -> Variation Selector-16
#
# The variation selector requests emoji-style presentation.
#
# Therefore, Python counts two code points even though
# they appear as one visible symbol.


# -----------------------------------------------------------------------------
# 11. UNICODE ESCAPE SEQUENCES
# -----------------------------------------------------------------------------

# Python allows us to represent Unicode code points using
# Unicode escape sequences.
#
# Syntax:
#
#       \uXXXX
#
# Where XXXX represents four hexadecimal digits.
#
# Example:
#
#       \u2764
#
# represents the Unicode code point U+2764.


print("\u2764")

# Output:
# ❤
#
# We can combine multiple Unicode escape sequences.


print("\u2764\uFE0F")

# Output:
# ❤️
#
# Explanation:
#
# \u2764  -> Heart symbol
# \uFE0F  -> Emoji-style variation selector
#
# Together, they produce the familiar emoji-style heart.


# IMPORTANT:
# Unicode escape sequences are a way of representing characters.
# They are not a method of changing the colour of an existing
# character manually.


# -----------------------------------------------------------------------------
# 12. LEXICOGRAPHICAL STRING COMPARISON
# -----------------------------------------------------------------------------

# Python allows us to compare strings using comparison operators:
#
#       <    Less than
#       >    Greater than
#       <=   Less than or equal to
#       >=   Greater than or equal to
#       ==   Equal to
#       !=   Not equal to
#
# String comparison is performed lexicographically.
#
# This means Python compares strings character by character
# using their Unicode code point values.
#
# The comparison stops when:
#
#   1. A pair of characters differs.
#   2. One string ends after all compared characters are equal.


# Example 1:

print('a' < 'b')

# Output:
# True
#
# Explanation:
#
# Unicode value of 'a' = 97
# Unicode value of 'b' = 98
#
# Since 97 < 98, the result is True.


# -----------------------------------------------------------------------------
# 13. COMPARING UPPERCASE AND LOWERCASE CHARACTERS
# -----------------------------------------------------------------------------

# Uppercase and lowercase letters have different Unicode values.
#
# For the English alphabet, the ASCII values are:
#
# Uppercase A-Z: 65 to 90
# Lowercase a-z: 97 to 122
#
# Since lowercase letters have higher values than uppercase
# letters, lowercase letters compare greater than their
# corresponding uppercase letters.


print("apple" > "Apple")

# Output:
# True
#
# Explanation:
#
# Python compares the first characters:
#
# 'a' = 97
# 'A' = 65
#
# Since 97 > 65, Python immediately determines that
# "apple" is greater than "Apple".
#
# It does not need to compare the remaining characters.


# IMPORTANT:
# Python string comparison is case-sensitive.
#
# Therefore:
#
# "Python" != "python"


# -----------------------------------------------------------------------------
# 14. CHARACTER-BY-CHARACTER COMPARISON
# -----------------------------------------------------------------------------

# Consider the following expression:

print("apple" < "apex")

# Output:
# False
#
# Explanation:
#
# Python compares the strings from left to right.
#
# String 1: apple
# String 2: apex
#
# Step 1:
#       a == a
#       Both characters are equal.
#
# Step 2:
#       p == p
#       Both characters are equal.
#
# Step 3:
#       p > e
#       The characters differ.
#
# Therefore, Python stops comparing and determines:
#
#       "apple" > "apex"
#
# Hence, "apple" < "apex" returns False.


# We can inspect the Unicode values of the differing characters.

print("Unicode value of p:", ord('p'))
print("Unicode value of e:", ord('e'))

# Output:
# Unicode value of p: 112
# Unicode value of e: 101
#
# Since 112 > 101, "apple" is lexicographically greater
# than "apex".


# -----------------------------------------------------------------------------
# 15. ord() FUNCTION
# -----------------------------------------------------------------------------

# ord() is a built-in Python function.
#
# It returns the Unicode code point of a single character.
#
# Syntax:
#
#       ord(character)
#
# The returned value is an integer.
#
# For English letters and basic ASCII characters,
# the Unicode code points match their ASCII values.


print(ord('p'))
print(ord('e'))
print(ord('A'))
print(ord('a'))
print(ord('3'))

# Output:
# 112
# 101
# 65
# 97
# 51


# IMPORTANT:
# ord() accepts a string containing exactly one Unicode code point.
#
# Valid:
#       ord('A')
#       ord('7')
#
# Invalid:
#       ord('AB')
#
# The last example raises a TypeError because the string
# contains more than one code point.


# -----------------------------------------------------------------------------
# 16. chr() FUNCTION
# -----------------------------------------------------------------------------

# chr() performs the reverse operation of ord().
#
# It converts a valid Unicode code point (integer) into
# the corresponding character.
#
# Syntax:
#
#       chr(integer)
#
# Example:


print(chr(51))

# Output:
# 3
#
# Explanation:
#
# ord('3') returns 51.
# chr(51) returns '3'.
#
# Therefore, ord() and chr() work in opposite directions.


# More examples:

print(chr(65))
print(chr(97))
print(chr(112))
print(chr(128512))

# Output:
# A
# a
# p
# 😀


# -----------------------------------------------------------------------------
# 17. RELATIONSHIP BETWEEN ord() AND chr()
# -----------------------------------------------------------------------------

# We can use both functions together.
#
# ord(character) -> Returns the Unicode code point.
# chr(integer)   -> Returns the corresponding character.
#
# Example:


character = 'K'

unicode_value = ord(character)
converted_character = chr(unicode_value)

print("Original character:", character)
print("Unicode code point:", unicode_value)
print("Converted character:", converted_character)

# Output:
# Original character: K
# Unicode code point: 75
# Converted character: K


# =============================================================================
# END OF STRING OPERATIONS AND FUNCTIONS
# =============================================================================
