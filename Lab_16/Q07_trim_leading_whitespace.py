# Question 7
# Write a script to trim leading whitespace characters from a string, S.

 S = input("Enter a string: ")

result = ""
for ch in S:
     if not ch.isspace():
         result += ch

print(result)
