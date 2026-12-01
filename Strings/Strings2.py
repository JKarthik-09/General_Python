
# =============================================================================
# PYTHON STRINGS - PART 2: QUOTES, COMPARISON AND CONCATENATION
# =============================================================================
#
# Topics Covered:
#   1. Single and Double Quotes
#   2. Why Python Supports Different Quotation Marks
#   3. Handling Apostrophes Inside Strings
#   4. String Equality Comparison
#   5. Boolean Results
#   6. Multiline Strings using Triple Quotes
#   7. Escape Sequences
#   8. Printing File Paths
#   9. String Concatenation
#  10. Concatenating Numeric Values after Type Conversion
#
# =============================================================================


# -----------------------------------------------------------------------------
# 1. INITIALIZING STRINGS USING SINGLE AND DOUBLE QUOTES
# -----------------------------------------------------------------------------

# Python allows us to define strings using:
#
#   1. Single quotation marks: ' '
#   2. Double quotation marks: " "
#
# Both approaches create objects of the same string data type.
#
# There is no difference in the resulting string simply because
# we used single quotes instead of double quotes.

name1 = "Hi this is Bond 007"
name2 = 'Hi this is Bond 007'

print("String using double quotes:", name1)
print("String using single quotes:", name2)

print("Type of name1:", type(name1))
print("Type of name2:", type(name2))


# -----------------------------------------------------------------------------
# 2. WHY DO WE USE SINGLE AND DOUBLE QUOTES?
# -----------------------------------------------------------------------------

# Having two ways to define strings is useful when our text
# already contains quotation marks or apostrophes.
#
# Consider the following sentence:
#
#       don't worry about the error
#
# If we enclose this sentence using single quotes, Python may
# interpret the apostrophe as the end of the string.

# The following is INVALID:
#
# al = 'don't worry about the error'
#
# Python interprets the quotation mark after n as the closing
# quotation mark, causing a SyntaxError.
#
# SOLUTION:
# Use double quotes around the entire string.

al = "don't worry about the error"

print(al)


# We can also do the reverse.
#
# If our sentence contains double quotation marks, we can
# enclose the complete sentence using single quotes.

message = 'He said, "Python is easy to learn."'

print(message)


# Another solution is to use an escape character.
#
# A backslash (\) can be used to escape a quotation mark.

message2 = 'It\'s a beautiful day.'

print(message2)

message3 = "He said, \"Hello!\""

print(message3)


# -----------------------------------------------------------------------------
# 3. STRING COMPARISON USING EQUALITY OPERATOR (==)
# -----------------------------------------------------------------------------

# Python allows us to compare two strings using comparison operators.
#
# The equality operator (==) checks whether two values are equal.
#
# When comparing strings, Python checks whether their character
# sequences are equal.
#
# The result is a Boolean value:
#
#       True  - Both strings are equal.
#       False - Both strings are different.

name1 = "Hi this is Bond 007"
name2 = 'Hi this is Bond 007'

print("Are name1 and name2 equal?", name1 == name2)

# Both strings contain exactly the same characters.
# Therefore, the result is True.


# Comparing different strings:

first = "Python"
second = "Java"

print("Are both strings equal?", first == second)

# Output:
# False


# IMPORTANT:
# String comparison using == is case-sensitive.
#
# Uppercase and lowercase characters are treated differently.

word1 = "Python"
word2 = "python"

print("Are both words equal?", word1 == word2)

# Output:
# False
#
# P and p are different characters.


# We can also use != to check whether two strings are NOT equal.

print("Are the strings different?", word1 != word2)

# Output:
# True


# -----------------------------------------------------------------------------
# 4. BOOLEAN RESULTS FROM STRING COMPARISON
# -----------------------------------------------------------------------------

# A Boolean is a built-in Python data type that represents
# one of two possible values:
#
#       True
#       False
#
# String comparison expressions produce Boolean results.

city1 = "New York"
city2 = "New York"
city3 = "London"

result1 = city1 == city2
result2 = city1 == city3

print("Result 1:", result1)
print("Result 2:", result2)

print("Type of result1:", type(result1))

# Output:
# Result 1: True
# Result 2: False
# Type of result1: <class 'bool'>


# -----------------------------------------------------------------------------
# 5. MULTILINE STRINGS USING TRIPLE QUOTES
# -----------------------------------------------------------------------------

# We can represent multiline strings using:
#
#   1. Triple single quotes: ''' '''
#   2. Triple double quotes: """ """
#
# Triple quotes allow us to write a string across multiple
# lines without manually inserting \n at every line break.
#
# They are useful for:
#   - Poems
#   - Songs
#   - Long messages
#   - Paragraphs
#   - Multiline text


# Method 1: Using triple single quotes.

song1 = '''
I used to believe we were burning on the edges of something beautiful
Selling a dream, smoking mirrors, something riding on beautiful
Say go through the darkest of days
Having a heartbreak someway
Never let you go, never let me down
'''

print(song1)


# Method 2: Using triple double quotes.

poem = """
Kabhi jo badal barse, main dekhu tujhe aankhein bharke
Tu lage mujhe pehli baarish ki dua
"""

print(poem)


# IMPORTANT:
# Triple-quoted strings preserve line breaks and spaces.
# Any indentation inside the quotation marks becomes part
# of the string content.
#
# Also, triple quotes create ordinary strings.
# They are not a separate Python data type.


# -----------------------------------------------------------------------------
# 6. MULTILINE OUTPUT USING THE NEWLINE ESCAPE SEQUENCE
# -----------------------------------------------------------------------------

# Another way to print multiple lines is by using the newline
# escape sequence: \n
#
# \n moves the output to the next line.
#
# Example:

message = "Hello\nWelcome to Python\nLet's learn strings"

print(message)

# Output:
#
# Hello
# Welcome to Python
# Let's learn strings
#
# The string is written on one physical line in the source code,
# but \n instructs Python to create line breaks in the output.


# -----------------------------------------------------------------------------
# 7. ESCAPE SEQUENCES
# -----------------------------------------------------------------------------

# An escape sequence starts with a backslash (\) followed by
# another character.
#
# It represents a special character or instruction inside
# a string.
#
# Common escape sequences:
#
#   \n  -> Newline
#   \t  -> Horizontal tab
#   \\  -> A literal backslash
#   \'  -> A single quotation mark
#   \"  -> A double quotation mark
#
# These sequences are interpreted by Python when it reads
# a normal string.


# Example 1: Newline

print("Hello\nWorld")


# Example 2: Tab

print("Name:\tVictor Von Doom")


# Example 3: Backslash

print("C:\\Users\\Doom\\Documents")


# Example 4: Quotation marks

print("He said, \"Welcome!\"")


# -----------------------------------------------------------------------------
# 8. PRINTING WINDOWS FILE PATHS
# -----------------------------------------------------------------------------

# Consider this Windows file path:
#
#       C:\Users\Doom\Latverian_Records
#
# The problem is that backslash (\) has a special meaning
# inside Python strings.
#
# For example:
#
#   \n -> Newline
#   \t -> Tab
#   \u -> Begins a Unicode escape sequence
#
# Therefore, writing certain Windows paths directly inside
# a normal string can produce unexpected results or errors.


# METHOD 1: DOUBLE BACKSLASH
#
# We can write \\ whenever we want an actual backslash
# inside a normal Python string.

path1 = "C:\\Users\\Doom\\Latverian_Records"

print("Path using double backslashes:", path1)


# METHOD 2: RAW STRINGS
#
# We can also use the letter r before the opening quotation mark.
#
# This creates a raw string.
#
# A raw string tells Python not to process backslashes as
# ordinary escape sequences in the usual way.

path2 = r"C:\Users\Doom\Latverian_Records"

print("Path using a raw string:", path2)


# Both methods produce the same path text.
#
# Note:
# A raw string cannot end with an odd number of backslashes.
# For example, r"C:\Folder\" is invalid syntax.


# -----------------------------------------------------------------------------
# 9. STRING CONCATENATION
# -----------------------------------------------------------------------------

# Concatenation means combining two or more strings to create
# a new string.
#
# In Python, the + operator can be used to concatenate strings.
#
# Syntax:
#
#       new_string = string1 + string2
#
# The original strings are not modified.
# A new string is created as the concatenation result.

s1 = "Hello World"
s2 = "This is model 234"

s3 = s1 + " " + s2

print("First string:", s1)
print("Second string:", s2)
print("Combined new string:", s3)

# Explanation:
#
# s1 = "Hello World"
# s2 = "This is model 234"
#
# s3 = s1 + " " + s2
#
# The + operator joins the first string, a space character,
# and the second string.
#
# Result:
# Hello World This is model 234


# -----------------------------------------------------------------------------
# 10. CONCATENATING TWO STRINGS
# -----------------------------------------------------------------------------

# We can combine first names and last names to form
# a complete name.

first_name = "Victor Von"
last_name = "Doom"

full_name = first_name + " " + last_name

print("First name:", first_name)
print("Last name:", last_name)
print("Full name:", full_name)

# Notice that we added " " between the two strings.
# Without it, the words would be joined directly.


# -----------------------------------------------------------------------------
# 11. STRING CONCATENATION VS NUMERIC ADDITION
# -----------------------------------------------------------------------------

# The + operator behaves differently depending on the data types
# of the operands.
#
# When used with numbers:
#       + performs arithmetic addition.
#
# When used with strings:
#       + performs string concatenation.

num1 = 0
num2 = 1

print("Numeric addition:", num1 + num2)


# Now consider the same values represented as strings.

text1 = "0"
text2 = "1"

print("String concatenation:", text1 + text2)

# Output:
#
# Numeric addition: 1
# String concatenation: 01
#
# Explanation:
#
# 0 + 1       -> Numeric addition -> 1
# "0" + "1"   -> Concatenation    -> "01"
#
# Python does not perform mathematical addition when both
# operands are strings.


# -----------------------------------------------------------------------------
# 12. WHY CAN'T WE DIRECTLY CONCATENATE A STRING AND AN INTEGER?
# -----------------------------------------------------------------------------

# Consider the following variables:

city = "New-York"
temperature = 35

# The following operation is INVALID:
#
# weather_message = "Temperature: " + temperature
#
# Why?
#
# Because the + operator cannot directly concatenate a string
# and an integer.
#
# Python raises:
#
# TypeError: can only concatenate str (not "int") to str
#
# To solve this, we need to convert the integer into a string.


# -----------------------------------------------------------------------------
# 13. CONVERTING NUMERIC VALUES USING str()
# -----------------------------------------------------------------------------

# The str() function converts a value into its string representation.
#
# Syntax:
#
#       str(value)
#
# After conversion, we can concatenate the resulting string
# with other strings.

city = "New-York"
temperature = 35

temperature_text = str(temperature)

weather_message = (
    "At the city " + city +
    ", the temperature recorded is " +
    temperature_text
)

print(weather_message)

# Explanation:
#
# city = "New-York"
# temperature = 35
#
# str(temperature) converts 35 into "35".
#
# Now all operands being combined with + are strings.
#
# The final output is:
#
# At the city New-York, the temperature recorded is 35


# -----------------------------------------------------------------------------
# 14. CHECKING THE DATA TYPE BEFORE AND AFTER CONVERSION
# -----------------------------------------------------------------------------

value = 100

print("Original value:", value)
print("Original type:", type(value))

converted_value = str(value)

print("Converted value:", converted_value)
print("Converted type:", type(converted_value))

# The value has been converted from int to str.
#
# Remember:
# Printing a number and printing a string containing digits
# may look similar, but their data types are different.


# =============================================================================
# END OF STRING QUOTES, COMPARISON AND CONCATENATION
# =============================================================================
