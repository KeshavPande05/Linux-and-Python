# Question 6
# Write print alternate characters of a string, S

s = input("Enter the String")

for i in range(len(s)):
    if i % 2 == 0:
        print(s[i], end=" ")
