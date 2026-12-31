# Question 5
# Write a script to print the first half of a string, S.

# Answer from the notebook
string =input("Enter the String")
n= len(string) //2

for i in range(n):
    print(string[i] ,end = " ")
