
# =============================================================================
# PYTHON STRINGS - PART 4: STRING INDEXING AND SLICING
# =============================================================================
#
# Topics Covered:
#   1. Introduction to String Indexing
#   2. Positive Indexing
#   3. Accessing the Last Character
#   4. IndexError and Valid Index Ranges
#   5. Negative Indexing
#   6. Positive vs Negative Indexing
#   7. Introduction to String Slicing
#   8. Slicing Syntax and Boundary Rules
#   9. Specifying Start and End Positions
#  10. Omitting Start and End Positions
#  11. Extracting the Entire String
#  12. Negative Indexing in Slicing
#  13. Slicing with Step Values
#  14. Extracting Characters at Even Indexes
#  15. Reverse Slicing
#  16. Common Slicing Mistakes
#
# =============================================================================


# -----------------------------------------------------------------------------
# 1. INTRODUCTION TO STRING INDEXING
# -----------------------------------------------------------------------------

# Indexing is the process of accessing an individual element
# from a sequence using its position.
#
# Python strings are sequences of Unicode code points.
# Therefore, we can access individual characters using indexes.
#
# Syntax:
#
#       string_name[index]
#
# Python supports two types of indexing:
#
#       1. Positive Indexing
#       2. Negative Indexing


# -----------------------------------------------------------------------------
# 2. POSITIVE INDEXING
# -----------------------------------------------------------------------------

# Positive indexing starts from 0 and moves towards the end
# of the string.
#
# Consider the following string:

wrd = "Python"

# Character:       P   y   t   h   o   n
# Positive Index:  0   1   2   3   4   5
#
# Since the string contains 6 characters:
#
#       Length = 6
#       First index = 0
#       Last index = 6 - 1 = 5
#
# General formula:
#
#       Last valid index = len(string) - 1


print("First character:", wrd[0])
print("Second character:", wrd[1])
print("Third character:", wrd[2])
print("Fourth character:", wrd[3])


# -----------------------------------------------------------------------------
# 3. ACCESSING THE LAST CHARACTER
# -----------------------------------------------------------------------------

# What happens if we try to access:
#
#       wrd[len(wrd)]
#
# Since len(wrd) returns 6, the expression becomes:
#
#       wrd[6]
#
# But the valid indexes are only 0 to 5.
#
# Therefore, accessing wrd[6] raises an IndexError.
#
# Uncomment the following line to observe the error:
#
# print(wrd[len(wrd)])


# To access the last character using positive indexing,
# we subtract 1 from the length.

print("Last character of the string:", wrd[len(wrd) - 1])

# Output:
# n


# -----------------------------------------------------------------------------
# 4. UNDERSTANDING INDEXERROR
# -----------------------------------------------------------------------------

# IndexError occurs when we attempt to access an index
# that does not exist in a sequence.
#
# For a string of length n:
#
# Positive indexing:
#       0 to n-1
#
# Negative indexing:
#       -n to -1
#
# Example:

name = "Arjun"

print("String length:", len(name))
print("Last valid index:", len(name) - 1)

# Valid indexes:
# 0, 1, 2, 3, 4
#
# Invalid indexes:
# 5, 6, 7, etc.
#
# Uncomment to observe the error:
#
# print(name[5])


# -----------------------------------------------------------------------------
# 5. NEGATIVE INDEXING
# -----------------------------------------------------------------------------

# Python provides another indexing mechanism called
# NEGATIVE INDEXING.
#
# Unlike positive indexing, which starts from the beginning,
# negative indexing starts from the end of the string.
#
# The last character always has index -1.
#
# Consider:

wrd = "Python"

# Character:        P    y    t    h    o    n
# Positive Index:   0    1    2    3    4    5
# Negative Index:  -6   -5   -4   -3   -2   -1
#
# Negative indexing moves from right to left.
#
# General rule:
#
#       First negative index = -1
#       Last negative index  = -len(string)


print("Last character:", wrd[-1])
print("Second-last character:", wrd[-2])
print("Third-last character:", wrd[-3])


# -----------------------------------------------------------------------------
# 6. POSITIVE INDEXING VS NEGATIVE INDEXING
# -----------------------------------------------------------------------------

# Both indexing approaches can access the same characters.
#
# The only difference is the direction from which
# we calculate their positions.

wrd = "Python"

print("First character using positive indexing:", wrd[0])
print("First character using negative indexing:", wrd[-len(wrd)])

print("Last character using positive indexing:", wrd[len(wrd) - 1])
print("Last character using negative indexing:", wrd[-1])

# Explanation:
#
# wrd[0] and wrd[-6] both access P.
#
# wrd[5] and wrd[-1] both access n.
#
# Both approaches access the same string.
# They simply use different index representations.


# -----------------------------------------------------------------------------
# 7. INTRODUCTION TO STRING SLICING
# -----------------------------------------------------------------------------

# Indexing retrieves one individual character.
#
# But what if we want to extract multiple characters
# from a string?
#
# This is where SLICING becomes useful.
#
# Slicing allows us to extract a portion of a sequence
# without modifying the original sequence.
#
# The extracted portion is called a slice.
#
# Syntax:
#
#       string_name[start:end]
#
# Boundary rules:
#
#       start -> Inclusive
#       end   -> Exclusive
#
# Mathematical representation:
#
#       [start, end)
#
# This means the starting index is included,
# but the ending index is excluded.


# -----------------------------------------------------------------------------
# 8. BASIC STRING SLICING
# -----------------------------------------------------------------------------

example = "Python Programming"

# Suppose we want to extract the word "Python".
#
# Character: P y t h o n   P r o g r a m m i n g
# Index:     0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
#
# We want indexes 0 through 5.
#
# Therefore, we specify:
#
#       start = 0
#       end   = 6
#
# Remember:
# Index 6 is excluded.

new_str = example[0:6]

print("Extracted string:", new_str)

# Output:
# Python


# -----------------------------------------------------------------------------
# 9. UNDERSTANDING START AND END POSITIONS
# -----------------------------------------------------------------------------

# Consider another example:

language = "Python"

# Extract characters from index 1 to index 4.
#
# Character: P   y   t   h   o   n
# Index:     0   1   2   3   4   5
#
# Expression:
#
#       language[1:4]
#
# Included indexes:
#       1, 2, 3
#
# Excluded index:
#       4

print(language[1:4])

# Output:
# yth


# -----------------------------------------------------------------------------
# 10. OMITTING THE START INDEX
# -----------------------------------------------------------------------------

# We can skip the starting index in a slicing expression.
#
# Syntax:
#
#       string[:end]
#
# When the starting index is omitted, Python assumes it is 0.
#
# Therefore:
#
#       string[:6]
#
# is equivalent to:
#
#       string[0:6]


example = "Python Programming"

print(example[:6])

# Output:
# Python


# -----------------------------------------------------------------------------
# 11. OMITTING THE END INDEX
# -----------------------------------------------------------------------------

# We can also skip the ending index.
#
# Syntax:
#
#       string[start:]
#
# When the ending index is omitted, Python continues
# until the end of the string.
#
# Example:

example = "Python Programming"

print(example[7:])

# Output:
# Programming
#
# Explanation:
#
# Starting index = 7
# Ending index   = End of string
#
# Python automatically extracts the remaining characters.


# -----------------------------------------------------------------------------
# 12. EXTRACTING THE ENTIRE STRING
# -----------------------------------------------------------------------------

# What if we omit both the start and end indexes?
#
# Syntax:
#
#       string[:]
#
# Python extracts the complete string.

example = "Python Programming"

print(example[:])

# Output:
# Python Programming
#
# Important:
# Slicing creates a new string object.
# It does not modify the original string.


# -----------------------------------------------------------------------------
# 13. NEGATIVE INDEXING IN SLICING
# -----------------------------------------------------------------------------

# Negative indexes can also be used inside slicing.
#
# Consider:

example = "Python Programming"

# Character:       P y t h o n   P r o g r a m m i n g
# Positive index:  0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
#
# Negative index: -18 -17 -16 -15 -14 -13 -12 -11 -10 -9 -8 -7
#                  -6  -5  -4  -3  -2  -1
#
# Suppose we want to extract "Programming".
#
# We can use:
#
#       example[-11:]
#
# This begins at the negative index -11 and continues
# until the end of the string.


neg_slice = example[-11:]

print("The slice using negative indexing is:", neg_slice)

# Output:
# Programming


# Another example:

word = "Programming"

print(word[-5:])

# Output:
# mming


# -----------------------------------------------------------------------------
# 14. INTRODUCTION TO STEP VALUES IN SLICING
# -----------------------------------------------------------------------------

# So far, we have used only two parameters:
#
#       start
#       end
#
# Python slicing also supports a third parameter called STEP.
#
# Syntax:
#
#       string[start:end:step]
#
# Parameters:
#
#       start -> Starting index (inclusive)
#       end   -> Ending index (exclusive)
#       step  -> Distance between selected indexes
#
# The default value of step is 1.
#
# A step value of 1 means Python moves through the string
# one position at a time.
#
# Example:
#
#       string[0:6:1]
#
# Selected indexes:
#       0, 1, 2, 3, 4, 5


word = "Python"

print(word[0:6:1])

# Output:
# Python


# -----------------------------------------------------------------------------
# 15. USING STEP TO SKIP CHARACTERS
# -----------------------------------------------------------------------------

# What if we want to select every second character?
#
# We can specify step = 2.
#
# Example:

example = "Python Programming"

even_slice = example[0:18:2]

print("Characters at alternate indexes:", even_slice)

# Explanation:
#
# Starting index = 0
# Ending index   = 18 (exclusive)
# Step           = 2
#
# Selected indexes:
#
#       0, 2, 4, 6, 8, 10, 12, 14, 16
#
# The corresponding characters are selected.
#
# IMPORTANT:
# Step 2 means moving two index positions forward.
# It does not mean selecting only even-valued characters.


# -----------------------------------------------------------------------------
# 16. EXTRACTING CHARACTERS AT EVEN AND ODD INDEXES
# -----------------------------------------------------------------------------

# We can use slicing to extract characters at even indexes.

word = "ABCDEFGHIJ"

even_indexes = word[::2]

print("Characters at even indexes:", even_indexes)

# Output:
# ACEGI
#
# Indexes selected:
# 0, 2, 4, 6, 8


# Similarly, we can extract characters at odd indexes.

odd_indexes = word[1::2]

print("Characters at odd indexes:", odd_indexes)

# Output:
# BDFHJ
#
# Indexes selected:
# 1, 3, 5, 7, 9


# -----------------------------------------------------------------------------
# 17. REVERSE SLICING USING NEGATIVE STEP
# -----------------------------------------------------------------------------

# The step value can also be negative.
#
# A negative step tells Python to move backwards
# through the sequence.
#
# The most common reverse slicing expression is:
#
#       string[::-1]
#
# This extracts the entire string in reverse order.


word = "Python"

reversed_word = word[::-1]

print("Original string:", word)
print("Reversed string:", reversed_word)

# Output:
# Original string: Python
# Reversed string: nohtyP


# We can also reverse a specific portion of a string.

word = "ABCDEFGHIJ"

print(word[8:2:-1])

# Output:
# IHG FED? 
#
# More precisely, the selected characters are:
# I H G F E D
#
# The indexes are:
# 8, 7, 6, 5, 4, 3
#
# Index 2 is excluded.


# -----------------------------------------------------------------------------
# 18. COMMON SLICING MISTAKES
# -----------------------------------------------------------------------------

# MISTAKE 1:
#
# Confusing the end index as inclusive.
#
# Example:

word = "Python"

print(word[0:3])

# Output:
# Pyt
#
# Index 3 is excluded.
# Therefore, the result contains only indexes 0, 1, and 2.


# MISTAKE 2:
#
# Using an invalid indexing position.
#
# Indexing:
#
#       word[10]
#
# Raises IndexError.
#
# However, slicing behaves differently.


# MISTAKE 3:
#
# Using a slicing boundary greater than the string length.
#
# Slicing generally does not raise IndexError merely because
# its start or end boundary exceeds the sequence length.

print(word[0:100])

# Output:
# Python
#
# Python simply returns the available characters.


# MISTAKE 4:
#
# Using step = 0.
#
# A slicing step cannot be zero.
#
# Uncomment to observe the error:
#
# print(word[0:5:0])
#
# ValueError: slice step cannot be zero


# -----------------------------------------------------------------------------
# 19. INDEXING VS SLICING
# -----------------------------------------------------------------------------

# INDEXING:
# Returns one individual element.
#
# Syntax:
#       string[index]
#
# SLICING:
# Returns a portion of a sequence.
#
# Syntax:
#       string[start:end:step]


word = "Python"

print("Indexing result:", word[2])
print("Slicing result:", word[1:4])

# Output:
# Indexing result: t
# Slicing result: yth


# =============================================================================
# END OF STRING INDEXING AND SLICING
# =============================================================================
