# Question 7
# Write a script to trim leading whitespace characters from a string, S.

# Corrected answer
# The original removes all whitespace, including spaces between words.
S = input("Enter a string: ")
print(S.lstrip())


# Original notebook answer for reference
# S = input("Enter a string: ")

# result = ""
# for ch in S:
#     if not ch.isspace():
#         result += ch

# print(result)
